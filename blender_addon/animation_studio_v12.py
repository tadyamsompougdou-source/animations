bl_info = {
    "name": "Animation Studio V12",
    "author": "Animation Studio",
    "version": (12, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Outils pédagogiques légers de blocking et rig simple",
    "category": "Animation",
}

import bpy
from mathutils import Vector

PARTS = {
    "AS_Bassin": ("AS_Hips", (0, 0, 1.00), (0.36, 0.23, 0.23)),
    "AS_Torse": ("AS_Spine", (0, 0, 1.57), (0.31, 0.22, 0.48)),
    "AS_Tete": ("AS_Head", (0, 0, 2.25), (0.23, 0.23, 0.25)),
    "AS_Bras_G": ("AS_UpperArm.L", (-0.43, 0, 1.58), (0.12, 0.13, 0.43)),
    "AS_Bras_D": ("AS_UpperArm.R", (0.43, 0, 1.58), (0.12, 0.13, 0.43)),
    "AS_Jambe_G": ("AS_Thigh.L", (-0.17, 0, 0.48), (0.15, 0.16, 0.48)),
    "AS_Jambe_D": ("AS_Thigh.R", (0.17, 0, 0.48), (0.15, 0.16, 0.48)),
}

def get_collection(context):
    return context.collection or context.scene.collection

class ANIMSTUDIO_OT_scene(bpy.types.Operator):
    bl_idname = "animstudio_v12.scene"
    bl_label = "Préparer une scène légère"
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        col = get_collection(context)
        if not bpy.data.objects.get("AS12_Sol"):
            bpy.ops.mesh.primitive_plane_add(size=12)
            context.object.name = "AS12_Sol"
        if not bpy.data.objects.get("AS12_Camera"):
            data = bpy.data.cameras.new("AS12_Camera")
            cam = bpy.data.objects.new("AS12_Camera", data)
            col.objects.link(cam)
            cam.location = (6, -9, 5)
            cam.rotation_euler = (Vector((0, 0, 1.2)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
            context.scene.camera = cam
        if not bpy.data.objects.get("AS12_Lumiere"):
            data = bpy.data.lights.new("AS12_Lumiere", 'AREA')
            light = bpy.data.objects.new("AS12_Lumiere", data)
            col.objects.link(light)
            light.location = (2, -4, 6)
            data.energy = 650
            data.shape = 'DISK'
            data.size = 4
        try:
            context.scene.render.engine = 'BLENDER_EEVEE_NEXT'
        except Exception:
            try:
                context.scene.render.engine = 'BLENDER_EEVEE'
            except Exception:
                pass
        self.report({'INFO'}, "Scène légère préparée.")
        return {'FINISHED'}

class ANIMSTUDIO_OT_proxy(bpy.types.Operator):
    bl_idname = "animstudio_v12.proxy"
    bl_label = "Créer le mannequin"
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        for name in list(PARTS):
            old = bpy.data.objects.get(name)
            if old:
                bpy.data.objects.remove(old, do_unlink=True)
        old_rig = bpy.data.objects.get("AS12_Rig")
        if old_rig:
            bpy.data.objects.remove(old_rig, do_unlink=True)
        for name, (_bone, loc, scale) in PARTS.items():
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, location=loc)
            obj = context.object
            obj.name = name
            obj.scale = scale
            bpy.ops.object.shade_smooth()
        self.report({'INFO'}, "Mannequin créé. Clique ensuite sur Créer le rig simple.")
        return {'FINISHED'}

class ANIMSTUDIO_OT_rig(bpy.types.Operator):
    bl_idname = "animstudio_v12.rig"
    bl_label = "Créer le rig simple"
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        if not all(bpy.data.objects.get(n) for n in PARTS):
            self.report({'WARNING'}, "Crée d'abord le mannequin.")
            return {'CANCELLED'}
        old = bpy.data.objects.get("AS12_Rig")
        if old:
            bpy.data.objects.remove(old, do_unlink=True)
        arm_data = bpy.data.armatures.new("AS12_Armature")
        arm = bpy.data.objects.new("AS12_Rig", arm_data)
        get_collection(context).objects.link(arm)
        bpy.context.view_layer.objects.active = arm
        arm.select_set(True)
        bpy.ops.object.mode_set(mode='EDIT')
        bones = {
            "AS_Hips": ((0, 0, 0.88), (0, 0, 1.18), None),
            "AS_Spine": ((0, 0, 1.18), (0, 0, 2.02), "AS_Hips"),
            "AS_Head": ((0, 0, 2.02), (0, 0, 2.55), "AS_Spine"),
            "AS_UpperArm.L": ((0, 0, 1.86), (-0.62, 0, 1.38), "AS_Spine"),
            "AS_UpperArm.R": ((0, 0, 1.86), (0.62, 0, 1.38), "AS_Spine"),
            "AS_Thigh.L": ((-0.17, 0, 0.92), (-0.17, 0, 0.05), "AS_Hips"),
            "AS_Thigh.R": ((0.17, 0, 0.92), (0.17, 0, 0.05), "AS_Hips"),
        }
        made = {}
        for name, (head, tail, parent) in bones.items():
            b = arm_data.edit_bones.new(name)
            b.head, b.tail = head, tail
            made[name] = b
        for name, (_head, _tail, parent) in bones.items():
            if parent:
                made[name].parent = made[parent]
        bpy.ops.object.mode_set(mode='OBJECT')
        for obj_name, (bone_name, _loc, _scale) in PARTS.items():
            obj = bpy.data.objects[obj_name]
            world = obj.matrix_world.copy()
            obj.parent = arm
            obj.parent_type = 'BONE'
            obj.parent_bone = bone_name
            pose_bone = arm.pose.bones.get(bone_name)
            if pose_bone:
                obj.matrix_parent_inverse = (arm.matrix_world @ pose_bone.matrix).inverted()
            obj.matrix_world = world
        arm.show_in_front = True
        arm_data.display_type = 'OCTAHEDRAL'
        self.report({'INFO'}, "Rig pédagogique créé. Sélectionne l'armature et passe en Pose Mode.")
        return {'FINISHED'}

class ANIMSTUDIO_OT_walk(bpy.types.Operator):
    bl_idname = "animstudio_v12.walk"
    bl_label = "Créer un blocking de marche"
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        arm = bpy.data.objects.get("AS12_Rig")
        if not arm or arm.type != 'ARMATURE':
            self.report({'WARNING'}, "Crée le mannequin et le rig avant la marche.")
            return {'CANCELLED'}
        scene = context.scene
        scene.frame_start, scene.frame_end = 1, 25
        hips = arm.pose.bones.get("AS_Hips")
        left = arm.pose.bones.get("AS_Thigh.L")
        right = arm.pose.bones.get("AS_Thigh.R")
        spine = arm.pose.bones.get("AS_Spine")
        poses = [(1, 0.00, -0.32, 0.32), (7, 0.07, 0.22, -0.22),
                 (13, 0.00, 0.32, -0.32), (19, 0.07, -0.22, 0.22),
                 (25, 0.00, -0.32, 0.32)]
        for frame, bob, lrot, rrot in poses:
            scene.frame_set(frame)
            hips.location.z = bob
            hips.keyframe_insert(data_path="location", frame=frame, group="Bassin")
            left.rotation_mode = 'XYZ'
            right.rotation_mode = 'XYZ'
            left.rotation_euler.x = lrot
            right.rotation_euler.x = rrot
            left.keyframe_insert(data_path="rotation_euler", frame=frame, group="Jambe G")
            right.keyframe_insert(data_path="rotation_euler", frame=frame, group="Jambe D")
            spine.rotation_euler.y = -bob * 0.35
            spine.keyframe_insert(data_path="rotation_euler", frame=frame, group="Torse")
        if arm.animation_data and arm.animation_data.action:
            action = arm.animation_data.action
            if hasattr(action, "fcurves"):
                for fc in action.fcurves:
                    for key in fc.keyframe_points:
                        key.interpolation = 'BEZIER'
        scene.frame_set(1)
        self.report({'INFO'}, "Blocking créé : ajuste les contacts et le glissement des pieds.")
        return {'FINISHED'}

class ANIMSTUDIO_OT_markers(bpy.types.Operator):
    bl_idname = "animstudio_v12.markers"
    bl_label = "Ajouter les marqueurs du pipeline"
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        scene = context.scene
        for name, frame in [("Blocking", 1), ("Breakdown", 9), ("Spline", 17), ("Polish", 25)]:
            if not any(m.name == name for m in scene.timeline_markers):
                scene.timeline_markers.new(name, frame=frame)
        self.report({'INFO'}, "Marqueurs de pipeline ajoutés.")
        return {'FINISHED'}

class ANIMSTUDIO_OT_preview(bpy.types.Operator):
    bl_idname = "animstudio_v12.preview"
    bl_label = "Réglages prévisualisation légère"
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        scene = context.scene
        scene.render.resolution_percentage = 35
        scene.render.fps = 24
        scene.render.image_settings.file_format = 'PNG'
        scene.render.engine = 'BLENDER_EEVEE_NEXT' if hasattr(scene, "eevee") else scene.render.engine
        self.report({'INFO'}, "Prévisualisation réglée à 35 %, 24 i/s, PNG.")
        return {'FINISHED'}

class ANIMSTUDIO_PT_panel(bpy.types.Panel):
    bl_label = "Animation Studio V12"
    bl_idname = "ANIMSTUDIO_PT_panel_v12"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"
    def draw(self, context):
        layout = self.layout
        layout.label(text="Scène et personnage")
        layout.operator("animstudio_v12.scene", icon='SCENE_DATA')
        layout.operator("animstudio_v12.proxy", icon='OUTLINER_OB_MESH')
        layout.operator("animstudio_v12.rig", icon='ARMATURE_DATA')
        layout.separator()
        layout.label(text="Animation")
        layout.operator("animstudio_v12.walk", icon='ACTION')
        layout.operator("animstudio_v12.markers", icon='MARKER')
        layout.separator()
        layout.operator("animstudio_v12.preview", icon='RENDER_STILL')
        layout.label(text="Rig de blocage pédagogique", icon='INFO')

CLASSES = (ANIMSTUDIO_OT_scene, ANIMSTUDIO_OT_proxy, ANIMSTUDIO_OT_rig,
           ANIMSTUDIO_OT_walk, ANIMSTUDIO_OT_markers, ANIMSTUDIO_OT_preview,
           ANIMSTUDIO_PT_panel)

def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()
