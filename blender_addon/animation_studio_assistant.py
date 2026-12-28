bl_info = {
    "name": "Animation Studio - Assistant central",
    "author": "Animation Studio",
    "version": (1, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre laterale > Studio Anim",
    "description": "Panneau central qui rassemble les commandes des modules V13 a V21",
    "category": "Animation",
}

import bpy


def _object(name):
    return bpy.data.objects.get(name)


def _face_ready():
    head = _object("AS13_Tete")
    if not head or head.type != 'MESH' or not head.data.shape_keys:
        return False
    keys = head.data.shape_keys.key_blocks
    required = ("Bouche_Ouverte", "Sourire", "Clignement_G",
                "Clignement_D", "Viseme_A", "Viseme_O", "Viseme_E")
    return all(keys.get(name) for name in required)


def _body_skinned():
    body = _object("AS16_Corps_Skinned")
    rig = _object("AS13_Rig")
    if not body or body.type != 'MESH' or not rig:
        return False
    has_modifier = any(
        modifier.type == 'ARMATURE'
        and modifier.object == rig
        and modifier.show_viewport
        for modifier in body.modifiers
    )
    vertices = body.data.vertices
    weighted_count = sum(1 for vertex in vertices if len(vertex.groups) > 0)
    has_weights = bool(vertices) and weighted_count == len(vertices)
    return has_modifier and body.parent == rig and has_weights


def _module_available(module_name, operator_name):
    namespace = getattr(bpy.ops, module_name, None)
    return namespace is not None and hasattr(namespace, operator_name)


class AS00_OT_check_scene(bpy.types.Operator):
    bl_idname = "as00.check_scene"
    bl_label = "Verifier la scene et les modules"
    bl_description = "Verifie les objets et donne un bilan dans la console Blender"
    bl_options = {'REGISTER'}

    def execute(self, context):
        checks = (
            ("Mannequin", all(_object(n) for n in (
                "AS13_Bassin", "AS13_Torse", "AS13_Tete",
                "AS13_Cuisse_G", "AS13_Cuisse_D"))),
            ("Rig", bool(_object("AS13_Rig") and _object("AS13_Rig").type == 'ARMATURE')),
            ("Corps fusionne et pondere", _body_skinned()),
            ("Expressions faciales", _face_ready()),
            ("Controleurs mains", bool(_object("AS14_Hand_CTRL.L") or _object("AS14_Hand_CTRL.R"))),
            ("Controleurs doigts", any(o.name.startswith("AS15_Finger.") for o in bpy.data.objects)),
            ("Controleurs pieds", bool(_object("AS13_Foot_CTRL.L") and _object("AS13_Foot_CTRL.R"))),
        )
        missing = [name for name, ok in checks if not ok]
        for name, ok in checks:
            print("[Animation Studio] {} : {}".format(name, "OK" if ok else "A preparer"))
        if missing:
            self.report({'WARNING'}, "A preparer : " + ", ".join(missing))
        else:
            self.report({'INFO'}, "Les elements principaux de la scene sont presents.")
        return {'FINISHED'}


class AS00_PT_hub(bpy.types.Panel):
    bl_label = "Assistant Animation Studio"
    bl_idname = "AS00_PT_hub"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"

    def draw(self, context):
        layout = self.layout
        rig = _object("AS13_Rig")
        body = _object("AS16_Corps_Skinned")
        body_ready = _body_skinned()
        head = _object("AS13_Tete")

        status = layout.box()
        status.label(text="Etat du projet", icon='INFO')
        status.label(text="Rig : " + ("present" if rig else "absent"),
                     icon='CHECKMARK' if rig else 'ERROR')
        status.label(text="Corps skinné : " + ("oui" if body_ready else "à vérifier"),
                     icon='CHECKMARK' if body_ready else 'ERROR')
        status.label(text="Expressions : " + ("pretes" if _face_ready() else "a creer"),
                     icon='CHECKMARK' if _face_ready() else 'INFO')
        layout.operator("as00.check_scene", icon='VIEWZOOM')

        modules = (
            ("V13", "as13", "create_proxy"),
            ("V14", "as14", "add_controls"),
            ("V15", "as15", "setup_controls"),
            ("V16", "as16", "skin_proxy"),
            ("V17", "as17", "key_phonemes"),
            ("V18", "as18", "import_bvh"),
            ("V19", "as19", "audio_jaw"),
            ("V20", "as20", "retarget_bvh"),
            ("V21", "as21", "key_face"),
        )
        modules_box = layout.box()
        modules_box.label(text="Modules installés et activés")
        for label, namespace, operator_name in modules:
            available = _module_available(namespace, operator_name)
            modules_box.label(
                text=label + (" : actif" if available else " : non détecté"),
                icon='CHECKMARK' if available else 'ERROR'
            )
        if not all(_module_available(namespace, operator_name)
                   for _label, namespace, operator_name in modules):
            modules_box.label(
                text="Active les modules manquants dans les préférences Blender.",
                icon='INFO'
            )

        box = layout.box()
        box.label(text="1. Scene et personnage", icon='OUTLINER_OB_MESH')
        box.operator("as13.prepare_scene", text="Preparer la scene", icon='SCENE_DATA')
        box.operator("as13.create_proxy", text="Creer le mannequin", icon='OUTLINER_OB_MESH')
        box.operator("as16.skin_proxy", text="Fusionner et ponderer le corps", icon='MOD_ARMATURE')
        box.operator("as16.create_face_shapes", text="Creer les expressions faciales", icon='SHAPEKEY_DATA')

        box = layout.box()
        box.label(text="2. Rig et controles", icon='ARMATURE_DATA')
        box.operator("as13.create_rig", text="Creer le rig IK", icon='ARMATURE_DATA')
        box.operator("as14.add_controls", text="Ajouter les controles des bras", icon='EMPTY_AXIS')
        box.operator("as15.setup_controls", text="Configurer IK/FK et doigts", icon='POSE_HLT')
        box.operator("as19.setup_foot_roll", text="Installer le deroule des pieds", icon='CONSTRAINT')
        box.operator("as16.toggle_foot_pin", text="Ancrer / liberer le pied actif", icon='PINNED')

        box = layout.box()
        box.label(text="3. Animation", icon='ACTION')
        box.operator("as13.block_walk", text="Ajouter un blocking de marche", icon='ANIM')
        box.operator("as13.pipeline_markers", text="Ajouter les marqueurs", icon='MARKER')
        box.operator("as18.snap_switch", text="Basculer IK / FK (reglages apres clic)", icon='CONSTRAINT')
        box.operator("as17.key_phonemes", text="Creer les cles de phonemes", icon='KEY_HLT')
        box.operator("as21.key_face", text="Inserer les cles du visage", icon='KEY_HLT')

        box = layout.box()
        box.label(text="4. Audio, BVH et production", icon='SOUND')
        box.operator("as19.audio_jaw", text="Piloter la bouche par audio WAV", icon='SOUND')
        box.operator("as18.import_bvh", text="Importer un mouvement BVH", icon='IMPORT')
        box.operator("as20.retarget_bvh", text="Retargeter vers le rig AS13", icon='ARMATURE_DATA')
        box.operator("as20.clear_retarget", text="Effacer le retargeting", icon='TRASH')
        box.operator("as18.render_preset", text="Appliquer un preset de rendu", icon='RENDER_STILL')
        box.operator("as13.preview_settings", text="Previsualisation legere", icon='PLAY')

        if head and head.data.shape_keys:
            face = layout.box()
            face.label(text="5. Visage — curseurs", icon='SHAPEKEY_DATA')
            keys = head.data.shape_keys.key_blocks
            for name in ("Bouche_Ouverte", "Sourire", "Clignement_G",
                         "Clignement_D", "Viseme_A", "Viseme_O", "Viseme_E"):
                key = keys.get(name)
                if key:
                    face.prop(key, "value", text=name.replace("_", " "))
            face.operator("as21.key_face", icon='KEY_HLT')
            face.operator("as21.reset_face", icon='LOOP_BACK')

        layout.label(text="Les modules V13 a V21 restent independants.", icon='INFO')


CLASSES = (AS00_OT_check_scene, AS00_PT_hub)


def register():
    for cls in CLASSES:
        try:
            bpy.utils.register_class(cls)
        except ValueError:
            pass


def unregister():
    for cls in reversed(CLASSES):
        try:
            bpy.utils.unregister_class(cls)
        except RuntimeError:
            pass


if __name__ == "__main__":
    register()
