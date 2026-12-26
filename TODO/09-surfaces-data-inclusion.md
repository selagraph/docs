# 09 — Surfaces, data, and inclusion

- **Series:** Selagraph 9
- **Status:** drafted — `sources/009/document.adoc`
- **Budget:** ~6,000 words
- **Depends on:** 4

## Scope

How text becomes model instances and data enters the document: surface
declarations, the ASCII surfaces, data blocks and formats, wire mappings,
inclusion/embedding.

## Clause outline

1. **Surfaces** — `surface <name> { parse, render }`; a surface is a
   parse/render pair bound to a type; grammar artifacts (PARG)
2. **ASCII surfaces** — asciimath, asciiunits, asciichem, pubid string,
   mermaid, plantuml, cham; the syntax they read and write
3. **Document surfaces** — AsciiDoc, Markdown, RST, CHAM as surfaces over
   the same model (the superset claim); native syntax
4. **Data blocks and formats** — `{ type: … format: json|yaml|lml|toml|table … }`;
   `data <name> from "<path>"`; tabular data (`format: table`, header row
   names slots)
5. **Wire mappings** — `mapping xml|key_value|yaml|json|toml`; serialization
   and round-trip rules
6. **Inclusion and embedding** — `include "<path>" [as <name>]`; anchors
   `name#anchor`; cycles; flatten; type check; root instance fills a slot
   or content
7. **Identity** — a model instance can carry identity (InChI, DOI, pubid,
   URN) → citable

## Inputs

- surfaces concept: "a model has surfaces — linear ASCII encodings with a
  parse/render pair"; all surfaces share one PARG family.
- surface list: asciimath, asciiunits, asciichem, pubid string, mermaid,
  plantuml, cham; AsciiDoc, Markdown, RST documents parse as surfaces.
- data blocks: `[type: X, format: json]`; data x from; typed tables;
  `format: table` header row = slots.
- wire mappings from LML: xml, key_value, yaml, json, toml.
- include: `include "<path>" [as name]`; includes resolved before
  evaluation; cycles error; flatten.
- identity: InChI/DOI/pubid/URN.

## Open items

- surface declaration syntax in the document profile
- how a surface round-trips (parse → render → parse)
- data block declaration head syntax in the brace-block model
