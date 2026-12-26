# 04 — The model layer

- **Series:** Selagraph 4
- **Status:** drafted — `sources/004/document.adoc`
- **Budget:** ~10,000 words
- **Depends on:** 1, 2

## Scope

What a model is and how a document/type gets its vocabulary. LML is the
universal model language (adopted wholesale); Selagraph adds the document
profile; models are imported and resolved; models are versioned.

## Clause outline

1. **LML as the model language** — `lml "1.0"`, `models`/`package`, `class`
   (inheritance `class X < Y`), `attribute`, `cardinality`, `values`,
   `enum`, `pattern`, `default`, `derive`, `instances`, `mapping`
   (xml/key_value/yaml/json/toml), `transform`, `namespace`/`prefix`,
   `require`/`import`/`include`, `version`, `abstract`, `interface`,
   `visibility`, `association`, `string_format`, `validation`.
   Adopted semantics wholesale — no Selagraph dialect of the data model.
2. **The document profile** — the document-only concepts added on top of
   LML: `role` (section, block, inline, list, table, row, cell), content
   model (`requires`, `allows`, `title`), `region` (localized titled region
   for `~~ { module.region }`), `fn` (function signatures and behaviour),
   `surface`, `projection`, `config` (module configuration options),
   `meta` (metadata vocabulary), `shorthand`.
3. **Model import and resolution** — `use <name>`; `use <name> from "<path>"`;
   one resolved vocabulary; both modes read the same table; schema import
   surfaces: LML/`.selm`, XSD/RNG/RNC, JSON Schema, EXPRESS, UML/XMI/EA;
   namespace prefixes; unknown type retained.
4. **Model versioning and evolution** — model version; `@since` /
   `@deprecated`; model register; migration; edition.

## Inputs

- "for model use, why not just adopt LML semantics directly?" → yes: LML is
  the model language; Selagraph adds only the document profile.
- LML surface read from `~/src/lutaml/lutaml` grammar (`lml.parg`) and
  fixtures (`ext/lutaml_rs_native/fixtures/grammar/rs3001/*.lml`).
- document profile concepts: role, content model, region, fn, surface,
  projection, config, meta, shorthand (see 01/02).
- the earlier Selagraph 1 ed.4 `module`/`type`/`slot`/`meta`/`fn` syntax is
  dropped (or kept only as sugar normalising to LML).
- one slot table for declared and imported vocabularies.
- models from the ecosystem: basicdoc-models, standoc-models, relaton-models,
  glossarist concept-model, pubid, edoxen-model, cham, etc.

## Open items

- exact document-profile block syntax (inside the same `.lml` document)
- how `fn` behaviour is expressed (it has executable semantics; LML
  operations do not)
- `region` and localized title declaration
- `shorthand` declaration syntax
- migration of edition-4 models
