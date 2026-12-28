bl_info = {
    "name": "Animation Studio V17 - Séquenceur de phonèmes",
    "author": "Animation Studio",
    "version": (17, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Pose des clés de phonèmes manuels hors ligne pour le lip-sync",
    "category": "Animation",
}

import bpy
from bpy.props import StringProperty, IntProperty


VISeme_KEYS = {
    "A": "Viseme_A",
    "O": "Viseme_O",
    "E": "Viseme_E",
}


class AS17_OT_key_phonemes(bpy.types.Operator):
    bl_idname = "as17.key_phonemes"
    bl_label = "Créer les clés de phonèmes"
    bl_options = {'REGISTER', 'UNDO'}

    start_frame: IntProperty(name="Image de départ", default=1, min=1)
    frames_per_phoneme: IntProperty(name="Images par phonème", default=4, min=1, max=60)
    sequence: StringProperty(
        name="Séquence",
        default="A O E A SIL O",
        description="Suite de jetons séparés par des espaces : A, O, E ou SIL"
    )

    def execute(self, context):
        head = bpy.data.objects.get("AS13_Tete")
        if not head or not head.data.shape_keys:
            self.report({'WARNING'}, "Crée d'abord les expressions V16 sur AS13_Tete.")
            return {'CANCELLED'}

        blocks = head.data.shape_keys.key_blocks
        missing = [name for name in VISeme_KEYS.values() if blocks.get(name) is None]
        if missing:
            self.report({'WARNING'}, "Shape keys V16 manquantes : " + ", ".join(missing))
            return {'CANCELLED'}

        sequence = context.scene.as17_phoneme_sequence
        start_frame = context.scene.as17_start_frame
        frames_per_phoneme = context.scene.as17_frames_per_phoneme
        tokens = [token.upper() for token in sequence.replace(",", " ").split()]
        if not tokens:
            self.report({'WARNING'}, "Entre une séquence comme A O E SIL.")
            return {'CANCELLED'}
        allowed = set(VISeme_KEYS) | {"SIL"}
        invalid = [token for token in tokens if token not in allowed]
        if invalid:
            self.report({'WARNING'}, "Jetons inconnus : " + ", ".join(invalid) + ". Utilise A, O, E, SIL.")
            return {'CANCELLED'}

        keyed = [blocks[name] for name in VISeme_KEYS.values()]
        mouth = blocks.get("Bouche_Ouverte")
        for index, token in enumerate(tokens):
            frame = start_frame + index * frames_per_phoneme
            active_name = VISeme_KEYS.get(token)
            for key in keyed:
                key.value = 1.0 if key.name == active_name else 0.0
                key.keyframe_insert(data_path="value", frame=frame, group="LipSync manuel")
            if mouth:
                mouth.value = 0.65 if token != "SIL" else 0.0
                mouth.keyframe_insert(data_path="value", frame=frame, group="LipSync manuel")

        end_frame = start_frame + len(tokens) * frames_per_phoneme
        for key in keyed:
            key.value = 0.0
            key.keyframe_insert(data_path="value", frame=end_frame, group="LipSync manuel")
        if mouth:
            mouth.value = 0.0
            mouth.keyframe_insert(data_path="value", frame=end_frame, group="LipSync manuel")

        context.scene.frame_start = min(context.scene.frame_start, start_frame)
        context.scene.frame_end = max(context.scene.frame_end, end_frame)
        context.scene.frame_set(start_frame)
        self.report({'INFO'}, str(len(tokens)) + " phonème(s) keyframé(s). Ajuste le timing à l'écoute.")
        return {'FINISHED'}


class AS17_PT_panel(bpy.types.Panel):
    bl_label = "Animation Studio V17"
    bl_idname = "AS17_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Lip-sync manuel hors ligne")
        layout.prop(context.scene, "as17_phoneme_sequence", text="Séquence")
        layout.prop(context.scene, "as17_start_frame", text="Image de départ")
        layout.prop(context.scene, "as17_frames_per_phoneme", text="Images / phonème")
        layout.operator("as17.key_phonemes", icon='KEY_HLT')
        layout.label(text="Ce n'est pas une analyse audio automatique.", icon='INFO')


CLASSES = (AS17_OT_key_phonemes, AS17_PT_panel)


def register():
    for cls in CLASSES:
        try:
            bpy.utils.register_class(cls)
        except ValueError:
            # Permet le rechargement du module sans bloquer Blender.
            pass
    if not hasattr(bpy.types.Scene, "as17_phoneme_sequence"):
        bpy.types.Scene.as17_phoneme_sequence = StringProperty(
            name="Séquence phonétique", default="A O E A SIL O"
        )
    if not hasattr(bpy.types.Scene, "as17_start_frame"):
        bpy.types.Scene.as17_start_frame = IntProperty(
            name="Image de départ", default=1, min=1
        )
    if not hasattr(bpy.types.Scene, "as17_frames_per_phoneme"):
        bpy.types.Scene.as17_frames_per_phoneme = IntProperty(
            name="Images par phonème", default=4, min=1, max=60
        )


def unregister():
    for name in (
        "as17_phoneme_sequence",
        "as17_start_frame",
        "as17_frames_per_phoneme",
    ):
        if hasattr(bpy.types.Scene, name):
            delattr(bpy.types.Scene, name)
    for cls in reversed(CLASSES):
        try:
            bpy.utils.unregister_class(cls)
        except RuntimeError:
            pass


if __name__ == "__main__":
    register()
