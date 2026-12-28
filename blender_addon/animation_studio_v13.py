bl_info = {
    "name": "Animation Studio V13",
    "author": "Animation Studio",
    "version": (13, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Rig pédagogique avec contrôleurs IK de jambes et outils de blocking",
    "category": "Animation",
}
import bpy
from mathutils import Vector

# Prototype de rig : primitives rigides, sans skinning de maillage organique.
PARTS = {
    "AS13_Bassin": ("Hips", (0, 0, 1.02), (0.34, 0.23, 0.22)),
    "AS13_Torse": ("Spine", (0, 0, 1.57), (0.30, 0.22, 0.48)),
    "AS13_Tete": ("Head", (0, 0, 2.27), (0.23, 0.23, 0.25)),
    "AS13_BrasSup_G": ("UpperArm.L", (-0.42, 0, 1.70), (0.12, 0.13, 0.27)),
    "AS13_BrasInf_G": ("Forearm.L", (-0.57, 0, 1.37), (0.10, 0.11, 0.24)),
    "AS13_BrasSup_D": ("UpperArm.R", (0.42, 0, 1.70), (0.12, 0.13, 0.27)),
    "AS13_BrasInf_D": ("Forearm.R", (0.57, 0, 1.37), (0.10, 0.11, 0.24)),
    "AS13_Cuisse_G": ("Thigh.L", (-0.17, 0, 0.76), (0.15, 0.16, 0.29)),
    "AS13_Mollet_G": ("Shin.L", (-0.17, 0, 0.29), (0.12, 0.13, 0.25)),
    "AS13_Pied_G": ("Foot.L", (-0.17, -0.13, 0.08), (0.14, 0.25, 0.09)),
    "AS13_Cuisse_D": ("Thigh.R", (0.17, 0, 0.76), (0.15, 0.16, 0.29)),
    "AS13_Mollet_D": ("Shin.R", (0.17, 0, 0.29), (0.12, 0.13, 0.25)),
    "AS13_Pied_D": ("Foot.R", (0.17, -0.13, 0.08), (0.14, 0.25, 0.09)),
}
BONES = {
    "Hips": ((0,0,0.92),(0,0,1.18),None),
    "Spine": ((0,0,1.18),(0,0,2.03),"Hips"),
    "Head": ((0,0,2.03),(0,0,2.55),"Spine"),
    "UpperArm.L": ((0,0,1.88),(-0.48,0,1.55),"Spine"),
    "Forearm.L": ((-0.48,0,1.55),(-0.62,0,1.12),"UpperArm.L"),
    "UpperArm.R": ((0,0,1.88),(0.48,0,1.55),"Spine"),
    "Forearm.R": ((0.48,0,1.55),(0.62,0,1.12),"UpperArm.R"),
    "Thigh.L": ((-0.17,0,0.94),(-0.17,0,0.48),"Hips"),
    "Shin.L": ((-0.17,0,0.48),(-0.17,0,0.10),"Thigh.L"),
    "Foot.L": ((-0.17,0,0.10),(-0.17,-0.34,0.08),"Shin.L"),
    "Thigh.R": ((0.17,0,0.94),(0.17,0,0.48),"Hips"),
    "Shin.R": ((0.17,0,0.48),(0.17,0,0.10),"Thigh.R"),
    "Foot.R": ((0.17,0,0.10),(0.17,-0.34,0.08),"Shin.R"),
}

def collection(context):
    return context.collection or context.scene.collection

def remove_named(name):
    obj = bpy.data.objects.get(name)
    if obj:
        bpy.data.objects.remove(obj, do_unlink=True)

class AS13_OT_scene(bpy.types.Operator):
    bl_idname = "as13.prepare_scene"
    bl_label = "Préparer la scène"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, context):
        col = collection(context)
        if not bpy.data.objects.get("AS13_Sol"):
            bpy.ops.mesh.primitive_plane_add(size=12)
            context.object.name = "AS13_Sol"
        cam = bpy.data.objects.get("AS13_Camera")
        if not cam:
            data = bpy.data.cameras.new("AS13_Camera")
            cam = bpy.data.objects.new("AS13_Camera", data)
            col.objects.link(cam)
            cam.location = (6,-9,4.8)
            cam.rotation_euler = (Vector((0,0,1.2))-cam.location).to_track_quat('-Z','Y').to_euler()
        if cam.type == 'CAMERA' and not context.scene.camera:
            context.scene.camera = cam
        if not bpy.data.objects.get("AS13_Lumiere"):
            data = bpy.data.lights.new("AS13_Lumiere",'AREA')
            light = bpy.data.objects.new("AS13_Lumiere",data); col.objects.link(light)
            light.location=(2,-4,6); data.energy=700; data.shape='DISK'; data.size=4
        try: context.scene.render.engine='BLENDER_EEVEE_NEXT'
        except Exception:
            try: context.scene.render.engine='BLENDER_EEVEE'
            except Exception: pass
        self.report({'INFO'},"Scène de départ créée.")
        return {'FINISHED'}

class AS13_OT_proxy(bpy.types.Operator):
    bl_idname="as13.create_proxy"; bl_label="Créer le mannequin"; bl_options={'REGISTER','UNDO'}
    def execute(self,context):
        if context.object and context.object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        # Nettoyer les objets générés par les versions précédentes.
        for name in (
            "AS16_Corps_Skinned", "AS13_Rig",
            "AS13_Foot_CTRL.L", "AS13_Foot_CTRL.R",
            "AS13_Knee_POLE.L", "AS13_Knee_POLE.R",
            "AS14_Hand_CTRL.L", "AS14_Hand_CTRL.R",
            "AS14_Elbow_POLE.L", "AS14_Elbow_POLE.R",
            "AS15_Face_CTRL.Jaw", "AS15_Face_CTRL.Eye.L",
            "AS15_Face_CTRL.Eye.R", "AS15_Face_CTRL.Brow.L",
            "AS15_Face_CTRL.Brow.R", "AS15_Face_CTRL.Mouth",
            "AS16_Ancre_L", "AS16_Ancre_R",
        ):
            remove_named(name)
        for obj in list(bpy.data.objects):
            if obj.name.startswith(("AS19_Heel_", "AS19_Ball_", "AS19_Toe_")):
                remove_named(obj.name)
        for n in list(PARTS):
            remove_named(n)
        for name,(_bone,loc,scale) in PARTS.items():
            is_head = name == "AS13_Tete"
            bpy.ops.mesh.primitive_uv_sphere_add(
                segments=32 if is_head else 16,
                ring_count=20 if is_head else 8,
                location=loc
            )
            ob=context.object; ob.name=name; ob.scale=scale
            bpy.ops.object.shade_smooth()
        self.report({'INFO'},"Mannequin segmenté créé.")
        return {'FINISHED'}

class AS13_OT_rig(bpy.types.Operator):
    bl_idname="as13.create_rig"; bl_label="Créer le rig IK"; bl_options={'REGISTER','UNDO'}
    def execute(self,context):
        if context.object and context.object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        if not all(bpy.data.objects.get(n) for n in PARTS):
            self.report({'WARNING'},"Crée d'abord le mannequin."); return {'CANCELLED'}
        remove_named("AS13_Rig")
        ad=bpy.data.armatures.new("AS13_Armature"); arm=bpy.data.objects.new("AS13_Rig",ad)
        collection(context).objects.link(arm)
        bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); context.view_layer.objects.active=arm
        bpy.ops.object.mode_set(mode='EDIT')
        made={}
        for name,(head,tail,parent) in BONES.items():
            b=ad.edit_bones.new(name); b.head=head; b.tail=tail; made[name]=b
        for name,(_h,_t,parent) in BONES.items():
            if parent: made[name].parent=made[parent]
        bpy.ops.object.mode_set(mode='OBJECT')
        for obj_name,(bone_name,_loc,_scale) in PARTS.items():
            ob=bpy.data.objects[obj_name]; world=ob.matrix_world.copy()
            ob.parent=arm; ob.parent_type='BONE'; ob.parent_bone=bone_name
            pb=arm.pose.bones.get(bone_name)
            if pb: ob.matrix_parent_inverse=(arm.matrix_world @ pb.matrix).inverted()
            ob.matrix_world=world
        arm.show_in_front=True; ad.display_type='OCTAHEDRAL'
        # Pieds contrôleurs et pôles de genou : objets Empty faciles à sélectionner.
        for side,x in (("L",-0.17),("R",0.17)):
            remove_named("AS13_Foot_CTRL."+side)
            remove_named("AS13_Knee_POLE."+side)
            target=bpy.data.objects.new("AS13_Foot_CTRL."+side,None)
            collection(context).objects.link(target); target.empty_display_type='CUBE'
            target.empty_display_size=0.18; target.location=(x,-0.02,0.10)
            pole=bpy.data.objects.new("AS13_Knee_POLE."+side,None)
            collection(context).objects.link(pole); pole.empty_display_type='SPHERE'
            pole.empty_display_size=0.10; pole.location=(x,-0.75,0.52)
            shin=arm.pose.bones["Shin."+side]
            ik=shin.constraints.new('IK'); ik.name="IK_Jambe_"+side
            ik.target=target; ik.pole_target=pole; ik.chain_count=2
            ik.pole_angle=0.0
            # Les contrôleurs sont visibles en dehors de l'armature.
        self.report({'INFO'},"Rig IK pédagogique créé : déplace les Empty Foot_CTRL et Knee_POLE.")
        return {'FINISHED'}

class AS13_OT_walk(bpy.types.Operator):
    bl_idname="as13.block_walk"; bl_label="Ajouter un blocking de marche"; bl_options={'REGISTER','UNDO'}
    def execute(self,context):
        arm=bpy.data.objects.get("AS13_Rig")
        if not arm:
            self.report({'WARNING'},"Crée le rig IK avant le blocking."); return {'CANCELLED'}
        scene=context.scene; scene.frame_start=1; scene.frame_end=25
        for side,phase in (("L",0),("R",12)):
            ctrl=bpy.data.objects.get("AS13_Foot_CTRL."+side)
            if not ctrl: continue
            base_x=-0.17 if side=="L" else 0.17
            keys=[(1+phase,0.0,0.10),(7+phase,0.20,0.20),(13+phase,0.0,0.10),(19+phase,-0.20,0.20),(25+phase,0.0,0.10)]
            for frame,dx,z in keys:
                f=((frame-1)%24)+1
                ctrl.location=(base_x+dx,-0.02,z)
                ctrl.keyframe_insert(data_path="location",frame=f,group="Pied "+side)
        hips=arm.pose.bones.get("Hips")
        if hips:
            for frame,z in ((1,0),(7,0.045),(13,0),(19,0.045),(25,0)):
                hips.location.z=z; hips.keyframe_insert(data_path="location",frame=frame,group="Bassin")
        if arm.animation_data and arm.animation_data.action:
            act=arm.animation_data.action
            if hasattr(act,"fcurves"):
                for fc in act.fcurves:
                    for kp in fc.keyframe_points: kp.interpolation='BEZIER'
        scene.frame_set(1)
        self.report({'INFO'},"Blocking de marche posé. Ajuste les contacts et le timing.")
        return {'FINISHED'}

class AS13_OT_markers(bpy.types.Operator):
    bl_idname="as13.pipeline_markers"; bl_label="Ajouter les marqueurs"; bl_options={'REGISTER','UNDO'}
    def execute(self,context):
        for name,frame in (("Blocking",1),("Breakdown",9),("Spline",17),("Polish",25)):
            if not any(m.name==name for m in context.scene.timeline_markers):
                context.scene.timeline_markers.new(name,frame=frame)
        self.report({'INFO'},"Marqueurs ajoutés."); return {'FINISHED'}

class AS13_OT_preview(bpy.types.Operator):
    bl_idname="as13.preview_settings"; bl_label="Prévisualisation légère"; bl_options={'REGISTER','UNDO'}
    def execute(self,context):
        s=context.scene; s.render.resolution_percentage=35; s.render.fps=24
        s.render.image_settings.file_format='PNG'
        self.report({'INFO'},"Prévisualisation réglée à 35 %, 24 i/s, PNG."); return {'FINISHED'}

class AS13_PT_panel(bpy.types.Panel):
    bl_label="Animation Studio V13"; bl_idname="AS13_PT_panel"
    bl_space_type='VIEW_3D'; bl_region_type='UI'; bl_category="Studio Anim"
    def draw(self,context):
        l=self.layout
        l.label(text="Scène")
        l.operator("as13.prepare_scene",icon='SCENE_DATA')
        l.operator("as13.create_proxy",icon='OUTLINER_OB_MESH')
        l.separator(); l.label(text="Rig et contrôleurs")
        l.operator("as13.create_rig",icon='ARMATURE_DATA')
        l.operator("as13.block_walk",icon='ACTION')
        l.separator(); l.operator("as13.pipeline_markers",icon='MARKER')
        l.operator("as13.preview_settings",icon='RENDER_STILL')
        l.label(text="Prototype IK : rig non-production",icon='INFO')

CLASSES=(AS13_OT_scene,AS13_OT_proxy,AS13_OT_rig,AS13_OT_walk,AS13_OT_markers,AS13_OT_preview,AS13_PT_panel)
def register():
    for cls in CLASSES: bpy.utils.register_class(cls)
def unregister():
    for cls in reversed(CLASSES): bpy.utils.unregister_class(cls)
if __name__=="__main__": register()
