bl_info = {
    "name": "Animation Studio V21 - Commandes faciales",
    "author": "Animation Studio",
    "version": (21, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Curseurs faciaux et pose-clé groupée pour les shape keys V16",
    "category": "Animation",
}

import bpy


FACE_KEYS = (
    "Bouche_Ouverte", "Sourire", "Clignement_G", "Clignement_D",
    "Viseme_A", "Viseme_O", "Viseme_E",
)


def get_head():
    head = bpy.data.objects.get("AS13_Tete")
    if not head or head.type != 'MESH' or not head.data.shape_keys:
        return None, None
    return head, head.data.shape_keys.key_blocks


class AS21_OT_key_face(bpy.types.Operator):
    bl_idname = "as21.key_face"
    bl_label = "Insérer les clés du visage"
    bl_description = "Insère une image-clé pour chaque commande faciale à la frame courante"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        head, keys = get_head()
        if not keys:
            self.report({'WARNING'}, "Shape keys absentes. Crée d'abord les expressions avec V16.")
            return {'CANCELLED'}
        inserted = 0
        for name in FACE_KEYS:
            key = keys.get(name)
            if key:
                key.keyframe_insert(data_path="value", frame=context.scene.frame_current,
                                    group="Animation faciale")
                inserted += 1
        if not inserted:
            self.report({'WARNING'}, "Aucune commande faciale V16 reconnue.")
            return {'CANCELLED'}
        self.report({'INFO'}, f"{inserted} image(s)-clé insérée(s) à la frame {context.scene.frame_current}.")
        return {'FINISHED'}


class AS21_OT_reset_face(bpy.types.Operator):
    bl_idname = "as21.reset_face"
    bl_label = "Réinitialiser le visage"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        head, keys = get_head()
        if not keys:
            self.report({'WARNING'}, "Shape keys absentes. Crée d'abord les expressions avec V16.")
            return {'CANCELLED'}
        for name in FACE_KEYS:
            key = keys.get(name)
            if key:
                key.value = 0.0
        self.report({'INFO'}, "Valeurs faciales remises à zéro. Insère une clé si nécessaire.")
        return {'FINISHED'}


class AS21_PT_face_panel(bpy.types.Panel):
    bl_label = "Animation Studio V21 — Visage"
    bl_idname = "AS21_PT_face_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"
    bl_parent_id = "AS16_PT_panel"

    @classmethod
    def poll(cls, context):
        head, keys = get_head()
        return keys is not None

    def draw(self, context):
        layout = self.layout
        head, keys = get_head()
        if not keys:
            layout.label(text="Crée les expressions avec V16.", icon='INFO')
            return
        layout.label(text=f"Tête : {head.name}", icon='OUTLINER_OB_MESH')
        for name in FACE_KEYS:
            key = keys.get(name)
            if key:
                layout.prop(key, "value", text=name.replace("_", " "))
        layout.operator("as21.key_face", icon='KEY_HLT')
        layout.operator("as21.reset_face", icon='LOOP_BACK')
        layout.label(text="Curseurs manuels : anime puis insère les clés.", icon='INFO')


CLASSES = (AS21_OT_key_face, AS21_OT_reset_face, AS21_PT_face_panel)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
