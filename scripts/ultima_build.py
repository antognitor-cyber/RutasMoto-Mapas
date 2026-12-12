"""Devuelve la URL de la última compilación diaria del mapa mundial de Protomaps."""
import datetime as dt
import json
import sys
import urllib.request

UA = {"User-Agent": "RutasMoto-Mapas (github.com/antognitor-cyber/RutasMoto-Mapas)"}

def existe(url):
    try:
        req = urllib.request.Request(url, method="HEAD", headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status == 200
    except Exception:
        return False

# 1) Lista oficial de compilaciones
try:
    req = urllib.request.Request("https://build-metadata.protomaps.dev/builds.json", headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        builds = json.load(r)
    keys = sorted(b["key"] for b in builds if b.get("key", "").endswith(".pmtiles"))
    for k in reversed(keys[-5:]):
        url = f"https://build.protomaps.com/{k}"
        if existe(url):
            print(url)
            sys.exit(0)
except Exception as e:
    print(f"builds.json no disponible: {e}", file=sys.stderr)

# 2) Si falla, probar las fechas de los últimos 10 días
hoy = dt.date.today()
for d in range(10):
    url = f"https://build.protomaps.com/{(hoy - dt.timedelta(days=d)):%Y%m%d}.pmtiles"
    if existe(url):
        print(url)
        sys.exit(0)
sys.exit("No se encontró ninguna compilación reciente de Protomaps")
