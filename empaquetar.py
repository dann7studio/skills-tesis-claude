"""Genera paquetes/<skill>.skill (zip con la carpeta de la skill) para cada carpeta de skills/."""
import os, zipfile

base = os.path.dirname(os.path.abspath(__file__))
src, dst = os.path.join(base, "skills"), os.path.join(base, "paquetes")
os.makedirs(dst, exist_ok=True)
for name in sorted(os.listdir(src)):
    folder = os.path.join(src, name)
    if not os.path.isfile(os.path.join(folder, "SKILL.md")):
        continue
    with zipfile.ZipFile(os.path.join(dst, name + ".skill"), "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(folder):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, src).replace(os.sep, "/"))
    print(name)
