// Genera los estilos de día (light) y de noche (dark) de Protomaps para usar SIN CONEXIÓN.
// Marcadores que sustituye la app al cargarlos:
//   __PMTILES__  -> ruta del paquete descargado (file:///…/region.pmtiles)
//   __RECURSOS__ -> carpeta local con fuentes y símbolos (file:///…/recursos)
import { layers, namedFlavor } from "@protomaps/basemaps";
import { mkdirSync, writeFileSync } from "node:fs";

const ATTR = "© OpenStreetMap (ODbL) · Protomaps";
// Nombres de fuente sin espacios: así las rutas file:// no necesitan codificación
const fontName = (f) => f.replace(/\s+/g, "");

mkdirSync("recursos/styles", { recursive: true });
for (const flavor of ["light", "dark"]) {
  const ls = layers("protomaps", namedFlavor(flavor), { lang: "es" });
  // Fuentes: "Noto Sans Regular" -> "NotoSansRegular" (también dentro de expresiones)
  const json = JSON.stringify(ls).replace(/"Noto Sans (Regular|Medium|Italic)"/g, (_, w) => `"NotoSans${w}"`);
  const fixed = JSON.parse(json);
  // Edificios en 3D (desde el zoom 14), justo después de la capa plana de edificios
  const i = fixed.findIndex((l) => l["source-layer"] === "buildings");
  const extrusion = {
    id: "edificios-3d",
    type: "fill-extrusion",
    source: "protomaps",
    "source-layer": "buildings",
    minzoom: 14,
    paint: {
      "fill-extrusion-color": flavor === "dark" ? "#2A3446" : "#D9D4CC",
      "fill-extrusion-opacity": 0.85,
      "fill-extrusion-height": ["coalesce", ["get", "height"], 8],
      "fill-extrusion-base": ["coalesce", ["get", "min_height"], 0],
    },
  };
  fixed.splice(i >= 0 ? i + 1 : fixed.length, 0, extrusion);
  const style = {
    version: 8,
    name: `Rutas Moto ${flavor === "dark" ? "noche" : "día"} (sin conexión)`,
    glyphs: "__RECURSOS__/fonts/{fontstack}/{range}.pbf",
    sprite: `__RECURSOS__/sprites/${flavor}`,
    sources: {
      protomaps: { type: "vector", url: "pmtiles://__PMTILES__", attribution: ATTR },
    },
    layers: fixed,
  };
  writeFileSync(`recursos/styles/${flavor}.json`, JSON.stringify(style));
  const fonts = new Set((JSON.stringify(fixed).match(/NotoSans(Regular|Medium|Italic)/g) || []));
  console.log(flavor, fixed.length, "capas; fuentes:", [...fonts].join(", "));
}
