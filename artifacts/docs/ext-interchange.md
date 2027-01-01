<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-interchange/document.adoc · Extension 12 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-interchange/ -->

# Selagraph Extension 12: Canonical LML profiles and interchange

**Extension 12** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-interchange/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-interchange/document.adoc)

**Foreword**

This document specifies the interchange interface of Selagraph: canonical LML
1.0 as the common model language, the versioned canonical LML profile models in
reserved namespaces, the Selagraph profile (`selm:`) and the embedding of the
Primmel profile (`primmel:`) as an external canonical LML model library.

<a id="introduction"></a>
## Introduction


Selagraph and Primmel are separate languages with separate semantics. They
share one interchange interface: canonical LutaML LML (LML 1.0; RS 3001 and
RS 3010). Language-specific constructs are not new keywords of LML. They are
versioned canonical LML profile models carried in reserved namespaces: the
Selagraph profile `selm:` in the namespace
`https://www.selagraph.org/ns/selm#`, and the Primmel profile
`primmel:` in the namespace `urn:primmel:vocab:`.

A profile is a canonical LML model package with a capability manifest. A
document declares the profiles it requires with `require "<profile>/<version>"`
and binds their namespaces. A processor that does not own a profile preserves
its data losslessly and either delegates its executable semantics to an
evaluator adapter or refuses them with a diagnostic; it never silently
reinterprets them.

Selagraph owns document and model-graph authoring, prose, localization,
templates and views, evaluation and assertions, projections, and the agent and
runtime surfaces. Primmel owns executable smart-standards semantics: subjects,
requirements and limits, OCL constraints, conformance tests, verdicts,
evidence, processes and state machines, forms and passports. Selagraph embeds
Primmel profile models as external canonical LML model libraries, as it embeds
Relaton or glossarist, and never reimplements Primmel semantics.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- states canonical LML as the interchange interface and the rules that keep
  the LML core free of language keywords;
- specifies the profile model: reserved namespaces, the `<prefix>::Profile`
  manifest, the capability manifest and the `require` and `namespace`
  declarations of a document;
- specifies the full canonical LML 1.0 support contract: which constructs
  import, materialize and export, the fixed point and the lossless
  preservation of foreign profiles;
- specifies the Selagraph profile `selm:` and the lossless `.selm` round-trip;
- specifies the embedding of the Primmel profile `primmel:` as an external
  canonical LML model library and the evaluator delegation boundary;
- specifies the four conformance classes of an interchange-conforming
  processor.

<a id="conformance"></a>
### Conformance


A conforming Selagraph processor SHALL read and write canonical LML 1.0 as
specified in **Full canonical LML 1.0 support contract**: every construct of the
contract SHALL import to the model graph, materialize to canonical LML and
export to canonical bytes.

A conforming processor SHALL preserve the data of every profile it does not
own without loss, SHALL validate the profile manifest, and SHALL NOT silently
reinterpret or drop a construct of a foreign profile.

A conforming processor SHALL delegate the executable semantics of a foreign
profile to an evaluator adapter where one is available and SHALL refuse them
with a diagnostic where none is available.

<a id="how-to-read-this-document"></a>
### How to read this document


Each construct is presented in four subsections: Purpose, Syntax, Notes and
Implementation notes. The constructs of this document are the profile model,
the canonical LML contract, the Selagraph profile and the Primmel embedding.
The worked examples are collected in Guide G6.

<a id="normative-references"></a>
## Normative references


<a id="normative-references-2"></a>
## Normative references


- **Core 0** Selagraph Core 0, The model graph
- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 6** Selagraph Extension 6, Types and values
- **R3** Selagraph R3, Diagnostics catalogue
- **R5** Selagraph R5, Model library catalogue
- **R8** Selagraph R8, Conformance suite
- **LML 1.0** LutaML LML — Language reference, RS 3001
- **LML declarations** LutaML LML — declarations reference, RS 3010
- **Primmel specification** Primmel Specification, https://github.com/primmel/spec

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="canonical-lml"></a>
### canonical LML


LutaML LML 1.0 (RS 3001 and RS 3010): the model language of models, classes,
attributes, enums, data types, instances, references, namespaces, mappings and
views, in its deterministic canonical form.

<a id="canonical-lml-profile"></a>
### canonical LML profile


A canonical LML model package that carries the constructs a language adds to
canonical LML, declared in a reserved namespace, versioned, and accompanied by
a profile manifest. A profile is a model, not a new keyword of LML.

<a id="reserved-namespace"></a>
### reserved namespace


A namespace URI that belongs to one profile and is used by no other model: the
URI `https://www.selagraph.org/ns/selm#` for the Selagraph profile
`selm:` and the URI `urn:primmel:vocab:` for the Primmel profile `primmel:`.

<a id="profile-manifest"></a>
### profile manifest


An instance of `<prefix>::Profile` — the class `Profile` in the profile's own
namespace — declaring the profile's `name`, `version`, `namespace`, `uri`,
`evaluator` and `constructs`. The manifest is also the capability manifest: its
`constructs` lists the capability names the profile declares.

<a id="capability"></a>
### capability


A named construct of a profile, listed in the `constructs` of its manifest, such
as `profile`, `region` or `requirement`.

<a id="capability-negotiation"></a>
### capability negotiation


The comparison of the profile manifest a document requires with the profiles a
processor supports and the capabilities it implements, yielding either a
supported construct, a delegated construct or a refused construct with a
diagnostic.

<a id="foreign-profile"></a>
### foreign profile


A profile a processor does not own: the Primmel profile for a Selagraph
processor, the Selagraph profile for a Primmel processor, or any third profile.

<a id="lossless-preservation"></a>
### lossless preservation


The rule that a processor that does not own a profile parses, retains and
re-emits every declaration and value of its profile data — instances, classes,
attributes, references, namespaces and mappings — without dropping or altering
it.

<a id="evaluator"></a>
### evaluator


The identifier in a profile manifest of the processor that owns and executes
the profile's semantics: `selagraph` for the Selagraph profile, `primmel` for
the Primmel profile.

<a id="evaluator-adapter"></a>
### evaluator adapter


An optional pure function, supplied as an evaluation option, through which
Selagraph delegates the executable semantics of a profile it does not own to
the processor that owns them.

<a id="canonical-lml-export"></a>
### canonical LML export


The materialization of a model graph to canonical LML 1.0 bytes. The export is
a projection (Extension 3) with a deterministic canonical form.

<a id="fixed-point"></a>
### fixed point


The property of canonical LML export that export, import and export again yield
the same bytes: `export(import(export(x))) = export(x)`.

<a id="interchange-conformance-class"></a>
### interchange conformance class


One of the four classes of an interchange-conforming processor: (1) core LML
conformance, (2) own-profile lossless round-trip, (3) foreign-profile
preserve-and-round-trip, (4) executable-semantics capability declaration.

<a id="external-model-library"></a>
### external model library


A canonical LML model library a document or model imports as a model, such as
Relaton, glossarist or the Primmel profile; the processor resolves it through
the registry (Extension 1) and treats its constructs as it treats those of any
imported model.

<a id="the-interchange-interface"></a>
## The interchange interface


<a id="the-core-is-canonical-lml"></a>
### The core is canonical LML


The interchange interface between Selagraph and Primmel is canonical LML 1.0.
The core grammar is fixed: models, classes, attributes, enums, data types,
instances, associations, namespaces, mappings, views and string formats
(RS 3001 and RS 3010). Neither language adds a keyword to it.

====
A canonical LML model carried between the two languages is LML in both.

```lml
lml "1.0"

namespace grain {
  prefix "grain"
  uri "https://example.org/ns/grain#"
}

models Grain {
  class Sample {
    attribute id, String { cardinality 1 }
    attribute mass, Quantity
  }
}
```

====

A language-specific construct is a model, not a production of the grammar. A
processor reads canonical LML through the LML parser and reads the profile
classes of a language through the profile model that declares them.

<a id="profiles-are-models-not-keywords"></a>
### Profiles are models, not keywords


A canonical LML profile uses only the standard LML constructs to declare its
constructs: classes, enums, data types, attributes, instances, references,
namespaces, mappings and views, in the profile's reserved namespace. Adding a
profile never changes the LML core grammar and never adds a keyword to the
LML parser.

====
A profile declares its capability as a class and its manifest as an instance
of `Profile`; no new LML keyword is introduced.

```lml
namespace selm {
  prefix selm
  uri "https://www.selagraph.org/ns/selm#"
}

models Selm version "1.0" {
  class Profile {
    attribute name {
      type String
      cardinality 1
    }

    attribute version {
      type String
      cardinality 1
    }

    attribute namespace {
      type String
      cardinality 1
    }

    attribute uri {
      type String
      cardinality 1
    }

    attribute evaluator {
      type String
      cardinality 1
    }

    attribute constructs {
      type ConstructKind
      cardinality 0..n
    }
  }
}

selm::Profile "selm" {
  name = "selm"

  version = "1.0"

  namespace = "selm"

  uri = "https://www.selagraph.org/ns/selm#"

  evaluator = "selagraph"

  constructs = ["profile", "region"]
}
```

====

<a id="reserved-namespaces"></a>
### Reserved namespaces


Two namespaces are reserved for the two exchange profiles. No other model
declares a class, a type value or an instance in either.

| Prefix | Namespace URI | Owner |
| --- | --- | --- |
| `selm` | `https://www.selagraph.org/ns/selm#` | Selagraph |
| `primmel` | `urn:primmel:vocab:` | Primmel |


A profile declares its own namespace and its own `<prefix>::Profile` manifest;
a model that declares a reserved namespace it does not own is rejected (a
proposed diagnostic, not yet a shipped code — see the roadmap note in R3).

<a id="the-asymmetry"></a>
### The asymmetry


The two languages share the interchange interface but keep separate
responsibilities. The division is normative: a processor does not take over the
other language's semantics.

| Concern | Selagraph owns | Primmel owns |
| --- | --- | --- |
| Authoring | the document and model graph, text and prose, headings, blocks, inline constructs | the standard workbook and its data model |
| Localization | localized values, title delegation, locale profiles | the multilingual field conventions of the profile |
| Templates and views | templates, views and their evaluation | the form and passport shapes of the profile |
| Evaluation | evaluation of the document graph, assertions and validation | executable standard semantics: subjects, requirements and limits, OCL constraints, conformance tests, verdicts and evidence, processes and state machines, forms and passports |
| Projection | projections and flattenings to every target | the verdict and evidence shapes the profile declares |
| Runtime | the agent, CLI, C ABI, wasm and MCP surfaces | the evaluator that decides conformance |


<a id="no-loss-no-reimplementation"></a>
### No loss, no reimplementation


A processor that does not own a profile SHALL preserve its data losslessly and
SHALL NOT reinterpret it or approximate its executable semantics.

====
A Selagraph processor carries a Primmel requirement and its verdict as data; it
does not evaluate the requirement.

```text
{
type: primmel.requirement
id: req-001
...
}
```

====

The four rules of the interchange are:

1. **Canonical core.** The LML core grammar is not extended with a language
   keyword; a language construct is a profile class (Extension 12, *The
   interchange interface*).
2. **Lossless preservation.** A foreign profile's data is preserved and re-emitted
   without loss; a processor never drops a construct it does not interpret.
3. **Explicit delegation.** The executable semantics of a foreign profile are
   delegated to its evaluator through an evaluator adapter or refused: a
   foreign profile requirement is reported as `SG-Profile-003` (its data is
   preserved losslessly and its semantics are refused), and a preserved
   Primmel construct delegated to the external evaluator is `SG-Profile-004`.
4. **No reimplementation.** A processor does not reimplement the semantics of a
   profile it does not own.

<a id="implementation-notes"></a>
### Implementation notes


1. A conforming processor SHALL implement canonical LML 1.0 and SHALL NOT add a
   keyword of a language to the LML core grammar.
2. A conforming processor SHALL declare language-specific constructs as classes
   of a profile model in a reserved namespace and as instances of `<prefix>::Profile`.
3. A conforming processor SHALL preserve the data of a foreign profile without
   loss and SHALL NOT silently drop, alter or reinterpret it.
4. A conforming processor SHALL delegate the executable semantics of a foreign
   profile to an evaluator adapter or refuse them with a diagnostic.
5. A conforming processor SHALL NOT reimplement the executable semantics of a
   foreign profile.

<a id="the-profile-model-and-its-manifest"></a>
## The profile model and its manifest


<a id="the-profile-class"></a>
### The Profile class


<a id="purpose"></a>
#### Purpose


Every profile declares its manifest as an instance of the class `Profile` in
its own namespace, `<prefix>::Profile`. The manifest states the profile's name,
version, namespace prefix, namespace URI, evaluator and the capabilities it
declares.

<a id="syntax"></a>
#### Syntax


**The Profile class**

====
The class `Profile` is declared in the profile's profile model.

```lml
namespace selm {
  prefix selm
  uri "https://www.selagraph.org/ns/selm#"
}

models Selm version "1.0" {
  class Profile {
    attribute name {
      type String
      cardinality 1
    } <1>

    attribute version {
      type String
      cardinality 1
    } <2>

    attribute namespace {
      type String
      cardinality 1
    } <3>

    attribute uri {
      type String
      cardinality 1
    } <4>

    attribute evaluator {
      type String
      cardinality 1
    } <5>

    attribute constructs {
      type ConstructKind
      cardinality 0..n
    } <6>
  }
}
```

- **<1>** The profile name, equal to its reserved prefix
- **<2>** The profile version
- **<3>** The namespace prefix the profile declares
- **<4>** The namespace URI the profile declares
- **<5>** The evaluator that owns the profile's executable semantics
- **<6>** The capability names the profile declares
====

**The manifest of the Selagraph profile**

====
```lml
selm::Profile "selm" {
  name = "selm"

  version = "1.0"

  namespace = "selm"

  uri = "https://www.selagraph.org/ns/selm#"

  evaluator = "selagraph"

  constructs = [
    "document", "node", "slot", "region", "profile", "template",
    "view", "rule", "assertion", "surface", "projection", "data",
    "security", "evaluation", "annotation"
  ]
}
```

====

**The manifest of the Primmel profile (illustrative)**

====
The Primmel profile model and its manifest are specified and published by
Primmel; the instance below shows the shape of the manifest only.

```lml
primmel::Profile "primmel" {
  name = "primmel"

  version = "1.0"

  namespace = "primmel"

  uri = "urn:primmel:vocab:"

  evaluator = "primmel"

  constructs = [
    "subject", "requirement", "limit", "conformance-test", "verdict",
    "evidence", "process", "state-machine", "form", "passport"
  ]
}
```

====

**A manifest that is missing or incomplete**

====
A profile package without a `Profile` instance, or with a manifest missing a
required member, is reported.

```lml
primmel::Profile "primmel" {
  name = "primmel"

  version = "1.0"
  // no namespace, uri, evaluator or constructs: SG-Profile-001
}
```

====

<a id="notes"></a>
#### Notes


The manifest is a canonical LML instance, serialized by the profile model's
own mapping. It is also the capability manifest: `constructs` is the complete
list of capability names the profile declares.

`evaluator` is absent for a data-only profile. Its presence names the
processor that owns the profile's executable semantics (`selagraph`,
`primmel`); a processor that is not that evaluator delegates them to the
external evaluator or refuses them (`SG-Profile-003`, `SG-Profile-004`).

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL read the manifest of every profile a document
   requires and SHALL report a profile package with no valid `Profile`
   instance, or a manifest with a missing or invalid required member, as
   `SG-Profile-001`.
2. A conforming processor SHALL read `constructs` as the complete list of
   capability names the profile declares.
3. A conforming processor SHALL read the `evaluator` of the manifest and SHALL
   NOT execute the profile's semantics where the evaluator is not this
   processor.
4. A conforming processor SHALL preserve a manifest it does not own without
   loss.

<a id="declaring-a-profile-in-a-document"></a>
### Declaring a profile in a document


<a id="purpose-2"></a>
#### Purpose


A document or a model declares the profiles it requires in its preamble with
`require "<profile>/<version>"` and binds the profile's namespace with a
`namespace` declaration.

<a id="syntax-2"></a>
#### Syntax


**Requiring a profile**

====
A Selagraph document requires the Selagraph profile and the Primmel profile
and binds their namespaces.

```text
require "selm/1.0" <1>
require "primmel/1.0" <2>

namespace selm {
  uri "https://www.selagraph.org/ns/selm#"
  prefix "selm"
}

namespace primmel {
  uri "urn:primmel:vocab:"
  prefix "primmel"
}

use primmel from "models/primmel/1.0/model.selm" <3>

~~ Scope
type: primmel.section.scope
```

- **<1>** The Selagraph profile requirement
- **<2>** The Primmel profile requirement
- **<3>** The Primmel profile model library, imported as a model
====

**The canonical inline form of a namespace declaration**

====
The inline form is the canonical LML `namespace` form.

```text
namespace selm "https://www.selagraph.org/ns/selm#" prefix "selm"
```

====

**A namespace that disagrees with its manifest**

====
A `namespace` declaration whose URI differs from the manifest of its profile
is reported.

```text
require "selm/1.0"

namespace selm {
  uri "https://example.org/ns/selm#" <1>
  prefix "selm"
}
```

- **<1>** A diagnostic: the URI does not match the manifest of the profile
====

<a id="notes-2"></a>
#### Notes


`require "<profile>/<version>"` names a canonical LML profile and the version
requirement the document admits. The version requirement has the form of a
model version requirement (Extension 1, **Versioning**): `1` admits every `1.x`
version, `1.0` every `1.0.x` version, and `1.0.0` is exact.

The `namespace` declaration binds the prefix of a required profile to its URI.
The binding SHALL agree with the `namespace` and `uri` of the profile manifest;
a disagreement is a proposed diagnostic, not yet a shipped code (see the
roadmap note in R3). Where a document declares no `namespace` declaration for a
required profile, the manifest of the profile supplies the binding.

A `require` declaration in a Selagraph document preamble is a profile
requirement; a `require` declaration in a model file that names a model
(Extension 1, **Importing the model**) imports a model. Both are resolved before
evaluation.

A document that declares no profile is read as a document whose constructs are
those of its imported models alone.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL resolve every `require "<profile>/<version>"`
   before evaluation and SHALL report a foreign profile as `SG-Profile-003`
   (its data preserved losslessly and its semantics refused), a version
   requirement it does not satisfy as `SG-Profile-002` and an invalid manifest
   as `SG-Profile-001`.
2. A conforming processor SHALL read the `namespace` declaration of a profile
   and SHALL report a prefix or URI that differs from the manifest (a proposed
   diagnostic; no shipped code).
3. A conforming processor SHALL bind the prefix of a required profile from the
   manifest where the document declares no `namespace` declaration.
4. A conforming processor SHALL NOT require a profile that a document does not
   declare, and SHALL NOT infer a profile from a construct.

<a id="capability-negotiation-2"></a>
### Capability negotiation


<a id="purpose-3"></a>
#### Purpose


Capability negotiation compares what a document requires with what a processor
supports: a construct declared by a required profile is supported, delegated
or refused, and the result is reported.

<a id="syntax-3"></a>
#### Syntax


**Capability negotiation**

====
A processor reports, for each required profile, its version, the capabilities
it implements and the capabilities it delegates or refuses.

```text
{
version: "1.0"
supported: ["profile", "region", "annotation"]
delegated: ["requirement", "conformance-test", "verdict"]
refused: []
}
```

====

**A preserved Primmel construct**

====
A construct of a profile the processor does not own is preserved and its
executable semantics are delegated to the external evaluator.

```text
{
type: primmel.conformance-test
id: ct-001 <1>
...
}
```

- **<1>** `SG-Profile-004`: the construct is preserved and delegated to the external evaluator
====

<a id="notes-3"></a>
#### Notes


Negotiation is data: its result is a value naming, for each required profile,
the profile version, the supported capabilities, the delegated capabilities and
the refused capabilities. A refused construct remains in the graph; refusal
concerns its semantics, not its data.

The negotiation of a profile the processor owns is total: every capability of
its manifest is supported. For a foreign profile, every capability is either
delegated (an evaluator adapter declares it) or refused.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL report the capability negotiation of every
   required profile as a value.
2. A conforming processor SHALL support every capability it declares in its own
   profile manifest.
3. A conforming processor SHALL delegate or refuse every capability of a
   foreign profile and SHALL NOT report a capability it neither supports nor
   delegates as supported.

<a id="full-canonical-lml-1-0-support-contract"></a>
## Full canonical LML 1.0 support contract


<a id="the-constructs-of-canonical-lml"></a>
### The constructs of canonical LML


A conforming Selagraph processor reads and writes canonical LML 1.0. Every
construct of the core has a representation in the model graph; the table
states, for each construct, how it imports, how an instance materializes and
how it exports.

| Canonical LML 1.0 construct | Import | Materialize | Export |
| --- | --- | --- | --- |
| `lml "1.0"` prologue | read; the version is checked against LML 1.0 | — | written first |
| `require` | read; the model or profile requirement is resolved | — | written for each resolved requirement in declaration order |
| `namespace` (block and inline forms), `prefix`, `uri` | read; prefix-URI binding; a reserved namespace is checked (proposed diagnostic, not yet a shipped code) | — | written once per namespace in block form |
| `models <Name> [version "..."] { … }` | read; model name and version | — | written with the declared name and version |
| `class` (abstract, superclass) | read; type value and inheritance | an instance of the class | written in class-declaration order |
| `attribute` (type, cardinality, default, pattern, values) | read; slot, type, cardinality and constraint | slot assignment `slot = value` | written with its declared type and constraints |
| `enum` | read; closed value set | a value of the enum | written |
| data type (primitive value type) | read; value kind (Extension 6) | a value in the canonical literal of its type | written with the same type |
| `instance`, `instances` | read; node instance | a node of the graph | written as `instance` in canonical order |
| `reference`, `association` | read; reference or relation edge | a reference value | written as a reference |
| `package` | read; qualified name | — | written |
| `mapping` (xml, key_value; json, yaml, toml) | read; wire mapping of the class | materialize through the mapping (Extension 3) | written |
| `view` | read; view of a type | view selected for the projection | written |
| `string_format` | read; format or pattern | — | written |
| `definition`, documentation comment | read; documentation of the declaration | — | written as documentation |


====
An instance of a class of an imported model materializes to canonical LML.

```lml
instance grain::Sample "sample-1" {
  id = "sample-1"
  mass = "2.5 µg"
}
```

====

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL import every construct of the contract table.
2. A conforming processor SHALL materialize an instance of any class of any
   loaded model, including a class of a profile model, to canonical LML.
3. A conforming processor SHALL export every construct it imported; it SHALL
   NOT silently omit a construct it does not interpret (a loss is reported in
   the loss report).
4. A conforming processor SHALL read canonical LML through the LML parser of
   the canonical core and SHALL NOT add a language keyword to it.

<a id="the-fixed-point"></a>
### The fixed point


<a id="purpose-4"></a>
#### Purpose


Canonical LML export has a canonical form and reaches a fixed point: export,
import and export again yield the same bytes; import, export and import again
yield the same graph.

<a id="syntax-4"></a>
#### Syntax


**The fixed point**

====
```text
export(import(export(x))) = export(x)
import(export(g)) = g
```

====

**An authored order and its canonical form**

====
Two documents that declare the same slots in different order export to the
same canonical bytes.

```lml
instance grain::Sample "sample-1" {
  mass = "2.5 µg"
  id = "sample-1"
}
```

====

<a id="notes-4"></a>
#### Notes


The canonical form is deterministic UTF-8: declarations in the order of the
model, instances in canonical order of their identity, values encoded as in the
canonical serialization of the graph (Core II). Two graphs that are equal
(Core 0, **Graph equality and canonical form**) export to the same canonical LML
bytes.

Source spans, insignificant whitespace and non-documentation comments are not
part of the graph and are not preserved by export. Every declaration, value,
localized value, reference and documentation the graph carries is preserved.
A loss is reported as a projection loss (Extension 3); a round trip that does
not reach the fixed point is reported by the round-trip report (a proposed
diagnostic, not yet a shipped code — see the roadmap note in R3).

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL export canonical LML in a deterministic
   canonical form.
2. A conforming processor SHALL reach the fixed point: export, import and
   export yield the same bytes, and import, export and import yield the same
   graph.
3. A conforming processor SHALL report a round trip that does not reach the
   fixed point.
4. A conforming processor SHALL NOT silently drop a declaration in export; a
   loss is reported in the loss report.

<a id="preservation-of-a-foreign-profile"></a>
### Preservation of a foreign profile


<a id="purpose-5"></a>
#### Purpose


A processor preserves the data of a profile it does not own: every construct,
instance, class, attribute, reference, namespace and mapping is read, retained
and re-emitted without loss.

<a id="syntax-5"></a>
#### Syntax


**A foreign profile preserved through Selagraph**

====
A Selagraph processor reads a Primmel requirement, keeps its data and emits it
again unchanged.

```text
{
type: primmel.requirement
id: req-001
statement: "The mass fraction of moisture shall not exceed 15 %."
limit { value: 15, unit: "%" }
}
```

====

**A foreign profile construct in an export that cannot be preserved**

====
An export that would drop a construct reports a loss; it does not silently
omit it.

```text
project(document, target: "lml", report: loss) <1>
```

- **<1>** The loss report names every declaration that was not exported
====

<a id="notes-5"></a>
#### Notes


Preservation is syntactic and semantic: the declaration keeps its type value,
identifier, slots, values, localized values, references, namespace binding and
source position in the canonical order. The processor does not interpret the
construct, and it does not rename, approximate or flatten it into another
type.

A foreign profile's data is preserved through every stage of the pipeline:
parse, check, evaluate, view and project. A projection that cannot carry a
foreign construct reports its loss; a round-trip projection (Extension 3) drops
nothing.

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL preserve every declaration and value of a
   foreign profile through parse, evaluate, view and project.
2. A conforming processor SHALL NOT reinterpret a foreign profile construct as
   a construct of its own.
3. A conforming processor SHALL report a loss in a non-round-trip projection
   and SHALL NOT silently drop a foreign construct.

<a id="the-interchange-conformance-classes"></a>
### The interchange conformance classes


A processor declares the interchange conformance class it satisfies.

| Class | Requirement |
| --- | --- |
| `lml-core` | reads, imports, materializes and exports canonical LML 1.0 in every construct of the contract table, to the fixed point |
| `own-profile` | also round-trips its own profile losslessly: the Selagraph profile `selm:` for a Selagraph processor |
| `foreign-profile` | also preserves and round-trips a foreign profile without loss, validating its manifest and negotiating its capabilities |
| `executable-semantics` | also declares the evaluator that owns a profile's executable semantics and delegates it through an evaluator adapter or refuses it with a diagnostic |


<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL declare the interchange conformance class it
   satisfies.
2. A processor of the `foreign-profile` class SHALL satisfy the `lml-core` and
   `own-profile` classes.
3. A processor of the `executable-semantics` class SHALL satisfy the
   `foreign-profile` class.
4. A conformance suite SHALL exercise each class with core LML cases, own
   profile round-trip cases, foreign profile preservation cases and
   capability negotiation cases (R8).

The conformance suite (`selagraph/testsuite`) carries the `interchange`
document: 23 cases in 7 clause files (core LML, the canonical form, the `selm`
profile, the `primmel` profile, the mixed profile, an unknown profile and the
profile manifest), with the capability outcomes and the `SG-Profile-001`,
`SG-Profile-002` and `SG-Profile-003` cases.

<a id="the-selagraph-profile-selm"></a>
## The Selagraph profile (selm:)


<a id="the-profile"></a>
### The profile


<a id="purpose-6"></a>
#### Purpose


The Selagraph profile `selm:` is the versioned canonical LML profile that
carries the constructs Selagraph adds to canonical LML: the document profile,
regions, documentation comments, annotations, functions, templates, views,
surfaces, projections, configuration, metadata, shorthands, rules and
assertions.

<a id="syntax-6"></a>
#### Syntax


**The profile identity**

====
| Member | Value |
| --- | --- |
| name | `selm` |
| namespace | `selm` |
| namespace URI | `https://www.selagraph.org/ns/selm#` |
| version | `1.0` |
| evaluator | `selagraph` |

====

**The Selagraph profile manifest**

====
```lml
selm::Profile "selm" {
  name = "selm"

  version = "1.0"

  namespace = "selm"

  uri = "https://www.selagraph.org/ns/selm#"

  evaluator = "selagraph"

  constructs = [
    "document", "node", "slot", "region", "profile", "template",
    "view", "rule", "assertion", "surface", "projection", "data",
    "security", "evaluation", "annotation"
  ]
}
```

====

<a id="notes-6"></a>
#### Notes


The profile is a canonical LML model package in the registry (Extension 1,
**The model registry and the lockfile**) under `selm/1.0`. A document that uses
a Selagraph construct requires the profile with `require "selm/1.0"`; a `.selm`
model file that carries Selagraph model-extension declarations requires it as
well.

Selagraph owns the profile. Its version and every change to it are the owner's
decision.

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming Selagraph processor SHALL read and declare the manifest of the
   `selm` profile with the members of this section.
2. A conforming Selagraph processor SHALL resolve the `selm` profile through
   the registry and SHOULD record its version and checksum in the lockfile.
3. A conforming Selagraph processor SHALL treat the `selm` profile as its own
   profile: every capability of its manifest is supported.

<a id="the-selagraph-profile-model"></a>
### The Selagraph profile model


The `selm` profile model declares one class per Selagraph construct. The
profile classes and the native Selagraph declaration each carries are:

| Class | Carries | Native surface |
| --- | --- | --- |
| `Profile` | name, version, namespace, uri, evaluator, constructs | the profile manifest instance |
| `ProfileBlock` | name, projection, class, function, template_decl, view, assertion, surface, config, meta, shorthand, and the documentation attributes (description, since, deprecated_version, deprecated_replacement) | `profile <name> { … }` block |
| `Class` | name, parent, role, content, kind, nature, layer, attributes, acyclic, and the documentation attributes | `class <name> { … }` block of a profile |
| `ContentModel` | requires, allows, title | `content:` of a profile class block |
| `Param` | name, type_name, default | a parameter of a `fn` or `template` declaration |
| `Function` | name, body, returns, param, and the documentation attributes | `fn` declaration |
| `Template` | name, target, slots, body, returns, param, and the documentation attributes | `template` declaration |
| `View` | name, show, and the documentation attributes | `view` declaration |
| `Assertion` | expression, message, and the documentation attributes | `assert` declaration |
| `Surface` | name, parse, render, member, and the documentation attributes | `surface` declaration |
| `SurfaceMember` | name, value | a member of a `surface` declaration |
| `Projection` | name, target, and the documentation attributes | `projection` declaration |
| `Region` | name, title, locale, titles, and the documentation attributes | `region <name> { title { … } }` block |
| `Config` | option, and the documentation attributes | `config` block |
| `ConfigOption` | key, value, default | an option of a `config` block |
| `Meta` | slot, and the documentation attributes | `meta` block |
| `MetaSlot` | name, type_name | a slot of a `meta` block |
| `Shorthand` | name, value, and the documentation attributes | `shorthand` declaration |
| `Node` | type, id, title, locale, role, slots, parent | a document node |
| `Slot` | name, value | a node slot |
| `Rule` | name, expression | `rule` declaration |
| `Data` | name, format, schema, source | a data block |
| `Security` | classification, algorithm | a security directive |
| `Evaluation` | mode, budget | an evaluation directive |
| `Annotation` | target, kind, text | an annotation |


The model also declares the `ConstructKind` enum, the construct names of the
manifest (`document`, `node`, `slot`, `region`, `profile`, `template`, `view`,
`rule`, `assertion`, `surface`, `projection`, `data`, `security`, `evaluation`,
`annotation`), and the `Role` enum (`section`, `block`, `inline`, `list`,
`table`, `row`, `cell`). The documentation attributes are `description` (the
`///` documentation comment), `since` (`@since`), `deprecated_version` and
`deprecated_replacement` (`@deprecated`). A view's `name` carries the type
value the view binds; a region's `titles` carries its localized titles. The
profile block's template child attribute is `template_decl` because `template`
is an LML instance block keyword. The `acyclic` attribute of `Class` carries
the reference slots whose chains the class forbids to cycle; its native
declaration is `acyclic: [<slot>, …]` in a profile class block (Extension 1,
**Constraints**).

===

====
The `Region` class of the Selagraph profile model.

```lml
models Selm version "1.0" {
  class Region {
    attribute name {
      type String
      cardinality 1
    }

    attribute title, String

    attribute locale, String

    attribute titles, String

    attribute description, String

    attribute since, String

    attribute deprecated_version, String

    attribute deprecated_replacement, String
  }
}
```

====

<a id="notes-7"></a>
#### Notes


The classes of the profile model use only canonical LML constructs. A
Selagraph model-extension declaration in a `.selm` file is the native surface of
the corresponding `selm:` class; its canonical LML form is an instance of that
class. The two forms parse to the same model graph.

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming Selagraph processor SHALL declare the classes of the `selm`
   profile model in the `selm` namespace and SHALL read and retain an instance
   of each.
2. A conforming Selagraph processor SHALL treat the native Selagraph
   model-extension declaration and the canonical LML instance of its `selm`
   class as the same declaration.
3. A conforming processor SHALL NOT add a class of the `selm` profile model
   outside the reserved namespace.

<a id="lossless-selm-round-trip"></a>
### Lossless .selm round-trip


<a id="purpose-7"></a>
#### Purpose


A `.selm` model file round-trips through canonical LML without loss: its LML
part and its Selagraph model extension are read to the model graph, exported
to canonical LML and read again to the same model graph.

<a id="syntax-7"></a>
#### Syntax


**A .selm file and its canonical LML form**

====
The native `.selm` file:

```selm
lml "1.0"

namespace rice {
  prefix "rice"
  uri "https://example.org/ns/rice#"
}

models rice {
  class Sample {
    attribute mass, Quantity
  }
}

region rice.scope.title {
  title: { en: "Scope", fr: "Domaine d'application" }
}

profile rice {
  class Sample {
    role: section
    content: { title: region(rice.scope.title) }
  }
}
```


Its canonical LML form:

```lml
lml "1.0"

require "selm/1.0"

namespace rice {
  uri "https://example.org/ns/rice#"
  prefix rice
}

namespace selm {
  uri "https://www.selagraph.org/ns/selm#"
  prefix selm
}

models rice {
  class Sample {
    attribute mass, Quantity
  }
}

instances {
  instance selm::ProfileBlock {
    name = "rice"

    class = instance selm::Class {
      name = "Sample"

      role = "section"

      content = instance selm::ContentModel {
        title = "rice.scope.title"
      }
    }
  }

  instance selm::Region {
    name = "rice.scope.title"

    titles = { en = "Scope" fr = "Domaine d'application" }
  }
}
```

====

<a id="notes-8"></a>
#### Notes


The round trip preserves the LML part, the namespace and prefix, the region and
its localized titles, the profile block and its class blocks, the documentation
comments and the annotations. The order of declarations in the
export is canonical; a second export produces the same bytes.

A round-trip failure or an export that drops a declaration is reported by the
round-trip and loss reports (a proposed diagnostic, not yet a shipped code —
see the roadmap note in R3). The round-trip projection of Extension 3 drops
nothing.

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming Selagraph processor SHALL round-trip a `.selm` model file
   through canonical LML to the same model graph and the same canonical bytes.
2. A conforming Selagraph processor SHALL preserve the LML part, the namespace
   and prefix, the regions and their localized titles, the document profile,
   the documentation comments and the annotations of a `.selm` file.
3. A conforming Selagraph processor SHALL report a round-trip failure and a
   lossy export in its round-trip and loss reports.

<a id="the-primmel-profile-as-an-external-model-library"></a>
## The Primmel profile as an external model library


<a id="the-primmel-profile"></a>
### The Primmel profile


<a id="purpose-8"></a>
#### Purpose


The Primmel profile `primmel:` is a canonical LML profile in the namespace
`urn:primmel:vocab:`. Its classes carry Primmel's executable smart-standards
semantics: subjects, requirements and limits, conformance tests, verdicts,
evidence, processes and state machines, forms and passports.

<a id="syntax-8"></a>
#### Syntax


**The profile identity (illustrative)**

====
| Member | Value |
| --- | --- |
| name | `primmel` |
| namespace | `primmel` |
| namespace URI | `urn:primmel:vocab:` |
| evaluator | `primmel` |

====

**Primmel constructs in a Selagraph document**

====
After the profile is imported and required, Primmel classes are type values in
the Selagraph vocabulary.

```text
require "primmel/1.0"

use primmel from "models/primmel/1.0/model.selm"

{
type: primmel.requirement
id: req-001
statement: "The mass fraction of moisture shall not exceed 15 %."
}
```

====

<a id="notes-9"></a>
#### Notes


The Primmel profile model and its manifest are specified and published by
Primmel (Primmel specification). Selagraph does not own the profile, does not
declare its classes and does not change its version. The version, every change
to it and every deprecation decision are Primmel's, subject to the owner's
decision in the Primmel programme.

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A Selagraph processor SHALL treat the Primmel profile as a foreign profile:
   read, preserved and re-emitted without loss.
2. A Selagraph processor SHALL resolve the Primmel profile model library
   through the registry (Extension 1) as an external model library.
3. A Selagraph processor SHALL NOT declare a class in the `primmel` namespace.

<a id="embedding-the-profile-model-library"></a>
### Embedding the profile model library


<a id="purpose-9"></a>
#### Purpose


Selagraph embeds Primmel profile models as external canonical LML model
libraries, as it embeds Relaton or glossarist: the profile model is imported
with `use`, resolved through the registry, locked and versioned.

<a id="syntax-9"></a>
#### Syntax


**Importing the Primmel profile model library**

====
```text
require "primmel/1.0"
use primmel from "models/primmel/1.0/model.selm"
use primmel@1.0 <1>
```

- **<1>** Resolution through the registry: `<registry>/primmel/1.0/model.selm`
====

**A Primmel class filled by a Selagraph document**

====
```text
{
type: primmel.requirement
id: req-001
statement: "The mass fraction of moisture shall not exceed 15 %."

limit {
  type: primmel.limit
  value: 15
  unit: "%"
}
}
```

====

<a id="notes-10"></a>
#### Notes


The profile library is a canonical LML model package: its classes, enums,
attributes, instances, references, namespaces, mappings and views are read by
the LML parser and resolved into the document vocabulary as any imported model.
A type value whose first segment is `primmel` resolves to a class of the
profile model.

The registry entry is recorded like any model: name, version, location and
checksum. A checksum that differs is `SG-Model-002`.

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming Selagraph processor SHALL import the Primmel profile model
   library through `use` and resolve it through the registry as an external
   model library.
2. A conforming Selagraph processor SHALL resolve a `primmel` type value to a
   class of the Primmel profile model.
3. A conforming Selagraph processor SHALL record the resolved profile model in
   the lockfile with its version, location and checksum.

<a id="the-evaluator-delegation-boundary"></a>
### The evaluator delegation boundary


<a id="purpose-10"></a>
#### Purpose


Primmel owns the executable semantics of its profile. Selagraph delegates
them through an optional evaluator adapter and never reimplements them.

<a id="syntax-10"></a>
#### Syntax


**The evaluator adapter**

====
The adapter is supplied as an evaluation option and is a pure function from
the profile instances to instances of the profile's result classes.

```text
evaluate(document, evaluators: ["primmel"]) <1>
```

- **<1>** The Primmel evaluator adapter supplies the executable semantics
====

**A delegated evaluation result**

====
The adapter returns canonical LML instances of the profile's result classes;
they join the graph as data.

```text
{
type: primmel.verdict
id: verdict-001
subject: #req-001
outcome: pass
}
```

====

<a id="notes-11"></a>
#### Notes


The boundary is fixed:

| Selagraph | Primmel |
| --- | --- |
| reads and preserves `primmel:` instances, classes, references and mappings | defines and owns those classes and their meaning |
| supplies the graph, the declared inputs and the options to the adapter | provides the evaluator that computes verdicts, evidence and conformance results |
| materializes the adapter's result as profile instances and projects it | owns the result shapes |
| delegates or refuses a Primmel construct, preserving it (`SG-Profile-004`, `SG-Profile-003`) | decides the semantics it would compute |


The adapter is an evaluation option, like the inputs, the budgets, the keys
and the capabilities of Core 0. It is a pure function: it reads no clock, file,
network or random source, and the same profile instances, inputs and options
yield the same result. The adapter declares the profile name, version and
capabilities it serves; a mismatch is refused. A result that is not an
instance of the requested profile class is refused (a proposed diagnostic, not
yet a shipped code — see the roadmap note in R3).

Where no adapter is supplied, a construct of the Primmel profile is preserved
and reported as delegated with `SG-Profile-004`. Where the external evaluator
is unavailable, the outcome is explicitly degraded with `SG-Evaluator-001` and
no verdict is fabricated; an evaluator failure is `SG-Evaluator-002` and a path
outside the configured roots is `SG-Evaluator-003`. A processor SHALL NOT
approximate, reinterpret or reimplement a Primmel semantic to produce a result.

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming Selagraph processor SHALL delegate the executable semantics of
   the Primmel profile through an evaluator adapter where one is supplied.
2. A conforming Selagraph processor SHALL preserve a Primmel construct and
   report it as delegated (`SG-Profile-004`) where no adapter is supplied; it
   SHALL report an unavailable evaluator as `SG-Evaluator-001` (degraded, no
   verdict fabricated), an evaluator failure as `SG-Evaluator-002` and a path
   outside the configured roots as `SG-Evaluator-003`.
3. A conforming Selagraph processor SHALL NOT reimplement the executable
   semantics of the Primmel profile.
4. A conforming Selagraph processor SHALL accept an adapter result only as an
   instance of the requested profile class and SHALL refuse any other result.

<a id="foreign-profiles"></a>
## Foreign profiles


<a id="an-unknown-profile-is-preserved"></a>
### An unknown profile is preserved


<a id="purpose-11"></a>
#### Purpose


A document may carry a profile a processor does not own or does not know. The
processor validates the manifest, preserves the data and delegates or refuses
its semantics.

<a id="syntax-11"></a>
#### Syntax


**An unknown profile carried in a document**

====
```text
require "other/1.0" <1>

{
type: other.widget
id: w-001
label: "Widget"
}
```

- **<1>** `SG-Profile-003`: the foreign profile is preserved losslessly; its semantics are refused
====

**Preserve and refuse**

====
A processor that cannot resolve the profile preserves the instance and reports
the diagnostics; it does not drop the construct or guess its meaning.

```text
{
type: other.widget
id: w-001
label: "Widget"
}
```

====

<a id="notes-12"></a>
#### Notes


A processor that knows the profile model but not its semantics preserves the
data and delegates or refuses the executable semantics: a foreign profile
requirement is `SG-Profile-003` (the data is preserved losslessly and the
semantics are refused), and a preserved Primmel construct is delegated with
`SG-Profile-004`. A processor that does not have the profile model at all
cannot resolve the type value: it reports `SG-Profile-003` (or
`SG-Unresolved-001`) and preserves the construct as written.

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL validate the manifest of every required
   profile and SHALL report a foreign profile as `SG-Profile-003`, an invalid
   manifest as `SG-Profile-001` and an unsatisfied version requirement as
   `SG-Profile-002`.
2. A conforming processor SHALL preserve the data of an unknown or foreign
   profile through every stage.
3. A conforming processor SHALL delegate or refuse the executable semantics of
   a foreign profile and SHALL report a foreign profile requirement as
   `SG-Profile-003` and a delegated Primmel construct as `SG-Profile-004`.

<a id="no-silent-reinterpretation"></a>
### No silent reinterpretation


A conforming processor SHALL NOT read a construct of a foreign profile as a
construct of its own, rename it, or flatten it into a different type.

====
A Primmel requirement is not a Selagraph requirement or a Selagraph clause; it
is a `primmel.requirement`.

```text
{
type: primmel.requirement
id: req-001
statement: "..."
}
```

====

<a id="canonical-lml-export-2"></a>
## Canonical LML export


<a id="the-export-projection"></a>
### The export projection


<a id="purpose-12"></a>
#### Purpose


Canonical LML export is the materialization of a model graph to canonical LML
1.0 bytes: a projection (Extension 3) with a deterministic canonical form and a
loss report.

<a id="syntax-12"></a>
#### Syntax


**A canonical LML export**

====
```sh
selagraph export document.sel <1>
```

- **<1>** The canonical LML export of the whole document, through the LML interchange surface
====

The canonical LML export is available through the `export` command and the LML
interchange API (the C ABI `selagraph_export_lml` and its wasm binding). The
`project --target lml` projection stays legacy-compatible: it writes the
instance-text wire form of the graph, not the canonical LML export.

**An export with a loss report**

====
A projection that cannot carry a non-exportable value reports the loss.

```sh
selagraph export document.sel --json <1>
```

- **<1>** The JSON form reports the canonical text and whether the round trip is a fixed point
====

<a id="notes-13"></a>
#### Notes


The export writes `lml "1.0"`, the `require` declarations, the namespace
declarations, the models the graph uses and the instances of the graph in
canonical order. Every class of every loaded model, including a class of a
profile model, materializes to canonical LML.

The export is a projection in the sense of Extension 3: it is a pure function
of the graph, the target and the options. Its canonical form and fixed point
are specified in **The fixed point**.

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming processor SHALL provide the canonical LML export through its
   LML interchange surface (`selagraph export`, the LML interchange API and the
   C ABI and wasm entry points); `project --target lml` keeps its
   legacy-compatible instance-text form.
2. A conforming processor SHALL emit the prologue, the `require` declarations,
   the namespaces, the models and the instances in canonical order.
3. A conforming processor SHALL report a loss in the export with its loss
   report and SHALL NOT silently drop a declaration.

<a id="projecting-profile-instances"></a>
### Projecting profile instances


A graph that carries instances of a foreign profile exports them unchanged.
The export does not require the exporting processor to own the profile's
semantics: it requires the profile model for the classes, and it emits the
instances by the canonical LML mapping.

====
A Primmel verdict exported by Selagraph stays a `primmel.verdict` with its
slots and references.

```lml
instance primmel::Verdict "verdict-001" {
  subject = ref:(primmel::Requirement.req-001)
  outcome = "pass"
}
```

====

<a id="migration-and-interoperability"></a>
## Migration and interoperability


<a id="from-the-model-extension-to-profile-instances"></a>
### From the model extension to profile instances


A `.selm` file that carries the Selagraph model-extension surface stays valid.
Its canonical LML form writes the same declarations as instances of the `selm:`
profile classes. A `.lml` file that carries a bare Selagraph model-extension
declaration remains `SG-Model-004`; a `.lml` file that carries the canonical
LML instance of the `selm` class is a canonical LML profile document and is
read and preserved.

<a id="from-subset-lml-import-to-canonical-lml-1-0"></a>
### From subset LML import to canonical LML 1.0


Earlier Selagraph documentation described LML import as a subset. Canonical LML
1.0 is the contract: every construct of the contract table imports,
materializes and exports, and every other construct is reported, not dropped.

<a id="co-release-and-deprecation"></a>
### Co-release and deprecation


The version of the `selm` profile, the version of the `primmel` profile, the
deprecation window of a pre-profile syntax and every release decision are the
owner's decision. A deprecation is recorded as a Selagraph annotation
(`@deprecated`) and reported as `SG-Type-013`.

<a id="implementation-notes-17"></a>
### Implementation notes


1. A conforming processor SHALL accept both the native Selagraph model-extension
   surface and its canonical LML profile-instance form and SHALL read them to
   the same graph.
2. A conforming processor SHALL report a pre-profile syntax it no longer reads
   as a diagnostic, not as silent content.

<a id="conformance-2"></a>
## Conformance


A conforming Selagraph processor SHALL:

- implement canonical LML 1.0 and the full support contract of this document:
  every construct imports, materializes and exports to the fixed point;
- read and write the `selm` profile as its own profile and round-trip a `.selm`
  model file losslessly through canonical LML;
- treat the Primmel profile as an external canonical LML model library: import
  it with `use`, resolve it through the registry, preserve its constructs
  losslessly, and never reimplement or silently reinterpret its semantics;
- validate the profile manifest of every required profile and negotiate its
  capabilities (`SG-Profile-001` to `SG-Profile-004`; `SG-Lml-001`–`002` for
  canonical LML parse and validation, and `SG-Evaluator-001`–`003` for the
  evaluator boundary);
- delegate the executable semantics of a foreign profile to an evaluator
  adapter where one is supplied and refuse them with a diagnostic where none
  is;
- declare the interchange conformance class it satisfies.

<a id="bibliography"></a>
## Bibliography


- **Core 0** Selagraph Core 0, The model graph
- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 6** Selagraph Extension 6, Types and values
- **R3** Selagraph R3, Diagnostics catalogue
- **R8** Selagraph R8, Conformance suite
- **R5** Selagraph R5, Model library catalogue
- **LML 1.0** LutaML LML — Language reference, RS 3001
- **LML declarations** LutaML LML — declarations reference, RS 3010
- **Primmel specification** Primmel Specification, https://github.com/primmel/spec
