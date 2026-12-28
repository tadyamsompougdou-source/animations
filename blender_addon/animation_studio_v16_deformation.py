bl_info = {
    "name": "Animation Studio V16 - Maillage et visage",
    "author": "Animation Studio",
    "version": (16, 0, 0),
    "blender": (3, 6, 0),
    "location": "Vue 3D > Barre latérale > Studio Anim",
    "description": "Fusion pondérée du mannequin, morphs faciaux manuels et ancrage de pied",
    "category": "Animation",
}

import bpy
from mathutils import Vector


def collection(context):
    return context.collection or context.scene.collection


def distance_point_segment(point, start, end):
    axis = end - start
    length_sq = axis.length_squared
    if length_sq < 1e-10:
        return (point - start).length
    t = max(0.0, min(1.0, (point - start).dot(axis) / length_sq))
    return (point - (start + t * axis)).length


def assign_nearest_bone_weights(mesh_obj, rig):
    groups = {bone.name: mesh_obj.vertex_groups.new(name=bone.name)
              for bone in rig.data.bones}
    bone_segments = []
    for bone in rig.data.bones:
        start = rig.matrix_world @ bone.head_local
        end = rig.matrix_world @ bone.tail_local
        bone_segments.append((bone.name, start, end))

    for vertex in mesh_obj.data.vertices:
        world = mesh_obj.matrix_world @ vertex.co
        distances = sorted(
            ((distance_point_segment(world, start, end), name)
             for name, start, end in bone_segments),
            key=lambda item: item[0]
        )[:2]
        if not distances:
            continue
        if len(distances) == 1 or distances[0][0] < 1e-6:
            groups[distances[0][1]].add([vertex.index], 1.0, 'REPLACE')
        else:
            d0, n0 = distances[0]
            d1, n1 = distances[1]
            w0 = 1.0 / max(d0, 1e-5)
            w1 = 1.0 / max(d1, 1e-5)
            total = w0 + w1
            groups[n0].add([vertex.index], w0 / total, 'REPLACE')
            groups[n1].add([vertex.index], w1 / total, 'REPLACE')


class AS16_OT_skin_proxy(bpy.types.Operator):
    bl_idname = "as16.skin_proxy"
    bl_label = "Fusionner et pondérer le mannequin"
    bl_options = {'REGISTER', 'UNDO'}

    voxel_size: bpy.props.FloatProperty(
        name="Taille voxel", default=0.07, min=0.01, max=0.12,
        description="Plus petit = plus détaillé mais plus lourd"
    )

    def execute(self, context):
        if context.object and context.object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        rig = bpy.data.objects.get("AS13_Rig")
        if not rig or rig.type != 'ARMATURE':
            self.report({'WARNING'}, "Rig AS13_Rig introuvable.")
            return {'CANCELLED'}

        source_names = (
            "AS13_Bassin", "AS13_Torse",
            "AS13_BrasSup_G", "AS13_BrasInf_G", "AS13_BrasSup_D", "AS13_BrasInf_D",
            "AS13_Cuisse_G", "AS13_Mollet_G", "AS13_Pied_G",
            "AS13_Cuisse_D", "AS13_Mollet_D", "AS13_Pied_D",
        )
        sources = [bpy.data.objects.get(name) for name in source_names]
        sources = [obj for obj in sources if obj and obj.type == 'MESH']
        if any(obj.data is None for obj in sources):
            self.report({'ERROR'}, "Une pièce du mannequin ne possède pas de maillage valide.")
            return {'CANCELLED'}
        if len(sources) < 10:
            self.report({'WARNING'}, "Mannequin V13 incomplet. Recrée-le avant la fusion.")
            return {'CANCELLED'}

        # Construire une nouvelle version temporaire sans détruire le dernier
        # corps valide : en cas d'échec, l'utilisateur conserve son résultat.
        duplicates = []
        for source in sources:
            dup = bpy.data.objects.new(source.name + "_AS16_TMP", source.data.copy())
            collection(context).objects.link(dup)
            dup.matrix_world = source.matrix_world.copy()
            dup.hide_set(False)
            dup.hide_render = False
            duplicates.append(dup)

        bpy.ops.object.select_all(action='DESELECT')
        for obj in duplicates:
            obj.select_set(True)
        active = duplicates[0]
        context.view_layer.objects.active = active
        try:
            bpy.ops.object.join()
        except Exception as exc:
            for obj in duplicates:
                if obj.name in bpy.data.objects:
                    bpy.data.objects.remove(obj, do_unlink=True)
            self.report({'ERROR'}, "Assemblage des pièces impossible : " + str(exc))
            return {'CANCELLED'}
        body = context.object
        body.name = "AS16_Corps_Skinned_TEMP"
        # Appliquer l'échelle de l'objet pour que la taille voxel soit exprimée
        # dans des unités cohérentes sur les trois axes.
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

        # Voxel remesh soude les intersections des volumes pour obtenir une
        # surface continue de départ. Le maillage obtenu reste pédagogique.
        remesh = body.modifiers.new("AS16_VoxelFusion", 'REMESH')
        remesh.mode = 'VOXEL'
        remesh.voxel_size = self.voxel_size
        remesh.use_smooth_shade = True
        try:
            bpy.ops.object.modifier_apply(modifier=remesh.name)
        except Exception as exc:
            self.report({'ERROR'}, "Fusion voxel impossible : " + str(exc))
            bpy.data.objects.remove(body, do_unlink=True)
            return {'CANCELLED'}

        smooth = body.modifiers.new("AS16_Lissage", 'SMOOTH')
        smooth.factor = 0.65
        smooth.iterations = 3
        try:
            bpy.ops.object.modifier_apply(modifier=smooth.name)
        except Exception:
            body.modifiers.remove(smooth)

        # Calculer les poids avant le parentage : les sommets et les os sont
        # ainsi comparés dans le même espace monde, sans ambiguïté de matrice.
        assign_nearest_bone_weights(body, rig)

        # Conserver exactement la position mondiale du maillage en le parentant.
        world_matrix = body.matrix_world.copy()
        body.parent = rig
        body.matrix_world = world_matrix

        arm_mod = body.modifiers.new("AS16_Deformation_Armature", 'ARMATURE')
        arm_mod.object = rig
        arm_mod.use_vertex_groups = True
        arm_mod.use_bone_envelopes = False
        # Vérifier qu'un groupe de sommets a bien été créé pour chaque os
        # et qu'au moins un sommet est effectivement pondéré.
        weighted_vertices = sum(
            1 for vertex in body.data.vertices if len(vertex.groups) > 0
        )
        if weighted_vertices == 0 or not body.vertex_groups:
            bpy.data.objects.remove(body, do_unlink=True)
            self.report({'ERROR'}, "Aucun poids valide n'a été généré. Le corps fusionné a été annulé.")
            return {'CANCELLED'}

        previous = bpy.data.objects.get("AS16_Corps_Skinned")
        if previous and previous != body:
            bpy.data.objects.remove(previous, do_unlink=True)
        body.name = "AS16_Corps_Skinned"
        for source in sources:
            source.hide_set(True)
            source.hide_render = True

        body["AS16_Skinned"] = True
        body["AS16_WeightedVertices"] = weighted_vertices
        body["AS16_Note"] = "Poids automatiques aux deux os les plus proches; retouches manuelles recommandées."
        body.show_wire = False
        self.report({'INFO'}, "Corps fusionné et pondéré. Vérifie les articulations et retouche les poids si nécessaire.")
        return {'FINISHED'}


def add_shape_key(head, name, transform):
    key = head.shape_key_add(name=name, from_mix=False)
    for vertex in head.data.vertices:
        key.data[vertex.index].co = transform(vertex.co.copy())
    return key


def smooth_falloff(value):
    value = max(0.0, min(1.0, value))
    return value * value * (3.0 - 2.0 * value)


def face_region_weight(co, center_x, center_z, radius_x, radius_z):
    # La face regarde vers -Y sur la sphère V13.
    front = smooth_falloff((-co.y - 0.35) / 0.45)
    dx = (co.x - center_x) / radius_x
    dz = (co.z - center_z) / radius_z
    radius = (dx * dx + dz * dz) ** 0.5
    region = smooth_falloff((1.0 - radius) / 0.35)
    return front * region


class AS16_OT_face_shapes(bpy.types.Operator):
    bl_idname = "as16.create_face_shapes"
    bl_label = "Créer les expressions faciales"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        head = bpy.data.objects.get("AS13_Tete")
        if not head or head.type != 'MESH':
            self.report({'WARNING'}, "Tête V13 introuvable. Recrée le mannequin segmenté.")
            return {'CANCELLED'}
        if len(head.data.vertices) < 150:
            self.report({'WARNING'}, "La tête est trop peu détaillée. Recrée le mannequin avec la V13 mise à jour.")
            return {'CANCELLED'}

        generated = {
            "Bouche_Ouverte", "Sourire", "Clignement_G",
            "Clignement_D", "Viseme_A", "Viseme_O", "Viseme_E"
        }
        if head.data.shape_keys:
            for key in list(head.data.shape_keys.key_blocks)[1:]:
                if key.name in generated:
                    head.shape_key_remove(key)
        if not head.data.shape_keys:
            head.shape_key_add(name="Basis", from_mix=False)

        def mouth_open(co):
            weight = face_region_weight(co, 0.0, -0.30, 0.48, 0.30)
            co.z -= 0.17 * weight
            co.y += 0.045 * weight
            return co

        def smile(co):
            left = face_region_weight(co, -0.34, -0.23, 0.27, 0.20)
            right = face_region_weight(co, 0.34, -0.23, 0.27, 0.20)
            co.z += 0.12 * max(left, right)
            return co

        def blink_left(co):
            weight = face_region_weight(co, -0.34, 0.30, 0.25, 0.15)
            co.z = 0.30 + (co.z - 0.30) * (1.0 - 0.92 * weight)
            return co

        def blink_right(co):
            weight = face_region_weight(co, 0.34, 0.30, 0.25, 0.15)
            co.z = 0.30 + (co.z - 0.30) * (1.0 - 0.92 * weight)
            return co

        def viseme_a(co):
            weight = face_region_weight(co, 0.0, -0.30, 0.43, 0.27)
            co.z -= 0.21 * weight
            co.y += 0.035 * weight
            return co

        def viseme_o(co):
            weight = face_region_weight(co, 0.0, -0.30, 0.40, 0.27)
            co.x *= (1.0 - 0.20 * weight)
            co.z -= 0.09 * weight
            co.y -= 0.055 * weight
            return co

        def viseme_e(co):
            weight = face_region_weight(co, 0.0, -0.27, 0.45, 0.24)
            co.x *= (1.0 + 0.12 * weight)
            co.z += 0.035 * weight
            return co

        for name, fn in (
            ("Bouche_Ouverte", mouth_open),
            ("Sourire", smile),
            ("Clignement_G", blink_left),
            ("Clignement_D", blink_right),
            ("Viseme_A", viseme_a),
            ("Viseme_O", viseme_o),
            ("Viseme_E", viseme_e),
        ):
            add_shape_key(head, name, fn)

        head["AS16_FaceShapes"] = True
        head["AS16_FaceNote"] = "Morphs de base sur la tête sphérique V13; ajouter des traits géométriques pour un visage détaillé."
        self.report({'INFO'}, "7 expressions faciales créées. Les curseurs sont disponibles dans V21.")
        return {'FINISHED'}

class AS16_OT_pin_foot(bpy.types.Operator):
    bl_idname = "as16.toggle_foot_pin"
    bl_label = "Ancrer / libérer le pied sélectionné"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        ctrl = context.active_object
        if not ctrl or not ctrl.name.startswith("AS13_Foot_CTRL."):
            self.report({'WARNING'}, "Sélectionne un contrôleur AS13_Foot_CTRL.")
            return {'CANCELLED'}
        name = "AS16_Ancre_" + ctrl.name.split(".")[-1]
        pin = next((c for c in ctrl.constraints if c.name == "AS16_Pied_Ancre"), None)
        if pin:
            ctrl.constraints.remove(pin)
            anchor = bpy.data.objects.get(name)
            if anchor:
                bpy.data.objects.remove(anchor, do_unlink=True)
            ctrl["AS16_Pinned"] = False
            self.report({'INFO'}, "Pied libéré.")
            return {'FINISHED'}

        anchor = bpy.data.objects.new(name, None)
        collection(context).objects.link(anchor)
        anchor.empty_display_type = 'SPHERE'
        anchor.empty_display_size = 0.07
        anchor.matrix_world = ctrl.matrix_world.copy()
        pin = ctrl.constraints.new('COPY_LOCATION')
        pin.name = "AS16_Pied_Ancre"
        pin.target = anchor
        pin.owner_space = 'WORLD'
        pin.target_space = 'WORLD'
        ctrl["AS16_Pinned"] = True
        self.report({'INFO'}, "Pied ancré à sa position mondiale actuelle. Déplace l'ancre pour ajuster le contact.")
        return {'FINISHED'}


class AS16_PT_panel(bpy.types.Panel):
    bl_label = "Animation Studio V16"
    bl_idname = "AS16_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Studio Anim"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Maillage et déformations")
        layout.operator("as16.skin_proxy", icon='MOD_ARMATURE')
        layout.operator("as16.create_face_shapes", icon='SHAPEKEY_DATA')
        layout.separator()
        layout.label(text="Contact au sol")
        layout.operator("as16.toggle_foot_pin", icon='CONSTRAINT')
        layout.label(text="Ancre le contrôleur de pied actif", icon='INFO')


CLASSES = (AS16_OT_skin_proxy, AS16_OT_face_shapes, AS16_OT_pin_foot, AS16_PT_panel)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
