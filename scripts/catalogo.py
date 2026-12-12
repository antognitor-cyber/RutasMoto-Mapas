"""Actualiza catalogo.json: recursos (estilos, fuentes, símbolos) y regiones generadas."""
import datetime as dt
import json
import os
import sys

REPO = os.environ.get("GITHUB_REPOSITORY", "antognitor-cyber/RutasMoto-Mapas")
BASE = f"https://github.com/{REPO}/releases/download/mapas/"

modo = sys.argv[1]
cat_path = "catalogo.json"
try:
    with open(cat_path) as f:
        cat = json.load(f)
except Exception:
    cat = {"version": 1, "regiones": [], "recursos": []}
cat.setdefault("version", 1)
cat.setdefault("regiones", [])
cat.setdefault("recursos", [])
cat["base"] = BASE
cat["actualizado"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
cat["atribucion"] = "© colaboradores de OpenStreetMap (ODbL) · Protomaps"

if modo == "recursos":
    res = []
    for root, _, files in os.walk("recursos"):
        for fn in sorted(files):
            ruta = os.path.relpath(os.path.join(root, fn), "recursos").replace(os.sep, "/")
            res.append({"asset": "recurso__" + ruta.replace("/", "__"), "ruta": ruta,
                        "bytes": os.path.getsize(os.path.join(root, fn))})
    cat["recursos"] = sorted(res, key=lambda r: r["ruta"])
    for r in cat["recursos"]:
        print(r["asset"], os.path.join("recursos", r["ruta"]))
elif modo == "region":
    rid, archivo, build = sys.argv[2], sys.argv[3], sys.argv[4]
    with open("regiones.json") as f:
        reg = next(r for r in json.load(f)["regiones"] if r["id"] == rid)
    entrada = {"id": rid, "nombre": reg["nombre"], "grupo": reg["grupo"], "bbox": reg["bbox"],
               "archivo": os.path.basename(archivo), "bytes": os.path.getsize(archivo),
               "build": build, "fecha": dt.date.today().isoformat()}
    cat["regiones"] = [r for r in cat["regiones"] if r["id"] != rid] + [entrada]
    orden = {r["id"]: i for i, r in enumerate(json.load(open("regiones.json"))["regiones"])}
    cat["regiones"].sort(key=lambda r: orden.get(r["id"], 999))

with open(cat_path, "w") as f:
    json.dump(cat, f, ensure_ascii=False, indent=1)
