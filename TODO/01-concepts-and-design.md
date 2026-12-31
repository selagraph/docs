# 01 — Concepts and design

- **Series:** Selagraph 1
- **Status:** drafted — `sources/001/document.adoc`
- **Budget:** ~2,500 words
- **Depends on:** —

## Scope

The foundation of the series: what Selagraph is, the design principles,
the conformance model, and how to read the series.

## Clause outline

1. Foreword
2. Introduction — Purpose and scope — Conformance
3. Normative references
4. Terms and definitions (Selagraph, document, model-text-graph, node,
   edge, model, type value, slot, vocabulary, surface, projection,
   materialization, evaluation, template, view, conformance class)
5. The model-text-graph — nodes, edges (containment, slots, references,
   relations), text is node content, the graph is the document
6. Model-first design — against presentation-first markup
7. Vocabulary is data — LML; the document profile; extensibility by model
8. Surfaces and projections
9. Design axioms
10. The series — the 14 normative documents (Core 0, Core I, Core II and
    Extensions 1–11) and how they fit
11. Conformance classes
12. Versioning
13. Bibliography

## Inputs

- the model-text-graph definition: typed nodes; edges are containment, slots,
  references, relations; text is nodes not a string.
- model-first vs presentation-first: no HTML/XML/typography/layout semantics;
  no "markup"; a document is a model instance.
- no fixed metamodel: LML is the universal model language; models are data;
  Selagraph is not a metamodel-bound MDE language (not SysML/KerML, not
  Xtext/MPS, not Acceleo/M2Doc).
- the axioms: (1) the document is a model instance; (2) text is node content;
  (3) vocabulary is data; (4) one resolved vocabulary in both modes;
  (5) no presentation semantics in the language; (6) evaluation is pure;
  (7) fail loudly — diagnostics, no silent loss; (8) retain what is not
  understood; (9) extensible by model, not grammar; (10) round-trip is
  graph equality; (11) projections are pure; (12) everything introspectable.
- surfaces: native Selagraph; AsciiDoc, Markdown, RST, CHAM; data formats.
- projections: materialization, rendering; escaping belongs to the projection.
- superset relation: Selagraph adopts only AsciiDoc∩Markdown shared syntax;
  the three formats are surfaces; every construct they offer has a native
  equivalent.
- conformance classes: conforming processor (reader), conforming evaluator,
  conforming projection, conforming document, conforming model.

## Open items

- final axiom numbering (A1–A12)
- the exact conformance-class names (processor / evaluator / projection)
- the reading-guide table for the 14-document series
