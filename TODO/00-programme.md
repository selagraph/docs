# Selagraph specification programme

The specification series of Selagraph: one core, its extension points, and the
reference and guide apparatus.

## The series

| Document | File | Status |
|---|---|---|
| Selagraph Core 0: The model graph | `sources/core-0/document.adoc` | **drafted** |
| Selagraph Core I: The language | `sources/core-1/document.adoc` | **drafted** — syntax v2 |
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
| Extension 10: Change, diff and review | `sources/ext-change/document.adoc` | **drafted** |
| Extension 11: Collections and multi-document composition | `sources/ext-collection/document.adoc` | **drafted** |
| Extension 12: Canonical LML profiles and interchange | `sources/ext-interchange/document.adoc` | **drafted** |
| References R1–R8 | `sources/r1`–`sources/r8` | drafted |
| Guides G1–G6 | `sources/g1`–`sources/g6` | drafted |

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

- **Model graph.** A Selagraph document is a programmable model graph: nodes
  of the text model, of LML models and of imported models (Relaton, glossarist,
  pubid, edoxen, CHAM), joined by containment, slot, reference and relation
  edges. Every output is a projection and flattening of the graph into a
  configurable format — model-to-text programming.
- **Model-first.** The vocabulary is data (LML); adding semantics imports a
  model, never a grammar change. There is no mode switching and no shebang:
  one language, read as one graph.
- **Syntax v2.** Distinct value forms (`key: phrase`, `key: [list]`,
  `key: {map}`, `key: = expr`, `key: |` text block, `key { group }`); reserved
  structural keys `type`, `id`, `nesting`; slot-first components; inline
  constructs begin with `type:`; `|>` is the only pipe; predicates are `where`
  or `[? … ]`; `if` blocks and `match` replace `when`; localized values are
  maps of locale tags and `locale` carries language and script; a delegated
  title is `title-from: <region>` under an untitled heading.
- **Nesting styles.** Bodies nest by delimiters or by indentation; the style is
  a configuration of the current context (`nesting:`), inherited and
  overridable.
- **Self.** `this` and `self` are the current-node axis.
- **Edition-5 completeness pass.** Executable specification (R8) with a formal
  grammar and error recovery (R7); static checking, incremental and streaming
  evaluation, canonical graph serialization and machine-readable model
  descriptions (Core II); model registry and lockfile (Extension 1); schema-
  validated JSON/YAML/XML data and round-trip loss reports (Extension 2);
  accessible projections (Extension 3); message formatting (Extension 6);
  Engyon/enprot security — key declarations, group keys, threshold, timed
  declassification, deterministic encryption, content-addressed storage and
  conflicts (Extension 7); semantic diff, merge and review (Extension 10); the
  toolchain (G5).
- **One concern per document.** The Core covers the language and its evaluation
  in full; each extension point has its own document.
- **Conformance.** Each document states its conformance requirements as SHALL
  statements.
