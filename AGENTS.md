# AGENTS.md — Selagraph specifications

This repository (`selagraph/docs`) holds the Selagraph specification series,
the sample corpus, the IANA registration dossier and the machine-readable
specification artifacts. Read this file before editing.

## Where things are

- `sources/<id>/document.adoc` — the normative documents: `core-0`, `core-1`,
  `core-2`, `ext-model` … `ext-interchange` (Extensions 1–12), `r1`–`r8`
  (references), `g1`–`g11` (guides), `policy` (P1 versioning and stability)
  and `alignment` (A1 standards alignment and roadmap). `metanorma.yml` is the
  collection manifest; a source not listed there is not built.
- `samples/` — the sample corpus (one sample per feature) and
  `samples/guides/` (the worked examples of G8–G11).
- `artifacts/` — generated, versioned machine-readable artifacts:
  `docs-index.json`, `versions.json`, `diagnostics.json`/`.yaml`,
  `projection-matrix.json`, `selm.schema.json`, `grammar/` (EBNF, ABNF and
  tree-sitter-shaped JSON), `docs/*.md` (Markdown twins).
- `llms.txt` and `llms-full.txt` — the agent-readable index and full text,
  generated from the same sources.
- `skills/selagraph/SKILL.md` — the installable agent skill for the check,
  describe, project and convert workflows.
- `iana/` — media type and structured syntax suffix registration dossier,
  submission record and the owner-approval boundary (submission-ready;
  unsubmitted pending owner approval and a named contact).
- `tools/` — the generator (`build_artifacts.py`, with `selm_json.py`) and the
  validator (`check_docs.py`).
- `ERRATA.adoc` — the errata register of Edition 1.0.
- `archive/` — superseded edition-4 sources and edition-5 drafts. Do not edit.

## Rules for changes

- The edition is frozen: Edition 1.0, revision date 2027-01-01, status
  `published`. The stability and change rules are in Selagraph P1
  (`sources/policy/document.adoc`). Do not bump the edition, create a tag,
  publish a release or change a version without the maintainer's decision.
- Every source document begins with `// SPDX-License-Identifier: CC-BY-4.0`.
  Scripts under `tools/` are MIT. See `LICENSE`, `LICENSE-MIT` and `NOTICE`.
- Do not edit `artifacts/`, `llms.txt`, `llms-full.txt` or
  `artifacts/docs/*.md` by hand: they are generated from the sources. Change
  the sources and regenerate:

  ```sh
  pip install -r tools/requirements.txt
  python3 tools/build_artifacts.py          # regenerate
  python3 tools/build_artifacts.py --check  # verify checked-in artifacts are current
  python3 tools/check_docs.py               # metadata, licenses, guides, examples, links
  ```

- A change to a construct, code, diagnostic or example also updates the
  affected conformance case (`selagraph/testsuite`) or the reference apparatus
  (R3, R4, R7); add a sample under `samples/guides/` for a guide and list it in
  the guide and in G4.
- House style is Metanorma AsciiDoc with the `ribose` flavor: header
  attributes at the top, `.Foreword`, `== Introduction`, `=== Purpose and
  scope`, `=== Conformance`, `[example]` blocks with callouts, and
  `[bibliography]`. A table with `[cols="...",options="header"]`.

## Workflows with the `selagraph` CLI

The released CLI (0.0.22 for Edition 1.0) runs the engine verbs. Install it
from the release assets of `selagraph/selagraph-rs`.

### check

```sh
selagraph check document.sel
selagraph check --format json document.sel
selagraph check --format sarif document.sel
```

Read the diagnostic codes from `artifacts/diagnostics.json` (code, family,
meaning, fix); the normative catalogue is `sources/r3/document.adoc`. The JSON
diagnostic object fields are `code`, `path`, `slot`, `value`, `message`,
`span` (and `constraint`, `suggestion` where present). Do not invent codes.

### describe

`model.describe(<type>)` and `types.available` describe a class as data and as
JSON Schema (Core II, *Machine-readable model descriptions*). With the CLI:

```sh
printf '.type iso-standard.section.scope\n.quit\n' | selagraph repl document.sel
selagraph explain document.sel --slot "document.#scope"
selagraph matrix document.sel
```

The MCP server (`selagraph mcp`) exposes the same as the `selagraph_describe`
and `selagraph_types` tools. The machine-readable spec index is
`artifacts/docs-index.json`; a model file's JSON form is validated by
`artifacts/selm.schema.json`; the grammar is `artifacts/grammar/`.

### project

```sh
selagraph project document.sel --target jsonld
selagraph materialize document.sel --to json
selagraph render document.sel --target html --out out/
selagraph project document.sel --target html --view sanitized
```

Targets are the projections the loaded models declare (R4;
`artifacts/projection-matrix.json`): `json`, `yaml`, `xml`, `csv`, `text`,
`jsonld`, `html`, `pdf`, `svg`, `toml`, `lml`, `urn`, `rdf`, `mathml`,
`latex`, `omml`, `openmath`, `cml`, `skos`, `rxl`, `json-schema`. A projection
is pure and deterministic; for a protected document select `--view`
(`full`, `protected`, `sanitized`) and pass key material only as options.

### convert

```sh
selagraph convert document.adoc --from asciidoc --to sel --out document.sel
selagraph convert document.sel --from sel --to markdown --round-trip
selagraph convert document.markdown --from markdown
```

Surfaces are `sel`, `asciidoc`, `markdown`, `rst`, `cham` and `pandoc-json`.
A conversion reports its losses on standard error as `loss: <path>: <reason>`;
`--round-trip` with `--from sel` prints every graph difference. Do not claim a
conversion is lossless when it reports a loss.

## Verification before a commit

1. `python3 tools/build_artifacts.py --check`
2. `python3 tools/check_docs.py`
3. `selagraph check samples/guides/*.sel` (with the CLI installed)
4. `git diff --cached --name-only` — stage explicit paths only; no `.claude/`,
   no `CLAUDE.local.md`, no generated secrets.

No AI attribution in commits or PRs.
