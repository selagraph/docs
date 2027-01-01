<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-model/document.adoc · Extension 1 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-model/ -->

# Selagraph Extension 1: Model import and vocabulary

**Extension 1** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-model/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-model/document.adoc)

**Foreword**

This document is the first of the Selagraph Extension documents. It specifies
the vocabulary extension point: how a model declares the types a document may
use, how a document imports it, and how the document profile adapts a model
to the needs of a document.

<a id="introduction"></a>
## Introduction


The vocabulary of Selagraph is data. A model is written in a model file with
the suffix `.selm`: the LutaML Model Language (LML) part declares classes,
slots, constraints, instances and mappings, and the Selagraph model extension
adds the document profile, regions, documentation comments and annotations.
The document profile is the Metanorma flavour document scheme — the model that
determines what a Metanorma document can or cannot contain. A document imports
the models it uses and types its nodes by value from their vocabulary.

This document specifies that extension point in full: what a model may declare,
how it is imported and resolved, and how a new vocabulary is authored, tested
and versioned.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- states the extension contract: what a model may add and what it may not
  change;
- specifies the model file: the LutaML LML part of a `.selm` file and the
  boundary with a plain `.lml` schema;
- specifies the declaration of a model: namespace, classes, slots,
  constraints, instances, mappings and transforms;
- specifies the Selagraph model extension: the document profile (`profile`
  blocks), `region` blocks, documentation comments and annotations;
- specifies the document profile: role, content model, region, function
  declarations, surface and projection declarations, configuration, metadata
  and shorthand;
- specifies model import, resolution, conflicts and versioning;
- specifies canonical LML profiles and external model libraries: the `selm:`
  profile model, the Primmel profile embedded as an external model library and
  profile requirements (Extension 12);
- gives a worked example of a model authored from scratch;
- specifies the testing and conformance of a model.

<a id="conformance"></a>
### Conformance


A Selagraph model is a Selagraph model file (`.selm`): a LutaML LML model (the
LML part) plus, where present, the Selagraph model extension of this document —
the document profile (`profile` blocks), `region` blocks, documentation comments
and annotations. A plain LutaML LML schema (`.lml`) is imported unchanged and
SHALL NOT carry a Selagraph model-extension declaration; a `.lml` file that
carries one is the diagnostic `SG-Model-004`.

A conforming processor SHALL read the LML part of a `.selm` file through the
LutaML LML parser and the Selagraph model extension with its own typed parser.
It SHALL parse and retain every declaration of the extension in a typed AST and
SHALL NOT silently drop a declaration it does not interpret: a malformed
extension declaration is `SG-Model-004`, and an unknown member of a `profile`
block or of a profile class block is `SG-Model-005`.

A conforming processor SHALL resolve every type value and slot name against one
resolved vocabulary, and SHALL NOT recognise a type value by a keyword of the
parser.

A conforming processor SHALL preserve and report a type value, slot or
constraint that cannot be resolved.

<a id="how-to-read-this-document"></a>
### How to read this document


Each construct is presented in four subsections: Purpose, Syntax, Notes and
Implementation notes.

<a id="normative-references"></a>
## Normative references


<a id="normative-references-2"></a>
## Normative references


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 4** Selagraph Extension 4, Templates and views
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="model"></a>
### model


A vocabulary declared in a model file: the LutaML LML part (classes, attributes,
constraints, instances and mappings) and, where present, the Selagraph model
extension (the document profile, regions, documentation comments and
annotations).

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
comments and `@since` / `@deprecated` annotations. LutaML LML does not define
them; a `.lml` file carries none of them.

<a id="vocabulary"></a>
### vocabulary


The set of types, slots, functions, regions and declarations that a set of
models makes available to a document.

<a id="document-profile"></a>
### document profile


The Metanorma flavour document scheme: the model that determines what a
Metanorma document can or cannot contain. It is declared in `profile` blocks of
a `.selm` model file, processed at the Selagraph/Ceradoc layer, and consumed
within Metanorma. It is a Selagraph model-layer extension, not part of LutaML
LML; it declares role, content model, function declarations, surface and
projection declarations, configuration, metadata and shorthand, with titles
delegated to regions.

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

<a id="mapping"></a>
### mapping


A wire shape for a class: a binding of a slot to the name it takes on the
wire.

<a id="transform"></a>
### transform


A declared transformation between two models.

<a id="model-register"></a>
### model register


The catalogue of models, their versions and their status.

<a id="canonical-lml-profile"></a>
### canonical LML profile


A versioned canonical LML model package in a reserved namespace that carries the
constructs a language adds to canonical LML, with a profile manifest. Selagraph's
profile is `selm:` in `https://www.selagraph.org/ns/selm#`; the Primmel
profile is `primmel:` in `urn:primmel:vocab:` (Extension 12).

<a id="profile-manifest"></a>
### profile manifest


An instance of `<prefix>::Profile` declaring the profile's name, version,
namespace, URI, evaluator and capabilities. The manifest is the capability
manifest of the profile.

<a id="external-model-library"></a>
### external model library


A canonical LML model library a document or model imports as a model, such as
Relaton, glossarist or the Primmel profile. It is resolved through the registry
and treated as any imported model.

<a id="the-extension-contract"></a>
## The extension contract


<a id="what-an-extension-may-add"></a>
### What an extension may add


<a id="purpose"></a>
#### Purpose


A model may add types, slots, constraints, instances, mappings, transforms,
functions, regions, surfaces, projections, configuration options, metadata
slots and shorthands. Every addition is data.

<a id="syntax"></a>
#### Syntax


**Additions in a model**

====
A model declares its classes in its LutaML LML part, its function in its
document profile and its region in a `region` block.

```selm
lml "1.0"

namespace rice {
  uri "https://example.org/ns/rice#"
  prefix "rice"
}

models rice {
  class Sample {
    id: string
    mass: quantity
  }
}

region rice.scope.title {
  title: { en: "Scope" }
}

profile rice {
  fn rice.fn.percent(m: quantity) -> quantity {
    convert(m * 100, to: "%")
  }
}
```

====

**Additions in a document**

====
A document may declare a local shorthand, a local prefix and a local view.

```text
use rice

prefixes {
  r: rice
}

view rice.sample {
  show: sample-card
}
```

====

<a id="notes"></a>
#### Notes


Every addition is a declaration of data. No addition changes the grammar.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read every addition a model declares.
2. A conforming processor SHALL NOT require a grammar change for any addition.

<a id="what-an-extension-may-not-change"></a>
### What an extension may not change


<a id="purpose-2"></a>
#### Purpose


An extension may not change the syntax of the language, the meaning of a
value, or the conformance of a reader.

<a id="syntax-2"></a>
#### Syntax


**A change that is not an extension**

====
A model cannot add a keyword to the parser: a type value is resolved by the
vocabulary, never by a new word of the grammar.

```text
{
type: rice.sample <1>
id: sample-1
}
```

- **<1>** The parser reads a type value; the vocabulary resolves `rice.sample`
====

**A change to a value meaning**

====
A model cannot change the meaning of a quantity, a date or a reference.

```text
mass: 2.5 µg <1>
revdate: 2016-05-01
```

- **<1>** The quantity is a value of the units model; a model cannot redefine it
====

<a id="notes-2"></a>
#### Notes


An extension that needs a new syntax is a change to the language, not an
extension of a vocabulary.

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL NOT let a model change the syntax of the
   language.
2. A conforming processor SHALL NOT let a model change the meaning of a value
   kind.

<a id="declaring-a-model"></a>
## Declaring a model


<a id="the-model-file"></a>
### The model file


<a id="purpose-3"></a>
#### Purpose


A model is written in a model file with the suffix `.selm`. The file holds the
LutaML LML part of the model — the optional `lml "1.0"` prologue, the namespace
declaration and the `models` block with its classes and enums — followed,
where present, by the Selagraph model extension. A plain LutaML LML schema is a
file with the suffix `.lml`: the LML part alone, imported unchanged.

<a id="syntax-3"></a>
#### Syntax


**A model file**

====
The file opens with the optional LML prologue, declares the namespace of the
model and opens the `models` block with its classes and enums.

```selm
lml "1.0"

namespace rice { <1>
  uri "https://example.org/ns/rice#"
  prefix "rice"
}

models rice { <2>
  class Sample {
    id: string
  }
}
```

- **<1>** The namespace of the model, in canonical LML block form
- **<2>** The `models` block declares the classes and enums of the model
====

**A model file with the Selagraph model extension**

====
The Selagraph model extension follows the LML part: `region` blocks, `profile`
blocks (the document profile), documentation comments and annotations.

```selm
lml "1.0"

namespace rice {
  uri "https://example.org/ns/rice#"
  prefix "rice"
}

models rice {
  /// A sample of rice. <1>
  class Sample {
    id: string
  }
}

region rice.scope.title {
  title: { en: "Scope" }
}

profile rice { <2>
  class Scope {
    role: section
    content: {
      requires: title
      title: region(rice.scope.title)
    }
  }
}
```

- **<1>** A `///` documentation comment
- **<2>** The document profile of the model
====

**A plain LML schema**

====
A file with the suffix `.lml` holds the LML part alone; it carries no Selagraph
model-extension declaration.

```lml
lml "1.0"

namespace units {
  uri "https://www.selagraph.org/ns/units#"
  prefix "units"
}

models Units {
  class Quantity {
    attribute value, Number { cardinality 1 }
    attribute unit, Unit { cardinality 1 }
  }
}
```

====

<a id="notes-3"></a>
#### Notes


The LML part of a `.selm` file is canonical LutaML LML: the optional
`lml "1.0"` prologue; the namespace declaration in canonical form only — the
block form `namespace Name { uri "..." prefix "..." }` or the canonical inline
form `namespace Name "..." prefix "..."`; and a `models Name [version "..."]
{ ... }` block holding the classes and enums.

The namespace gives the model its base IRI; every class and slot gets an IRI
under it unless it declares its own.

The Selagraph model extension follows the LML part of a `.selm` file: `profile`
blocks (the document profile), `region` blocks, `///` documentation comments
and `@since` / `@deprecated` annotations (**The Selagraph model extension**).
These are Selagraph-owned declarations and not part of LutaML LML.

A `.lml` file is the LML part alone: a plain LutaML LML schema, imported
unchanged. A Selagraph model-extension declaration in a `.lml` file is the
diagnostic `SG-Model-004`.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL read the LML part of a `.selm` file through the
   LutaML LML parser and the Selagraph model extension through its own typed
   parser.
2. A conforming processor SHALL read a model from a file with the `.selm`
   suffix, and SHALL read a `.lml` file as a plain LutaML LML schema.
3. A conforming processor SHALL report a Selagraph model-extension declaration
   in a `.lml` file, or a malformed extension declaration, as the diagnostic
   `SG-Model-004`, and SHALL NOT drop it silently.
4. A conforming processor SHALL read the namespace and prefix of a model.

<a id="the-selagraph-model-extension"></a>
### The Selagraph model extension


<a id="purpose-4"></a>
#### Purpose


A Selagraph model file is the LutaML LML model plus, where present, the
Selagraph model extension. Selagraph owns the extension; LutaML LML does not
define it. The extension declares the document profile (`profile` blocks),
regions (`region` blocks), model documentation comments (`///`) and model
annotations (`@since`, `@deprecated`).

<a id="syntax-4"></a>
#### Syntax


**The extension declarations of a model file**

====
A model file carries documentation comments and annotations before its
declarations, a `region` block and a `profile` block after its LML part.

```selm
lml "1.0"

namespace rice {
  uri "https://example.org/ns/rice#"
  prefix "rice"
}

models rice {
  /// A sample of rice. <1>
  class Sample {
    /// The mass of the sample.
    @since: "1.0"
    attribute mass, Quantity
  }

  @deprecated: "1.1", replacement: rice.sample <2>
  class LegacySample {
    attribute mass, Quantity
  }
}

region rice.limit.title { <3>
  title: {
    en: "Limit"
    fr: "Limite"
  }
}

profile rice { <4>
  class Limit {
    role: section
    content: {
      title: region(rice.limit.title)
    }
  }
}
```

- **<1>** A `///` documentation comment
- **<2>** A model annotation (`@deprecated`) before a declaration
- **<3>** A `region` block
- **<4>** A `profile` block — the document profile
====

<a id="notes-4"></a>
#### Notes


The extension is read by a Selagraph parser separate from the LutaML LML
parser: the LML part of the file is parsed as LutaML LML, and the extension
declarations are parsed and retained as the typed declarations of this section.
The extension adds no syntax to the LML part and changes no LML declaration.

The extension constructs are the `profile` block (**The profile block**), the
`region` block (**Region**), the `///` documentation comment (*Model documentation
comments*) and the `@since` and `@deprecated` annotations (**Model annotations**).

The model extension is the native surface of the Selagraph canonical LML profile
`selm:` (Extension 12, **The Selagraph profile model**): each extension declaration
is an instance of its `selm:` profile class in canonical LML form, and the two
forms parse to the same model graph. A `.selm` model file that carries the
extension requires the `selm` profile (`require "selm/1.0"`).

A `.lml` file is the LML part alone and SHALL NOT carry any of these
declarations; a `.lml` file that carries one is `SG-Model-004`.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL parse the Selagraph model extension of a
   `.selm` file with a parser separate from the LutaML LML parser, and SHALL
   retain every extension declaration in a typed AST.
2. A conforming processor SHALL NOT silently drop an extension declaration it
   cannot interpret.
3. A conforming processor SHALL report a malformed extension declaration as the
   diagnostic `SG-Model-004`.
4. A conforming processor SHALL report an unknown member of a `profile` block
   or profile class block as the diagnostic `SG-Model-005`.

<a id="model-documentation-comments"></a>
### Model documentation comments


<a id="purpose-5"></a>
#### Purpose


A `///` line documents the model declaration that follows it. Documentation
comments are a Selagraph model-layer extension; LutaML LML has no
documentation-comment syntax for model declarations.

<a id="syntax-5"></a>
#### Syntax


**A documentation comment**

====
One or more `///` lines immediately before a declaration document it.

```selm
models rice {
  /// A sample of rice. <1>
  /// The mass is measured in micrograms.
  class Sample {
    /// The mass of the sample.
    attribute mass, Quantity
  }
}
```

- **<1>** The documentation of the class `Sample`
====

<a id="notes-5"></a>
#### Notes


A documentation comment is one or more consecutive lines beginning with `///`
placed immediately before a class, enum, enum value, attribute or other model
declaration. The comment attaches to the declaration that follows it; its lines
are joined into one text with newlines. A plain `//` comment is an LML comment
and is not documentation.

A `///` comment that precedes no declaration is malformed (`SG-Model-004`).

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL attach each `///` comment to the declaration
   that follows it and SHALL retain its text.
2. A conforming processor SHALL report a `///` comment that precedes no
   declaration as the diagnostic `SG-Model-004`.

<a id="model-annotations"></a>
### Model annotations


<a id="purpose-6"></a>
#### Purpose


An annotation states the version at which a declaration was introduced
(`@since`) or deprecated (`@deprecated`), with the replacement to use instead.
Annotations are a Selagraph model-layer extension; LutaML LML has no annotation
syntax on model declarations.

<a id="syntax-6"></a>
#### Syntax


**Introduction and deprecation**

====
An annotation is a line beginning with `@` placed immediately before the
declaration it annotates.

```selm
models rice {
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
- **<2>** `LegacyLimit` was deprecated in version `1.1`; use `rice.limit`
====

<a id="notes-6"></a>
#### Notes


An annotation is `@since: "<version>"` or `@deprecated: "<version>",
replacement: <type>`; the `replacement` is optional and names the declaration
to use instead. An annotation may precede a class, slot, enum, enum value or
function declaration, and a declaration may carry several annotations.

An annotation that precedes no declaration, or whose form is not one of these,
is malformed (`SG-Model-004`).

The version of a model itself is the LML declaration of the `models` block:
`models Name version "<version>" { ... }`.

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL parse and retain the `@since` and `@deprecated`
   annotations of the declaration they precede.
2. A conforming processor SHALL report a malformed annotation, or an annotation
   that precedes no declaration, as the diagnostic `SG-Model-004`.
3. A conforming processor SHALL report a use of a declaration with a
   `@deprecated` annotation as the diagnostic `SG-Type-013`, naming the
   replacement when one is given.

<a id="classes-and-slots"></a>
### Classes and slots


<a id="purpose-7"></a>
#### Purpose


A class declares the slots of a node. A slot is typed by a value type or by
another class.

<a id="syntax-7"></a>
#### Syntax


**Classes and slots**

====
A class declares its slots with their types and cardinalities.

```lml
class Requirement {
  obligation: Obligation <1>
  statement: string
  verification: Verification <2>
  notes: string [0..*] <3>
}
```

- **<1>** A slot typed by an enum
- **<2>** A slot typed by a class
- **<3>** A collection slot
====

**Inheritance**

====
A subclass inherits the slots of its superclass.

```lml
class Grain {
  variety: string
  length: quantity
}

class MilledGrain < Grain {
  degree-of-milling: quantity
}
```

====

**An abstract class**

====
An abstract class is not instantiated.

```lml
abstract class Section {
  id: string
  title: string
}
```

====

<a id="notes-7"></a>
#### Notes


A subclass satisfies a slot typed by its superclass.

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL read the slots of a class, including inherited
   slots.
2. A conforming processor SHALL accept a subclass where a slot requires its
   superclass.

<a id="constraints"></a>
### Constraints


<a id="purpose-8"></a>
#### Purpose


A slot may constrain its values with an enum, a closed set of values, a
pattern, a default or bounds, and a document profile may declare a reference
slot acyclic.

<a id="syntax-8"></a>
#### Syntax


**An enum**

====
An enum declares a closed set of named values.

```lml
enum Obligation {
  value normative
  value informative
}

class Requirement {
  obligation: Obligation
}
```

====

**A pattern and a default**

====
A pattern constrains a string; a default supplies a missing value.

```lml
class Identifier {
  attribute docnumber, String { pattern /^[0-9]+$/ } <1>
}

class Requirement {
  attribute kind, String { default: "general" } <2>
}
```

- **<1>** A value that does not match the pattern is a diagnostic
- **<2>** A requirement with no `kind` takes `general`
====

**A derived slot**

====
A derived slot is computed from the other slots of the instance.

```lml
class Grain {
  length: quantity
  width: quantity
  derive aspect: number
}
```

====

**An acyclic reference**

====
A profile class block declares a reference slot acyclic: the chain of
references through the slot shall not revisit a node.

```selm
models rice {
  class Concept {
    attribute broader, Concept [0..*]
  }
}

profile rice {
  class Concept {
    acyclic: [broader] <1>
  }
}
```

- **<1>** A chain of `broader` references shall not return to a node already on the chain
====

<a id="notes-8"></a>
#### Notes


A default is never written back into the document.

A slot may declare numeric, text-length or collection-size bounds (`minimum`,
`maximum`, `min-length`, `max-length`, `min-items`, `max-items`,
`multiple-of`); a value outside its bounds is the diagnostic `SG-Type-016`.

The `acyclic` constraint is declared in a profile class block of the Selagraph
model extension, not in the LML part of the file: it is the native surface of
the `acyclic` attribute of the `selm::Class` class (Extension 12, *The Selagraph
profile model*). It names one or more slots of the class whose values are
references to a class (or a collection of them); a name that is not a slot of
the class is the diagnostic `SG-Model-004`. A chain that follows an acyclic
slot from a node and revisits a node is the diagnostic `SG-Ref-002`
(Extension 5, **The constraints checked**; R3). A model that declares no acyclic
slot admits every reference chain, including a bidirectional one (Core II,
**References and back-references**).

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL check a value against the enum, the pattern,
   the bounds and the permitted values of its slot.
2. A conforming processor SHALL apply a default at materialization and SHALL
   NOT write it into the document.
3. A conforming processor SHALL compute a derived slot from the other slots of
   the instance; a derived slot that depends on itself is the diagnostic
   `SG-Type-015`.
4. A conforming processor SHALL read the `acyclic` declaration of a profile
   class block, SHALL report a slot name it does not declare as the diagnostic
   `SG-Model-004`, and SHALL report a reference chain that revisits a node by
   following an acyclic slot as the diagnostic `SG-Ref-002`.

<a id="instances-mappings-and-transforms"></a>
### Instances, mappings and transforms


<a id="purpose-9"></a>
#### Purpose


A model may declare named instances of its own classes, mappings of its classes
to wire formats, and transforms between models.

<a id="syntax-9"></a>
#### Syntax


**Named instances**

====
A model declares instances of its own class.

```lml
class Variety {
  name: string

  instance indica { name: "indica" }
  instance japonica { name: "japonica" }
}
```

====

**A mapping**

====
A mapping binds a slot to its wire name.

```lml
mapping json Sample {
  map "mass", to: mass
  map "moistureContent", to: moisture
}
```

====

**A transform**

====
A transform carries an instance of one model to an instance of another.

```text
transform rice-to-relaton
```

====

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL read a named instance of a model.
2. A conforming processor SHALL use the mapping a model declares for a wire
   format.
3. A conforming processor SHALL apply a declared transform.

<a id="schema-import"></a>
### Schema import


<a id="purpose-10"></a>
#### Purpose


A model may be derived from a schema that is not written in LML: XML Schema
(XSD), RELAX NG (RNG or RNC), JSON Schema, EXPRESS or UML/XMI. The import
produces the LML part of a model; a schema language the processor does not
support is a diagnostic.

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

<a id="notes-9"></a>
#### Notes


The import produces the LML part of the model only: its classes, slots and
constraints, and a recorded note for every construct of the source schema that
has no LML equivalent. A Selagraph model extension (a document profile,
regions, annotations) may be added to the derived model by hand.

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming processor SHALL import an XSD, RNG, RNC, JSON Schema, EXPRESS
   or UML/XMI schema as the LML part of a model.
2. A conforming processor SHALL report a schema language it does not support
   as the diagnostic `SG-Schema-002`.
3. A conforming processor SHALL record the information of the source schema
   that has no LML equivalent as a recorded note on the derived class.

<a id="the-document-profile"></a>
## The document profile


The document profile is the Metanorma flavour document scheme: the model that
determines what a Metanorma document can or cannot contain. A Selagraph model
file declares its document profile in `profile` blocks; the blocks are a
Selagraph model-layer extension, parsed and processed at the Selagraph/Ceradoc
layer and consumed within Metanorma. The document profile is not part of LutaML
LML: a plain `.lml` schema carries none of its declarations.

<a id="the-profile-block"></a>
### The profile block


<a id="purpose-11"></a>
#### Purpose


A model declares its document profile in one or more `profile` blocks of its
`.selm` file. A `profile` block declares the document-profile members of a
class or of the model: profile class blocks (`role` and `content`),
projections, functions, surfaces, templates, views, assertions, configuration,
metadata and shorthands.

<a id="syntax-11"></a>
#### Syntax


**A profile block**

====
The profile declares a class of the model with its role, its content model and
its title region, and a projection.

```selm
profile rice { <1>
  class Scope { <2>
    role: section
    content: {
      requires: [title, statement]
      allows: [note, table, formula]
      title: region(rice.scope.title)
    }
  }

  projection html { target: "html" } <3>
}
```

- **<1>** The document profile of the `rice` model
- **<2>** A profile class block
- **<3>** A projection declaration
====

<a id="notes-10"></a>
#### Notes


The members of a `profile` block are a profile class block,
`class <Class> [< <parent>] { <role> <content> }`; `projection <name>
{ target: "..." }` (Extension 3); `fn <name>(<params>) -> <type> { ... }` (Core
II); `surface <name> { ... }` (Extension 2); `template <name>(<params>) ->
<type> { ... }` and `view <type> { show: <projection> }` (Extension 4);
`assert: "<expression>"` (Extension 5); `config { <option>: { default: <value> }
}`; `meta { <slot>: <type> }`; and `shorthand <name>: "<expansion>"`.

A member of a `profile` block or profile class block that is not one the model
language defines is a diagnostic (`SG-Model-005`); a malformed declaration is
`SG-Model-004`.

A `profile` block follows the LML part of the model file. A `region` block is a
top-level declaration of the extension, not a member of a `profile` block.

The document profile is not part of LutaML LML; it is one of the
Selagraph-defined declarations of a model file, alongside `region` blocks,
documentation comments and annotations (**The Selagraph model extension**).

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming processor SHALL parse and retain every declaration of a
   `profile` block and of a profile class block in a typed AST; it SHALL NOT
   silently drop a declaration it does not interpret.
2. A conforming processor SHALL report a member of a `profile` block or
   profile class block that is not one the model language defines as the
   diagnostic `SG-Model-005`.
3. A conforming processor SHALL report a malformed profile declaration as the
   diagnostic `SG-Model-004`.
4. A conforming processor SHALL NOT treat a document-profile declaration as a
   data-model declaration.
5. The reference engine applies every declaration of the document profile:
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

<a id="role-2"></a>
### Role


<a id="purpose-12"></a>
#### Purpose


`role` declares the structural position a class occupies in a document: a
section, a block, an inline, a list, a table, a row or a cell.

<a id="syntax-12"></a>
#### Syntax


**A role**

====
A class that types a section declares the role `section`.

```selm
profile rice {
  class Scope {
    role: section <1>
  }
}
```

- **<1>** The class may be the type of a heading
====

**A block role**

====
A class that types a block declares the role `block`.

```selm
profile rice {
  class Requirement {
    role: block
  }
}
```

====

**An inline role**

====
A class that types an inline span declares the role `inline`.

```selm
profile rice {
  class Underline {
    role: inline
  }
}
```

====

**A role that does not fit the construct**

====
A type value whose class role does not fit the construct is a diagnostic.

```text
~~ Scope
type: rice.requirement <1>

The scope.
```

- **<1>** A diagnostic: `requirement` is a block class, not a section class
====

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL read the role of a class and SHALL accept a
   type value only where its role fits the construct. The reference engine
   rejects a type value whose class role does not fit the construct (a
   heading, block, list, table or inline) as `SG-Type-008`.

<a id="content-model-2"></a>
### Content model


<a id="purpose-13"></a>
#### Purpose


The content model states what a class requires of its content, what it allows,
and where its title comes from.

<a id="syntax-13"></a>
#### Syntax


**Requires and allows**

====
A class declares the children its content requires and admits.

```selm
profile rice {
  class Clause {
    role: section
    content: {
      requires: [title, statement] <1>
      allows: [clause, note, table, formula, list] <2>
    }
  }
}
```

- **<1>** The content requires a title and a statement
- **<2>** The content admits the listed children
====

**A title region**

====
The title of a class may come from a region.

```selm
profile rice {
  class Scope {
    role: section
    content: {
      requires: title
      title: region(rice.scope.title) <1>
    }
  }
}
```

- **<1>** The title is resolved in the language of the document
====

**A child that is not allowed**

====
A child whose class the content model does not admit is a diagnostic.

```text
~~ Scope
type: rice.scope

{
type: rice.unknown-child <1>

A child of a class the scope does not admit.
}
```

- **<1>** A diagnostic: the child is not allowed
====

<a id="notes-11"></a>
#### Notes


A class that declares neither `requires` nor `allows` admits any content.

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming processor SHALL check the children of a node against the
   content model of its class.
2. A conforming processor SHALL report a missing required child and a child
   not allowed as diagnostics.
3. The reference engine applies the title region `title: region(...)` of a
   class to title delegation and checks `requires` and `allows` against the
   content of every node of the class: a missing required child is
   `SG-Type-007` and a child the model does not admit is `SG-Type-006`. The
   title is a required child named `title`; a required `statement` is
   satisfied by text content; entries match child classes, superclasses,
   roles, structural kinds and the class name.

<a id="region-2"></a>
### Region


<a id="purpose-14"></a>
#### Purpose


A region is a localized, titled region of a document. It is the mechanism by
which a title is delegated to the model.

<a id="syntax-14"></a>
#### Syntax


**A region**

====
A region declares its title as a localized value: a map from locale tags to
strings.

```selm
region rice.scope.title {
  title: { <1>
    en: "Scope"
    fr: "Domaine d'application"
  }
}
```

- **<1>** The title per locale
====

**A heading that delegates its title**

====
The class binds its title slot to the region, so a heading of the class with
no literal title takes the title of the region in the locale of the document.

```text
~~ <1>
type: rice.scope
```

- **<1>** A heading with no literal title
====

**An explicit delegation**

====
A heading may name the region itself with `title-from`.

```text
~~
type: rice.scope
title-from: rice.scope.title <1>
```

- **<1>** The region that supplies the title in the locale of the document
====

**A literal override**

====
A literal title overrides the region.

```text
~~ Domaine d'application <1>
type: rice.scope
```

- **<1>** The literal title is an override
====

<a id="notes-12"></a>
#### Notes


A region with no title in the locale of the document falls back through the
fallback chain (Selagraph Extension 6).

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a region in the locale of the document.
2. A conforming processor SHALL record a literal title as an override.

<a id="function-declarations"></a>
### Function declarations


<a id="purpose-15"></a>
#### Purpose


`fn` declares a function a model makes available to the expression language.

<a id="syntax-15"></a>
#### Syntax


**A function**

====
A function declares its name, its typed parameters and its result type.

```selm
profile rice {
  fn rice.fn.percent(m: quantity) -> quantity { <1>
    convert(m * 100, to: "%")
  }
}
```

- **<1>** The signature of the function
====

**A call of the function**

====
A document calls the function by its name.

```text
The moisture is { rice.fn.percent(0.15) } of the mass.
```

====

<a id="notes-13"></a>
#### Notes


A function is pure: it reads its parameters and the constants of the model and
nothing else.

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL read a function declaration and expose it to
   the expression language. The reference engine exposes every model function
   by its declared name, binds its typed parameters (positional or named),
   checks the call statically and at call time (`SG-Type-011`,
   `SG-Unresolved-010`), and evaluates the body in a pure context that reads
   only its parameters; a recursion past the depth budget is `SG-Eval-003`.
2. A conforming processor SHALL treat a function as pure.

<a id="surface-and-projection-declarations"></a>
### Surface and projection declarations


<a id="purpose-16"></a>
#### Purpose


A model declares the surfaces it reads and writes and the projections it
offers.

<a id="syntax-16"></a>
#### Syntax


**A surface declaration**

====
A surface declares its type and its parse and render operations.

```selm
profile math {
  surface asciimath { <1>
    parse: ...
    render: ...
  }
}
```

- **<1>** A surface of the math model
====

**A projection declaration**

====
A projection declares the target it serves.

```selm
profile math {
  projection mathml { target: "mathml" } <1>
  projection svg { target: "svg" }
}
```

- **<1>** The projection serves the `mathml` target
====

<a id="notes-14"></a>
#### Notes


Surfaces and projections are specified in Selagraph Extension 2 and Selagraph
Extension 3.

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming processor SHALL read a surface declaration of a model,
   including its `parse` and `render` operations; a declaration without either
   operation is malformed (`SG-Model-004`). The reference engine reads a
   surface declaration and its operations; a typed node whose model declares
   surfaces resolves the surface it names in its `surface` slot against them
   (`SG-Unresolved-008`).
2. A conforming processor SHALL read a projection declaration of a model; the
   reference engine applies it to the projection matrix (Extension 3).

<a id="configuration-metadata-and-shorthand"></a>
### Configuration, metadata and shorthand


<a id="purpose-17"></a>
#### Purpose


A model declares the configuration options a document may set, its metadata
vocabulary, and the shorthands it adds to the syntax.

<a id="syntax-17"></a>
#### Syntax


**Configuration options**

====
A model declares its options with their defaults.

```selm
profile iso-standard {
  config {
    section.refsig: { default: "Clause" } <1>
    table.caption: { default: "Table" }
  }
}
```

- **<1>** The default of the option
====

**Metadata vocabulary**

====
A model declares the slots of its metadata schema.

```selm
profile iso-standard {
  meta {
    language: string
    revdate: date
  }
}
```

====

**A shorthand**

====
A model declares a shorthand bound to a type.

```selm
profile iso-standard {
  shorthand strong: "**" <1>
}
```

- **<1>** The shorthand expands to an inline construct of type `strong`
====

<a id="notes-15"></a>
#### Notes


An option a model does not declare is a diagnostic when a document sets it.

<a id="implementation-notes-17"></a>
#### Implementation notes


1. A conforming processor SHALL read the configuration options, the metadata
   vocabulary and the shorthands a model declares. The reference engine reads
   them: configuration options and their defaults are validated and resolved
   (`SG-Unresolved-012` for an undeclared option); metadata nodes are checked
   against the declared metadata slots (`SG-Unresolved-002` for an undeclared
   slot, `SG-Type-001` for a value of the wrong type); and the declared
   shorthands, alongside the shared shorthand set, expand to inline constructs
   in inline extraction.
2. A conforming processor SHALL report an option the model does not declare as
   a diagnostic (`SG-Unresolved-012`).

<a id="canonical-lml-profiles-and-external-model-libraries"></a>
## Canonical LML profiles and external model libraries


<a id="profiles-are-models"></a>
### Profiles are models


<a id="purpose-18"></a>
#### Purpose


The constructs a language adds to canonical LML are a canonical LML profile: a
versioned model package in a reserved namespace, declared with standard LML
constructs and accompanied by a `<prefix>::Profile` manifest. A profile is a
model, not a keyword of the grammar (Extension 12).

<a id="syntax-18"></a>
#### Syntax


**A profile model and its manifest**

====
The Selagraph profile model declares its classes in the `selm` namespace and its
manifest as an instance of `selm::Profile`.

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

  constructs = [
    "document", "node", "slot", "region", "profile", "template",
    "view", "rule", "assertion", "surface", "projection", "data",
    "security", "evaluation", "annotation"
  ]
}
```

====

**Reserved namespaces**

====
| Prefix | Namespace URI |
| --- | --- |
| `selm` | `https://www.selagraph.org/ns/selm#` |
| `primmel` | `urn:primmel:vocab:` |

====

**A model that declares a reserved namespace it does not own**

====
```lml
namespace primmel {
  prefix "primmel"
  uri "urn:primmel:vocab:" <1>
}

models Widget {
  class Thing {
    attribute name, String
  }
}
```

- **<1>** A diagnostic (a proposed diagnostic, not yet a shipped code): the `primmel` namespace belongs to the Primmel profile
====

<a id="notes-16"></a>
#### Notes


The profile model declares one class per language construct. Its classes use
only canonical LML constructs; adding a profile imports a model and changes no
LML production and no LML keyword.

A profile is resolved through the registry (Extension 1, *The model registry
and the lockfile*) and recorded in the lockfile like any model. The manifest's
`constructs` is the complete list of capability names the profile declares.

<a id="implementation-notes-18"></a>
#### Implementation notes


1. A conforming processor SHALL read a profile model as an imported model and
   its manifest as a canonical LML instance of `<prefix>::Profile`.
2. A conforming processor SHALL report a model that declares a reserved
   namespace it does not own (a proposed diagnostic; no shipped code).
3. A conforming processor SHALL invalidate a profile manifest that is missing
   or incomplete as `SG-Profile-001`.

<a id="the-selagraph-profile-model"></a>
### The Selagraph profile model


<a id="purpose-19"></a>
#### Purpose


The Selagraph profile `selm:` carries the Selagraph model-extension constructs
as `selm:` classes: the profile declaration (`ProfileBlock`, with its
`Class`, `ContentModel`, `Param`, `Function`, `Template`, `View`, `Assertion`,
`Surface`, `SurfaceMember`, `Projection`, `Config`, `ConfigOption`, `Meta`,
`MetaSlot` and `Shorthand` classes), regions, documentation and annotations,
and the shared extension classes (`Node`, `Slot`, `Region`, `Rule`, `Data`,
`Security`, `Evaluation` and `Annotation`). The native `.selm` model-extension
surface and the canonical LML profile instances are two surfaces of the same
declarations.

<a id="syntax-19"></a>
#### Syntax


**A region in the native surface and in canonical LML**

====
The native `region` block:

```selm
region rice.scope.title {
  title: { en: "Scope", fr: "Domaine d'application" }
}
```


Its canonical LML form, an instance of the `selm::Region` class:

```lml
require "selm/1.0"

selm::Region "rice.scope.title" {
  name = "rice.scope.title"

  titles = { en = "Scope", fr = "Domaine d'application" }
}
```

====

**A .selm file that requires the Selagraph profile**

====
```selm
lml "1.0"

require "selm/1.0" <1>

namespace rice {
  prefix "rice"
  uri "https://example.org/ns/rice#"
}

models rice {
  class Sample {
    attribute mass, Quantity
  }
}
```

- **<1>** The model-extension declarations are the native surface of the `selm:` profile
====

<a id="notes-17"></a>
#### Notes


The Selagraph model extension of a `.selm` file is the native surface of the
`selm:` profile model (Extension 12, **The Selagraph profile model**). Its
canonical LML form is the instance of the corresponding `selm:` class; both
parse to the same model graph, and the `.selm` file round-trips through
canonical LML without loss. A `.lml` file that carries a bare Selagraph
model-extension declaration remains `SG-Model-004`.

<a id="implementation-notes-19"></a>
#### Implementation notes


1. A conforming processor SHALL treat the native Selagraph model-extension
   declaration and the canonical LML instance of its `selm` class as the same
   declaration.
2. A conforming processor SHALL round-trip a `.selm` model file through
   canonical LML to the same model graph and canonical bytes.
3. A conforming processor SHALL report a round trip that does not reach the
   fixed point (a proposed diagnostic; no shipped code).

<a id="external-model-libraries-and-the-primmel-profile"></a>
### External model libraries and the Primmel profile


<a id="purpose-20"></a>
#### Purpose


Selagraph embeds the Primmel profile model library as an external canonical LML
model library, as it embeds Relaton or glossarist. Primmel owns the profile's
semantics; Selagraph preserves its constructs and delegates or refuses its
executable semantics.

<a id="syntax-20"></a>
#### Syntax


**Importing the Primmel profile model library**

====
```text
require "primmel/1.0" <1>
use primmel from "models/primmel/1.0.0/model.lml" <2>

{
type: primmel.requirement
id: req-001
statement: "The mass fraction of moisture shall not exceed 15 %."
}
```

- **<1>** The profile requirement
- **<2>** The profile model library imported as an external model
====

**A foreign profile construct preserved without an evaluator**

====
```text
{
type: primmel.conformance-test
id: ct-001 <1>
}
```

- **<1>** `SG-Profile-004`: the construct is preserved and delegated to the external evaluator
====

<a id="notes-18"></a>
#### Notes


The Primmel profile model library is a canonical LML model package in the
`primmel` namespace (`urn:primmel:vocab:`), resolved through the registry as
`primmel/1.0.0`. Its classes, enums, attributes, instances, references,
namespaces and mappings resolve into the document vocabulary as any imported
model, and a `primmel` type value resolves to a class of the profile.

Selagraph preserves every declaration and value of the Primmel profile through
parse, check, evaluate, view and project. The executable semantics of the
profile — requirements, limits, OCL constraints, conformance tests, verdicts,
evidence, processes, state machines, forms and passports — are delegated to an
external evaluator and reported as delegated with `SG-Profile-004`; when the
evaluator is unavailable the outcome is degraded with `SG-Evaluator-001` and no
verdict is fabricated. Selagraph never reimplements them (Extension 12, *The
evaluator delegation boundary*).

The registry entry of an external model library records its name, version,
location and checksum; a checksum that differs is `SG-Model-002`.

<a id="implementation-notes-20"></a>
#### Implementation notes


1. A conforming processor SHALL import the Primmel profile model library as an
   external model library and resolve its classes into the document vocabulary.
2. A conforming processor SHALL preserve a `primmel:` construct without loss and
   SHALL NOT reinterpret it as a Selagraph construct.
3. A conforming processor SHALL delegate the executable semantics of the Primmel
   profile to the external evaluator and report the construct as delegated with
   `SG-Profile-004`; it SHALL NOT reimplement them.

<a id="importing-the-model"></a>
## Importing the model


<a id="use-by-name-and-by-path"></a>
### Use by name and by path


<a id="purpose-21"></a>
#### Purpose


A document imports a model with `use`. A model may be known by name or declared
at a path.

<a id="syntax-21"></a>
#### Syntax


**Import by name**

====
The implementation knows the model by name.

```text
use iso-standard <1>
```

- **<1>** Imports the vocabulary of the model
====

**Import by path**

====
The model is declared by the document at the path.

```text
use rice from "models/rice.selm" <1>
```

- **<1>** The path is relative to the document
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

<a id="implementation-notes-21"></a>
#### Implementation notes


1. A conforming processor SHALL resolve `use <name>` and `use <name> from
   "<path>"` before evaluation.
2. A conforming processor SHALL compose the document vocabulary transitively.

<a id="resolution-and-conflicts"></a>
### Resolution and conflicts


<a id="purpose-22"></a>
#### Purpose


A type value is resolved by its first segment against the loaded models. Two
models that declare the same name differently conflict.

<a id="syntax-22"></a>
#### Syntax


**Resolution by first segment**

====
The first segment names the model; the rest walks its vocabulary.

```text
type: rice.sample <1>
```

- **<1>** The class `sample` of the `rice` model
====

**A conflict**

====
Two models that declare the same name differently are reported.

```text
use rice
use grain <1>
```

- **<1>** A diagnostic when both declare `sample` differently
====

**An unresolved type value**

====
A type value whose first segment names no imported model is unresolved.

```text
{
type: unknown.sample <1>

The content is preserved.
}
```

- **<1>** A diagnostic: no such type
====

<a id="notes-19"></a>
#### Notes


A conflict may be resolved by prefixing the type value with the namespace
prefix.

<a id="implementation-notes-22"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a type value by its first segment.
2. A conforming processor SHALL report a conflict between two definitions of the
   same name.
3. A conforming processor SHALL preserve and report an unresolved type value.

<a id="versioning"></a>
### Versioning


<a id="purpose-23"></a>
#### Purpose


A model declares its version. A class, slot or function may state when it was
introduced and when it was deprecated.

<a id="syntax-23"></a>
#### Syntax


**A version**

====
A model declares its version in the `models` opener.

```lml
models rice version "1.0" {
  class Sample {
    id: string
  }
}
```

====

**A deprecation**

====
A deprecated class names its replacement. The annotation is a Selagraph model
annotation, not part of LutaML LML.

```selm
models rice {
  @deprecated: "1.1", replacement: rice.limit <1>
  class LegacyLimit {
    attribute statement, String
  }
}
```

- **<1>** A use of `LegacyLimit` is reported with its replacement
====

**A version requirement**

====
A document may state the version of a model it requires.

```text
use rice from "models/rice.selm" version: "1.0"
```

====

<a id="notes-20"></a>
#### Notes


The model version is the LML `version` declaration of the `models` block.
`@since` and `@deprecated` are Selagraph model annotations (**Model annotations**).
A deprecated declaration is not removed while a document in the model register
uses it.

<a id="implementation-notes-23"></a>
#### Implementation notes


1. A conforming processor SHALL report a use of a deprecated declaration with
   the replacement it names.
2. A conforming processor SHALL report a model version that does not satisfy a
   stated requirement.
3. A conforming processor SHALL parse and retain the `@since` and `@deprecated`
   annotations of a declaration, and SHALL report a malformed annotation as the
   diagnostic `SG-Model-004`.

<a id="profile-requirements"></a>
### Profile requirements


<a id="purpose-24"></a>
#### Purpose


A document or model declares the canonical LML profiles it requires in its
preamble with `require "<profile>/<version>"` and binds the profile namespace.
Profile resolution is part of model resolution.

<a id="syntax-24"></a>
#### Syntax


**A profile requirement**

====
```text
require "selm/1.0" <1>
require "primmel/1.0"

namespace primmel {
  uri "urn:primmel:vocab:"
  prefix "primmel"
}
```

- **<1>** A profile requirement: the Selagraph profile, version `1.0`
====

**A foreign profile**

====
```text
require "other/1.0" <1>
```

- **<1>** `SG-Profile-003`: the foreign profile is preserved losslessly; its semantics are refused
====

<a id="notes-21"></a>
#### Notes


The profile requirement names a profile and the version requirement it admits:
`1` admits every `1.x` version, `1.0` every `1.0.x` version and `1.0.0` is
exact. A foreign profile is `SG-Profile-003` (its data is preserved losslessly
and its semantics are refused); a version the profile does not satisfy is
`SG-Profile-002`; an invalid profile manifest is `SG-Profile-001`.

The profile model resolves through the registry as a model package and is
recorded in the lockfile. The `namespace` declaration of a required profile
SHALL agree with the `namespace` and `uri` of the profile manifest (a proposed
diagnostic, not yet a shipped code — see the roadmap note in R3).

<a id="implementation-notes-24"></a>
#### Implementation notes


1. A conforming processor SHALL resolve every profile requirement through the
   registry and record the resolved profile model in the lockfile.
2. A conforming processor SHALL report a foreign profile as `SG-Profile-003`,
   an unsatisfied version requirement as `SG-Profile-002` and an invalid
   manifest as `SG-Profile-001`; it SHALL report a namespace disagreement (a
   proposed diagnostic; no shipped code).

<a id="the-model-registry-and-the-lockfile"></a>
## The model registry and the lockfile


<a id="the-registry"></a>
### The registry


<a id="purpose-25"></a>
#### Purpose


A model named without a path resolves through the model registry: a catalogue
that resolves a model name and version to its location and its checksum.

<a id="syntax-25"></a>
#### Syntax


**A model resolved through the registry**

====
```text
use rice <1>
use rice@1.2.0 from "https://models.selagraph.org/rice/1.2.0" <2>
```

- **<1>** The registry resolves the latest compatible version
- **<2>** An explicit version and location
====

<a id="notes-22"></a>
#### Notes


A resolution records the model, its version, its location and its checksum. An
unresolvable model is a diagnostic naming the model and the version constraint.
The registry does not change the syntax: `use` is the same declaration.

<a id="implementation-notes-25"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a model name through the registry and
   SHALL record the resolved version, location and checksum.
2. A conforming processor SHALL report an unresolvable model with the model
   name and the constraint.

<a id="the-lockfile"></a>
### The lockfile


<a id="purpose-26"></a>
#### Purpose


A document records the models it resolved in a lockfile, so that an evaluation
is reproducible: the same lockfile resolves the same models.

<a id="syntax-26"></a>
#### Syntax


**A lockfile entry**

====
```text
rice:
  version: 1.2.0
  location: https://models.selagraph.org/rice/1.2.0
  checksum: sha3-256:9f2c… <1>
```

- **<1>** The canonical checksum of the model
====

<a id="notes-23"></a>
#### Notes


A lockfile whose checksum does not match the resolved model is a diagnostic and
the model is not loaded.

<a id="implementation-notes-26"></a>
#### Implementation notes


1. A conforming processor SHALL write a lockfile for the models a document
   resolved.
2. A conforming processor SHALL verify the checksum of a locked model before
   loading it.

<a id="namespace-alignment"></a>
## Namespace alignment


<a id="alignment"></a>
### Alignment


<a id="purpose-27"></a>
#### Purpose


A model may declare that a term of its namespace corresponds to an external
term: the declaration is an **alignment**, and `same-as` states the strongest
correspondence, identity of meaning.

<a id="syntax-27"></a>
#### Syntax


**An alignment**

====
The term is aligned to an external term by its IRI.

```text
align rice.moisture same-as "http://qudt.org/vocab/quantitykind/MassFraction" <1>
align rice.mass close-match "http://qudt.org/vocab/quantitykind/Mass"
```

- **<1>** An external term by its IRI
====

<a id="notes-24"></a>
#### Notes


An alignment is data: it projects to the semantic graph (Core 0, **projection**)
and to JSON-LD (Extension 3). The kinds of correspondence are `same-as` for
identity of meaning, `close-match` for a near correspondence and `related` for
an association.

<a id="implementation-notes-27"></a>
#### Implementation notes


1. A conforming processor SHALL read an alignment declaration and its
   correspondence kind.
2. A conforming processor SHALL report an unknown correspondence kind as a
   diagnostic.

<a id="a-worked-model"></a>
## A worked model


<a id="the-model"></a>
### The model

<a id="purpose-28"></a>
#### Purpose


A worked example shows a small model authored from scratch and used by a
document.

<a id="syntax-28"></a>
#### Syntax


**The model file**

====
A model file with a namespace, two classes and the Selagraph model extension: a
region, a profile class block, a function, configuration and metadata.

```selm
lml "1.0"

namespace rice {
  uri "https://example.org/ns/rice#"
  prefix "rice"
}

models rice {
  class Sample {
    id: string
    mass: quantity
    moisture: quantity
  }

  class Limit {
    statement: string
  }
}

region rice.limit.title {
  title: {
    en: "Limit"
    fr: "Limite"
  }
}

profile rice {
  class Limit {
    role: section
    content: {
      requires: [title, statement]
      allows: [paragraph, table]
      title: region(rice.limit.title)
    }
  }

  fn rice.fn.percent(m: quantity) -> quantity {
    convert(m * 100, to: "%")
  }

  config {
    section.refsig: { default: "Clause" }
  }

  meta {
    language: string
    revdate: date
  }
}
```

====

**The document that uses it**

====
The document imports the model, configures it and fills it.

```text
use rice from "models/rice.selm"

rice {
  section.refsig: Clause
}

meta {
  language: en
  revdate: 2026-12-27
}

~~
type: rice.limit

The mass fraction of moisture shall not exceed
{ rice.fn.percent(15 %) }.

{
type: rice.sample
id: sample-1
mass: 2.5 µg
moisture: 15 %
}
```

====

<a id="notes-25"></a>
#### Notes


The model declares no grammar; the document adds no syntax. Every type value in
the document resolves by the vocabulary.

<a id="implementation-notes-28"></a>
#### Implementation notes


1. A conforming processor SHALL resolve every type value of the worked document
   against the worked model.

<a id="testing-a-model"></a>
### Testing a model


<a id="purpose-29"></a>
#### Purpose


A model is tested by the documents that use it: a document that fills the model
and passes validation is a conformance test of the model.

<a id="syntax-29"></a>
#### Syntax


**A conformance document**

====
A document that fills every class and every constraint of the model.

```text
use rice from "models/rice.selm"

~~
type: rice.limit

The mass fraction of moisture shall not exceed 15 %.

{
type: rice.sample
id: sample-1
mass: 2.5 µg
moisture: 15 %
}

assert count(sections[? type ~= "rice.limit"]) == 1
```

====

**An invalid document**

====
A document that violates a constraint is a test that the constraint is
enforced.

```text
{
type: rice.sample
id: sample-1
mass: "heavy" <1>
}
```

- **<1>** A diagnostic: `mass` requires a quantity
====

<a id="implementation-notes-29"></a>
#### Implementation notes


1. A conforming processor SHALL report every violation of a model constraint.
2. A conforming model SHALL be covered by at least one document that fills its
   classes.

<a id="conformance-2"></a>
## Conformance


A Selagraph model is a Selagraph model file (`.selm`): a LutaML LML model (the
LML part) plus, where present, the Selagraph model extension of this document. A
plain LutaML LML schema (`.lml`) is imported unchanged and carries no extension
declaration. A conforming model SHALL declare its document profile, where
present, in the `profile` blocks of this document.

A conforming processor SHALL resolve every type value and slot name against one
resolved vocabulary, and SHALL NOT recognise a type value by a keyword of the
parser.

A conforming processor SHALL parse and retain every declaration of the
Selagraph model extension in a typed AST, and SHALL NOT silently drop a
declaration it does not interpret: a malformed extension declaration is
`SG-Model-004`, and an unknown member of a `profile` block or profile class
block is `SG-Model-005`.

A conforming processor SHALL apply every declaration of the document profile:
the projection declarations to the projection matrix; the region titles
(including the class title region `content.title: region(...)`) to title
delegation; role, content `requires` and `allows`, functions, surfaces,
templates, views, assertions, configuration, metadata and shorthands to the
constructs they govern (Core II, **The document profile**; Extension 4;
Extension 5).

A conforming processor SHALL report a conflict, a deprecated declaration, an
unknown option and an unresolved type value as diagnostics.

A conforming processor SHALL resolve a profile requirement
(`require "<profile>/<version>"`) through the registry, validate the profile manifest,
negotiate its capabilities, preserve a foreign profile without loss and
delegate or refuse its executable semantics (Extension 12).

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 4** Selagraph Extension 4, Templates and views
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
