"""Draws every SVG of the course into ../../phys-121/assets/images and lists them in figures.json."""
import json, os, glob, importlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(sys.path[0], "../../phys-121/assets/images"); index = []
for m in sorted(glob.glob(os.path.join(sys.path[0], "figs_*.py"))):
    mod = importlib.import_module(os.path.basename(m)[:-3])
    for f in mod.FIGS:
        open(os.path.join(OUT, f.id+".svg"), "w", encoding="utf8").write(f.svg()); index.append({"id": f.id, "title": f.title, "desc": f.desc})
ids = [i["id"] for i in index]; assert len(ids) == len(set(ids)), "duplicate figure id"
json.dump(index, open(os.path.join(sys.path[0], "figures.json"), "w"), indent=1, ensure_ascii=False)
print(len(index), "figures")
