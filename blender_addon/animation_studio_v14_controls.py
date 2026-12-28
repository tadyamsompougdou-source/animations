bl_info = {
    "name": "Animation Studio V14 - Contrôles",
    "author": "Animation Studio",
    "version": (14, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Extension de contrôles IK des bras et commandes de pieds pour le rig V13",
    "category": "Animation",
}

import bpy


def active_collection(context):
    return context.collection or context.scene.collection


def remove_object(name):
    obj = bpy.data.objects.get(name)
    if obj:
        bpy.data.objects.remove(obj, do_unlink=True)


class AS14_OT_add_controls(bpy.types.Operator):
    bl_idname = "as14.add_controls"
    bl_label = "Ajouter les contrôleurs V14"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        rig = bpy.data.objects.get("AS13_Rig")
        if rig is None or rig.type != 'ARMATURE':
            self.report({'WARNING'}, "Rig V13 introuvable. Crée d'abord le mannequin et le rig V13.")
            return {'CANCELLED'}

        required = ("Forearm.L", "Forearm.R", "Foot.L", "Foot.R")
        if any(rig.pose.bones.get(name) is None for name in required):
            self.report({'WARNING'}, "Le rig ne contient pas tous les os attendus par V14.")
            return {'CANCELLED'}

        col = active_collection(context)
        # Recréation idempotente des contrôleurs générés par cet opérateur.
        for side, x in (("L", -0.62), ("R", 0.62)):
            remove_object("AS14_Hand_CTRL." + side)
            remove_object("AS14_Elbow_POLE." + side)

            hand = bpy.data.objects.new("AS14_Hand_CTRL." + side, None)
            col.objects.link(hand)
            hand.empty_display_type = 'CIRCLE'
            hand.empty_display_size = 0.20
            hand.location = (x, -0.04, 1.12)

            pole = bpy.data.objects.new("AS14_Elbow_POLE." + side, None)
            col.objects.link(pole)
            pole.empty_display_type = 'SPHERE'
            pole.empty_display_size = 0.11
            pole.location = (x * 0.72, -0.72, 1.55)

            forearm = rig.pose.bones["Forearm." + side]
            # Évite d'empiler plusieurs contraintes si l'utilisateur relance le bouton.
            for constraint in list(forearm.constraints):
                if constraint.name == "IK_Bras_" + side:
                    forearm.constraints.remove(constraint)
            ik = forearm.constraints.new('IK')
            ik.name = "IK_Bras_" + side
            ik.target = hand
            ik.pole_target = pole
            ik.chain_count = 2
            ik.pole_angle = 0.0

        # Propriétés simples pour annoter le travail de pied. Elles ne pilotent
        # pas encore un mécanisme de déroulé automatique du pied.
        for side in ("L", "R"):
            foot = rig.pose.bones["Foot." + side]
            if "Rotation_pied" not in foot:
                foot["Rotation_pied"] = 0.0
            foot.id_properties_ui("Rotation_pied").update(
                description="Commande manuelle indicative de rotation du pied (radian)",
                min=-1.2, max=1.2, soft_min=-1.2, soft_max=1.2
            )

        rig["AS14_Controls_Installed"] = True
        self.report({'INFO'}, "Contrôleurs IK des bras ajoutés. Les commandes de pied sont des propriétés indicatives.")
        return {'FINISHED'}


class AS14_OT_select_controls(bpy.types.Operator):
    bl_idname = "as14.select_controls"
    bl_label = "Sélectionner les contrôleurs"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        names = (
            "AS13_Foot_CTRL.L", "AS13_Foot_CTRL.R",
            "AS13_Knee_POLE.L", "AS13_Knee_POLE.R",
            "AS14_Hand_CTRL.L", "AS14_Hand_CTRL.R",
            "AS14_Elbow_POLE.L", "AS14_Elbow_POLE.R",
        )
        bpy.ops.object.select_all(action='DESELECT')
        found = []
        for name in names:
            obj = bpy.data.objects.get(name)
            if obj:
                obj.select_set(True)
                found.append(obj)
        if not found:
            self.report({'WARNING'}, "Aucun contrôleur trouvé. Lance d'abord Ajouter les contrôleurs V14.")
            return {'CANCELLED'}
        context.view_layer.objects.active = found[0]
        self.report({'INFO'}, str(len(found)) + " contrôleur(s) sélectionné(s).")
        return {'FINISHED'}


class AS14_PT_panel(bpy.types.Panel):
    bl_label = "Animation Studio V14"
    bl_idname = "AS14_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Extension du rig V13")
        layout.operator("as14.add_controls", icon='CONSTRAINT_BONE')
        layout.operator("as14.select_controls", icon='RESTRICT_SELECT_OFF')
        layout.separator()
        layout.label(text="Bras : contrôleurs IK + pôles")
        layout.label(text="Pieds : propriétés indicatives")
        layout.label(text="Pas de déroulé automatique", icon='INFO')


CLASSES = (AS14_OT_add_controls, AS14_OT_select_controls, AS14_PT_panel)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
