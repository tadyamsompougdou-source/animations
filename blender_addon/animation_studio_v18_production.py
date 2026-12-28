bl_info = {'name': 'Animation Studio V18 - Outils de production', 'author': 'Animation Studio', 'version': (18, 0, 0), 'blender': (3, 6, 0), 'location': 'Vue 3D > Barre latérale > Studio Anim', 'description': 'Snapping IK FK, import BVH et préréglages de rendu', 'category': 'Animation'}
import bpy
from bpy.props import EnumProperty, BoolProperty

def get_rig():
    rig = bpy.data.objects.get('AS13_Rig')
    return rig if rig and rig.type == 'ARMATURE' else None

def limb_data(limb, side):
    if limb == 'LEG':
        return 'Thigh.' + side, 'Shin.' + side, 'AS13_Foot_CTRL.' + side, 'AS15_Legs_IK_FK', 'IK_Jambe_' + side
    return 'UpperArm.' + side, 'Forearm.' + side, 'AS14_Hand_CTRL.' + side, 'AS15_Arms_IK_FK', 'IK_Bras_' + side

def key_bone(pb, frame):
    pb.keyframe_insert(data_path='location', frame=frame, group='Animation Studio V18')
    if pb.rotation_mode == 'QUATERNION':
        pb.keyframe_insert(data_path='rotation_quaternion', frame=frame, group='Animation Studio V18')
    elif pb.rotation_mode == 'AXIS_ANGLE':
        pb.keyframe_insert(data_path='rotation_axis_angle', frame=frame, group='Animation Studio V18')
    else:
        pb.keyframe_insert(data_path='rotation_euler', frame=frame, group='Animation Studio V18')
    pb.keyframe_insert(data_path='scale', frame=frame, group='Animation Studio V18')

class AS18_OT_snap_switch(bpy.types.Operator):
    bl_idname = 'as18.snap_switch'
    bl_label = 'Basculer IK / FK avec snapping'
    bl_options = {'REGISTER', 'UNDO'}
    limb: EnumProperty(name='Membre', items=(('LEG', 'Jambe', ''), ('ARM', 'Bras', '')), default='LEG')
    side: EnumProperty(name='Côté', items=(('L', 'Gauche', ''), ('R', 'Droit', '')), default='L')
    target: EnumProperty(name='Mode cible', items=(('IK', 'IK', ''), ('FK', 'FK', '')), default='IK')
    insert_keys: BoolProperty(name='Insérer des clés', default=True)

    def execute(self, context):
        rig = get_rig()
        if not rig:
            self.report({'ERROR'}, 'Armature AS13_Rig introuvable.')
            return {'CANCELLED'}
        upper, lower, ctrl_name, prop, constraint_name = limb_data(self.limb, self.side)
        ctrl = bpy.data.objects.get(ctrl_name)
        upper_pb, lower_pb = rig.pose.bones.get(upper), rig.pose.bones.get(lower)
        if not upper_pb or not lower_pb or prop not in rig:
            self.report({'ERROR'}, 'Rig incomplet : installe V13, V14 et V15.')
            return {'CANCELLED'}
        ik = next((c for c in lower_pb.constraints if c.type == 'IK' and c.name == constraint_name), None)
        if not ik:
            self.report({'ERROR'}, 'Contrainte IK attendue introuvable.')
            return {'CANCELLED'}
        if self.target == 'IK' and not ctrl:
            self.report({'ERROR'}, 'Contrôleur absent : ' + ctrl_name)
            return {'CANCELLED'}
        context.view_layer.update()
        depsgraph = context.evaluated_depsgraph_get()
        evaluated_rig = rig.evaluated_get(depsgraph)
        evaluated_upper = evaluated_rig.pose.bones.get(upper)
        evaluated_lower = evaluated_rig.pose.bones.get(lower)
        if not evaluated_upper or not evaluated_lower:
            return {'CANCELLED'}
        upper_matrix = evaluated_upper.matrix.copy()
        lower_matrix = evaluated_lower.matrix.copy()
        frame = context.scene.frame_current
        if self.target == 'IK':
            ctrl.location = evaluated_rig.matrix_world @ evaluated_lower.tail
            context.view_layer.update()
            rig[prop] = 1.0
            context.view_layer.update()
            if self.insert_keys:
                ctrl.keyframe_insert(data_path='location', frame=frame, group='Animation Studio V18')
                rig.keyframe_insert(data_path='[\"' + prop + '\"]', frame=frame, group='Animation Studio V18')
        else:
            rig[prop] = 0.0
            context.view_layer.update()
            upper_pb.matrix = upper_matrix
            context.view_layer.update()
            lower_pb.matrix = lower_matrix
            context.view_layer.update()
            if self.insert_keys:
                key_bone(upper_pb, frame)
                key_bone(lower_pb, frame)
                rig.keyframe_insert(data_path='[\"' + prop + '\"]', frame=frame, group='Animation Studio V18')
        self.report({'INFO'}, 'Transfert vers ' + self.target + ' effectué. Vérifie la pose et les courbes.')
        return {'FINISHED'}

class AS18_OT_import_bvh(bpy.types.Operator):
    bl_idname = 'as18.import_bvh'
    bl_label = 'Importer une capture BVH'
    bl_options = {'REGISTER', 'UNDO'}
    filepath: bpy.props.StringProperty(subtype='FILE_PATH')
    filter_glob: bpy.props.StringProperty(default='*.bvh', options={'HIDDEN'})
    def execute(self, context):
        if not self.filepath.lower().endswith('.bvh'):
            self.report({'ERROR'}, 'Choisis un fichier .bvh.')
            return {'CANCELLED'}
        try:
            bpy.ops.import_anim.bvh(filepath=self.filepath, use_fps_scale=True)
        except Exception as exc:
            self.report({'ERROR'}, 'Import BVH impossible : ' + str(exc))
            return {'CANCELLED'}
        self.report({'INFO'}, 'BVH importé. Vérifie axes, échelle, hiérarchie et retargeting.')
        return {'FINISHED'}
    def invoke(self, context, event):
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}

class AS18_OT_render_preset(bpy.types.Operator):
    bl_idname = 'as18.render_preset'
    bl_label = 'Appliquer un préréglage de rendu'
    bl_options = {'REGISTER', 'UNDO'}
    quality: EnumProperty(name='Qualité', items=(('DRAFT', 'Brouillon', ''), ('FINAL', 'Final', '')), default='DRAFT')
    def execute(self, context):
        scene = context.scene
        scene.render.fps = 24
        scene.render.resolution_percentage = 35 if self.quality == 'DRAFT' else 100
        scene.render.image_settings.file_format = 'PNG'
        try:
            scene.render.engine = 'BLENDER_EEVEE_NEXT'
        except Exception:
            try:
                scene.render.engine = 'BLENDER_EEVEE'
            except Exception:
                pass
        self.report({'INFO'}, 'Préréglage ' + self.quality + ' appliqué. Définis le chemin de sortie.')
        return {'FINISHED'}

class AS18_PT_panel(bpy.types.Panel):
    bl_label = 'Animation Studio V18'
    bl_idname = 'AS18_PT_panel'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Studio Anim'
    def draw(self, context):
        layout = self.layout
        layout.label(text='Snapping IK / FK')
        for limb, label in (('LEG', 'Jambes'), ('ARM', 'Bras')):
            box = layout.box()
            box.label(text=label)
            row = box.row(align=True)
            for side in ('L', 'R'):
                op = row.operator('as18.snap_switch', text=side + ' vers IK')
                op.limb, op.side, op.target = limb, side, 'IK'
            row = box.row(align=True)
            for side in ('L', 'R'):
                op = row.operator('as18.snap_switch', text=side + ' vers FK')
                op.limb, op.side, op.target = limb, side, 'FK'
        layout.separator()
        layout.label(text='Animation importée')
        layout.operator('as18.import_bvh', icon='IMPORT')
        layout.label(text='BVH existant ; pas de capture caméra.')
        layout.separator()
        row = layout.row(align=True)
        op = row.operator('as18.render_preset', text='Brouillon')
        op.quality = 'DRAFT'
        op = row.operator('as18.render_preset', text='Final')
        op.quality = 'FINAL'

CLASSES = (AS18_OT_snap_switch, AS18_OT_import_bvh, AS18_OT_render_preset, AS18_PT_panel)
def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)
def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
if __name__ == '__main__':
    register()
