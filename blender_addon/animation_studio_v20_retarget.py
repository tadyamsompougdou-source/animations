bl_info = {
    "name": "Animation Studio V20 - Retarget BVH",
    "author": "Animation Studio",
    "version": (20, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Retargeting initial depuis une armature BVH vers le rig AS13",
    "category": "Animation",
}

import bpy
import re
from bpy.props import BoolProperty


TARGET_TO_ALIASES = {
    "Hips": ("hips", "pelvis", "root"),
    "Spine": ("spine", "spine1", "abdomen", "chest"),
    "Head": ("head",),
    "UpperArm.L": ("leftarm", "leftupperarm", "upperarml", "arml"),
    "Forearm.L": ("leftforearm", "leftlowerarm", "forearml", "lowerarml"),
    "UpperArm.R": ("rightarm", "rightupperarm", "upperarmr", "armr"),
    "Forearm.R": ("rightforearm", "rightlowerarm", "forearmr", "lowerarmr"),
    "Thigh.L": ("leftupleg", "leftthigh", "thighl", "upperlegl"),
    "Shin.L": ("leftleg", "leftcalf", "shinl", "lowerlegl"),
    "Foot.L": ("leftfoot", "footl"),
    "Thigh.R": ("rightupleg", "rightthigh", "thighr", "upperlegr"),
    "Shin.R": ("rightleg", "rightcalf", "shinr", "lowerlegr"),
    "Foot.R": ("rightfoot", "footr"),
}


def normalized_bone_name(name):
    # Retire les namespaces usuels (mixamorig:, armature|) et séparateurs.
    value = name.split(":")[-1].split("|")[-1]
    return re.sub(r"[^a-z0-9]", "", value.lower())


def find_source_bone(source, aliases):
    lookup = {normalized_bone_name(b.name): b.name for b in source.data.bones}
    for alias in aliases:
        key = normalized_bone_name(alias)
        if key in lookup:
            return lookup[key]
    return None


class AS20_OT_retarget(bpy.types.Operator):
    bl_idname = "as20.retarget_bvh"
    bl_label = "Retargeter l'armature sélectionnée vers AS13"
    bl_options = {'REGISTER', 'UNDO'}

    clear_old: BoolProperty(name="Remplacer les contraintes V20 existantes", default=True)

    def execute(self, context):
        target = bpy.data.objects.get("AS13_Rig")
        source = context.view_layer.objects.active
        if not target or target.type != 'ARMATURE':
            self.report({'ERROR'}, "Armature cible AS13_Rig introuvable.")
            return {'CANCELLED'}
        if not source or source.type != 'ARMATURE' or source == target:
            self.report({'ERROR'}, "Sélectionne l'armature BVH importée et rends-la active.")
            return {'CANCELLED'}

        mapped = []
        missing = []
        for target_name, aliases in TARGET_TO_ALIASES.items():
            target_bone = target.pose.bones.get(target_name)
            source_name = find_source_bone(source, aliases)
            if target_bone and source_name:
                mapped.append((target_bone, source_name))
            else:
                missing.append(target_name)

        if len(mapped) < 5:
            self.report({'ERROR'}, "Moins de cinq correspondances trouvées. Vérifie les noms de l'armature BVH.")
            return {'CANCELLED'}

        # Le retargeting est basé sur les rotations locales ; l'orientation de repos
        # différente entre squelettes peut nécessiter un ajustement manuel.
        for target_bone, source_name in mapped:
            if self.clear_old:
                for constraint in list(target_bone.constraints):
                    if constraint.name.startswith("AS20_BVH_"):
                        target_bone.constraints.remove(constraint)
            con = target_bone.constraints.new('COPY_ROTATION')
            con.name = "AS20_BVH_" + source_name
            con.target = source
            con.subtarget = source_name
            con.owner_space = 'LOCAL'
            con.target_space = 'LOCAL'
            con.mix_mode = 'REPLACE'
            con.influence = 1.0

        # Couper les IK V15 pendant le retarget pour éviter la compétition des contraintes.
        if "AS15_Arms_IK_FK" in target:
            target["AS15_Arms_IK_FK"] = 0.0
        if "AS15_Legs_IK_FK" in target:
            target["AS15_Legs_IK_FK"] = 0.0

        context.view_layer.update()
        self.report({'INFO'}, str(len(mapped)) + " os reliés. " +
                    str(len(missing)) + " correspondance(s) absente(s) : " +
                    (", ".join(missing) if missing else "aucune") +
                    ". Ajuste les axes et la pose de repos.")
        return {'FINISHED'}


class AS20_OT_clear_retarget(bpy.types.Operator):
    bl_idname = "as20.clear_retarget"
    bl_label = "Retirer le retargeting V20"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        target = bpy.data.objects.get("AS13_Rig")
        if not target or target.type != 'ARMATURE':
            self.report({'ERROR'}, "Armature AS13_Rig introuvable.")
            return {'CANCELLED'}
        removed = 0
        for pb in target.pose.bones:
            for constraint in list(pb.constraints):
                if constraint.name.startswith("AS20_BVH_"):
                    pb.constraints.remove(constraint)
                    removed += 1
        self.report({'INFO'}, str(removed) + " contrainte(s) de retargeting retirée(s).")
        return {'FINISHED'}


class AS20_PT_panel(bpy.types.Panel):
    bl_label = "Animation Studio V20"
    bl_idname = "AS20_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Retargeting BVH vers AS13")
        layout.label(text="Sélectionne l'armature BVH et rends-la active.")
        layout.operator("as20.retarget_bvh", icon='CONSTRAINT_BONE')
        layout.operator("as20.clear_retarget", icon='X')
        layout.label(text="Correspondance par noms, rotations locales.", icon='INFO')
        layout.label(text="Ajustements de repos souvent nécessaires.", icon='INFO')


CLASSES = (AS20_OT_retarget, AS20_OT_clear_retarget, AS20_PT_panel)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
