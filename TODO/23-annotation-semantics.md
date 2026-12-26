# 23 — Annotation semantics

- **Series:** Selagraph 23
- **Status:** drafted — `sources/023/document.adoc`
- **Budget:** ~2,500 words
- **Depends on:** 4

## Scope

CHAM (Classical Han with Annotations Markup) and the general base
annotation model that CHAM is a profile of — extensible to other annotation
domains.

## Clause outline

1. The annotation base model —`annotation.text`, `annotation.text-block`,
   `annotation.marker`, `annotation.entry`, `annotation.target`,
   `annotation.kind` (open), `annotation.layer`, `annotation.section`,
   `annotation.registry`, `annotation.variant`, `annotation.reference`,
   `annotation.source`, `annotation.hierarchy`
2. CHAM — the file structure (book/piece/part/subordinate), frontmatter
   (id, title, contributors, date, genre, source, hierarchy), text blocks
   (blank-line semantics), inline markers `{N}`/`{/N}`, annotation entries
   (target, kind, params, bracket values), annotation sections & natures,
   three-layer override, registries, textual criticism, hierarchy,
   multi-file/multi-part, cross-references
3. CHAM kinds — pron, meaning, person, place, event, date, allusion,
   commentary, translation, collation, variant, see-also, speaker,
   skqs-variant
4. Other annotation domains — CHAM is a profile; a domain declares its own
   kinds/natures/registries
5. The corpus — `~/src/hanology/library`

## Inputs

- CHAM spec `~/src/hanology/cham-format` (20 sections), `cham-js`,
  `cham-format/sections/*.adoc`.
- the annotation base model design (generic profiles).
- "make them possible and extendable e.g. for other domains".

## Open items

- the base annotation model vs CHAM profile split
- how `{N}` markers appear in the native Selagraph surface
- how kind values are declared (open enumeration)
