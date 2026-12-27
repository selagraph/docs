# 21 — Visual semantics

- **Series:** Selagraph 21
- **Status:** drafted — `sources/021/document.adoc`
- **Budget:** ~6,800 words
- **Depends on:** 4

## Scope

The visual domains: diagrams, vector graphics and raster, fonts, geospatial.

## Clause outline

1. **Diagrams** — etassia: Mermaid and PlantUML; the diagram model; SVG
2. **Vector graphics and raster** — eikogram (EKM + SVG/PDF/CGM/EMF/
   PostScript), eikopixel (EPM + PNG/APNG/MNG/JNG), eikomatrix (matrix
   symbols, QR), claricle (hub, lenses, projections)
3. **Fonts** — fontist (formula/resolution) and fontisan (glyphs, metrics,
   OpenType MATH); fonts are output directives, not document content
4. **Geospatial** — OGC GML (only for now)

## Inputs

- etassia: `~/src/etassia/*` (Mermaid 24 diagram types; PlantUML family:
   class, sequence, activity, usecase, component, entity, state, objects,
   mindmap, wbs, gantt, git, ditaa, ebnf).
- eikogram/eikopixel/eikomatrix/claricle: `~/src/eikogram/*` etc.
- fontist/fontisan: `~/src/fontist/*`.
- ogc-gml: `~/src/lutaml/ogc-gml`.

## Open items

- diagram model & surfaces
- vector/raster model types
- font model
- GML feature model
