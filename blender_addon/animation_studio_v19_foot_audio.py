bl_info = {
    "name": "Animation Studio V19 - Pied et audio",
    "author": "Animation Studio",
    "version": (19, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Déroulé de pied à pivots et ouverture de bouche pilotée par amplitude WAV",
    "category": "Animation",
}

import bpy
import wave
import math
import struct
from bpy.props import FloatProperty, StringProperty, IntProperty


def get_collection(context):
    return context.collection or context.scene.collection


def add_property_driver(owner, data_path, index, target, prop):
    try:
        owner.driver_remove(data_path, index)
    except Exception:
        pass
    fc = owner.driver_add(data_path, index)
    driver = fc.driver
    driver.type = 'SCRIPTED'
    driver.expression = 'v'
    var = driver.variables.new()
    var.name = 'v'
    var.type = 'SINGLE_PROP'
    var.targets[0].id = target
    var.targets[0].data_path = '[\"' + prop + '\"]'


def ensure_float_property(obj, name, default, description, minimum=-1.5, maximum=1.5):
    if name not in obj:
        obj[name] = default
    obj.id_properties_ui(name).update(
        description=description, min=minimum, max=maximum,
        soft_min=minimum, soft_max=maximum
    )


class AS19_OT_setup_foot_roll(bpy.types.Operator):
    bl_idname = "as19.setup_foot_roll"
    bl_label = "Installer le déroulé complet du pied"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        col = get_collection(context)
        created = 0
        for side, x in (("L", -0.17), ("R", 0.17)):
            ctrl = bpy.data.objects.get("AS13_Foot_CTRL." + side)
            if not ctrl:
                self.report({'ERROR'}, "Contrôleur de pied V13 absent : " + side)
                return {'CANCELLED'}
            names = {
                "HEEL": "AS19_Heel_PIVOT." + side,
                "BALL": "AS19_Ball_PIVOT." + side,
                "TOE": "AS19_Toe_PIVOT." + side,
            }
            pivots = {key: bpy.data.objects.get(name) for key, name in names.items()}
            toe = pivots["TOE"]
            if ctrl.parent and (toe is None or ctrl.parent != toe):
                self.report({'ERROR'}, "Le contrôleur " + side + " a déjà un parent externe. Retire-le ou sauvegarde puis vérifie la hiérarchie.")
                return {'CANCELLED'}

            # Créer les pivots aux points de contact du pied du mannequin V13.
            positions = {
                "HEEL": (x, 0.02, 0.08),
                "BALL": (x, -0.19, 0.08),
                "TOE": (x, -0.34, 0.08),
            }
            for key in ("HEEL", "BALL", "TOE"):
                if pivots[key] is None:
                    obj = bpy.data.objects.new(names[key], None)
                    col.objects.link(obj)
                    obj.empty_display_type = 'CIRCLE'
                    obj.empty_display_size = 0.13
                    obj.location = positions[key]
                    obj.rotation_mode = 'XYZ'
                    obj.hide_render = True
                    pivots[key] = obj
                    created += 1

            heel, ball, toe = pivots["HEEL"], pivots["BALL"], pivots["TOE"]
            # Parentage en conservant les matrices monde afin de ne pas déplacer le contrôleur.
            if ball.parent != heel:
                world = ball.matrix_world.copy()
                ball.parent = heel
                ball.matrix_world = world
            if toe.parent != ball:
                world = toe.matrix_world.copy()
                toe.parent = ball
                toe.matrix_world = world
            if ctrl.parent != toe:
                world = ctrl.matrix_world.copy()
                ctrl.parent = toe
                ctrl.matrix_world = world

            for prop, default, desc in (
                ("Heel_Roll", 0.0, "Rotation du talon en radians"),
                ("Ball_Roll", 0.0, "Rotation de la plante en radians"),
                ("Toe_Roll", 0.0, "Rotation de la pointe en radians"),
                ("Foot_Bank", 0.0, "Bascule latérale du pied en radians"),
            ):
                ensure_float_property(ctrl, prop, default, desc)
            add_property_driver(heel, "rotation_euler", 0, ctrl, "Heel_Roll")
            add_property_driver(ball, "rotation_euler", 0, ctrl, "Ball_Roll")
            add_property_driver(toe, "rotation_euler", 0, ctrl, "Toe_Roll")
            add_property_driver(heel, "rotation_euler", 1, ctrl, "Foot_Bank")

        self.report({'INFO'}, "Déroulé talon/plante/pointe installé. Les contrôleurs ont été conservés en position.")
        return {'FINISHED'}


class AS19_OT_audio_jaw(bpy.types.Operator):
    bl_idname = "as19.audio_jaw"
    bl_label = "Générer l'ouverture de bouche depuis un WAV"
    bl_options = {'REGISTER', 'UNDO'}

    filepath: StringProperty(subtype='FILE_PATH')
    filter_glob: StringProperty(default="*.wav", options={'HIDDEN'})
    start_frame: IntProperty(name="Image de départ", default=1, min=1)
    threshold: FloatProperty(name="Seuil", default=0.015, min=0.0, max=1.0)
    gain: FloatProperty(name="Sensibilité", default=8.0, min=0.1, max=80.0)

    def execute(self, context):
        head = bpy.data.objects.get("AS13_Tete")
        if not head or not head.data.shape_keys:
            self.report({'ERROR'}, "Shape keys V16 absentes. Crée d'abord les expressions faciales.")
            return {'CANCELLED'}
        mouth = head.data.shape_keys.key_blocks.get("Bouche_Ouverte")
        if mouth is None:
            self.report({'ERROR'}, "Shape key Bouche_Ouverte introuvable.")
            return {'CANCELLED'}
        if not self.filepath.lower().endswith(".wav"):
            self.report({'ERROR'}, "Choisis un fichier WAV PCM 16 bits.")
            return {'CANCELLED'}

        try:
            # Lire et valider tout le fichier avant de créer des clés :
            # un WAV invalide ne laisse ainsi pas une animation partielle.
            values = []
            with wave.open(self.filepath, 'rb') as audio:
                if audio.getcomptype() != 'NONE' or audio.getsampwidth() != 2:
                    self.report({'ERROR'}, "Format requis : WAV PCM non compressé, 16 bits.")
                    return {'CANCELLED'}
                rate = audio.getframerate()
                channels = audio.getnchannels()
                total = audio.getnframes()
                if rate <= 0 or channels <= 0 or total <= 0:
                    self.report({'ERROR'}, "Fichier audio vide ou invalide.")
                    return {'CANCELLED'}
                fps_base = context.scene.render.fps_base
                fps = context.scene.render.fps / fps_base if fps_base else 0.0
                if fps <= 0:
                    self.report({'ERROR'}, "La fréquence d'images de la scène est invalide.")
                    return {'CANCELLED'}
                samples_per_frame = max(1, int(round(rate / fps)))
                while True:
                    raw = audio.readframes(samples_per_frame)
                    if not raw:
                        break
                    count = len(raw) // 2
                    samples = struct.unpack("<" + "h" * count, raw)
                    if channels > 1:
                        mono = [
                            sum(samples[i:i + channels]) / channels
                            for i in range(0, count, channels)
                        ]
                    else:
                        mono = samples
                    rms = (
                        math.sqrt(sum((sample / 32768.0) ** 2 for sample in mono) / len(mono))
                        if mono else 0.0
                    )
                    values.append(max(0.0, min(1.0, (rms - self.threshold) * self.gain)))
        except Exception as exc:
            self.report({'ERROR'}, "Lecture WAV impossible : " + str(exc))
            return {'CANCELLED'}

        keyed = len(values)
        if keyed == 0:
            self.report({'ERROR'}, "Aucun échantillon audio exploitable.")
            return {'CANCELLED'}
        for offset, value in enumerate(values):
            mouth.value = value
            mouth.keyframe_insert(
                data_path="value",
                frame=self.start_frame + offset,
                group="Lip-sync amplitude WAV"
            )
        scene = context.scene
        scene.frame_start = min(scene.frame_start, self.start_frame)
        scene.frame_end = max(scene.frame_end, self.start_frame + keyed - 1)
        scene.frame_set(self.start_frame)
        self.report({'INFO'}, str(keyed) + " images générées. Amplitude seulement : ce n'est pas une reconnaissance des phonèmes.")
        return {'FINISHED'}

    def invoke(self, context, event):
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}


class AS19_PT_panel(bpy.types.Panel):
    bl_label = "Animation Studio V19"
    bl_idname = "AS19_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Déroulé du pied")
        layout.operator("as19.setup_foot_roll", icon='CONSTRAINT_BONE')
        for side in ("L", "R"):
            ctrl = bpy.data.objects.get("AS13_Foot_CTRL." + side)
            if ctrl:
                box = layout.box()
                box.label(text="Pied " + ("gauche" if side == "L" else "droit"))
                for prop, label in (
                    ("Heel_Roll", "Talon"),
                    ("Ball_Roll", "Plante"),
                    ("Toe_Roll", "Pointe"),
                    ("Foot_Bank", "Bascule latérale"),
                ):
                    if prop in ctrl:
                        box.prop(ctrl, '["' + prop + '"]', text=label, slider=True)
        layout.separator()
        layout.label(text="Lip-sync depuis l'amplitude audio")
        layout.operator("as19.audio_jaw", icon='SPEAKER')
        layout.label(text="WAV PCM 16 bits ; ouverture, pas phonèmes.", icon='INFO')


CLASSES = (AS19_OT_setup_foot_roll, AS19_OT_audio_jaw, AS19_PT_panel)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
