"""Tests statiques sans Blender : syntaxe et cohérence des opérateurs."""
import ast
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
ADDON = ROOT / "blender_addon"


class AddonStaticTests(unittest.TestCase):
    def test_all_addon_files_parse(self):
        files = sorted(ADDON.glob("*.py"))
        self.assertTrue(files, "Aucun module Blender trouvé")
        for path in files:
            with self.subTest(module=path.name):
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))

    def test_operator_ids_are_unique(self):
        found = {}
        for path in ADDON.glob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if not isinstance(node, ast.ClassDef):
                    continue
                for item in node.body:
                    if (isinstance(item, ast.Assign)
                            and any(isinstance(target, ast.Name)
                                    and target.id == "bl_idname"
                                    for target in item.targets)
                            and isinstance(item.value, ast.Constant)
                            and isinstance(item.value.value, str)):
                        operator_id = item.value.value
                        if operator_id in found:
                            self.fail(
                                f"Identifiant Blender dupliqué : {operator_id} "
                                f"dans {found[operator_id]} et {path.name}"
                            )
                        found[operator_id] = path.name

    def test_central_assistant_calls_existing_operators(self):
        assistant = ADDON / "animation_studio_assistant.py"
        tree = ast.parse(assistant.read_text(encoding="utf-8"))
        registered = set()
        for path in ADDON.glob("*.py"):
            module_tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(module_tree):
                if isinstance(node, ast.ClassDef):
                    for item in node.body:
                        if (isinstance(item, ast.Assign)
                                and any(isinstance(target, ast.Name)
                                        and target.id == "bl_idname"
                                        for target in item.targets)
                                and isinstance(item.value, ast.Constant)
                                and isinstance(item.value.value, str)):
                            registered.add(item.value.value)

        called = set()
        for node in ast.walk(tree):
            if (isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and node.func.attr == "operator"
                    and node.args
                    and isinstance(node.args[0], ast.Constant)
                    and isinstance(node.args[0].value, str)):
                called.add(node.args[0].value)
        missing = sorted(called - registered)
        self.assertFalse(missing, "Opérateurs absents : " + ", ".join(missing))


if __name__ == "__main__":
    unittest.main()
