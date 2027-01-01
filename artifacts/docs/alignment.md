<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/alignment/document.adoc · A1 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/alignment/ -->

# Selagraph A1: Standards alignment and roadmap

**A1** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/alignment/) · [source](https://github.com/selagraph/docs/blob/main/sources/alignment/document.adoc)

**Foreword**

This statement names the standards and ecosystems Selagraph aligns with,
states what alignment means for each, records what is specified and
implemented in Edition 1.0, and lists the interoperability commitments and the
roadmap items that remain open.

<a id="introduction"></a>
## Introduction


Selagraph is a model graph authoring language for standards and structured
documents. It does not replace the standards ecosystems a document lives in:
it names their models, reads their surfaces and projects into their formats.
The vocabulary that types a graph is data — a LutaML model file (`.selm`) —
so alignment with a domain is an imported model, a declared surface or a
projection, never a new grammar keyword (Core 0; Extension 1; R7).

This document is informative for the implementation status; the normative
requirements of each alignment are the clauses it names. Where this statement
and a specification differ, the specification governs.

<a id="conformance"></a>
### Conformance


This document adds no conformance requirement of its own. A conforming
implementation SHALL meet the conformance requirements of the Core, the
Extensions and R8 for the classes it claims, and SHALL declare the edition and
the conformance class it conforms to (P1).

<a id="what-alignment-means"></a>
## What alignment means


Selagraph aligns with another ecosystem in one or more of four ways:

| Mode | What Selagraph provides |
| --- | --- |
| Model alignment | a model of the ecosystem's domain in the model library (`.selm`), so its classes are type values and its slots are the fields of a node |
| Surface alignment | a surface (Extension 2) that reads the ecosystem's text form into the model graph and renders the graph back to it |
| Projection alignment | a projection (Extension 3) that writes a graph into the ecosystem's format, declared by the model and selected by an output directive |
| Interchange alignment | a shared canonical model layer: canonical LML 1.0 and the profiles of Extension 12, Relaton bibliographic items, public identifiers, quantities and terminology |


Alignment is always bidirectional where a round trip is claimed: an imported
document keeps what the model can carry, and a loss report names what it
cannot (Extension 2; G5, **The converter**). Alignment never means that
Selagraph reimplements the semantics of another standard; where semantics are
executable, they are delegated to the evaluator that owns them (Extension 12,
**Primmel**).

<a id="target-ecosystems"></a>
## Target ecosystems


<a id="standards-authoring-and-publishing"></a>
### Standards authoring and publishing


| Ecosystem | Alignment | Where |
| --- | --- | --- |
| ISO SMART (machine-applicable, readable and testable standards) | the document model `iso-standard` (`selm`), the `document` model, assertions and rules (Extension 5), the canonical LML interchange (Extension 12) and the Primmel profile for executable requirements | Extension 1, 5, 9, 12; R5; samples `rice.sel`, `governance.sel` |
| NISO STS (Standards Tag Suite) | the `iso-standard`, `standoc` and `basicdoc` models; an exchange surface is a roadmap item (selagraph/selagraph-rs#149) | R5; Extension 9; roadmap |
| JATS (Journal Article Tag Suite) | the `document` and `relaton` models for article structure and bibliography; an exchange surface is a roadmap item (selagraph/selagraph-rs#149) | R5; Extension 9; roadmap |
| Relaton (bibliographic items and citations) | the `relaton` model (`BibliographicItem`, `Citation`, `DocumentIdentifier`, `Contributor`); identifiers resolve through `pubid` | Extension 9; R5; `samples/fill-in.sel` |
| Pubid (ISO and public identifiers) | the `pubid` model for document numbers, parts, editions and typed stages | Extension 9; R5 |
| Glossarist (terminology) | the `glossarist` model (`Concept`, `Designation`, `DetailedDefinition`, `ConceptSource`); the reference document's terms fill it | Extension 9; R5; `samples/rice.sel` |
| UnitsML and UnitsDB (quantities and units) | the `units` and `unitsml` models and the `asciiunits` surface | Extension 6, 9; R5; `samples/quantities.sel`, `formula.sel` |
| Plurimath and AsciiMath (formulas) | the `math` model and the `asciimath` surface; projections to MathML, SVG, LaTeX, OMML and OpenMath (R4) | Extension 9; R4; `samples/formula.sel` |
| Edoxen (meetings, agendas, minutes, motions, decisions) | the `edoxen` model | Extension 9; R5; `samples/governance.sel` |
| CHAM (classical Han annotations) | the `annotation` and `cham` models and the CHAM document surface | Extension 8, 9; R5; `samples/annotation.sel` |
| Metanorma and AsciiDoc | the `iso-standard`, `standoc` and `basicdoc` models; the AsciiDoc document surface; the AsciiDoc projection and its loss report | Extension 2, 9; G1; G5 |


<a id="topic-authoring-and-technical-documentation"></a>
### Topic authoring and technical documentation


| Ecosystem | Alignment | Where |
| --- | --- | --- |
| DITA (topics, maps and specialization) | the `document` model maps topic, concept, task and reference content to typed sections, blocks and inline nodes; a DITA surface is a roadmap item (selagraph/selagraph-rs#149) | G8; roadmap |
| S1000D (data modules, common source data base, BREX) | the `document` model carries the content of a data module; assertions and rules (Extension 5) carry BREX-like checks; a S1000D surface is a roadmap item (selagraph/selagraph-rs#149) | G8; roadmap |
| iiRDS and iiRDS/H (intelligent information) | the `document` model and typed metadata; a metadata/iiRDS surface is a roadmap item (selagraph/selagraph-rs#149) | roadmap |
| Markdown and reStructuredText | the Markdown and reStructuredText document surfaces; conversion to and from Selagraph with a loss report | Extension 2; G1; G5; R2 |


<a id="knowledge-modelling-provenance-and-the-semantic-web"></a>
### Knowledge modelling, provenance and the semantic web


| Ecosystem | Alignment | Where |
| --- | --- | --- |
| RDF, RDFS and OWL | the graph is typed by model classes with IRIs; the `rdf` and `jsonld` projections write the graph as RDF and JSON-LD with a generated `@context` | Extension 3; Core 0; R4 |
| SHACL | class constraints (cardinalities, enums, patterns, bounds) map to SHACL shapes; external SHACL validation is a check of the projected graph | Core 0; Extension 1; R4 |
| JSON Schema and XML Schema | data blocks validate against JSON Schema or XSD; a model may be derived from a schema (XSD, RNG, RNC, JSON Schema, EXPRESS, UML/XMI); `model.describe` projects a class to JSON Schema | Extension 1, 2; Core II; R4 |
| LinkML | model alignment: LinkML classes, slots, enums and ranges correspond to the LML classes, slots, enums and types of a model; a LinkML surface is a roadmap item (selagraph/selagraph-rs#149) | Extension 1, 2; roadmap |
| LinkML, SHACL and OWL exchange adapters | an exchange adapter reads or writes a schema or data of the target and reports the loss; roadmap item (selagraph/selagraph-rs#149) | roadmap |
| Canonical LML and Primmel | canonical LML 1.0 is the shared model interchange; profiles (`selm:`, `primmel:`) carry language-specific constructs in reserved namespaces | Extension 12; G6 |


<a id="localization-accessibility-and-package-formats"></a>
### Localization, accessibility and package formats


| Ecosystem | Alignment | Where |
| --- | --- | --- |
| XLIFF 2.2 | localized values, localized titles and messages in the graph map to XLIFF 2.2 units and segments; an XLIFF 2.2 export/import is a roadmap item (selagraph/selagraph-rs#150); the translation workflow is G11 | Extension 6; G11; roadmap |
| Unicode MessageFormat 2 (MF2) | message values (`plural`, `select`) of Extension 6 carry localized messages; an MF2 export is a roadmap item (selagraph/selagraph-rs#150); G11 states the mapping | Extension 6; G11; roadmap |
| WCAG 2.2 AA and PDF/UA | accessible projections preserve the structure of the graph, emit semantic HTML and tagged PDF/UA, and require alternative text for media (`SG-IO-005`); conformance outputs (PDF/UA-2, WCAG 2.2 AA, EPUB accessibility) are a roadmap item (selagraph/selagraph-rs#150); the checklist is G10 | Extension 3; G10; roadmap |
| EPUB | the HTML projection and the accessible structure of the graph; an EPUB packaging target is a roadmap item (selagraph/selagraph-rs#150) | Extension 3; roadmap |
| IANA media type `application/selagraph` and suffix `+sel` | the registration dossier (RFC 6838, RFC 6839) is prepared in `iana/`; the registration is unsubmitted pending maintainer approval and a named contact | G5; R1; `iana/` |


<a id="interoperability-commitments"></a>
## Interoperability commitments


For every ecosystem above, Selagraph commits to the following:

1. **Models, not keywords.** Alignment with a domain is a model declaration
   (Extension 1) or a declared surface (Extension 2); it never changes the
   grammar of Core I or R7.
2. **Round trip with a loss report.** A surface parses to the model graph and
   renders back to the same graph where the surface claims a round trip; where
   it cannot, the loss is reported with its path and reason (`loss: <path>:
   <reason>`; G5).
3. **No silent reinterpretation.** A construct the processor cannot interpret
   is preserved as authored and reported with a stable diagnostic (R3); it is
   never dropped or guessed.
4. **Delegation, not reimplementation.** Executable semantics of another
   profile or standard are delegated to the evaluator that owns them or refused
   with a diagnostic (Extension 12, `SG-Profile-003`, `SG-Profile-004`,
   `SG-Evaluator-001`).
5. **Stable vocabularies.** A type value resolves against the loaded vocabulary;
   a model is versioned, deprecated with a replacement and removed only at a
   major version (Core II, **Model versioning and deprecation**; P1).
6. **Machine-readable descriptions.** Every class description is available as
   data and as JSON Schema (`model.describe`, Extension 1; Core II); the
   specification itself is published as machine-readable artifacts
   (`artifacts/`; G5).
7. **Stable interchange.** Canonical LML 1.0 and the `selm` and `primmel`
   profiles are the shared model layer; the canonical export is deterministic
   and a fixed point (Extension 12).
8. **Versioned publication.** An edition is frozen, cited by a versioned URL and
   governed by the errata and change-request process of P1.

<a id="roadmap"></a>
## Roadmap


The roadmap below records what remains open at Edition 1.0. An item is
tracked in the engine repository; the specification clauses that state the
requirement are already normative.

| Area | Status at Edition 1.0 | Open item |
| --- | --- | --- |
| Document surfaces | native Selagraph, AsciiDoc, Markdown, reStructuredText, CHAM and Pandoc JSON surfaces; conversion with a loss report | exchange adapters for NISO STS, JATS, DITA, S1000D, iiRDS/H, AAS, LinkML/SHACL/OWL and XLIFF 2.2 (selagraph/selagraph-rs#149) |
| Accessibility and localization outputs | accessible projections specified (Extension 3); localized values and messages specified (Extension 6); diagnostics localized in the engine | PDF/UA-2, WCAG 2.2 AA and EPUB accessibility conformance outputs, XLIFF 2.2 round trip and MF2 export (selagraph/selagraph-rs#150) |
| Schema import | XSD, RNG, RNC, JSON Schema and the documented LML part of a derived model | complete RELAX NG compact, EXPRESS and UML/XMI import coverage (selagraph/selagraph-rs#146) |
| Model library | standard models of the model library (R5) | further domain models through the registry; the library is data and needs no language change |
| Media type | dossier prepared and submission-ready in `iana/` | maintainer approval, a named contact and submission to IANA |
| C ABI version macro | policy stated in P1; `SELAGRAPH_ABI_VERSION` in the header | header update in `selagraph/selagraph-rs` and in the runtime bindings |
| Diagnostics | 97 of 98 catalogued codes emitted by the reference engine | `SG-Ref-002` emission for the `acyclic` constraint (selagraph/selagraph-rs#134) |


<a id="where-to-go-next"></a>
## Where to go next


- Selagraph P1, Versioning, stability and change control — the edition,
  stability and errata policy.
- Selagraph G1, Coming from AsciiDoc, Markdown, and RST — the shared-syntax
  migration guide.
- Selagraph G8, Coming from DITA and S1000D — the topic-authoring migration
  guide.
- Selagraph G10, Accessibility guide and G11, Localization guide — the
  accessibility and localization workflows.
- Selagraph G5, The toolchain — the converter, the projections and the IANA
  dossier.

<a id="bibliography"></a>
## Bibliography


- **Core 0** Selagraph Core 0, The model graph
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R5** Selagraph R5, Model library catalogue
- **G5** Selagraph G5, The toolchain
- **P1** Selagraph P1, Versioning, stability and change control
