---
name: selagraph
description: Author, validate, describe, project and convert Selagraph documents and models with the selagraph CLI and the machine-readable Selagraph specification artifacts. Use when a task mentions a .sel or .selm file, a Selagraph diagnostic code (SG-*), the Selagraph CLI, or the Selagraph specification.
---

# Selagraph

Selagraph is a model graph authoring language: a `.sel` document is a
programmable model graph whose nodes are instances of classes declared in
`.selm` model files; `.lml` files are imported LutaML LML schemas. The text is
a surface over the graph and every output is a projection of the graph.

This skill drives the released `selagraph` CLI (Edition 1.0 uses 0.0.22). It
does not reimplement any rule of the language.

## Before you start

- `selagraph --version` should print the CLI version. If the command is not
  found, install the release asset of `selagraph/selagraph-rs` for your
  platform.
- The specification and its machine-readable artifacts live in
  `github.com/selagraph/docs`:
  - `artifacts/docs-index.json` — documents, editions and clause anchors
  - `artifacts/diagnostics.json` / `.yaml` — every diagnostic code, meaning, fix
  - `artifacts/projection-matrix.json` — types, models, projections, targets
  - `artifacts/selm.schema.json` — JSON Schema for the JSON model-document form
    of a `.selm` model file
  - `artifacts/grammar/` — EBNF, ABNF and tree-sitter-shaped grammar JSON
  - `llms.txt` and `llms-full.txt` — the index and full text of the series
- Never invent a diagnostic code: use the stable code from
  `artifacts/diagnostics.json` (the normative catalogue is R3).

## Workflow: check

Validate a document against its loaded models (parse, static check,
evaluate):

```sh
selagraph check document.sel
selagraph check --format json document.sel
selagraph check --format sarif document.sel
selagraph check --locale ja document.sel
```

- `--format json` prints one object per diagnostic with `file`, `code`,
  `path`, `slot`, `value`, `message`, `span` (and `constraint`, `suggestion`
  where present). Read `code` and `suggestion`; do not print localized messages
  as if they were stable identifiers.
- Exit status is 0 when no diagnostic is reported and 1 otherwise.
- For each diagnostic, look up `code` in `artifacts/diagnostics.json` and
  apply its `fix`. The most common codes: `SG-Lex-001` (unrecognised line),
  `SG-Lex-002` (unclosed brace block), `SG-Type-001` (wrong value type),
  `SG-Type-002` (missing required slot), `SG-Type-004` (value outside enum),
  `SG-Unresolved-001` (unknown type value), `SG-Ref-001` (unresolved
  reference), `SG-IO-001` (missing file), `SG-IO-005` (media node without
  `alt`).
- A diagnostic preserves the offending value as authored; fix the source, then
  re-run `check` until it is clean.

## Workflow: describe

Describe a type, a model or the loaded vocabulary as data:

```sh
selagraph matrix document.sel
selagraph explain document.sel --slot "document.#scope"
selagraph explain document.sel --expr "count(sections)"
printf '.type iso-standard.section.scope\n.quit\n' | selagraph repl document.sel
```

- `model.describe(<type>)` (Core II, *Machine-readable model descriptions*)
  returns the class, its slots with their types, required flag, collection
  flag, enum values, pattern and default, its mappings and its subtypes.
  `project(model.describe(<type>), target: json-schema)` returns the class JSON
  Schema.
- The MCP server exposes the same as the tools `selagraph_describe` and
  `selagraph_types`, with resources `selagraph://types/<type>` and
  `selagraph://diagnostics/<code>` (`selagraph mcp`, JSON-RPC 2.0 over stdio).
- For the specification itself, read `artifacts/docs-index.json` for a
  document's edition, clause anchors and Markdown twin (`artifacts/docs/*.md`);
  read `artifacts/selm.schema.json` for the JSON Schema of a model file and
  `artifacts/grammar/selagraph.ebnf` for the syntax grammar.

## Workflow: project

Project (materialize or render) a document to a target:

```sh
selagraph project document.sel --target jsonld
selagraph project document.sel --target json
selagraph materialize document.sel --to json
selagraph materialize document.sel --to yaml
selagraph render document.sel --target html --out out/
selagraph render document.sel --target html --theme dark --highlight --out out/
selagraph render document.sel --target pdf --out out/
```

- Targets are the projections the loaded models declare; check
  `artifacts/projection-matrix.json` (R4) or `selagraph matrix document.sel`.
  Common targets: `json`, `yaml`, `xml`, `csv`, `text`, `jsonld`, `rdf`,
  `html`, `pdf`, `svg`, `mathml`, `latex`, `omml`, `openmath`, `cml`, `skos`,
  `rxl`, `toml`, `lml`, `urn`, `json-schema`.
- A projection is pure and deterministic; it reads no clock, file or network.
- For a protected document, select the view explicitly: `--view full`,
  `--view protected` or `--view sanitized`. Key material, capabilities and the
  evaluation instant are options (`--key name=material`, `--holder name`,
  `--capability role=holder`, `--now instant`) and are never read from a file;
  never print key material. A projection with no view keeps ciphertext or
  reports `SG-Security-011`.
- `materialize` uses the model's wire mappings; `project` prints any target;
  `render` writes into `--out`.

## Workflow: convert

Convert between Selagraph and another surface, and report the loss:

```sh
selagraph convert document.adoc --from asciidoc --to sel --out document.sel
selagraph convert document.md --from markdown
selagraph convert document.rst --from rst
selagraph convert document.pandoc.json --from pandoc-json
selagraph convert document.sel --from sel --to asciidoc
selagraph convert document.sel --from sel --to markdown --round-trip
```

- Surfaces: `sel`, `asciidoc` (`adoc`), `markdown` (`md`), `rst`, `cham`,
  `pandoc-json`. Without `--from` the surface is inferred from the extension.
- Conversion losses print on standard error as `loss: <path>: <reason>`. Report
  them; never describe a conversion as lossless when it reports a loss.
- `--round-trip` with `--from sel` reads the projected text back and prints
  each graph difference as `difference: <path>`.
- DITA and S1000D have no automatic surface at Edition 1.0: follow the mapping
  in Selagraph G8 (`sources/g8/document.adoc`) and convert extracted AsciiDoc,
  Markdown or Pandoc JSON text through the surfaces above.

## Other useful verbs

```sh
selagraph parse document.sel                 # parsed model graph as JSON
selagraph fmt --check document.sel           # canonical form check
selagraph fmt --diff document.sel            # unified diff to the canonical form
selagraph diff left.sel right.sel --format json
selagraph merge base.sel ours.sel theirs.sel --out merged.sel
selagraph review document.sel
selagraph round-trip document.sel
selagraph lock document.sel
selagraph new project --model
selagraph test --conformance testsuite/ --class reader
selagraph completions zsh
```

## Specification lookup

- `sources/r3/document.adoc` — R3 diagnostics catalogue (every `SG-*` code)
- `sources/r7/document.adoc` — R7 grammar reference
- `sources/g5/document.adoc` — G5 the toolchain (every CLI verb)
- `sources/g7/document.adoc` — G7 learning paths (personas and reading order)
- `sources/g9/document.adoc` — G9 security guide (`protect`, views, chain)
- `sources/g10/document.adoc` — G10 accessibility guide (`alt`, WCAG 2.2 AA, PDF/UA)
- `sources/g11/document.adoc` — G11 localization guide (locale, messages, XLIFF/MF2)
- `sources/g12/document.adoc` — G12 Metanorma and MXG input guide (.sel as a Metanorma source, MXG file:metanorma+selagraph, .selm profile/config packages)
- `sources/policy/document.adoc` — P1 versioning, stability and change control

## Guard rails

- Do not edit generated artifacts (`artifacts/`, `llms.txt`, `llms-full.txt`)
  by hand; regenerate from the sources with `python3 tools/build_artifacts.py`
  and verify with `python3 tools/build_artifacts.py --check` and
  `python3 tools/check_docs.py`.
- Do not add a new grammar keyword for a semantic type: declare a class in a
  model (`.selm`) or import a model; the vocabulary is data.
- Do not claim a diagnostic, target, surface or conversion feature the CLI and
  the specification do not have; consult `artifacts/docs-index.json` and R3.
- Do not read, print or store key material in a report; name the keys used.
