bl_info = {
    "name": "Animation Studio V15 - IK FK et contrôles",
    "author": "Animation Studio",
    "version": (15, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Commutation IK/FK, rotation des pieds, os de doigts et contrôleurs faciaux de référence",
    "category": "Animation",
}

import bpy


def get_collection(context):
    return context.collection or context.scene.collection


def remove_object(name):
    obj = bpy.data.objects.get(name)
    if obj:
        bpy.data.objects.remove(obj, do_unlink=True)


def set_driver(owner, data_path, rig, property_name, index=None):
    try:
        if index is None:
            owner.driver_remove(data_path)
        else:
            owner.driver_remove(data_path, index)
    except Exception:
        pass
    if index is None:
        curve = owner.driver_add(data_path)
    else:
        curve = owner.driver_add(data_path, index)
    driver = curve.driver
    driver.type = 'SCRIPTED'
    driver.expression = "v"
    variable = driver.variables.new()
    variable.name = "v"
    variable.type = 'SINGLE_PROP'
    target = variable.targets[0]
    target.id = rig
    target.data_path = '["' + property_name + '"]'
    return curve


def add_finger_bones(rig):
    arm = rig.data
    old_mode = rig.mode
    if old_mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.object.select_all(action='DESELECT')
    rig.select_set(True)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    ebones = arm.edit_bones

    for bone in list(ebones):
        if bone.name.startswith("AS15_Finger."):
            ebones.remove(bone)

    for side, sign in (("L", -1.0), ("R", 1.0)):
        parent = ebones.get("Forearm." + side)
        if parent is None:
            continue
        finger_defs = (
            ("Index", -0.075, 3),
            ("Middle", -0.025, 3),
            ("Ring", 0.025, 3),
            ("Pinky", 0.075, 3),
            ("Thumb", 0.125 * sign, 2),
        )
        for finger, offset, count in finger_defs:
            previous = None
            for segment in range(1, count + 1):
                bone = ebones.new("AS15_Finger." + finger + "." + str(segment) + "." + side)
                if finger == "Thumb":
                    x = sign * 0.62 + offset
                    z0 = 1.10 - (segment - 1) * 0.065
                    z1 = z0 - 0.065
                else:
                    x = sign * 0.62 + offset
                    z0 = 1.10 - (segment - 1) * 0.085
                    z1 = z0 - 0.085
                bone.head = (x, -0.11, z0)
                bone.tail = (x, -0.11, z1)
                bone.parent = previous or parent
                bone.use_connect = False
                previous = bone
    bpy.ops.object.mode_set(mode='OBJECT')
    return old_mode


class AS15_OT_setup(bpy.types.Operator):
    bl_idname = "as15.setup_controls"
    bl_label = "Installer les commandes V15"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        rig = bpy.data.objects.get("AS13_Rig")
        if rig is None or rig.type != 'ARMATURE':
            self.report({'WARNING'}, "Rig V13 introuvable. Crée d'abord le mannequin et le rig V13.")
            return {'CANCELLED'}

        leg_constraints = []
        arm_constraints = []
        for side in ("L", "R"):
            shin = rig.pose.bones.get("Shin." + side)
            forearm = rig.pose.bones.get("Forearm." + side)
            if shin:
                leg_constraints.extend([c for c in shin.constraints if c.type == 'IK'])
            if forearm:
                arm_constraints.extend([c for c in forearm.constraints if c.type == 'IK'])
        if len(leg_constraints) < 2:
            self.report({'WARNING'}, "IK des jambes absent. Lance d'abord Créer le rig IK dans V13.")
            return {'CANCELLED'}
        if len(arm_constraints) < 2:
            self.report({'WARNING'}, "IK des bras absent. Lance d'abord Ajouter les contrôleurs V14.")
            return {'CANCELLED'}

        rig["AS15_Legs_IK_FK"] = 1.0
        rig["AS15_Arms_IK_FK"] = 1.0
        for prop, label in (
            ("AS15_Legs_IK_FK", "Jambes : 0 = FK, 1 = IK"),
            ("AS15_Arms_IK_FK", "Bras : 0 = FK, 1 = IK"),
        ):
            rig.id_properties_ui(prop).update(
                description=label, min=0.0, max=1.0, soft_min=0.0, soft_max=1.0
            )

        for side in ("L", "R"):
            shin = rig.pose.bones["Shin." + side]
            forearm = rig.pose.bones["Forearm." + side]
            for constraint in shin.constraints:
                if constraint.type == 'IK':
                    set_driver(constraint, "influence", rig, "AS15_Legs_IK_FK")
            for constraint in forearm.constraints:
                if constraint.type == 'IK':
                    set_driver(constraint, "influence", rig, "AS15_Arms_IK_FK")

            foot_ctrl = bpy.data.objects.get("AS13_Foot_CTRL." + side)
            foot_bone = rig.pose.bones.get("Foot." + side)
            if foot_ctrl and foot_bone:
                foot_ctrl["Foot_Roll"] = 0.0
                foot_ctrl.id_properties_ui("Foot_Roll").update(
                    description="Rotation manuelle du pied autour de l'axe X (radians)",
                    min=-1.2, max=1.2, soft_min=-1.2, soft_max=1.2
                )
                # La propriété Foot_Roll pilote l'axe X du contrôleur.
                try:
                    foot_ctrl.driver_remove("rotation_euler", 0)
                except Exception:
                    pass
                fc = foot_ctrl.driver_add("rotation_euler", 0)
                fc.driver.type = 'SCRIPTED'
                fc.driver.expression = "roll"
                var = fc.driver.variables.new()
                var.name = "roll"
                var.type = 'SINGLE_PROP'
                var.targets[0].id = foot_ctrl
                var.targets[0].data_path = '["Foot_Roll"]'

                for c in list(foot_bone.constraints):
                    if c.name == "AS15_Foot_Orientation":
                        foot_bone.constraints.remove(c)
                copy = foot_bone.constraints.new('COPY_ROTATION')
                copy.name = "AS15_Foot_Orientation"
                copy.target = foot_ctrl
                copy.owner_space = 'WORLD'
                copy.target_space = 'WORLD'
                copy.use_x = True
                copy.use_y = False
                copy.use_z = False

        add_finger_bones(rig)
        col = get_collection(context)
        facial_controls = (
            ("Jaw", (0.0, -0.30, 2.15), 'CIRCLE'),
            ("Eye.L", (-0.105, -0.27, 2.31), 'SPHERE'),
            ("Eye.R", (0.105, -0.27, 2.31), 'SPHERE'),
            ("Brow.L", (-0.11, -0.27, 2.39), 'CUBE'),
            ("Brow.R", (0.11, -0.27, 2.39), 'CUBE'),
            ("Mouth", (0.0, -0.30, 2.20), 'CIRCLE'),
        )
        for label, location, display in facial_controls:
            name = "AS15_Face_CTRL." + label
            remove_object(name)
            obj = bpy.data.objects.new(name, None)
            col.objects.link(obj)
            obj.empty_display_type = display
            obj.empty_display_size = 0.07
            obj.location = location
            obj["Note"] = "Contrôleur de référence : aucune déformation faciale automatique n'est liée."
        rig["AS15_Installed"] = True
        self.report({'INFO'}, "V15 installé : curseurs IK/FK, rotation de pied, os de doigts et repères faciaux.")
        return {'FINISHED'}


class AS15_OT_select_fingers(bpy.types.Operator):
    bl_idname = "as15.select_fingers"
    bl_label = "Sélectionner les os des doigts"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        rig = bpy.data.objects.get("AS13_Rig")
        if not rig or rig.type != 'ARMATURE':
            self.report({'WARNING'}, "Rig V13 introuvable.")
            return {'CANCELLED'}
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        bpy.ops.object.select_all(action='DESELECT')
        rig.select_set(True)
        context.view_layer.objects.active = rig
        bpy.ops.object.mode_set(mode='POSE')
        bpy.ops.pose.select_all(action='DESELECT')
        count = 0
        for bone in rig.data.bones:
            if bone.name.startswith("AS15_Finger."):
                pb = rig.pose.bones.get(bone.name)
                if pb:
                    pb.bone.select = True
                    count += 1
        if count == 0:
            self.report({'WARNING'}, "Aucun os de doigt. Lance d'abord l'installation V15.")
            return {'CANCELLED'}
        self.report({'INFO'}, str(count) + " os de doigts sélectionnés en mode Pose.")
        return {'FINISHED'}


class AS15_PT_panel(bpy.types.Panel):
    bl_label = "Animation Studio V15"
    bl_idname = "AS15_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"

    def draw(self, context):
        layout = self.layout
        rig = bpy.data.objects.get("AS13_Rig")
        layout.label(text="Commandes avancées du rig")
        layout.operator("as15.setup_controls", icon='CONSTRAINT_BONE')
        layout.operator("as15.select_fingers", icon='BONE_DATA')
        if rig and rig.type == 'ARMATURE' and rig.get("AS15_Installed"):
            layout.separator()
            layout.label(text="0 = FK  |  1 = IK")
            layout.prop(rig, '["AS15_Arms_IK_FK"]', text="Bras IK/FK", slider=True)
            layout.prop(rig, '["AS15_Legs_IK_FK"]', text="Jambes IK/FK", slider=True)
            layout.label(text="Rotation pied : sélectionner Foot_CTRL")
            layout.label(text="Doigts : mode Pose sur l'armature")
            layout.label(text="Visage : repères non déformants", icon='INFO')


CLASSES = (AS15_OT_setup, AS15_OT_select_fingers, AS15_PT_panel)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
