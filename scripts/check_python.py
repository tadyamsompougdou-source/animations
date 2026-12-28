"""Contrôle statique minimal du dépôt. N'importe pas bpy et ne lance pas Blender.
Usage : python scripts/check_python.py
"""
from pathlib import Path
import ast
import sys

ROOT = Path(__file__).resolve().parents[1]
targets = sorted((ROOT / "blender_addon").glob("*.py"))
if not targets:
    print("Aucun addon Python trouvé.")
    raise SystemExit(1)

failed = False
for path in targets:
    try:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        print(f"OK syntaxe : {path.relative_to(ROOT)}")
    except (SyntaxError, UnicodeDecodeError) as exc:
        failed = True
        print(f"ERREUR : {path.relative_to(ROOT)} : {exc}")
print("Contrôle statique terminé (ceci ne remplace pas un test dans Blender).")
raise SystemExit(1 if failed else 0)
