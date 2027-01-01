<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/core-0/document.adoc · Core 0 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/core-0/ -->

# Selagraph Core 0: The model graph

**Core 0** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/core-0/) · [source](https://github.com/selagraph/docs/blob/main/sources/core-0/document.adoc)

**Foreword**

This document is the architectural preface of the Selagraph Core. It states
what Selagraph is: a model graph authoring language whose graph contains text,
LML models and imported models, and whose graph is programmable and is
projected and flattened into configurable formats.

<a id="introduction"></a>
## Introduction


Selagraph is a model graph authoring language. A Selagraph document is not
text with markup and not a template over data: it is a **model graph** — a typed
graph of model nodes and text — authored in a textual surface, computed by a
pure evaluator, and projected into every output form.

The model graph is not a single model. It contains:

- the **text model**: text runs, paragraphs, sections, inline spans;
- the **LML models**: the vocabularies that type the graph, written in the
  LutaML Model Language;
- the **imported models**: Relaton bibliographic items, glossarist concepts,
  pubid identifiers, edoxen decisions, CHAM annotations, and any model a
  document imports.

A node of the graph may be an instance of any of these models. Text is a model
too: a paragraph is a node whose content is a sequence of text nodes, and a
text node is a model instance like any other.

The graph is **programmable**. Expressions walk it, rules derive content from it,
templates construct model nodes, views select projections, and assertions check
properties of it. Evaluation is a pure function of the document, its models,
its inputs and its options.

The graph is **projected and flattened**. A projection carries the graph to an
output representation; a flattening carries it to a flat, configurable format —
JSON, YAML, XML, CSV, a text report — according to a declared mapping. The same
graph projects to HTML, PDF, SVG, JSON-LD and a flattened table without change
to the document.

This is model-to-text programming: the model is the source, the text is a
projection, and the program that produces the text is written in the same
language that fills the model.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- defines the model graph and the models it contains;
- states that text is a model and that LML models and imported models are
  nodes of the same graph;
- defines the programmable model graph: expressions, rules, templates, views
  and assertions over the graph;
- defines projection and flattening into configurable formats;
- defines the processing pipeline: parse, check, evaluate, view and project,
  and the laws every stage holds to;
- states the correspondence between the model graph and semantic-web
  representations (RDF, OWL, SHACL, JSON-LD), and why processing remains in
  Selagraph;
- states the position of Selagraph among model, markup and programming
  languages.

<a id="conformance"></a>
### Conformance


A conforming Selagraph processor SHALL represent a document as one model graph
whose nodes may be instances of the text model, of LML models and of imported
models.

A conforming Selagraph processor SHALL evaluate the graph as a pure function of
the document, the loaded models, the declared inputs and the options.

A conforming Selagraph projection SHALL be a pure function of the graph, its
target and its options, and a conforming flattening SHALL be a projection to a
flat format according to a declared mapping.

Where two documents of the series differ, this document governs.

<a id="normative-references"></a>
## Normative references


<a id="normative-references-2"></a>
## Normative references


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 4** Selagraph Extension 4, Templates and views
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **Extension 6** Selagraph Extension 6, Types and values
- **Extension 7** Selagraph Extension 7, Security, provenance and trust
- **Extension 9** Selagraph Extension 9, Domain models
- **Extension 10** Selagraph Extension 10, Change, diff and review
- **Extension 11** Selagraph Extension 11, Collections
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="model-graph"></a>
### model graph


The typed graph of a Selagraph document: nodes that are instances of the text
model, of LML models or of imported models, joined by containment, slot,
reference and relation edges.

<a id="text-model"></a>
### text model


The model of text: text runs, paragraphs, sections, inline spans and their
content.

<a id="imported-model"></a>
### imported model


A model a document imports: a domain model such as Relaton, glossarist, pubid,
edoxen or CHAM, or a model authored for the document.

<a id="programmable-model-graph"></a>
### programmable model graph


A model graph over which expressions, rules, templates, views and assertions
compute, and whose evaluation is pure.

<a id="projection"></a>
### projection


A pure function from the graph, a target and options to an output
representation.

<a id="flattening"></a>
### flattening


A projection of the graph to a flat format — JSON, YAML, XML, CSV or a text
report — according to a declared mapping.

<a id="node-identity"></a>
### node identity


The identity of a node in the graph: its path from the document root, and its
identifier (`id`) where the node declares one.

<a id="view"></a>
### view


A pure function from a graph to a graph that selects or transforms what a
projection sees, such as the output view of a type (Extension 4) or a
materialization view of a protected document (Extension 7).

<a id="model-to-text-programming"></a>
### model-to-text programming


The use of the model graph as the source of text: the model is authored and
computed, and every text is a projection of it.

<a id="canonical-lml"></a>
### canonical LML


LutaML LML 1.0 (RS 3001 and RS 3010): the model language of models, classes,
attributes, enums, data types, instances, references, namespaces, mappings and
views, in its deterministic canonical form. It is the interchange interface
between Selagraph and other LML languages.

<a id="canonical-lml-profile"></a>
### canonical LML profile


A versioned canonical LML model package in a reserved namespace that carries
the constructs a language adds to canonical LML, with a profile manifest.
Selagraph's profile is `selm:`; the Primmel profile is `primmel:`.

<a id="profile-manifest"></a>
### profile manifest


An instance of `<prefix>::Profile` declaring the profile's name, version,
namespace, URI, evaluator and capabilities. It is also the capability manifest
(Extension 12).

<a id="foreign-profile"></a>
### foreign profile


A canonical LML profile a processor does not own. A processor preserves its
data losslessly and delegates or refuses its executable semantics; it never
silently reinterprets it (Extension 12).

<a id="the-model-graph"></a>
## The model graph


<a id="one-graph-many-models"></a>
### One graph, many models


The model graph is one graph. Its nodes may be instances of different models:
a section of the text model, a bibliographic item of Relaton, a concept of
glossarist, an identifier of pubid, a decision of edoxen.

====
A document may mix the text model and imported models in one graph.

```text
use iso-standard
use relaton
use glossarist

~~ Scope
type: iso-standard.section.scope

{
type: relaton.bibliographic-item
id: iso712
title: Cereals and cereal products — Determination of moisture content
}

{
type: glossarist.concept
id: paddy
designation { text: paddy, locale: "en", status: preferred }
}
```

====

The models do not merge into one schema. Each model keeps its classes and its
constraints; the graph holds instances of each, and an edge may join a node of
one model to a node of another.

<a id="text-is-a-model"></a>
### Text is a model


Text is not a string attached to a node. A paragraph is a node whose content is
a sequence of text nodes, references and typed inline spans. A text run is a
node, addressable by path and queryable by type.

====
A paragraph with an inline span and a reference is a sequence of nodes.

```text
The *mass fraction* of moisture is measured; see { xref(#clause-1) }.
```

====

<a id="lml-is-the-model-language"></a>
### LML is the model language


The vocabularies that type the graph are written in the LutaML Model Language.
A model declares classes, slots, constraints, instances and mappings; the
document profile adds the concepts a document has and a data model does not
(Selagraph Extension 1).

<a id="imported-models"></a>
### Imported models


A document imports a model with `use`. The imported model's classes become
type values; its instances become nodes of the same graph.

====
A document imports a domain model and fills one of its classes.

```text
use rice from "models/rice.selm"

{
type: rice.sample
id: sample-1
mass: 2.5 µg
}
```

====

<a id="edges-and-identity"></a>
### Edges and identity


The graph has four kinds of edge (Core I, **The edges**), each with a direction,
a position and a meaning:

| Edge | Direction | Meaning |
| --- | --- | --- |
| containment | a node to a node in its content, in content order | The parent owns the child's place, order and scope; a child stays with its parent when the graph is copied, transformed or projected. |
| slot | a node to the value or node held in one of its named slots | The slot is declared by the node's class and named by the slot name; a node-valued slot is a named edge, not content order. |
| reference | a reference value (`#id`, `#id.slot`, `#alias#anchor`) to the node it names | The reference is a value, not ownership: it points at a node elsewhere in the document or in a collection member and does not change that node's scope or position. |
| relation | a node to the node a model-declared relation names | The relation is a typed edge declared by a model (a `related` slot taking a reference, for example); it joins nodes of one or of different models. |


An edge may join nodes of different models: a concept to its bibliographic
source, a requirement to the decision that mandates it, a term to the concept
it designates. The models do not merge: each keeps its classes and
constraints, and an edge is the only coupling between them.

<a id="identity-and-paths"></a>
#### Identity and paths


Every node has an identity in the graph. The **path** of a node is `document`
for the root, then `.#id` for a node carrying an identifier or `.type-value`
for a node without one, and `.slot` for a node held in a slot; repeated
siblings of the same name are indexed `[n]` (Core II, **Round trip**). The path
is the node's address in diagnostics, source maps and change reports.

A node's `id` is the name by which references reach it. An identifier is
scoped to its document; a collection member is reached as `#docid#anchor`
(Extension 11). A reference value resolves to the node carrying the
identifier and reports a diagnostic when no such node exists. A reference or
relation edge does not make the target a child: removing the referencing node
leaves the target in the graph.

<a id="graph-equality-and-canonical-form"></a>
#### Graph equality and canonical form


Two nodes are equal when their type value, identifier, locale, slots and
content are equal; source spans, comments and whitespace are not part of the
graph. Two graphs are equal when their roots are equal. A graph has one
canonical serialization (Core II, **Canonical serialization of the graph**):
two graphs are equal if and only if their canonical bytes are equal. The
canonical form is the identity used by hashing, signing, diff and merge.

<a id="the-programmable-model-graph"></a>
## The programmable model graph


<a id="expressions-over-the-graph"></a>
### Expressions over the graph


An expression walks the graph from an axis and produces a value.

====
An expression selects the clauses and counts them.

```text
There are { sections where type ~= "*.clause" |> count } clauses.
```

====

<a id="rules-and-derivation"></a>
### Rules and derivation


A rule derives content from a selection of nodes. The derivation is spliced
into the graph as authored content.

====
A rule derives a table of contents from the sections.

```text
rule table-of-contents {
  for s in sections where type ~= "*.clause" {
    ~~ { s.title }
    type: iso-standard.section.clause
  }
}
```

====

<a id="templates-and-views"></a>
### Templates and views


A template is a typed model constructor; a view binds a type to its default
projection.

====
A template constructs a term from a concept; a view projects the formula.

```text
template term-entry(c: glossarist.concept) -> iso-standard.term {
  term: c.designation
  definition: c.definition
}

view math.formula {
  show: mathml
}
```

====

<a id="assertions-and-validation"></a>
### Assertions and validation


An assertion states a property of the graph; validation checks the graph
against its models. A programmable model graph can state and check properties
of itself.

====
An assertion checks the structure of the document.

```text
assert count(sections where type ~= "*.section.scope") == 1
```

====

<a id="purity"></a>
### Purity


Evaluation is pure: it reads the document, the loaded models, the declared
inputs and the options, and produces the graph. It reads no clock, no file, no
network and no random source.

<a id="the-interchange-interface"></a>
## The interchange interface


<a id="canonical-lml-is-the-common-model-language"></a>
### Canonical LML is the common model language


The models a document imports, the models that type the graph and the data a
document exchanges with another LML language are canonical LutaML LML 1.0
(RS 3001 and RS 3010). The core grammar is fixed: models, classes, attributes,
enums, data types, instances, associations, namespaces, mappings, views and
string formats. Neither Selagraph nor a language it exchanges with adds a
keyword to it.

Language-specific constructs are canonical LML profile models: versioned model
packages in reserved namespaces, with a profile manifest. Selagraph's own
profile is `selm:` in `https://www.selagraph.org/ns/selm#`; the Primmel
profile is `primmel:` in `urn:primmel:vocab:`. A document declares the profiles
it requires with `require "<profile>/<version>"` and binds their namespaces
(Extension 12).

<a id="profiles-are-models-not-keywords"></a>
### Profiles are models, not keywords


A profile uses only canonical LML to declare its constructs: classes, enums,
data types, attributes, instances, references, namespaces, mappings and views.
Adding a profile imports a model; it never changes the grammar of the language
or the meaning of a value (Extension 1, **The extension contract**).

<a id="no-loss-no-reimplementation"></a>
### No loss, no reimplementation


Selagraph owns document and model-graph authoring, prose, localization,
templates and views, evaluation and assertions, projections, and the agent and
runtime surfaces. Primmel owns executable smart-standards semantics: subjects,
requirements and limits, OCL constraints, conformance tests, verdicts,
evidence, processes and state machines, forms and passports.

The two languages share the interchange interface without taking over each
other's semantics. A Selagraph processor imports Primmel profile models as
external canonical LML model libraries, preserves Primmel-only constructs
losslessly, and delegates Primmel's executable semantics to an optional
evaluator adapter or refuses them with a diagnostic. It never reimplements
Primmel semantics and never silently reinterprets a Primmel construct as a
Selagraph construct (Extension 12).

====
A document requires the Selagraph and Primmel profiles, imports the Primmel
profile model library and fills a Primmel class.

```text
require "selm/1.0"
require "primmel/1.0"

namespace primmel {
  uri "urn:primmel:vocab:"
  prefix "primmel"
}

use primmel from "models/primmel/1.0.0/model.lml"

{
type: primmel.requirement
id: req-001
statement: "The mass fraction of moisture shall not exceed 15 %."
}
```

====

<a id="the-processing-model"></a>
## The processing model


<a id="the-pipeline"></a>
### The pipeline


A conforming processor is a composition of pure stages over typed values:

```text
source text ──parse──▶ model graph ──check──▶ model graph
            ──evaluate──▶ evaluated graph ──view──▶ viewed graph
            ──project──▶ output representation
```


| Stage | Input | Output | Rule |
| --- | --- | --- | --- |
| parse | source text, model and schema imports, options | model graph or diagnostics | Reads the sealed grammar; model files are read only through declared `use`, registry and schema imports; source spans are kept on every node. |
| check | model graph | diagnostics | Static checking against the resolved vocabulary before evaluation; no evaluation and no side effect. |
| evaluate | model graph, declared inputs, options | evaluated graph or diagnostics | Pure, closed-world evaluation over the graph; every input, budget, locale and security option is explicit. |
| view | evaluated graph, view options | viewed graph | Pure selection or transformation before projection: the output view of a type (Extension 4), or the materialization view of a protected document (Extension 7). |
| project | viewed graph, target, options | output representation or instance | Pure, deterministic projection; materialization through the model's own mappings; flattening according to the declared mapping; the target escapes its own syntax. |
| change | two or three graphs | change set, conflict graph | Pure comparison over the canonical form; a conflict records both sides and is resolved only by a stated policy (Extension 10). |


<a id="processing-laws"></a>
### Processing laws


1. **Purity and determinism.** Every stage is a pure function of its declared
   inputs: the same graph, options and inputs yield the same graph, diagnostic
   codes and output bytes. Evaluation reads no clock, file, locale, environment
   variable, network or random source; the locale, budgets, inputs, security
   keys, capabilities, evaluation instant and content store are options.
2. **Diagnostics are values.** A stage that rejects its input returns
   diagnostics with stable codes (R3), the path of the node and, where the
   source is known, its span; it does not fail silently or fall back to a
   different meaning.
3. **Composition and the projection law.** Every output of a conforming
   processor is `project(view(evaluate(parse(source))))` for a declared view
   and target. There is no output channel outside the pipeline, and a
   projection never emits content the view excluded.
4. **Graph identity.** Equal graphs have equal canonical bytes and equal graphs
   are indistinguishable to diff, merge, hashing and signatures; nodes that
   differ only in source spans are equal.
5. **Model-driven filling.** A construct fills a class of a model: its type
   value resolves to the class, its field lines fill the class's scalar slots,
   nested constructs fill class-valued and collection slots, and a default is
   applied at materialization and never written back into the graph.
6. **Round trip.** A projection that writes the native syntax round-trips: parse,
   project and parse again yield the same graph; a lossy flattening reports its
   loss (Extension 3).
7. **Refinement is conservative.** Incremental evaluation and streaming
   projection return exactly the result of the batch pipeline; the chunks of a
   stream concatenate to the batch projection and preserve graph order (Core
   II, **Incremental and streaming evaluation**).
8. **The security boundary.** A projection of a protected document names its
   view and does not silently emit protected content: the `protected` view
   keeps ciphertext, the `sanitized` view removes protected content, and the
   `full` view is available only to a holder of the required capabilities; keys
   and capabilities are options, never read from a file, a device or the
   network during evaluation (Extension 7).
9. **Interchange losslessness and the fixed point.** Canonical LML export is a
   deterministic projection with a fixed point: export, import and export
   again yield the same bytes, and import, export and import again yield the
   same graph. The data of a foreign profile is preserved without loss; its
   executable semantics are delegated to an evaluator adapter or refused with a
   diagnostic, never silently reinterpreted (Extension 12).

<a id="projection-and-flattening"></a>
## Projection and flattening


<a id="projection-2"></a>
### Projection


A projection carries the graph to an output representation: HTML, PDF, SVG,
JSON-LD, a formula rendering, an attachment set. A projection is a pure
function of the graph, its target and its options.

====
A document is projected to HTML and to PDF.

```text
project(document, target: "html")
project(document, target: "pdf")
```

====

<a id="flattening-into-configurable-formats"></a>
### Flattening into configurable formats


A flattening carries the graph to a flat format according to a declared
mapping: JSON, YAML, XML, CSV, or a text report. The mapping names the slots
of the flattened records and the order of the fields.

====
A set of samples is flattened to CSV.

```text
flatten(samples, to: "csv", fields: [id, mass, moisture])
```

====

====
A bibliography is flattened to JSON through the Relaton mapping.

```text
flatten(bibliography, to: "json", mapping: relaton.json)
```

====

<a id="the-projection-matrix"></a>
### The projection matrix


The projection matrix names, for each type, the projections its model declares
and the targets they serve. The matrix is data: it is generated from the
projection declarations of the loaded models.

<a id="escaping-and-presentation"></a>
### Escaping and presentation


The projection escapes for its own syntax; the language has no presentation
semantics. A flattening chooses the flat format's quoting and delimiter rules;
the document does not.

<a id="model-to-text-programming-2"></a>
## Model-to-text programming


<a id="the-document-as-program"></a>
### The document as program


A Selagraph document is a program over its own model graph. Its expressions
read the graph; its rules derive content; its templates construct nodes; its
assertions check properties; its views select projections. The program is
declarative and pure.

<a id="text-as-output-model-as-source"></a>
### Text as output, model as source


The model is the source; the text is a projection. A document is authored as a
model fill, computed as a graph, and written as text by a projection. There is
no text that is not a projection of the model.

<a id="round-trip"></a>
### Round trip


A projection that writes the native syntax round-trips: parse, render and parse
again produce the same graph. A flattening is not required to round-trip; it is
a view of the graph for a flat format.

<a id="selagraph-and-the-semantic-web"></a>
## Selagraph and the semantic web


<a id="a-graph-that-can-be-represented"></a>
### A graph that can be represented


A Selagraph model graph is a typed attributed graph, so it can be represented
in the vocabulary of the semantic web without changing its meaning. The
correspondence is a projection, not a second semantics:

| Selagraph | Semantic-web representation |
| --- | --- |
| model namespace and prefix | an ontology IRI with a prefix binding |
| class and superclass | `owl:Class` / `rdfs:Class`, subclass chain as `rdfs:subClassOf` |
| slot | an object or datatype property under the model namespace |
| cardinality, enum, pattern and required slot | a SHACL shape (`sh:minCount`, `sh:maxCount`, `sh:in`, `sh:pattern`, `sh:datatype`) |
| node instance | a resource, or a blank node for a node without an identifier |
| node identifier `id` | the node's IRI, relative to the document base where not absolute |
| reference and relation | an object property linking the node to its target |
| slot and containment | a property from the parent to the value; content order as an ordered list |
| localized value | a language-tagged literal (or a JSON-LD language map) |
| quantity | a value with its unit and uncertainty |
| projection to `jsonld` | JSON-LD with the model namespaces in `@context`, `@type` as a compact IRI, `@id` for the identifier and `@language` for the locale (Extension 3, **The JSON-LD projection**) |


<a id="what-processing-adds"></a>
### What processing adds


RDF, OWL, SHACL and JSON-LD are representation and validation vocabularies:
they describe facts and constraints and leave query, transformation and output
to an external engine. Selagraph is an authoring language and an executable
model:

- **Closed-world evaluation.** Evaluation computes the document's own typed graph
  as authored, without an open-world reasoner. A missing slot is absent or takes
  its declared default; it is not an unknown fact. A model's declarations are
  authoritative for the document that imports them, and an alignment
  (`same-as`, Extension 1 and R6) is data, not an implicit entailment rule.
- **Programmability.** Expressions, rules, templates, views and assertions are
  written in the same file and over the same graph as the data. There is no
  second program language between the model and the output.
- **Projection.** One graph projects deterministically to HTML, PDF, SVG,
  JSON-LD, flattened formats and materialized instances; the projection is a
  pure function of the graph, its target and its options.
- **Identity and change.** The canonical serialization gives nodes a stable
  identity across revisions, which makes semantic diff, three-way merge,
  change sets and review annotations operations on the graph rather than on
  text (Extension 10).
- **Trust.** Classification, protected content, chain anchors and the
  materialization views are graph-level constructs with keys and capabilities as
  options, so a protected document does not leak through a projection
  (Extension 7).
- **Execution guarantees.** Static checking before evaluation, diagnostics with
  stable codes and source spans, budgets, and the same semantics in every
  runtime through the one engine and conformance suite (R8).

<a id="interoperability-rules"></a>
### Interoperability rules


A conforming processor that emits a semantic-web representation of a graph
SHALL:

1. bind every loaded model's namespace prefix to its declared namespace IRI,
   and bind an undeclared model segment to the default namespace base
   `https://www.selagraph.org/ns/<model>#`;
2. carry a node's type value as the class IRI under its model's namespace and
   its `id` as the node IRI or blank node;
3. keep the graph's slot names, content order and localized values; a lossy
   representation reports its loss as a projection loss; and
4. treat the Selagraph graph, not the emitted representation, as the
   authoritative form: parsing the representation back is a projection round
   trip, and validation by an external SHACL or OWL processor is a check
   outside the Selagraph pipeline.

<a id="the-position-of-selagraph"></a>
## The position of Selagraph


| Family | What Selagraph adds |
| --- | --- |
| Markdown, Djot, AsciiDoc | A typed model graph behind the text; vocabulary as data; validation and evaluation. |
| Typst, LaTeX | No presentation in the language; one graph projects to every output. |
| Quarto, Observable | The program is declarative and pure over the model graph, not a host-language script. |
| SysML v2, KerML | Any LML model is a vocabulary; adding a domain imports a model, not a grammar. |
| JSON, YAML, JSON-LD | Text is node content; slots and content models; projections and evaluation. |
| RDF, OWL, SHACL | A representation and validation vocabulary; Selagraph adds closed-world evaluation, deterministic projections, static checking, security views and canonical change. |
| Property graphs, knowledge graphs | Classes and relations are imported as models; authoring syntax, evaluation and projection are one graph. |
| MPS, Xtext | Plain text, readable in any editor, deterministic formatter. |
| Primmel | The language-specific constructs of both are canonical LML profile models; Selagraph preserves Primmel data losslessly and delegates Primmel's executable semantics, never reimplementing them. |


Selagraph is the only language in this field that is simultaneously a model
graph, a text, a program and a projection source — with the vocabulary as data
and no presentation semantics in the language.

<a id="conformance-2"></a>
## Conformance


A conforming Selagraph processor SHALL represent a document as one model graph
containing the text model, LML models and imported models, and SHALL evaluate
it as a pure function of the document, the loaded models, the declared inputs
and the options.

A conforming processor SHALL implement the processing pipeline as pure stages
whose every output is a projection of a view of the evaluated graph; a
conforming check SHALL report diagnostics without evaluating, and a conforming
security view SHALL NOT emit protected content to a projection that names no
view or a holder without the required capability.

A conforming projection SHALL be a pure function of the graph, its target and
its options; a conforming flattening SHALL project the graph to a flat format
according to a declared mapping.

A conforming processor SHALL implement canonical LML 1.0 as the interchange
interface: it SHALL preserve the data of a foreign canonical LML profile without
loss, SHALL validate the profile manifest and negotiate its capabilities, and
SHALL delegate or refuse the executable semantics of a foreign profile
(Extension 12).

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 4** Selagraph Extension 4, Templates and views
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **Extension 6** Selagraph Extension 6, Types and values
- **Extension 7** Selagraph Extension 7, Security, provenance and trust
- **Extension 9** Selagraph Extension 9, Domain models
- **Extension 10** Selagraph Extension 10, Change, diff and review
- **Extension 11** Selagraph Extension 11, Collections
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R3** Selagraph R3, Diagnostics catalogue
