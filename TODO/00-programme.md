# Selagraph specification programme — TODO

The specification series of Selagraph: 24 normative documents, one concern
each (MECE), plus references and guides. This file is the index; each
document has its own TODO in this directory.

## Convention

- **drafted** — text has started in `sources/NNN/document.adoc`
- **todo** — not started; its scope and clause outline are fixed here
- **review** — draft passed review

Every specification is a Metanorma AsciiDoc document following the house
style of the Metanorma specifications (`~/src/mn/docs/sources/`): the
header block, `.Foreword`, `== Introduction` (with `=== Purpose and scope`,
`=== Conformance`), `== Normative references`, `== Terms and definitions`,
substantive clauses, `== Bibliography`. Normative words are SHALL / SHALL NOT
/ SHOULD / MAY. Examples are `.Example` + `[example]` blocks.

## The series

| # | Document (slug) | Budget | Status | Depends on |
|---|---|---|---|---|
| 1 | Concepts and design (`01-concepts-and-design`) | 2,500 | **drafted** | — |
| 2 | Syntax (`02-syntax`) | 4,000 | **drafted** | 1 |
| 3 | Grammar reference (`03-grammar-reference`) | 2,000 | **drafted** | 2 |
| 4 | The model layer (`04-model-layer`) | 10,000 | **drafted** | 1, 2 |
| 5 | Values and types (`05-values-and-types`) | 3,000 | **drafted** | 4 |
| 6 | Expressions, paths, and filters (`06-expressions`) | 3,000 | **drafted** | 5 |
| 7 | Evaluation and control (`07-evaluation-and-control`) | 9,000 | **drafted** | 5, 6 |
| 8 | Templates and views (`08-templates-and-views`) | 2,000 | **drafted** | 7 |
| 9 | Surfaces, data, and inclusion (`09-surfaces-data-inclusion`) | 6,000 | **drafted** | 4 |
| 10 | Code, pseudocode, and verbatim (`10-code-pseudocode-verbatim`) | 1,500 | **drafted** | 2 |
| 11 | Projections and output (`11-projections-and-output`) | 4,000 | **drafted** | 4, 5 |
| 12 | Resources and attachments (`12-resources-and-attachments`) | 1,500 | **drafted** | 11 |
| 13 | Namespaces, IRIs, and the semantic graph (`13-namespaces-semantic-graph`) | 2,500 | **drafted** | 4 |
| 14 | Collections and multi-document composition (`14-collections`) | 2,000 | **drafted** | 9 |
| 15 | Language, script, and transliteration (`15-language-script-transliteration`) | 2,500 | **drafted** | 4 |
| 16 | Security, provenance, and trust (`16-security-provenance-trust`) | 2,500 | **drafted** | 4, 11 |
| 17 | Validation, diagnostics, and limits (`17-validation-diagnostics-limits`) | 4,500 | **drafted** | 4, 7 |
| 18 | Document semantics (`18-document-semantics`) | 7,000 | **drafted** | 4 |
| 19 | Knowledge semantics (`19-knowledge-semantics`) | 6,500 | **drafted** | 4 |
| 20 | Quantitative, temporal, and version semantics (`20-quantitative-semantics`) | 9,000 | **drafted** | 4 |
| 21 | Visual semantics (`21-visual-semantics`) | 6,800 | **drafted** | 4 |
| 22 | Governance semantics (`22-governance-semantics`) | 2,000 | **drafted** | 4 |
| 23 | Annotation semantics (`23-annotation-semantics`) | 2,500 | **drafted** | 4 |
| 24 | Tooling (`24-tooling`) | 6,000 | **drafted** | 2, 3 |

References and guides: `90-reference-and-guides.md`.

The edition-4 sources (Selagraph 1 syntax, Selagraph 2 grammar reference,
Selagraph 3 Metanorma semantics) are preserved in `../archive/edition-4/`.
They are superseded by this series.

## Writing order

1. **Done** — 1 Concepts and design; 2 Syntax.
2. **Next** — 4 The model layer; 5 Values and types; 6 Expressions.
3. Then 7 Evaluation and control; 8 Templates and views; 9 Surfaces, data,
   and inclusion; 11 Projections and output; 13 Namespaces.
4. Then 17 Validation, diagnostics, and limits; 15 Language; 16 Security;
   10 Code/pseudocode; 12 Resources; 14 Collections.
5. Then the domain documents: 18–23.
6. Then 3 Grammar reference (after syntax is stable); 24 Tooling.
7. Then the references and guides (R1–R6, G1–G4).

## Ground rules (from the design decisions)

- **Model-first.** A document is a typed model-text-graph; text is node
  content; every output is a projection. No presentation semantics
  (HTML/XML tags, typography, layout) in the language core.
- **Vocabulary is data.** Models are LML; Selagraph adds only the document
  profile (role, content model, region, fn, surface, projection, config,
  meta, shorthand). Adding a kind imports a model — never a grammar change.
- **No mixed concerns in one document.** If a clause starts to cover a
  different concern, it moves to the document that owns that concern.
- **Syntax is learnable.** Adopt only what AsciiDoc and Markdown share
  (paragraphs, `*`/`1.` lists, `**bold**`, `_italic_`, `` `code` ``,
  fenced code, `\` escape); everything else is native and mapped in R2.
- **Terminology.** The model-text-graph, node, slot, type value, surface,
  projection, materialization, view, template — as defined in Selagraph 1.
- **Conformance.** Each document ends with its conformance requirements,
  SHALL statements numbered and cross-referenced.
