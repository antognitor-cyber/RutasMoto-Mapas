# Rutas Moto · Mapas sin conexión

Paquetes de mapas vectoriales por región para la app **Rutas Moto** (Android e iOS).

- Se generan con GitHub Actions (**Generar mapas**) a partir del mapa mundial diario de
  [Protomaps](https://protomaps.com) (datos de OpenStreetMap), recortando cada región de
  `regiones.json` hasta el zoom 15 en formato [PMTiles](https://docs.protomaps.com/pmtiles/).
- Se publican en la release **mapas** junto con `catalogo.json` (lo que lee la app), los estilos
  de día y de noche, las fuentes y los símbolos.
- Se actualizan solos el día 1 de cada mes. Para hacerlo a mano: **Actions › Generar mapas ›
  Run workflow** (se pueden indicar solo algunas regiones).

Para añadir una región, añade una línea a `regiones.json` con su rectángulo
`[lon mín, lat mín, lon máx, lat máx]` y lanza el flujo.

Datos: © colaboradores de OpenStreetMap, licencia [ODbL](https://opendatacommons.org/licenses/odbl/).
Mapa base y estilos: [Protomaps basemaps](https://github.com/protomaps/basemaps) (BSD-3/ CC0 según
componente). Fuentes Noto (OFL).
