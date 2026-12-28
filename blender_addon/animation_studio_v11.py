bl_info = {
    "name": "Animation Studio V11",
    "author": "Animation Studio",
    "version": (11, 2, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Outils légers de préparation de scène et de blocage d'animation",
    "category": "Animation",
}

import bpy
from mathutils import Vector


class ANIMSTUDIO_OT_prepare_scene(bpy.types.Operator):
    bl_idname = "animstudio.prepare_scene"
    bl_label = "Préparer la scène"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        col = context.collection or context.scene.collection
        if bpy.data.objects.get("AS_Sol") is None:
            bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
            context.object.name = "AS_Sol"
        if bpy.data.objects.get("AS_Camera") is None:
            data = bpy.data.cameras.new("AS_Camera")
            cam = bpy.data.objects.new("AS_Camera", data)
            col.objects.link(cam)
            cam.location = (7, -10, 6)
            cam.rotation_euler = (Vector((0, 0, 1.2)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
            context.scene.camera = cam
        if bpy.data.objects.get("AS_Lumiere") is None:
            data = bpy.data.lights.new("AS_Lumiere", type='AREA')
            light = bpy.data.objects.new("AS_Lumiere", data)
            col.objects.link(light)
            light.location = (2, -4, 7)
            data.energy = 900
            data.shape = 'DISK'
            data.size = 5
        try:
            context.scene.render.engine = 'BLENDER_EEVEE_NEXT'
        except Exception:
            context.scene.render.engine = 'BLENDER_EEVEE'
        self.report({'INFO'}, "Scène de départ préparée.")
        return {'FINISHED'}


class ANIMSTUDIO_OT_create_proxy(bpy.types.Operator):
    bl_idname = "animstudio.create_proxy"
    bl_label = "Créer le personnage proxy"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        parts = [
            ("AS_Bassin", (0, 0, 1.05), (0.42, 0.25, 0.24)),
            ("AS_Torse", (0, 0, 1.65), (0.34, 0.23, 0.55)),
            ("AS_Tete", (0, 0, 2.35), (0.25, 0.25, 0.28)),
            ("AS_Bras_G", (-0.48, 0, 1.62), (0.13, 0.14, 0.48)),
            ("AS_Bras_D", (0.48, 0, 1.62), (0.13, 0.14, 0.48)),
            ("AS_Jambe_G", (-0.18, 0, 0.48), (0.16, 0.17, 0.5)),
            ("AS_Jambe_D", (0.18, 0, 0.48), (0.16, 0.17, 0.5)),
        ]
        for name, loc, scale in parts:
            old = bpy.data.objects.get(name)
            if old:
                bpy.data.objects.remove(old, do_unlink=True)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, location=loc)
            obj = context.object
            obj.name = name
            obj.scale = scale
            bpy.ops.object.shade_smooth()
        self.report({'INFO'}, "Proxy créé. Lance ensuite le blocage de marche.")
        return {'FINISHED'}


class ANIMSTUDIO_OT_walk_blocking(bpy.types.Operator):
    bl_idname = "animstudio.walk_blocking"
    bl_label = "Animer une marche (blocage)"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        pelvis = bpy.data.objects.get("AS_Bassin")
        left = bpy.data.objects.get("AS_Jambe_G")
        right = bpy.data.objects.get("AS_Jambe_D")
        if not all((pelvis, left, right)):
            self.report({'WARNING'}, "Crée d'abord le personnage proxy.")
            return {'CANCELLED'}
        scene = context.scene
        scene.frame_start, scene.frame_end = 1, 24
        poses = [(1, 0.00, -0.35, 0.35), (7, 0.08, 0.25, -0.25),
                 (13, 0.00, 0.35, -0.35), (19, 0.08, -0.25, 0.25),
                 (25, 0.00, -0.35, 0.35)]
        for frame, lift, lrot, rrot in poses:
            pelvis.location.z = 1.05 + lift
            pelvis.keyframe_insert(data_path="location", frame=frame)
            left.rotation_euler.x = lrot
            left.keyframe_insert(data_path="rotation_euler", frame=frame)
            right.rotation_euler.x = rrot
            right.keyframe_insert(data_path="rotation_euler", frame=frame)
        for obj in (pelvis, left, right):
            action = obj.animation_data.action if obj.animation_data else None
            if action:
                for fc in action.fcurves:
                    for key in fc.keyframe_points:
                        key.interpolation = 'BEZIER'
        scene.frame_set(1)
        self.report({'INFO'}, "Blocage de marche ajouté.")
        return {'FINISHED'}


class ANIMSTUDIO_PT_panel(bpy.types.Panel):
    bl_label = "Animation Studio V11"
    bl_idname = "ANIMSTUDIO_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Outils de démarrage")
        layout.operator("animstudio.prepare_scene", icon='SCENE_DATA')
        layout.operator("animstudio.create_proxy", icon='ARMATURE_DATA')
        layout.operator("animstudio.walk_blocking", icon='ACTION')
        layout.separator()
        layout.label(text="Mannequin proxy de démonstration", icon='INFO')


classes = (ANIMSTUDIO_OT_prepare_scene, ANIMSTUDIO_OT_create_proxy,
           ANIMSTUDIO_OT_walk_blocking, ANIMSTUDIO_PT_panel)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
