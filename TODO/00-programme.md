# Selagraph specification programme

The specification series of Selagraph: one core, its extension points, and the
reference and guide apparatus.

## The series

| Document | File | Status |
|---|---|---|
| Selagraph Core I: The language | `sources/core-1/document.adoc` | **drafted** |
| Selagraph Core II: Models and evaluation | `sources/core-2/document.adoc` | **drafted** |
| Extension 1: Model import and vocabulary | `sources/ext-model/document.adoc` | **drafted** |
| Extension 2: Surfaces and data | `sources/ext-surfaces/document.adoc` | **drafted** |
| Extension 3: Projections and output | `sources/ext-projections/document.adoc` | **drafted** |
| Extension 4: Templates and views | `sources/ext-templates/document.adoc` | **drafted** |
| Extension 5: Rules, derivation and validation | `sources/ext-rules/document.adoc` | **drafted** |
| Extension 6: Types and values | `sources/ext-types/document.adoc` | **drafted** |
| Extension 7: Security, provenance and trust | `sources/ext-security/document.adoc` | **drafted** |
| Extension 8: Annotation profiles | `sources/ext-annotation/document.adoc` | **drafted** |
| Extension 9: Domain models | `sources/ext-domains/document.adoc` | **drafted** |
| References R1–R6 | `sources/r1`–`sources/r6` | drafted |
| Guides G1–G4 | `sources/g1`–`sources/g4` | drafted |

The first edition-5 draft series (documents 001–024) is preserved in
`archive/edition-5-drafts/`; the edition-4 sources are preserved in
`archive/edition-4/`. Both are superseded by this series.

## The coverage template

Every construct of the Core and Extension documents is presented in four
subsections:

1. **Purpose** — what the construct is and where it may stand.
2. **Syntax** — the form of the construct and several examples. Each example is
   a captioned `[example]` block whose listing carries callout annotations.
3. **Notes** — the nuances: ambiguity, disambiguation, escaping, ordering,
   defaults and interactions.
4. **Implementation notes** — the requirements on a conforming processor, one
   per numbered line.

## Ground rules

- **Model-first.** A document is a typed model-text-graph; text is node
  content; every output is a projection. There is no mode switching and no
  shebang: one language, read as one graph.
- **Nesting styles.** Bodies nest by delimiters or by indentation; the style is
  a configuration of the current context (`nesting:`), inherited and
  overridable.
- **Self.** `this` and `self` are the current-node axis.
- **Vocabulary is data.** Models are LML; Selagraph adds only the document
  profile. Adding a kind imports a model — never a grammar change.
- **One concern per document.** The Core covers the language and its evaluation
  in full; each extension point has its own document.
- **Conformance.** Each document states its conformance requirements as SHALL
  statements.
