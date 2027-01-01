<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/core-2/document.adoc · Core II · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/core-2/ -->

# Selagraph Core II: Models and evaluation

**Core II** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/core-2/) · [source](https://github.com/selagraph/docs/blob/main/sources/core-2/document.adoc)

**Foreword**

This document is the second volume of the Selagraph Core. It specifies the
model layer that types a document, the evaluation that computes a document
over its own model, the templates and views that construct and render model
nodes, and the validation and diagnostics that check a document. Each construct
is specified with its purpose, its syntax, several worked examples, its notes
and implementation requirements.

<a id="introduction"></a>
## Introduction


A Selagraph document is a model graph. The graph is typed by a vocabulary
declared in model files (`.selm`), whose LutaML LML part is written in the
LutaML Model Language (LML); a document imports the models it uses and types
its nodes by value from their vocabulary.
Evaluation is a pure function of the document, its models, its inputs and its
options. Templates construct model nodes; views bind a type to its default
projection; validation checks the document against its models.

This volume specifies those layers. The syntax of the constructs it names is
specified in Selagraph Core I; this volume specifies what they mean and how a
processor computes with them.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- specifies the model layer: classes, slots, constraints, instances, mappings
  and the Selagraph model extension (the document profile, regions,
  documentation comments and annotations);
- specifies model import, resolution, conflicts and versioning;
- specifies evaluation: the evaluator, contexts, bindings, iteration, rules,
  assertions, introspection, purity, budgets and caching;
- specifies templates and views;
- specifies validation, diagnostics, normalizations, limits and round-trip.

This specification does not define the syntax of declarations and expressions
(Selagraph Core I), the surface and data extensions (Selagraph Extension 2),
the projections (Selagraph Extension 3), or the domain models (Selagraph
Extension 9).

<a id="conformance"></a>
### Conformance


A conforming Selagraph processor SHALL:

- resolve every type value and slot name against one resolved vocabulary
  composed of the models the document imports;
- evaluate a document as a pure function of the document, the loaded models,
  the declared inputs and the options;
- preserve and report a type value, slot or constraint that cannot be
  resolved;
- check a template call against the parameter types, block parameter, named
  slots and arity of the template;
- report every diagnostic with a code, a path, a slot, a value and a
  constraint.

<a id="how-to-read-this-document"></a>
### How to read this document


Each construct is presented in four subsections: Purpose, Syntax, Notes and
Implementation notes. An example is a captioned `[example]` block; the lines of
its listing that carry a callout `<1>` are explained below the listing.

<a id="normative-references"></a>
## Normative references


- **Core I** Selagraph Core I, The language
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 4** Selagraph Extension 4, Templates and views
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **Extension 6** Selagraph Extension 6, Types and values
- **Extension 9** Selagraph Extension 9, Domain models
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="model"></a>
### model


A vocabulary declared in a model file: the LutaML LML part (classes,
attributes, constraints, instances, mappings and transforms) and, where
present, the Selagraph model extension (the document profile, regions,
documentation comments and annotations).

<a id="model-file"></a>
### model file


A file that holds a model. A Selagraph model file has the suffix `.selm` and
carries the LutaML LML part and, where present, the Selagraph model extension.
A plain LutaML LML schema has the suffix `.lml`; it is imported unchanged and
carries no Selagraph model-extension declaration.

<a id="selagraph-model-extension"></a>
### Selagraph model extension


The declarations Selagraph adds to the LutaML LML part of a model file:
`profile` blocks (the document profile), `region` blocks, `///` documentation
comments and `@since` / `@deprecated` annotations (Extension 1).

<a id="class"></a>
### class


A named set of slots; the type of a node.

<a id="slot"></a>
### slot


A named place of a class, occupied by a value or a child node.

<a id="cardinality"></a>
### cardinality


The number of values a slot holds: one, optional, zero-or-more or
one-or-more.

<a id="enum"></a>
### enum


A closed enumeration of named values.

<a id="pattern"></a>
### pattern


A regular expression a value must match.

<a id="default"></a>
### default


The value a slot takes when it is not declared.

<a id="derive"></a>
### derive


A slot whose value is computed from the other slots of the instance.

<a id="mapping"></a>
### mapping


A wire shape for a class: a binding of a slot to the name it takes on the
wire.

<a id="transform"></a>
### transform


A declared transformation between two models.

<a id="document-profile"></a>
### document profile


The Metanorma flavour document scheme: the model that determines what a
Metanorma document can or cannot contain. It is declared in `profile` blocks of
a `.selm` model file, processed at the Selagraph/Ceradoc layer, and consumed
within Metanorma. It is a Selagraph model-layer extension, not part of LutaML
LML; it declares role, content model, function declarations, surface and
projection declarations, configuration, metadata and shorthand, with titles
delegated to regions.

<a id="canonical-lml-profile"></a>
### canonical LML profile


A versioned canonical LML model package in a reserved namespace that carries
the constructs a language adds to canonical LML, with a profile manifest. The
Selagraph profile is `selm:`; the Primmel profile is `primmel:` (Extension 12).

<a id="profile-manifest"></a>
### profile manifest


An instance of `<prefix>::Profile` declaring the profile's name, version,
namespace, URI, evaluator and capabilities. It is also the capability manifest.

<a id="foreign-profile"></a>
### foreign profile


A canonical LML profile a processor does not own. Its data is preserved
losslessly; its executable semantics are delegated to an evaluator adapter or
refused with a diagnostic.

<a id="canonical-lml-export"></a>
### canonical LML export


The materialization of a model graph to canonical LML 1.0 bytes: a
deterministic projection with a fixed point and a loss report.

<a id="role"></a>
### role


The structural position a class occupies in a document: section, block,
inline, list, table, row, cell.

<a id="content-model"></a>
### content model


The `requires`, `allows` and `title` declarations of a class.

<a id="region"></a>
### region


A localized, titled region of a document, named by a type value.

<a id="evaluation"></a>
### evaluation


The pure computation from a document, its models, its inputs and its options
to the model graph.

<a id="context-stack"></a>
### context stack


The immutable stack of frames in which an expression is evaluated.

<a id="binding"></a>
### binding


An immutable name-to-value association introduced by `let` or by a loop.

<a id="loop-object"></a>
### loop object


The value that describes the current iteration of a loop.

<a id="rule"></a>
### rule


A derivation declared in a document that produces content from a selection of
nodes.

<a id="assertion"></a>
### assertion


A document statement that must hold for the document to be valid.

<a id="budget"></a>
### budget


A declared limit on steps, iterations, depth or output.

<a id="template"></a>
### template


A typed model constructor: parameters and content produce a node of a model
type.

<a id="view"></a>
### view


The default projection of a type.

<a id="diagnostic"></a>
### diagnostic


A report of a violation: a code, a path, a slot, a value, a constraint, a
message and a suggestion.

<a id="normalization"></a>
### normalization


A transformation of a graph that preserves its meaning and adopts a canonical
form.

<a id="models-and-vocabulary"></a>
## Models and vocabulary


<a id="the-model"></a>
### The model


<a id="purpose"></a>
#### Purpose


A model is a vocabulary: classes, slots, constraints, instances and mappings,
declared in a `.selm` model file. The file holds the LutaML LML part and, where
present, the Selagraph model extension (Extension 1, **The model file**). A
document imports the models it uses and types its nodes by values from their
vocabulary.

<a id="syntax"></a>
#### Syntax


**A model with one class**

====
A model declares its namespace in canonical LML form, its `models` block and
its classes. The class declares its slots with their types.

```lml
lml "1.0"

namespace rice {
  uri "https://example.org/ns/rice#"
  prefix "rice"
}

models rice {
  class Sample {
    id: string <1>
    mass: quantity <2>
    moisture: quantity
  }
}
```

- **<1>** A string slot
- **<2>** A slot of the quantity value type
====

**A document that fills the model**

====
The document imports the model and types a block by its class.

```text
use rice from "models/rice.selm" <1>

~~ Sample
type: rice.sample <2>

{
type: rice.sample
id: sample-1
mass: 2.5 µg
moisture: 15 %
}
```

- **<1>** The import of the model
- **<2>** A type value of the imported vocabulary
====

**A model that declares a role**

====
A model declares the document profile of a class in a `profile` block of its
`.selm` file. A class that types a section declares its role there.

```selm
profile rice {
  class Scope {
    role: section <1>
    content: {
      requires: title
      allows: [paragraph, list]
      title: region(rice.scope.title)
    }
  }
}
```

- **<1>** The class types a section
====

<a id="notes"></a>
#### Notes


The data model language is LutaML LML. Selagraph adopts LML semantics wholesale
for classes, slots, constraints, instances, mappings and transforms; there is
no Selagraph dialect of the data model.

A model in a reserved namespace is a canonical LML profile model: the Selagraph
profile `selm:` carries the Selagraph constructs and the Primmel profile
`primmel:` carries Primmel's executable standard constructs (Extension 12).
A profile is a model, not a keyword of the grammar.

A Selagraph model file (`.selm`) adds the Selagraph model extension to the LML
part: the document profile (`profile` blocks), `region` blocks, documentation
comments and annotations. A plain `.lml` file is the LML part alone; it is
imported unchanged and carries no extension declaration (Extension 1, *The
Selagraph model extension*).

The vocabulary of a document is the union of the imported models and the models
they import, transitively. One resolved vocabulary is read by every part of the
processor.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read the LutaML LML part of a `.selm` file
   through the LutaML LML parser and its Selagraph model extension through its
   own typed parser; it SHALL read a `.lml` file as a plain LutaML LML schema.
2. A conforming processor SHALL resolve the classes, slots and constraints of
   the LML part.
3. A conforming processor SHALL compose the document vocabulary from the
   imported models, transitively.
4. A conforming processor SHALL read the same resolved vocabulary in every
   operation.
5. A conforming processor SHALL NOT silently drop a Selagraph model-extension
   declaration; a malformed extension declaration is the diagnostic
   `SG-Model-004`, and an unknown member of a `profile` block or profile class
   block is `SG-Model-005`.

<a id="classes-and-slots"></a>
### Classes and slots


<a id="purpose-2"></a>
#### Purpose


A class is a named set of slots. A slot is a named place of a class, typed by
a value type or by another class.

<a id="syntax-2"></a>
#### Syntax


**Scalar and class-valued slots**

====
A slot may hold a scalar or an instance of another class.

```lml
class Requirement {
  obligation: Obligation <1>
  statement: string
  verification: Verification <2>
}

class Verification {
  method: string
}
```

- **<1>** A slot typed by an enum
- **<2>** A slot typed by a class
====

**Inheritance**

====
A class may inherit from another; a subclass satisfies a slot typed by its
superclass.

```lml
class Grain {
  variety: string
  length: quantity
}

class MilledGrain < Grain { <1>
  degree-of-milling: quantity
}
```

- **<1>** MilledGrain is a Grain
====

**An abstract class**

====
An abstract class is not instantiated; its subclasses are.

```lml
abstract class Section { <1>
  id: string
  title: string
}

class Scope < Section {
  subject: string [0..*]
}
```

- **<1>** Section is abstract; Scope is its subclass
====

<a id="notes-2"></a>
#### Notes


A subclass inherits the slots of its superclass. A value of a subclass
satisfies a slot typed by the superclass.

A class that declares no role may still be used as a type value; it contributes
types and slots and adds no document-level behaviour.

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL resolve the slots of a class, including the
   slots inherited from its superclass.
2. A conforming processor SHALL accept a subclass where a slot requires its
   superclass.

<a id="cardinality-and-optionality"></a>
### Cardinality and optionality


<a id="purpose-3"></a>
#### Purpose


A cardinality states the number of values a slot holds. A slot may hold one
value, an optional value, zero or more values, or one or more values.

<a id="syntax-3"></a>
#### Syntax


**Cardinalities**

====
A slot with no cardinality holds one value; the cardinality after the type
states how many values it holds.

```lml
class Sample {
  id: string <1>
  note: string [0..1] <2>
  measurements: Measurement [0..*] <3>
  references: Reference [1..*] <4>
}
```

- **<1>** Exactly one value
- **<2>** Zero or one value
- **<3>** Zero or more values
- **<4>** One or more values
====

**A required slot that is not filled**

====
A required slot that the node does not fill is reported.

```text
{
type: rice.sample
id: sample-1 <1>

The mass is not given.
}
```

- **<1>** A diagnostic: `mass` is required and is not filled
====

<a id="notes-3"></a>
#### Notes


A collection slot takes a list of values or a list of components. An optional
slot takes `nil` where it is not filled.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL check the cardinality of every slot.
2. A conforming processor SHALL report a missing required value and a surplus
   value as diagnostics.

<a id="enumerations-patterns-and-defaults"></a>
### Enumerations, patterns and defaults


<a id="purpose-4"></a>
#### Purpose


A slot may constrain its values with an enum, a closed set of values, a
pattern, or a default.

<a id="syntax-4"></a>
#### Syntax


**An enum**

====
An enum declares a closed set of named values.

```lml
enum Obligation { <1>
  value normative
  value informative
}

class Requirement {
  obligation: Obligation
}
```

- **<1>** `obligation` takes one of the two values
====

**A pattern**

====
A pattern is a regular expression a string value must match.

```lml
class Identifier {
  attribute docnumber, String { pattern /^[0-9]+$/ } <1>
}
```

- **<1>** A value that does not match the pattern is a diagnostic
====

**A default**

====
A default is the value a slot takes when it is not declared.

```lml
class Requirement {
  attribute kind, String { default: "general" } <1>
}
```

- **<1>** A requirement with no `kind` takes the value `general`
====

**An invalid value**

====
A value outside the enum is reported.

```text
{
type: requirement
obligation: shall <1>

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** A diagnostic: `shall` is not an obligation
====

<a id="notes-4"></a>
#### Notes


A default is never written back into the document. A value that violates a
constraint is preserved as authored.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL check a value against the enum, the pattern and
   the permitted values of its slot.
2. A conforming processor SHALL apply the default of a slot at materialization
   and SHALL NOT write it into the document.

<a id="derived-slots-and-instances"></a>
### Derived slots and instances


<a id="purpose-5"></a>
#### Purpose


A derived slot computes its value from the other slots of the instance. A
model may also declare named instances of its own classes.

<a id="syntax-5"></a>
#### Syntax


**A derived slot**

====
The value of `aspect` is computed from `length` and `width`.

```lml
class Grain {
  length: quantity
  width: quantity
  derive aspect: number <1>
}
```

- **<1>** The derived slot is computed when it is read
====

**A named instance**

====
A model may declare an instance of its own class.

```lml
class Variety {
  name: string

  instance indica { name: "indica" } <1>
  instance japonica { name: "japonica" }
}
```

- **<1>** A named instance of the `Variety` class
====

<a id="notes-5"></a>
#### Notes


A derived slot is computed, not stored; its value is not written back into the
document. A derived slot that depends on itself, directly or through another
derived slot, is the diagnostic `SG-Type-015`. A reference to a named instance
the class does not declare is the diagnostic `SG-Unresolved-014`.

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL compute a derived slot from the other slots of
   the instance.
2. A conforming processor SHALL read a named instance of a model.
3. A conforming processor SHALL report a dependency cycle among derived slots
   as the diagnostic `SG-Type-015`, and a reference to an undeclared named
   instance as the diagnostic `SG-Unresolved-014`.

<a id="mappings-and-transforms"></a>
### Mappings and transforms


<a id="purpose-6"></a>
#### Purpose


A mapping binds a slot to the name it takes in a wire format. A transform
carries an instance of one model to an instance of another.

<a id="syntax-6"></a>
#### Syntax


**A mapping**

====
A mapping declares the wire name of a slot for a wire format.

```lml
mapping json Sample { <1>
  map "mass", to: mass
  map "moistureContent", to: moisture
}
```

- **<1>** The JSON mapping of the `Sample` class
====

**A transform**

====
A transform carries an instance from one model to another.

```text
transform rice-to-relaton <1>
```

- **<1>** A named transform between the rice and the Relaton models
====

<a id="notes-6"></a>
#### Notes


A mapping is the model's; the language has no serialization of its own. A
document read in a wire format uses the mapping the model declares for that
format (Selagraph Extension 2). A transform named in a document that resolves
to no declared transform is the diagnostic `SG-Unresolved-013`.

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL use the mapping a model declares for a wire
   format.
2. A conforming processor SHALL apply a declared transform to an instance, and
   SHALL report a transform that resolves to none as the diagnostic
   `SG-Unresolved-013`.

<a id="the-document-profile"></a>
### The document profile


<a id="purpose-7"></a>
#### Purpose


The document profile is the Metanorma flavour document scheme: the model that
determines what a Metanorma document can or cannot contain. A model declares it
in `profile` blocks of its `.selm` file — a Selagraph model-layer extension
processed at the Selagraph/Ceradoc layer and consumed within Metanorma, not
part of LutaML LML. The document profile declares the concepts a document has
and a data model does not: the role of a class, its content model, a titled
region, function declarations, surface and projection declarations,
configuration, metadata and shorthand.

<a id="syntax-7"></a>
#### Syntax


**A document profile**

====
The profile declares a section class with its role, content model and title
region.

```selm
region rice.scope.title {
  title: {
    en: "Scope"
    fr: "Domaine d'application"
  }
}

profile rice {
  class Scope {
    role: section <1>
    content: {
      requires: [title, statement] <2>
      allows: [note, table, formula] <3>
      title: region(rice.scope.title) <4>
    }
  }
}
```

- **<1>** The class types a section
- **<2>** The children the content requires
- **<3>** The children the content admits
- **<4>** The title comes from the region
====

**A function declaration**

====
A model may declare a function with its signature.

```selm
profile rice {
  fn rice.fn.percent(m: quantity) -> quantity { <1>
    convert(m * 100, to: "%")
  }
}
```

- **<1>** The name, the typed parameter and the result type
====

**A surface and a projection**

====
A model declares the surfaces it reads and writes and the projections it
offers.

```selm
profile math {
  surface asciimath { parse: ...; render: ... } <1>
  projection mathml { target: "mathml" } <2>
}
```

- **<1>** A surface declaration
- **<2>** A projection declaration
====

**Configuration, metadata and shorthand**

====
A model declares its configuration options, its metadata vocabulary and its
shorthands.

```selm
profile iso-standard {
  config {
    section.refsig: { default: "Clause" } <1>
    table.caption: { default: "Table" }
  }
  meta {
    language: string
    revdate: date
  }
  shorthand strong: "**" <2>
}
```

- **<1>** A configuration option and its default
- **<2>** A shorthand declaration
====

<a id="notes-7"></a>
#### Notes


The document profile is written in `profile` blocks of a `.selm` model file. It
is a Selagraph model-layer extension, not part of LutaML LML; the Selagraph
model extension also defines `region` blocks, documentation comments and
annotations (Extension 1, **The Selagraph model extension**). A plain `.lml`
file carries none of them; an extension declaration in a `.lml` file is
`SG-Model-004`.

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL parse and retain every declaration of a
   `profile` block and of a profile class block in a typed AST, and SHALL NOT
   silently drop a declaration it does not interpret.
2. A conforming processor SHALL report a member of a `profile` block or
   profile class block that is not one the model language defines as the
   diagnostic `SG-Model-005`, and a malformed declaration as `SG-Model-004`.
3. A conforming processor SHALL NOT treat a document-profile declaration as a
   data-model declaration.
4. The reference engine applies every declaration of the document profile:
   projection declarations to the projection matrix (Extension 3); region
   titles, including the class title region `content.title: region(...)`, to
   title delegation; class roles to construct checks (`SG-Type-008`); content
   models `requires` and `allows` (`SG-Type-007`, `SG-Type-006`); model
   functions as pure expression-language functions (`SG-Type-011`,
   `SG-Unresolved-010`); templates and views to the template registry and the
   default projection; assertions to evaluation (`SG-Eval-002`); surfaces to
   the surface names typed nodes declare (`SG-Unresolved-008`); configuration
   options and defaults (`SG-Unresolved-012`); the metadata vocabulary to
   metadata nodes (`SG-Unresolved-002`, `SG-Type-001`); and shorthands to
   inline construct extraction.

<a id="model-import-and-resolution"></a>
### Model import and resolution


<a id="purpose-8"></a>
#### Purpose


A document imports a model with `use`; a model may import another model. The
vocabulary of a document is resolved once, before evaluation.

<a id="syntax-8"></a>
#### Syntax


**Import by name and by path**

====
A document may import a model the implementation knows by name, or one declared
at a path.

```text
use iso-standard
use rice from "models/rice.selm"
```

====

**A model that imports another model**

====
A model declares the models it requires with the LML `require` declaration.

```lml
lml "1.0"

require "glossarist"
require "relaton" <1>

models rice {
  class Sample {
    id: string
  }
}
```

- **<1>** A document that imports `rice` composes `glossarist` and `relaton` transitively
====

**A conflict**

====
Two models that declare the same name differently conflict.

```text
use rice
use grain
```

====

<a id="notes-8"></a>
#### Notes


Resolution of a name is by type value: its first segment names the model, the
remaining segments walk the vocabulary of that model.

A conflict between two definitions of the same name is a diagnostic naming both
models. A document may disambiguate by prefixing the type value with the
namespace prefix.

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a type value by its first segment
   against the loaded models.
2. A conforming processor SHALL report a conflict between two definitions of
   the same name as a diagnostic.
3. A conforming processor SHALL preserve and report a type value that resolves
   to no class.

<a id="model-versioning-and-deprecation"></a>
### Model versioning and deprecation


<a id="purpose-9"></a>
#### Purpose


A model declares its version. A class, slot or function may state the version
at which it was introduced and the version at which it was deprecated.

<a id="syntax-9"></a>
#### Syntax


**A version and a deprecation**

====
A model declares its version in the LML `models` opener; a declaration may
carry the Selagraph model annotations `@since` and `@deprecated`.

```selm
lml "1.0"

models rice version "1.0" {
  @since: "1.0" <1>
  class Limit {
    attribute statement, String
  }

  @deprecated: "1.1", replacement: rice.limit <2>
  class LegacyLimit {
    attribute statement, String
  }
}
```

- **<1>** `Limit` was introduced in version `1.0`
- **<2>** A use of `LegacyLimit` is reported with its replacement
====

**A version requirement**

====
A document may state the version of a model it requires.

```text
use rice from "models/rice.selm" version: "1.0"
```

====

<a id="notes-9"></a>
#### Notes


The model version is the LML `version` declaration of the `models` block.
`@since` and `@deprecated` are Selagraph model annotations (Extension 1, *Model
annotations*). A deprecated declaration is not removed while a document in the
model register uses it. Removal is a major version change.

A model may declare versioned migration transforms between the versions of the
model (`from-version` and `to-version`); the migration chain from the version a
document was written against to a target version is applied in version order.
A version gap, a transform past the target, a cycle, or no versioned migration
is the diagnostic `SG-Model-006`.

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL report a use of a deprecated declaration with
   the replacement it names.
2. A conforming processor SHALL report a model version that does not satisfy a
   stated requirement.
3. A conforming processor SHALL parse and retain the `@since` and `@deprecated`
   annotations of a declaration, and SHALL report a malformed annotation as the
   diagnostic `SG-Model-004`.
4. A conforming processor SHALL apply the versioned migration transforms in
   version order, and SHALL report a version gap, a transform past the target,
   a cycle or no versioned migration as the diagnostic `SG-Model-006`.

<a id="schema-import"></a>
### Schema import


<a id="purpose-10"></a>
#### Purpose


A model may be derived from a schema that is not written in LML: XSD, RNG,
RNC, JSON Schema, EXPRESS or UML/XMI.

<a id="syntax-10"></a>
#### Syntax


**An imported schema**

====
A schema is imported as a model; its complex types become classes and its
elements and attributes become slots.

```text
use iso-standard from "schemas/iso-standard.xsd"
```

====

<a id="notes-10"></a>
#### Notes


A schema import produces the LML part of a model. The derived model may carry
a Selagraph model extension (a document profile, regions, annotations) added
by hand; the import itself creates the LML part only.

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming processor SHALL derive the LML part of a model from a schema
   of a supported schema language.
2. A conforming processor SHALL record information of the source schema that has
   no LML equivalent as a recorded note on the derived class.

<a id="canonical-lml-profiles-and-interchange"></a>
## Canonical LML profiles and interchange


A language-specific construct — a Selagraph document profile, a Primmel
requirement — is a canonical LML profile model in a reserved namespace, with a
profile manifest. This section states the model-layer rules: the profile
requirement of a document, the manifest and its capability negotiation, the
lossless preservation of a foreign profile and the canonical LML export.
Extension 12 is the normative statement of the profile contract.

<a id="the-profile-requirement"></a>
### The profile requirement


<a id="purpose-11"></a>
#### Purpose


A document declares the canonical LML profiles it requires in its preamble: a
profile requirement `require "<profile>/<version>"` and a `namespace`
declaration binding the profile's prefix to its URI.

<a id="syntax-11"></a>
#### Syntax


**A profile requirement**

====
The document requires the Selagraph profile and the Primmel profile.

```text
require "selm/1.0" <1>
require "primmel/1.0" <2>

namespace primmel {
  uri "urn:primmel:vocab:"
  prefix "primmel"
}
```

- **<1>** The Selagraph profile, version `1.0`
- **<2>** The Primmel profile, version `1.0`
====

<a id="notes-11"></a>
#### Notes


The requirement names a profile and the version requirement it admits: `1`
admits every `1.x` version, `1.0` every `1.0.x` version and `1.0.0` is exact.
The profile is resolved through the registry (Extension 1) before evaluation;
its profile model joins the document vocabulary and its classes become type
values.

A foreign profile is `SG-Profile-003` (its data is preserved losslessly and
its semantics are refused); a version requirement the profile does not satisfy
is `SG-Profile-002`; an invalid profile manifest is `SG-Profile-001`. A
`namespace` declaration that disagrees with the manifest is a proposed
diagnostic, not yet a shipped code (see the roadmap note in R3).

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming processor SHALL resolve every profile requirement and compose
   the profile model into the document vocabulary before evaluation.
2. A conforming processor SHALL report a foreign profile, an unsatisfied
   version requirement and an invalid manifest as `SG-Profile-003`,
   `SG-Profile-002` and `SG-Profile-001`.
3. A conforming processor SHALL NOT recognise a profile construct by a keyword
   of the parser.

<a id="the-profile-manifest"></a>
### The profile manifest


<a id="purpose-12"></a>
#### Purpose


A profile manifest is a canonical LML instance of `<prefix>::Profile`: the
class `Profile` in the profile's own namespace. It declares the profile's
name, version, namespace, URI, evaluator and capabilities.

<a id="syntax-12"></a>
#### Syntax


**The manifest of the Selagraph profile**

====
```lml
selm::Profile "selm" {
  name = "selm"

  version = "1.0"

  namespace = "selm"

  uri = "https://www.selagraph.org/ns/selm#"

  evaluator = "selagraph" <1>

  constructs = [
    "document", "node", "slot", "region", "profile", "template",
    "view", "rule", "assertion", "surface", "projection", "data",
    "security", "evaluation", "annotation"
  ] <2>
}
```

- **<1>** The processor that owns the profile's executable semantics
- **<2>** The capability names the profile declares
====

<a id="notes-12"></a>
#### Notes


The manifest is also the capability manifest: `constructs` is the complete list
of capability names the profile declares. A profile package with no valid
`Profile` instance, or a manifest missing or invalid a required member, is
`SG-Profile-001`.

`evaluator` is absent for a data-only profile. Where it names a processor that
is not this one, the profile is foreign: its data is preserved losslessly and
its executable semantics are delegated or refused.

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL read the manifest of every required profile
   and report a profile package with no valid manifest as `SG-Profile-001`.
2. A conforming processor SHALL read `constructs` as the complete list of
   capability names the profile declares.
3. A conforming processor SHALL preserve the manifest of a foreign profile
   without loss.

<a id="capability-negotiation"></a>
### Capability negotiation


<a id="purpose-13"></a>
#### Purpose


Capability negotiation compares the profile manifest a document requires with
the profiles a processor supports, its delegated capabilities and its refused
capabilities.

<a id="syntax-13"></a>
#### Syntax


**Capability negotiation**

====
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
A construct of a foreign profile is preserved and its executable semantics are
delegated to the external evaluator.

```text
{
type: primmel.conformance-test
id: ct-001 <1>
...
}
```

- **<1>** `SG-Profile-004`: the construct is preserved and delegated to the external evaluator
====

<a id="notes-13"></a>
#### Notes


Negotiation is data: its result names, for each required profile, the profile
version, the supported capabilities, the delegated capabilities and the refused
capabilities. A refused construct stays in the graph; the refusal concerns its
semantics, not its data.

Every capability of a processor's own profile is supported. A capability of a
foreign profile is either delegated to an evaluator adapter (Extension 12) or
refused.

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming processor SHALL report the capability negotiation of every
   required profile as a value.
2. A conforming processor SHALL support every capability it declares in its own
   profile manifest.
3. A conforming processor SHALL delegate or refuse every capability of a
   foreign profile and SHALL NOT report a capability it neither supports nor
   delegates as supported.

<a id="foreign-profile-preservation-and-delegation"></a>
### Foreign-profile preservation and delegation


<a id="purpose-14"></a>
#### Purpose


A processor that does not own a profile preserves its data losslessly, does
not reinterpret it, and delegates its executable semantics to an evaluator
adapter or refuses them with a diagnostic.

<a id="syntax-14"></a>
#### Syntax


**A foreign profile preserved**

====
A Selagraph processor preserves a Primmel requirement and its limit.

```text
{
type: primmel.requirement
id: req-001
statement: "The mass fraction of moisture shall not exceed 15 %."
limit { value: 15, unit: "%" }
}
```

====

**An evaluator adapter supplied as an option**

====
```text
evaluate(document, evaluators: ["primmel"]) <1>
```

- **<1>** The adapter delegates Primmel's executable semantics
====

<a id="notes-14"></a>
#### Notes


A processor preserves every declaration and value of a foreign profile — type
value, identifier, slots, localized values, references, namespace binding — and
re-emits it unchanged. It never renames the construct or flattens it into a
construct of its own.

The evaluator adapter is a pure function supplied as an evaluation option: it
reads the profile instances, the declared inputs and the options, and returns
instances of the profile's result classes. A result that is not an instance of
the requested profile class is refused (a proposed diagnostic, not yet a
shipped code — see the roadmap note in R3). Where no adapter is supplied, the
construct is preserved and reported as delegated with `SG-Profile-004`; an
unavailable evaluator is reported as `SG-Evaluator-001` (degraded, no verdict
fabricated). A processor SHALL NOT reimplement the semantics of a profile it
does not own.

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming processor SHALL preserve every declaration and value of a
   foreign profile through parse, check, evaluate, view and project.
2. A conforming processor SHALL NOT reinterpret a foreign profile construct as
   a construct of its own.
3. A conforming processor SHALL delegate or refuse the executable semantics of
   a foreign profile and SHALL NOT reimplement them.

<a id="canonical-lml-export-2"></a>
### Canonical LML export


<a id="purpose-15"></a>
#### Purpose


Canonical LML export materializes a model graph to canonical LML 1.0 bytes: a
deterministic projection with a fixed point and a loss report.

<a id="syntax-15"></a>
#### Syntax


**A canonical LML export**

====
```text
project(document, target: "lml") <1>
materialize(sample, to: "lml") <2>
```

- **<1>** The canonical LML export of the whole document
- **<2>** The canonical LML export of one instance
====

**An exported instance**

====
```lml
instance grain::Sample "sample-1" {
  id = "sample-1"
  mass = "2.5 µg"
}
```

====

<a id="notes-15"></a>
#### Notes


The export writes the `lml "1.0"` prologue, the `require` and namespace
declarations, the models the graph uses and the instances of the graph in
canonical order. Every class of every loaded model, including a class of a
profile model, materializes to canonical LML.

The export reaches a fixed point: export, import and export again yield the
same bytes, and import, export and import again yield the same graph. Source
spans, insignificant whitespace and non-documentation comments are not part of
the graph and are not exported; every declaration, value, localized value,
reference and documentation the graph carries is preserved. A loss is reported
as a projection loss; a round trip that does not reach the fixed point or an
export that drops a declaration is reported by the round-trip and loss reports
(proposed diagnostics, not yet shipped codes — see the roadmap note in R3).

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL provide canonical LML export through its LML
   interchange surface (`selagraph export`, the LML interchange API and the C
   ABI and wasm entry points) and SHALL produce deterministic canonical bytes;
   `project --target lml` keeps its legacy-compatible instance-text form.
2. A conforming processor SHALL reach the fixed point: export, import and
   export yield the same bytes.
3. A conforming processor SHALL report a loss in the export and SHALL report a
   round trip that does not reach the fixed point.

<a id="evaluation-2"></a>
## Evaluation


<a id="the-evaluator"></a>
### The evaluator


<a id="purpose-16"></a>
#### Purpose


The evaluator reads a document, its models, its inputs and its options, and
produces the model graph. Evaluation is a pure function of that quadruple.

<a id="syntax-16"></a>
#### Syntax


**The evaluation function**

====
The evaluator takes the document, the models, the inputs and the options and
returns the graph.

```text
evaluate(document, modules, inputs, options) -> graph <1>
```

- **<1>** The same four arguments produce the same graph
====

**A document that computes**

====
A document may declare expressions, bindings and assertions. They are evaluated
over the document's own model.

```text
use iso-standard

~~ Summary
type: iso-standard.section.clause

There are { count(sections[? type ~= "*.clause"]) } clauses in this document.

assert count(sections[? type ~= "*.section.scope"]) == 1
```

====

**The same document, the same result**

====
Evaluation is deterministic; the order in which the evaluator visits nodes does
not change the result.

```text
let total = count(sections[? type ~= "*.clause"])

~~ Summary
type: iso-standard.section.clause

There are { total } clauses.
```

====

<a id="notes-16"></a>
#### Notes


There is no mode and no switch: a document is read as one graph and its
expressions are evaluated where they occur. A document that declares no
expression evaluates trivially; a document that declares expressions is
computed by the same reader.

Evaluation does not mutate the document, the models or the options.

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming evaluator SHALL be a pure function of the document, the loaded
   models, the declared inputs and the options.
2. A conforming evaluator SHALL be deterministic and order-independent.
3. A conforming evaluator SHALL NOT mutate its arguments.

<a id="contexts-and-scoping"></a>
### Contexts and scoping


<a id="purpose-17"></a>
#### Purpose


An expression is evaluated in a context stack: an immutable stack of frames,
each naming the node in scope and the bindings visible there.

<a id="syntax-17"></a>
#### Syntax


**The context stack**

====
The frames of the stack are, from the outermost, the document, a module, a
section, a block and an annotation.

```text
document → module → section → block → annotation
```

====

**Name resolution**

====
A name resolves in the innermost frame that binds it; an outer binding is
visible in an inner frame.

```text
let total = 3

~~ Summary
type: iso-standard.section.clause

~~ Detail
type: iso-standard.section.clause

There are { total } clauses above. <1>
```

- **<1>** `total` resolves to the binding of the outer frame
====

**Shadowing**

====
A binding in an inner frame shadows an outer binding of the same name.

```text
let total = 3

{
let total = 4 <1>
type: note

This note sees { total }.
}
```

- **<1>** The inner binding shadows the outer one for this block
====

<a id="notes-17"></a>
#### Notes


The stack is immutable: evaluating an expression does not change the frame it
was evaluated in. A construct that introduces a binding pushes a frame, and the
frame is gone when the construct ends.

<a id="implementation-notes-17"></a>
#### Implementation notes


1. A conforming evaluator SHALL maintain the context stack of this document.
2. A conforming evaluator SHALL resolve a name in the innermost frame that binds
   it.
3. A conforming evaluator SHALL NOT mutate a frame during evaluation.

<a id="bindings-let-and-fn"></a>
### Bindings: let and fn


<a id="purpose-18"></a>
#### Purpose


`let` binds a name to the value of an expression for the rest of its block.
`fn` declares a document-local function.

<a id="syntax-18"></a>
#### Syntax


**A binding**

====
A binding is immutable and block-scoped.

```text
let limit = 15 % <1>

~~ Scope
type: iso-standard.section.scope

The limit is { limit }.
```

- **<1>** The binding is visible to the end of its block
====

**A function**

====
A function declares its parameters and its result type.

```text
fn clause-count(s: iso-standard.section) -> number { <1>
  count(s.sections[? type ~= "*.clause"])
}

~~ Summary
type: iso-standard.section.clause

This section has { clause-count(this) } clauses.
```

- **<1>** The parameter is typed by a model class
====

**A recursive function**

====
A function may call itself; the recursion is bounded by the depth budget.

```text
fn depth(s: iso-standard.section) -> number {
  if s.parent.type == "iso-standard.document" then 0 else depth(s.parent) + 1
}
```

====

<a id="notes-18"></a>
#### Notes


There is no assignment to a binding, no increment and no mutation of an outer
scope. A binding is evaluated once, in the frame of its introduction.

<a id="implementation-notes-18"></a>
#### Implementation notes


1. A conforming evaluator SHALL bind a name with `let` immutably and
   block-scoped.
2. A conforming evaluator SHALL evaluate a binding once, in the frame of its
   introduction.
3. A conforming evaluator SHALL check a call against the signature of the
   function.

<a id="iteration"></a>
### Iteration


<a id="purpose-19"></a>
#### Purpose


`for` evaluates its body for each element of a list; `repeat` evaluates its body
a number of times; `if` evaluates its body when a condition is true.

<a id="syntax-19"></a>
#### Syntax


**A for loop**

====
A `for` loop binds its variable to each element; a `where` clause filters the
elements.

```text
for s in sections[? type ~= "*.clause"] where s.obligation == "normative" {
  ~~ { s.title }
  type: iso-standard.section.clause
}
```

====

**A repeat loop**

====
A `repeat` loop runs a number of times; `as` binds the loop object.

```text
repeat 3 as i {
  {
  type: note

  This is repetition { i.index } of { i.length }.
  }
}
```

====

**An if block**

====
An `if` block runs when its condition is true.

```text
if count(sections) > 0 {
  {
  type: note

  The document has at least one section.
  }
}
```

====

**The loop object**

====
Every iteration has a loop object with `index`, `first`, `last` and `length`.

```text
for s in sections {
  {
  type: note

  Item { loop.index } of { loop.length }.
  }
}
```

====

**Loop modifiers**

====
A loop may be limited, offset or reversed.

```text
for s in sections limit: 3 { … }
for s in sections offset: 1 { … }
for s in sections reversed { … }
```

====

**A loop over a non-list**

====
A loop over a value that is not a list is a diagnostic.

```text
for s in this.title { … } <1>
```

- **<1>** A diagnostic: `title` is a string, not a list
====

<a id="notes-19"></a>
#### Notes


A `for` over an empty list produces nothing and is not an error.

<a id="implementation-notes-19"></a>
#### Implementation notes


1. A conforming evaluator SHALL evaluate `for`, `repeat` and `if` as this
   section specifies.
2. A conforming evaluator SHALL bind the loop object with `index`, `first`,
   `last` and `length`.
3. A conforming evaluator SHALL apply `limit`, `offset` and `reversed` before
   iteration.
4. A conforming evaluator SHALL report a loop over a non-list as a diagnostic.

<a id="rules-and-derivation"></a>
### Rules and derivation


<a id="purpose-20"></a>
#### Purpose


A rule derives content from a selection of nodes. The product of a rule is a
**derivation**, spliced into the graph at the position of the rule.

<a id="syntax-20"></a>
#### Syntax


**A rule**

====
A rule names itself, walks a selection and produces content.

```text
rule abbreviations {
  for s in sections[? type ~= "*.abbreviation"] { <1>
    term: s.term
    definition: s.definition
  }
}
```

- **<1>** The rule derives an entry for each abbreviation section
====

**A rule that derives sections**

====
A rule may derive whole sections.

```text
rule table-of-contents {
  for s in sections[? type ~= "*.clause"] {
    ~~ { s.title }
    type: iso-standard.section.clause
  }
}
```

====

**A recursive derivation**

====
A rule that derives from its own product is bounded by the depth budget.

```text
rule outline {
  for s in sections {
    {
    type: outline.entry
    title: s.title
    }

    rule outline
  }
}
```

====

<a id="notes-20"></a>
#### Notes


Rules are evaluated in the declaration order of the document. A derivation is
spliced as authored: it is parsed and typed as if written at the place of its
splice, and it is validated as authored content.

A rule cannot splice into a node that precedes it in the document.

<a id="implementation-notes-20"></a>
#### Implementation notes


1. A conforming evaluator SHALL evaluate rules in declaration order.
2. A conforming evaluator SHALL splice a derivation as authored content and
   validate it.
3. A conforming evaluator SHALL bound a recursive derivation by the depth
   budget.

<a id="assertions"></a>
### Assertions


<a id="purpose-21"></a>
#### Purpose


An assertion states a property the document must have. Assertions are evaluated
after the rules.

<a id="syntax-21"></a>
#### Syntax


**An assertion**

====
An assertion names a property of the document.

```text
assert count(sections[? type ~= "*.section.scope"]) == 1 <1>
assert count(terms) > 0
```

- **<1>** The scope is unique
====

**A failing assertion**

====
A false assertion is a diagnostic that names the assertion as written.

```text
assert count(sections) == 99 <1>
```

- **<1>** A diagnostic: the assertion is false
====

**A non-boolean assertion**

====
An assertion whose value is not a boolean is a diagnostic.

```text
assert sections <1>
```

- **<1>** A diagnostic: the value is a list, not a boolean
====

<a id="notes-21"></a>
#### Notes


An assertion is not a substitute for validation: a model constraint is enforced
whether or not the document asserts it.

<a id="implementation-notes-21"></a>
#### Implementation notes


1. A conforming evaluator SHALL evaluate assertions after the rules.
2. A conforming evaluator SHALL report a false assertion and a non-boolean
   assertion as diagnostics naming the assertion.

<a id="introspection"></a>
### Introspection


<a id="purpose-22"></a>
#### Purpose


A document can inspect itself and its vocabulary.

<a id="syntax-22"></a>
#### Syntax


**The axes and the introspection values**

====
The current node reports its path and its type; the vocabulary reports its
types and its modules.

```text
This clause is at { this.path } and is of type { this.type }. <1>
The loaded modules are { modules.loaded |> join(", ") }.
The available types are { types.available |> join(", ") }.
```

- **<1>** `this` and `self` are the current node
====

**Describing a type**

====
A type may be described: its class, slots, subtypes and functions.

```text
The slots of this type are { model.describe(this.type).slots |> join(", ") }.
Its subtypes are { model.describe(this.type).subtypes |> join(", ") }.
```

====

**References and back-references**

====
The references of a node and the nodes that reference it are available.

```text
This node is referenced by { backrefs(this) |> count } nodes.
```

====

<a id="notes-22"></a>
#### Notes


Introspection is read-only: it is a function of the vocabulary and the graph.

<a id="implementation-notes-22"></a>
#### Implementation notes


1. A conforming evaluator SHALL expose the introspection values of this
   section.
2. A conforming evaluator SHALL accept `this` and `self` as the current-node
   axis.

<a id="purity-determinism-and-budgets"></a>
### Purity, determinism and budgets


<a id="purpose-23"></a>
#### Purpose


Evaluation is pure and deterministic. A document declares the budgets the
evaluator enforces.

<a id="syntax-23"></a>
#### Syntax


**Purity**

====
Evaluation reads no clock, no file, no network and no random source; the values
a document needs from outside are its inputs.

```text
inputs {
  revision: "2026"
  reviewer: "alice"
}
```

====

**Budgets**

====
A document declares its budgets in `limits`.

```text
limits {
  steps: 100000
  iterations: 10000
  depth: 100
  output: 100000
}
```

====

**A budget exceeded**

====
A budget that is exceeded is a diagnostic naming the budget and the value
reached.

```text
limits {
  iterations: 2
}

repeat 5 {
  {
  type: note

  This loop exceeds its budget. <1>
  }
}
```

- **<1>** A diagnostic: the iteration budget is exceeded
====

<a id="notes-23"></a>
#### Notes


An evaluation over budget does not return a partial result silently.

<a id="implementation-notes-23"></a>
#### Implementation notes


1. A conforming evaluator SHALL NOT read the clock, the file system, the
   network or a random source.
2. A conforming evaluator SHALL enforce the declared budgets.
3. A conforming evaluator SHALL report an exceeded budget as a diagnostic.

<a id="caching-and-the-dependency-graph"></a>
### Caching and the dependency graph


<a id="purpose-24"></a>
#### Purpose


An evaluation result is cached under the tuple of the document, the models, the
inputs and the options. The dependencies of a result are visible before
evaluation.

<a id="syntax-24"></a>
#### Syntax


**The cache key**

====
A cached result is reused only when all four elements are equal.

```text
(document, modules, inputs, options)
```

====

**The dependency graph**

====
A result names what it depends on.

```text
depends-on(this) → [modules, inputs]
```

====

<a id="notes-24"></a>
#### Notes


The cache is an optimisation and has no observable effect on the result.

<a id="implementation-notes-24"></a>
#### Implementation notes


1. A conforming evaluator SHALL cache under the cache key of this section.
2. A conforming evaluator SHALL record the dependencies of a result.

<a id="templates-and-views"></a>
## Templates and views


<a id="the-template-declaration"></a>
### The template declaration


<a id="purpose-25"></a>
#### Purpose


A template is a typed model constructor. It takes typed parameters and content
and returns a node of a model type.

<a id="syntax-25"></a>
#### Syntax


**A template**

====
A template declares its parameters and its result type.

```text
template term-entry(c: glossarist.concept) -> iso-standard.term { <1>
  term: c.designation
  definition: c.definition
}
```

- **<1>** The parameter is typed by a model class
====

**A block parameter**

====
A template may take a block parameter whose value is the content supplied at
the call site.

```text
template callout(kind: string, body: content) -> iso-standard.admonition {
  kind: kind
  body: body
}
```

====

**A default parameter**

====
A parameter may declare a default value.

```text
template callout(kind: string, title: string = "") -> iso-standard.admonition {
  …
}
```

====

<a id="notes-25"></a>
#### Notes


A template is pure: it reads its parameters, the document and its vocabulary,
and produces model nodes.

<a id="implementation-notes-25"></a>
#### Implementation notes


1. A conforming processor SHALL read a template declaration with its
   parameters, its block parameter and its result type.
2. A conforming processor SHALL treat a template as a pure model constructor.

<a id="template-calls"></a>
### Template calls


<a id="purpose-26"></a>
#### Purpose


A template is called by an interpolation or an inline construct. A call may
supply a block parameter in a brace body.

<a id="syntax-26"></a>
#### Syntax


**A call**

====
The arguments of the call fill the parameters of the template.

```text
{ term-entry(#paddy) } <1>
```

- **<1>** The concept is passed to the template
====

**A call with a block parameter**

====
A brace body after the argument list supplies the block parameter.

```text
{ callout("warning") { Do not exceed the stated dose. } } <1>
```

- **<1>** The content in the braces is the block parameter
====

**A call as a value**

====
A call may stand wherever an expression stands.

```text
term: = term-entry(#paddy)
```

====

<a id="notes-26"></a>
#### Notes


The result of a call is a node of the declared type, or a list of such nodes.

<a id="implementation-notes-26"></a>
#### Implementation notes


1. A conforming processor SHALL evaluate a call and splice its result as
   authored content.
2. A conforming processor SHALL pass a brace body as the block parameter of the
   template.

<a id="views"></a>
### Views


<a id="purpose-27"></a>
#### Purpose


A view binds a type to its default projection.

<a id="syntax-27"></a>
#### Syntax


**A view**

====
A view names the projection that renders the type by default.

```text
view math.formula {
  show: mathml <1>
}
```

- **<1>** The formula is projected to MathML by default
====

**An explicit projection**

====
A projection may be asked for another projection of the type.

```text
{ type: math.formula, surface: asciimath, projection: svg | t_90 }
```

====

<a id="notes-27"></a>
#### Notes


A type with no view has no default projection; a projection that encounters a
node of such a type without an explicit projection is a diagnostic.

<a id="implementation-notes-27"></a>
#### Implementation notes


1. A conforming processor SHALL use the view of a type as its default
   projection.
2. A conforming processor SHALL allow an explicit projection to override the
   view.

<a id="type-checking-of-calls"></a>
### Type checking of calls


<a id="purpose-28"></a>
#### Purpose


A call is checked against the template declaration: the parameter types, the
block parameter, the named slots and the arity.

<a id="syntax-28"></a>
#### Syntax


**A wrong argument type**

====
A value of another type than the parameter requires is a diagnostic.

```text
template term-entry(t: glossarist.concept) -> iso-standard.term { … }

{ term-entry(42) } <1>
```

- **<1>** A diagnostic: the parameter requires a concept
====

**A wrong arity**

====
A call with a missing or surplus argument is a diagnostic.

```text
{ term-entry() } <1>
```

- **<1>** A diagnostic: the parameter is missing
====

**A named slot that does not exist**

====
A body declaration that names no slot of the result type is a diagnostic.

```text
{ callout("warning") { non-slot: value } } <1>
```

- **<1>** A diagnostic: `non-slot` is not a slot of the result type
====

<a id="notes-28"></a>
#### Notes


The check is structural: a subclass satisfies a parameter typed by its
superclass.

<a id="implementation-notes-28"></a>
#### Implementation notes


1. A conforming processor SHALL check every argument against its parameter
   type.
2. A conforming processor SHALL check the arity, the block parameter and the
   named slots of a call.
3. A conforming processor SHALL report a mismatch as a diagnostic.

<a id="recursion"></a>
### Recursion


<a id="purpose-29"></a>
#### Purpose


A template may call itself. The recursion is bounded by the depth budget.

<a id="syntax-29"></a>
#### Syntax


**A recursive template**

====
A template that walks a section and recurses on its children.

```text
template outline(s: iso-standard.section) -> iso-standard.outline {
  title: s.title

  for child in s.sections {
    { outline(child) } <1>
  }
}
```

- **<1>** One recursion per child
====

**An unbounded recursion**

====
A recursion that passes the depth budget is a diagnostic.

```text
template loop(x) -> demo.node {
  { loop(x) } <1>
}
```

- **<1>** A diagnostic: the depth budget is exceeded
====

<a id="implementation-notes-29"></a>
#### Implementation notes


1. A conforming processor SHALL bound template recursion by the depth budget.
2. A conforming processor SHALL report a bound exceeded as a diagnostic.

<a id="validation-and-diagnostics"></a>
## Validation and diagnostics


<a id="validation-constraints"></a>
### Validation constraints


<a id="purpose-30"></a>
#### Purpose


Validation checks a document against its models: a required slot, a
cardinality, a type, a permitted value, a pattern and a reference.

<a id="syntax-30"></a>
#### Syntax


**A missing required slot**

====
A required slot that the node does not fill is reported.

```text
{
type: rice.sample
id: sample-1

The mass is not given. <1>
}
```

- **<1>** A diagnostic: `mass` is required
====

**A wrong type**

====
A value of another type than its slot requires is reported.

```text
{
type: rice.sample
mass: "heavy" <1>
}
```

- **<1>** A diagnostic: `mass` requires a quantity
====

**A value outside the enum**

====
A value outside the enum of its slot is reported.

```text
{
type: requirement
obligation: shall <1>

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** A diagnostic: `shall` is not an obligation
====

**An invalid reference**

====
A reference that resolves to no node is reported.

```text
See { xref(#no-such-anchor) }. <1>
```

- **<1>** A diagnostic: unresolved reference target
====

<a id="notes-29"></a>
#### Notes


Validation happens after evaluation and before any projection. A node produced
by a rule or a template is validated as an authored node.

A value that fails validation is preserved as authored; no diagnostic removes
content.

<a id="implementation-notes-30"></a>
#### Implementation notes


1. A conforming validator SHALL check the required slots, the cardinalities, the
   types, the permitted values, the patterns and the references of every node.
2. A conforming validator SHALL preserve a value that fails validation.
3. A conforming validator SHALL report every diagnostic of the document in one
   pass.

<a id="diagnostics"></a>
### Diagnostics


<a id="purpose-31"></a>
#### Purpose


A diagnostic reports a violation: a code, a path, a slot, a value, a constraint,
a message and a suggestion.

<a id="syntax-31"></a>
#### Syntax


**A diagnostic**

====
The fields of a diagnostic.

```text
{
  code: SG-Type-001
  path: document.clause[7].requirement[2].obligation
  slot: obligation
  value: shall
  constraint: iso-standard.requirement.obligation: enum(normative, informative)
  message: The value "shall" is not an obligation of iso-standard.requirement.
  suggestion: Use "normative" or "informative".
}
```

====

**The code families**

====
The prefix of a code names its family.

| Prefix | Family |
| --- | --- |
| `SG-Lex` | a lexical or syntactic error |
| `SG-Type` | a type or constraint error |
| `SG-Ref` | an unresolved reference |
| `SG-Unresolved` | an unresolved name, unit, module or scheme |
| `SG-Eval` | an evaluation error, including a budget exceeded |
| `SG-Surface` | a surface or data error |
| `SG-IO` | a missing file or resource |

====

<a id="notes-30"></a>
#### Notes


A code is stable: it names a kind of diagnostic across releases and is never
reused for another kind.

<a id="implementation-notes-31"></a>
#### Implementation notes


1. A conforming validator SHALL give every diagnostic a stable code, a path, a
   slot, a value and a constraint.
2. A conforming validator SHALL include a suggestion where a candidate exists.

<a id="normalizations"></a>
### Normalizations


<a id="purpose-32"></a>
#### Purpose


A normalization transforms a graph into a canonical form without changing its
meaning.

<a id="syntax-32"></a>
#### Syntax


**The normalizations**

====
The normalizations a processor may apply.

| Normalization | Effect |
| --- | --- |
| paragraph reflow | adjacent lines of a paragraph are joined |
| metadata nesting | a dotted key is nested into the group it addresses |
| constructor to field form | a term written as a constructor is written as fields |
| derived to authored | derived content is recorded as authored at its splice |

====

**A normalization in practice**

====
The dotted and the group forms are normalized to one group.

```text
identifier.docnumber: 17301

identifier {
  docnumber: 17301
}
```

====

<a id="notes-31"></a>
#### Notes


A normalization is never lossy: a run that cannot be normalized without losing
content is left as authored and reported.

The formatter writes the canonical text form of a document. Its guarantees are
that formatting is idempotent, that formatting does not change the meaning of
the document, and that formatting does not change the diagnostics of the
document.

<a id="implementation-notes-32"></a>
#### Implementation notes


1. A conforming processor MAY apply the normalizations of this section.
2. A conforming processor SHALL report every normalization it applies.
3. A conforming processor SHALL NOT apply a lossy normalization.
4. A conforming formatter SHALL be idempotent: formatting a formatted document
   changes nothing.
5. A conforming formatter SHALL preserve the graph: the formatted document
   parses to the same graph as its source.
6. A conforming formatter SHALL preserve the diagnostics: the formatted
   document produces the same diagnostics as its source.

<a id="limits"></a>
### Limits


<a id="purpose-33"></a>
#### Purpose


Every implementation states its limits, and a document states its evaluation
budgets.

<a id="syntax-33"></a>
#### Syntax


**Implementation limits**

====
An implementation states its limits as limits, not as constraints of the
language.

```text
limits {
  implementation {
    depth: 64
    declaration-length: 4096
    anchors: 100000
  }
}
```

====

**Evaluation budgets**

====
A document declares its evaluation budgets.

```text
limits {
  steps: 100000
  iterations: 10000
  depth: 100
  output: 100000
}
```

====

<a id="notes-32"></a>
#### Notes


A limit is a property of the implementation, reported and configurable; a
budget is a property of the document.

<a id="implementation-notes-33"></a>
#### Implementation notes


1. A conforming processor SHALL state its implementation limits.
2. A conforming processor SHALL report an exceeded evaluation budget as a
   diagnostic.

<a id="round-trip"></a>
### Round trip


<a id="purpose-34"></a>
#### Purpose


A round trip compares a graph with the graph produced by writing the first graph
in a surface and parsing the result.

<a id="syntax-34"></a>
#### Syntax


**A round trip**

====
Parse, render, parse again; the two graphs are equal.

```text
parse(text) → graph
render(graph) → text
parse(text) → graph
```

====

**A loss report**

====
A round trip that is not equal produces a loss report naming every difference.

```text
loss-report: [document.clause[7].title]
```

====

<a id="notes-33"></a>
#### Notes


Graph equality compares nodes, types, slots, values, content and edges.
Semantic equivalence is not graph equality: a normalized graph is semantically
equivalent to its authored graph and is not equal to it.

<a id="implementation-notes-34"></a>
#### Implementation notes


1. A conforming processor SHALL compare a round trip by graph equality.
2. A conforming processor SHALL distinguish graph equality from semantic
   equivalence.
3. A conforming processor SHALL produce a loss report naming every difference.
<a id="static-checking"></a>
### Static checking


<a id="purpose-35"></a>
#### Purpose


A conforming evaluator checks an expression and a template call against the
types of the resolved vocabulary before it evaluates them: an unknown slot, an
operand of the wrong type or a `match` that is not exhaustive is reported
without evaluation.

<a id="syntax-35"></a>
#### Syntax


**A static check**

====
The expression names a slot of the class the path selects.

```text
sections.name <1>
```

- **<1>** A diagnostic: a section has no slot `name`
====

**An exhaustive match**

====
A `match` over a closed enumeration covers every member or an `else`.

```text
match kind {
  "clause" -> 1
  "annex" -> 2
  else -> 3
}
```

====

<a id="notes-34"></a>
#### Notes


A static check needs the resolved vocabulary. Where a type is not known (an
unresolved value, Extension 6), the check is deferred to evaluation and
reported there.

<a id="implementation-notes-35"></a>
#### Implementation notes


1. A conforming evaluator SHALL check the slot names, operand types and
   argument types of an expression against the resolved vocabulary before
   evaluation.
2. A conforming evaluator SHALL report a non-exhaustive `match` over a closed
   type as a diagnostic.
3. A conforming evaluator SHALL defer a check on an unresolved value to
   evaluation.

<a id="incremental-and-streaming-evaluation"></a>
### Incremental and streaming evaluation


<a id="purpose-36"></a>
#### Purpose


Evaluation is incremental: a change to a node re-evaluates the nodes that
depend on it and no others. Evaluation is streaming: a projection may consume
nodes as they are produced.

<a id="syntax-36"></a>
#### Syntax


**The cache key**

====
The cache key of a node is the tuple of its evaluation inputs.

```text
key: (document, modules, inputs, options, path) <1>
```

- **<1>** A change of any element of the tuple invalidates the node and its dependents
====

**Streaming**

====
A projection consumes the nodes of a stream in graph order.

```text
project(stream(graph), target: html)
```

====

<a id="notes-35"></a>
#### Notes


An incremental evaluation preserves the result of a full evaluation: the same
node, the same value, the same diagnostics. A streaming evaluation preserves
graph order; it changes when each node is produced, not the result.

<a id="implementation-notes-36"></a>
#### Implementation notes


1. A conforming evaluator SHALL cache a node under the tuple of its inputs and
   SHALL re-evaluate a node whose input tuple changed.
2. A conforming evaluator SHALL preserve the result of a full evaluation under
   incremental evaluation.
3. A conforming streaming evaluator SHALL emit nodes in graph order.

<a id="canonical-serialization-of-the-graph"></a>
### Canonical serialization of the graph


<a id="purpose-37"></a>
#### Purpose


A graph has a canonical serialization: the deterministic form used for hashing,
signing, diffing and comparing two graphs.

<a id="syntax-37"></a>
#### Syntax


**Canonical form**

====
The canonical serialization fixes the order of nodes, slots and values.

```text
canonical(graph) -> bytes
```

====

**Two authored orders, one canonical form**

====
The canonical serialization follows the declaration of the class, not the order
in which the document wrote its slots: two documents that fill the same slots
serialize to the same bytes.

```text
~~ Scope
type: demo.sample
second: b
first: a
```

====

<a id="notes-36"></a>
#### Notes


The canonical form is compact UTF-8: it carries no insignificant whitespace,
and a map is ordered by key. A node is serialized by its type; its identifier
and its locale where present; its slots in the order of the class declaration,
the remaining slots by name after them; and its content in graph order.

A value is encoded as in the JSON projection (Extension 3): a text as a JSON
string, a number as a JSON number, a quantity as its rendered text, a boolean
as a JSON boolean, nil as `null`, a localized value as an object of locale to
text, a list as an array, a map as an object, a reference as `#id`, an
expression as `= expr` and a nested node as a node object.

Two graphs that are equal serialize to the same bytes, whatever order their
documents were authored in. The canonical serialization is the input to
hashing and signing and the comparison behind diffing.

<a id="implementation-notes-37"></a>
#### Implementation notes


1. A conforming processor SHALL serialize a graph deterministically: equal
   graphs produce equal bytes.
2. A conforming processor SHALL write the canonical serialization compact, in
   UTF-8, with maps ordered by key and the slots of a node in the order of the
   class declaration.
3. A conforming processor SHALL use the canonical serialization for hashing,
   signing, diffing and comparing graphs.

<a id="machine-readable-model-descriptions"></a>
### Machine-readable model descriptions


<a id="purpose-38"></a>
#### Purpose


`model.describe(<type>)` and `types.available` answer in a machine-readable
form: a description of a class that an editor, a tool schema or an agent can
read.

<a id="syntax-38"></a>
#### Syntax


**A description of a class**

====
```text
model.describe(iso-standard.section.scope)
```

====

**A description value**

====
The value carries the class, its slots with their details, its mappings and
its subtypes.

```text
{
type: iso-standard.section.scope
class: Scope
model: iso-standard
abstract: false
slots: [title, id, blocks]
slot-details: {
  title: { type: String, required: false, collection: false }
  id: { type: String, required: false, collection: false }
  blocks: { type: Block, required: false, collection: true }
}
mappings: [
  { format: json, slot: title, wire: title }
]
subtypes: [iso-standard.section.scope.note]
}
```

====

**The schema projection**

====
The description projects to a JSON Schema of the class.

```text
project(model.describe(iso-standard.section.scope), target: json-schema) <1>
```

- **<1>** The JSON Schema of the class: its slots, their types and their constraints
====

<a id="notes-37"></a>
#### Notes


The description is a map. Where the vocabulary knows the class, it carries
`type`, the type value; `class`, the class name; `model`, the module; and
`abstract`, whether the class is abstract. It carries `slots`, the slot names;
`slot-details`, a map from each slot name to its `type`, `required`,
`collection`, `values`, `pattern` and `default`; `mappings`, the wire mappings
of the class, each with `format`, `slot` and `wire`; and `subtypes`, the type
values below the type. A member the class does not declare is absent.

The description is a pure projection of the resolved vocabulary: the same
vocabulary produces the same description.

<a id="implementation-notes-38"></a>
#### Implementation notes


1. A conforming processor SHALL expose the class description as a value and
   SHALL project it to a JSON Schema.
2. A conforming processor SHALL derive the description from the resolved
   vocabulary of the document.
3. A conforming processor SHALL answer `project(desc, target: json-schema)` —
   or `target: "json-schema"` — with the JSON Schema (draft 2020-12) of the
   class: `type: object`, `title` the type value, `properties` one entry per
   slot whose `type` maps String to `string`, Integer to `integer`, Number to
   `number`, Boolean to `boolean` and any other named type to `string`, a
   collection as an `array` with its `items`, `values` as `enum`, a `pattern`
   and a `default` where the slot declares them, and `required` the names of
   the required slots.
4. A conforming processor SHALL report a description projected to a target
   other than `json-schema` as `SG-Unresolved-006`.


<a id="conformance-2"></a>
## Conformance


A conforming Selagraph processor SHALL:

- resolve every type value and slot name against one resolved vocabulary;
- evaluate a document as a pure function of the document, the loaded models,
  the declared inputs and the options;
- maintain the context stack, lexical scoping and name resolution of this
  document;
- implement `let`, `fn`, `for`, `repeat`, `if`, the loop object and the loop
  modifiers;
- evaluate rules in declaration order and splice their derivations as authored
  content;
- evaluate assertions after the rules;
- expose the introspection values of this document;
- enforce the declared budgets and report an exceeded budget as a diagnostic;
- check a template call against the parameter types, block parameter, named
  slots and arity of the template;
- resolve the view of a type and use its projection as the default projection of
  the type;
- resolve every profile requirement and profile manifest, negotiate the
  capabilities of the required profiles, preserve a foreign profile without
  loss and delegate or refuse its executable semantics (Extension 12);
- export the graph to canonical LML to the fixed point;
- validate every node against its class and report every diagnostic with a
  code, a path, a slot, a value and a constraint.

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 4** Selagraph Extension 4, Templates and views
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **Extension 6** Selagraph Extension 6, Types and values
- **Extension 9** Selagraph Extension 9, Domain models
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
