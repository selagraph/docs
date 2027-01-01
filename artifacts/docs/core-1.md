<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/core-1/document.adoc · Core I · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/core-1/ -->

# Selagraph Core I: The language

**Core I** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/core-1/) · [source](https://github.com/selagraph/docs/blob/main/sources/core-1/document.adoc)

**Foreword**

This document is the first volume of the Selagraph Core. It specifies the
textual layer of Selagraph: the model graph it reads into, the lexical model,
the form of a document, declarations and values, typed and inline constructs,
references, inclusion and the expression language. Each construct is specified
with its purpose, its syntax, several worked examples, its notes and
implementation requirements.

<a id="introduction"></a>
## Introduction


Selagraph is a model graph authoring language. A Selagraph document is a
typed graph of model nodes and text, the **model graph**: nodes that are
instances of the text model, of LML models or of imported models, joined by
containment, slot, reference and relation edges. The native syntax is the
surface that reads into that graph and writes from it.

This document specifies the language from its first line to its expression
language: the lexical model, the document form, the preamble, headings, blocks,
declarations and values, typed and inline constructs, references, inclusion
and the expression language. The model graph architecture is stated in
Selagraph Core 0; the model layer and evaluation in Selagraph Core II.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- defines the model graph: nodes, slots, edges and text;
- specifies the lexical model: lines, names, comments, escapes;
- specifies the form of a document: the preamble, the title, headings and
  blocks;
- specifies the nesting styles: delimiters and indentation, configured at the
  current context;
- specifies declarations and the value forms;
- specifies typed constructs and type values;
- specifies inline constructs, the shared shorthand and interpolation;
- specifies anchors, references, links and include;
- specifies the expression language: operators, paths, predicates, pipelines,
  calls, lambdas and `match`;
- establishes the conformance requirements of a conforming reader.

<a id="conformance"></a>
### Conformance


A conforming Selagraph reader SHALL:

- parse every construct specified in this document;
- resolve a type value against the loaded vocabulary, and SHALL NOT recognise
  a type value by a keyword of the parser;
- resolve the nesting style from the configuration of the current context;
- preserve a construct whose type value, expression or reference does not
  resolve, and report it as a diagnostic;
- read an inline construct by its `type:` declaration and an interpolation by
  its expression;
- require a boolean for every condition.

<a id="how-to-read-this-document"></a>
### How to read this document


Each construct is presented in four subsections:

Purpose:: states what the construct is and where it may stand.
Syntax:: gives the form of the construct and several examples. An example is a
captioned `[example]` block; the lines of its listing that carry a callout
`<1>` are explained below the listing.
Notes:: states the nuances: ambiguity, disambiguation, escaping, ordering,
defaults and interactions.
Implementation notes:: states the requirements on a conforming reader, one
requirement per numbered line.

<a id="the-extension-points-of-the-language"></a>
### The extension points of the language


Selagraph is closed to change in its grammar and open to extension through
models. The extension points are: vocabulary (Selagraph Extension 1), surfaces
and data (2), projections and output (3), templates and views (4), rules,
derivation and validation (5), types and values (6), security (7), annotation
profiles (8), domain models (9) and canonical LML profiles (12). No extension
changes the grammar.

A profile is a versioned canonical LML model in a reserved namespace. A
document declares the profiles it requires in its preamble with `require` and
`namespace` (**Profile declarations**); the profile's classes become type values
of the document's vocabulary.

<a id="normative-references"></a>
## Normative references


<a id="normative-references-2"></a>
## Normative references


- **Core 0** Selagraph Core 0, The model graph
- **Core II** Selagraph Core II, Models and evaluation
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


<a id="model-graph"></a>
### model graph


The typed graph of a document: nodes that are instances of the text model, of
LML models or of imported models, joined by containment, slot, reference and
relation edges.

<a id="node"></a>
### node


One construct of the graph: a typed model instance, or a text run.

<a id="slot"></a>
### slot


A named place of a model class, occupied by a value or a child node.

<a id="type-value"></a>
### type value


A dotted name that names a model class: the first segment names the model, the
remaining segments are the class path.

<a id="vocabulary"></a>
### vocabulary


The set of types, slots, functions, regions and declarations a set of models
makes available to a document.

<a id="declaration"></a>
### declaration


A `key: value` line that assigns a value to a key.

<a id="declaration-head"></a>
### declaration head


The run of declarations at the top of a block body, or after a heading.

<a id="nesting-style"></a>
### nesting style


The style in which a construct nests its body: `delimiters` or `indentation`,
a configuration of the current context.

<a id="text-block"></a>
### text block


A literal text value, written `key: |` and an indented run.

<a id="inline-construct"></a>
### inline construct


A brace-delimited typed inline node written `{ type: … | content }`.

<a id="interpolation"></a>
### interpolation


A brace-delimited expression in content, written `{ expr }`.

<a id="shorthand"></a>
### shorthand


A declared spelling, bound to a type, that expands to an inline construct.

<a id="anchor"></a>
### anchor


A node's identifier, declared by `id:` or by the anchor line.

<a id="expression"></a>
### expression


A computation over the model graph that produces a value.

<a id="predicate"></a>
### predicate


A boolean expression that selects path nodes, written `where` or `[? … ]`.

<a id="pipeline"></a>
### pipeline


A left-to-right chain of operations joined by `|>`.

<a id="diagnostic"></a>
### diagnostic


A report of a violation: a code, a path, a slot, a value, a constraint, a
message and a suggestion.

<a id="profile-requirement"></a>
### profile requirement


A preamble declaration `require "<profile>/<version>"` that requires a
canonical LML profile and the version it admits (Extension 12).

<a id="namespace-declaration"></a>
### namespace declaration


A preamble declaration binding the prefix of a required canonical LML profile to
its namespace URI.

<a id="the-model-graph"></a>
## The model graph


<a id="the-node"></a>
### The node


<a id="purpose"></a>
#### Purpose


A node is a construct of the graph. Every node has a structural role — a
section, a block, an inline, a list, a table, a row, a cell, a value — and
optionally a type value that names the model class it instantiates.

<a id="syntax"></a>
#### Syntax


**A text node**

====
A paragraph is a block node whose content is a text run.

```text
Rice is the seed of the grass species Oryza sativa.
```

====

**A typed block**

====
A block carries a type value whose first segment names the module.

```text
{
type: requirement <1>
obligation: normative

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** The class `requirement` of the loaded vocabulary
====

**A typed section**

====
A section node is typed by a declaration in its declaration head.

```text
~~ Scope
type: iso-standard.section.scope

This document specifies minimum requirements for rice.
```

====

<a id="notes"></a>
#### Notes


The type value is not a keyword: the reader resolves it against the vocabulary
the document imports.

A text run is a node too, so a paragraph is a sequence of nodes and can be
queried by path.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming reader SHALL represent every construct of the document as a
   node of the graph, with its structural role.
2. A conforming reader SHALL NOT require a node to carry a type value.

<a id="the-slot"></a>
### The slot


<a id="purpose-2"></a>
#### Purpose


A slot is a named place of a model class. A scalar slot holds a value; a
class-valued slot holds a child node; a collection slot holds several.

<a id="syntax-2"></a>
#### Syntax


**Scalar slots**

====
The declaration head fills the slots of the node's class.

```text
{
type: requirement
obligation: normative <1>
id: req-moisture <2>

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** A scalar slot
- **<2>** The identifier of the node
====

**A class-valued slot, slot-first**

====
A group keyed by a class-valued slot name fills that slot; the class comes
from the parent class's content model.

```text
{
type: requirement
obligation: normative

verification {
  method: inspection <1>
}
}
```

- **<1>** The slot `verification` is filled with a component of the class the model
declares for it
====

**A collection slot**

====
A collection slot is filled by repeating the slot key.

```text
{
type: requirement
obligation: normative

verification { method: inspection }
verification { method: calculation }
}
```

====

<a id="notes-2"></a>
#### Notes


The slot-first form needs no type value: the parent class declares the class
of the slot. Where a slot admits a union of classes, a `type:` declaration
inside the component selects the class.

A slot that is not declared by the class is a diagnostic. A slot that is not
filled takes the class default at materialization; a default is never written
back into the document.

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming reader SHALL fill the slots of a node from its declaration head
   and its slot-first groups.
2. A conforming reader SHALL resolve the class of a slot-first component from
   the content model of the parent class.
3. A conforming reader SHALL report a slot that resolves to no slot of the
   class as a diagnostic.

<a id="the-edges"></a>
### The edges


<a id="purpose-3"></a>
#### Purpose


The graph has four kinds of edge: containment, slot, reference and relation.

<a id="syntax-3"></a>
#### Syntax


**Containment**

====
A section contains the blocks that follow it.

```text
~~ Scope
type: iso-standard.section.scope

The scope paragraph.

~~~ Test methods
type: iso-standard.section.clause

The test methods paragraph.
```

====

**Reference**

====
A reference points to the node carrying the identifier.

```text
~~ Scope
type: iso-standard.section.scope
id: clause-1

See { xref(#clause-1) }.
```

====

**Relation**

====
A model-declared relation takes a reference as its value.

```text
{
type: glossarist.concept
id: paddy
designation { text: paddy, locale: "en", status: preferred }
related { type: broader, concept: #rice }
}
```

====

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming reader SHALL build the containment tree from the block
   structure.
2. A conforming reader SHALL resolve every reference to the node carrying the
   identifier, and report an unresolved reference.
3. A conforming reader SHALL record every model-declared relation as an edge.

<a id="text-as-nodes"></a>
### Text as nodes


<a id="purpose-4"></a>
#### Purpose


Text is the content of nodes. The content of a paragraph is a sequence of text
runs, references, typed inline spans and formulas.

<a id="syntax-4"></a>
#### Syntax


**An inline sequence**

====
A paragraph with a bold word, a footnote and a reference.

```text
The mass fraction of *moisture*{ type: footnote | determined as in ISO 712 }
is measured; see { xref(#clause-1) }.
```

====

**A typed inline span**

====
An inline construct is a node with a type value.

```text
{ type: ruby, annotation: とうきょう, locale: "ja-Hira" | 東京 }
```

====

<a id="notes-3"></a>
#### Notes


Because a text run is a node, a projection can style an inline span without
re-parsing the paragraph, and an expression can query a span by its type.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming reader SHALL represent the content of a node as a sequence of
   nodes, in order.
2. A conforming reader SHALL NOT flatten inline constructs to strings.

<a id="lexical-model"></a>
## Lexical model


<a id="lines-and-whitespace"></a>
### Lines and whitespace


<a id="purpose-5"></a>
#### Purpose


A document is a sequence of lines. Whitespace is U+0020 and U+0009;
indentation is the whitespace before the first non-whitespace character of a
line.

<a id="syntax-5"></a>
#### Syntax


**Lines and paragraphs**

====
A blank line separates a paragraph and ends a declaration head.

```text
~~ Scope
type: iso-standard.section.scope

This is one paragraph.

This is a second paragraph.
```

====

**Indentation in a group**

====
Indentation is significant where a group is opened in the indentation style.

```text
title: {
  en: "Foreword"
  fr: "Avant-propos"
}
```

====

<a id="notes-4"></a>
#### Notes


Trailing whitespace is never meaningful. A hard line break is written with a
backslash at the end of the line.

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming reader SHALL end a line at U+000A or U+000D U+000A and report a
   lone U+000D as a diagnostic.
2. A conforming reader SHALL treat a line containing only whitespace as a blank
   line.
3. A conforming reader SHALL preserve the indentation of a text block and of
   code content byte for byte.

<a id="names"></a>
### Names


<a id="purpose-6"></a>
#### Purpose


A name is the key of a declaration, a segment of a type value, or the name of
a slot. A dotted name is a sequence of name segments separated by a dot.

<a id="syntax-6"></a>
#### Syntax


**Name segments and dotted names**

====
A segment is letters, digits, `_` and `-`; a dot separates segments.

```text
scope
rice.scope.title
iso-standard.section.scope <1>
my-term_2
```

- **<1>** A dotted name of four segments
====

**Mixed separators**

====
Hyphen and underscore are part of a segment.

```text
iso-standard <1>
my_term_2 <2>
```

- **<1>** One segment
- **<2>** One segment
====

<a id="notes-5"></a>
#### Notes


Names are case-sensitive. A segment that begins with a digit where a type value
or a slot name is expected is a diagnostic.

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming reader SHALL read a name segment as one or more of a Latin
   letter, a digit, `_` and `-`.
2. A conforming reader SHALL split a dotted name at its dots only.
3. A conforming reader SHALL treat names as case-sensitive.

<a id="comments"></a>
### Comments


<a id="purpose-7"></a>
#### Purpose


A comment is a line whose first non-whitespace characters are `//`. It adds no
content to the graph.

<a id="syntax-7"></a>
#### Syntax


**A comment**

====
```text
// The limit is stated once.
{
type: requirement
obligation: normative

The mass fraction of moisture shall not exceed 15 %.
}
```

====

**Two slashes in content**

====
Slashes that do not begin a line are content.

```text
The path is // not a comment here.
```

====

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming reader SHALL treat a line whose first non-whitespace
   characters are `//` as a comment, and SHALL NOT create a node for it.
2. A conforming reader SHALL treat `//` inside text as literal text.

<a id="escapes"></a>
### Escapes


<a id="purpose-8"></a>
#### Purpose


A backslash makes the following character literal.

<a id="syntax-8"></a>
#### Syntax


**The escapes**

====
```text
A literal brace is written \{ and \}. <1>
A literal bar in a table cell is written \|. <2>
A literal asterisk is written \*not a list\*. <3>
```

- **<1>** The braces do not open a construct
- **<2>** The bar does not split a cell
- **<3>** The asterisk does not open a list
====

**The escape set**

====
| Escape | Makes literal |
| --- | --- |
| `\{`, `\}` | a brace |
| `\\` | a backslash |
| `\*` | an asterisk |
| `\_` | an underscore |
| `` \` `` | a backtick |
| `\#` | a hash |
| `\~` | a tilde |
| `\|` | a bar |
| `\[` | a bracket |
| `\<` | an angle bracket |

====

**Inside code**

====
A code fence is verbatim: escapes are not processed.

```text
```
A literal brace is written \{ and \}.
```
```

====

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming reader SHALL consume the character following a backslash as
   literal text.
2. A conforming reader SHALL NOT process escapes inside a code fence.
3. A conforming reader SHALL report a backslash before a non-special character
   as a diagnostic in strict checking.

<a id="document-form"></a>
## Document form


<a id="the-order-of-parts"></a>
### The order of parts


<a id="purpose-9"></a>
#### Purpose


A document has, in order, an optional preamble, an optional title, and blocks.
Each part is optional.

<a id="syntax-9"></a>
#### Syntax


**The order of parts**

====
```text
use iso-standard <1>
use stem

= Rice <2>

~~ Scope <3>
type: iso-standard.section.scope

This document specifies minimum requirements for rice.
```

- **<1>** The preamble: declarations before the title
- **<2>** The document title
- **<3>** Blocks
====

**A document without a preamble**

====
```text
= Rice

~~ Scope
type: iso-standard.section.scope

The scope.
```

====

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming reader SHALL read the preamble as the declarations before the
   title or the first block.
2. A conforming reader SHALL accept a document in which the preamble or the
   title is absent.

<a id="the-preamble"></a>
### The preamble


<a id="purpose-10"></a>
#### Purpose


The preamble is the run of declarations and imports at the top of a document:
imports, profile requirements and namespace declarations, prefix bindings,
module configuration, metadata, document settings, inputs and limits. It is a
sequence of declarations without a marker.

<a id="syntax-10"></a>
#### Syntax


**A preamble**

====
```text
use iso-standard
use stem

iso-standard {
  section.refsig: Clause
}

meta {
  locale: "en"
  revdate: 2026-12-27
}
```

====

**A preamble group**

====
A preamble may be written as a group for clarity.

```text
preamble {
  use iso-standard
  use stem
}
```

====

**After the title**

====
A declaration after the title is content, not preamble.

```text
= Rice

~~ Scope
type: iso-standard.section.scope

use is not an import here; it is text. <1>
```

- **<1>** The preamble ends at the title
====

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming reader SHALL read preamble declarations before the title or the
   first block.
2. A conforming reader SHALL read a `preamble { … }` group as the preamble.
3. A conforming reader SHALL treat an import after the title as content.

<a id="profile-declarations"></a>
### Profile declarations


<a id="purpose-11"></a>
#### Purpose


A document declares the canonical LML profiles it requires in its preamble: a
profile requirement with `require` and, where it binds the prefix itself, a
namespace declaration. A profile is a versioned canonical LML model; requiring
it imports its profile model classes into the vocabulary and declares the
version the document admits (Extension 12).

<a id="syntax-11"></a>
#### Syntax


**A profile requirement and its namespace declaration**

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

- **<1>** The Selagraph profile requirement
- **<2>** The Primmel profile requirement
====

**A profile requirement in a preamble group**

====
```text
preamble {
  require "selm/1.0"
  namespace selm {
    uri "https://www.selagraph.org/ns/selm#"
    prefix "selm"
  }
}
```

====

**The inline namespace form**

====
```text
namespace selm "https://www.selagraph.org/ns/selm#" prefix "selm"
```

====

**A version the profile does not admit**

====
```text
require "selm/2.0" <1>
```

- **<1>** A diagnostic: the profile version does not satisfy the requirement
====

<a id="notes-6"></a>
#### Notes


`require "<profile>/<version>"` names a profile and the version requirement it
admits: `1` admits every `1.x` version, `1.0` every `1.0.x` version and
`1.0.0` is exact. A foreign profile is `SG-Profile-003` (its data is preserved
losslessly and its semantics are refused); a version the profile does not
satisfy is `SG-Profile-002`; an invalid profile manifest is `SG-Profile-001`.

The `namespace` declaration binds the prefix of a required profile to its
namespace URI. The binding SHALL agree with the `namespace` and `uri` of the
profile manifest (a disagreement is a proposed diagnostic, not yet a shipped
code — see the roadmap note in R3). Where a document declares no `namespace`
declaration for a required profile, the manifest supplies the binding. The
inline form `namespace <prefix> "<uri>" prefix "<prefix>"` is the canonical LML
form.

`require` is a preamble declaration. An occurrence after the title or the first
block is content, not a profile requirement.

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming reader SHALL read a `require "<profile>/<version>"` declaration
   of the preamble as a profile requirement and a `namespace` declaration as
   the prefix-URI binding of a required profile.
2. A conforming reader SHALL report a foreign profile as `SG-Profile-003`, a
   version the profile does not satisfy as `SG-Profile-002` and an invalid
   profile manifest as `SG-Profile-001`; it SHALL report a `namespace`
   declaration that disagrees with the manifest (a proposed diagnostic; no
   shipped code).
3. A conforming reader SHALL resolve the profile model of a required profile
   into the document vocabulary, and SHALL NOT recognise a profile construct by
   a keyword of the parser.
4. A conforming reader SHALL treat a `require` or `namespace` declaration after
   the title or the first block as content.

<a id="the-document-title"></a>
### The document title


<a id="purpose-12"></a>
#### Purpose


The document title is the title of the root document node.

<a id="syntax-12"></a>
#### Syntax


**A titled document**

====
```text
= Cereals and pulses — Rice <1>

~~ Scope
type: iso-standard.section.scope

The scope.
```

- **<1>** The title of the root node
====

**An untitled document**

====
```text
~~ Scope
type: iso-standard.section.scope

The scope.
```

====

**A second title**

====
```text
= Rice
= A second title <1>
```

- **<1>** A diagnostic: a document has one title
====

<a id="notes-7"></a>
#### Notes


`== Scope` is not a heading: a heading is written with tildes.

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming reader SHALL read the document title from a line beginning with
   `=` and a space, and report a second title.
2. A conforming reader SHALL NOT treat a line beginning `==` as a heading.

<a id="headings"></a>
## Headings


<a id="the-tilde-ladder"></a>
### The tilde ladder


<a id="purpose-13"></a>
#### Purpose


A heading opens a section. Its depth is the number of tildes that introduce it,
from two to six.

<a id="syntax-13"></a>
#### Syntax


**The ladder**

====
```text
~~ Scope <1>
type: iso-standard.section.scope

The scope.

~~~ Physical characteristics <2>
type: iso-standard.section.clause

A depth-3 clause.

~~~~ Moisture
type: iso-standard.section.clause

A depth-4 clause.
```

- **<1>** A depth-2 section
- **<2>** A depth-3 section nested in the scope
====

**A heading with inline content**

====
```text
~~ The *accuracy* of the _method_
```

====

**A title with a footnote**

====
```text
~~ Moisture content in rice{ type: footnote | as defined in ISO 712 }
```

====

<a id="notes-8"></a>
#### Notes


The depth decides nesting, not meaning: what a section is stated by its type
value, never by its depth. A heading whose depth has no parent section is a
diagnostic. One tilde is not a heading; seven or more tildes is a diagnostic.

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming reader SHALL read a heading from two to six tildes, a space and
   a title.
2. A conforming reader SHALL capture the number of tildes as the depth.
3. A conforming reader SHALL nest a section inside the nearest open section of
   a lesser depth.

<a id="the-declaration-head-of-a-heading"></a>
### The declaration head of a heading


<a id="purpose-14"></a>
#### Purpose


The declaration head of a heading fills the slots of the section's class. It
immediately follows the heading line and ends at the first blank line or the
first non-declaration line.

<a id="syntax-14"></a>
#### Syntax


**A declaration head**

====
```text
~~ Scope
type: iso-standard.section.scope <1>
id: clause-1 <2>
obligation: normative
```

- **<1>** The class of the section
- **<2>** The identifier of the section
====

**A body line ends the head**

====
```text
~~ Scope
type: iso-standard.section.scope

The body begins after a blank line.
```

====

**A declaration in the body is content**

====
```text
~~ Scope
type: iso-standard.section.scope

The body is content. type: is not a declaration here.
```

====

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming reader SHALL read the declaration head from the lines
   immediately following the heading line and end it at the first blank line or
   non-declaration line.
2. A conforming reader SHALL report a head slot that resolves to no slot of the
   section's class as a diagnostic.

<a id="title-delegation-to-a-region"></a>
### Title delegation to a region


<a id="purpose-15"></a>
#### Purpose


A class may delegate its title to a **region**: a localized title the model
supplies. The heading states the delegation with `title-from:`, a slot of the
section class.

<a id="syntax-15"></a>
#### Syntax


**A delegated title**

====
```text
~~ <1>
type: iso-standard.section.foreword
title-from: iso-standard.foreword <2>
```

- **<1>** A heading with no literal title
- **<2>** The region that supplies the title in the language of the document
====

**A literal override**

====
```text
~~ Avant-propos <1>
type: iso-standard.section.foreword
```

- **<1>** A literal title overrides the region
====

**A heading with a type and a delegated title**

====
```text
~~ Normative references
type: iso-standard.section.normref
title-from: iso-standard.normref.title
```

====

<a id="notes-9"></a>
#### Notes


The region is resolved in the locale of the document; a region with no title
in that locale falls back through the fallback chain.

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming reader SHALL resolve `title-from` to the title of the named
   region in the locale of the document.
2. A conforming reader SHALL record a literal title as an override.

<a id="headings-with-no-title"></a>
### Headings with no title


<a id="purpose-16"></a>
#### Purpose


A heading may have no title. It is written as a bare tilde run: a line whose
only content is two to six tildes.

<a id="syntax-16"></a>
#### Syntax


**An untitled heading**

====
```text
~~ <1>
type: iso-standard.section.scope
id: untitled
```

- **<1>** A bare tilde run opens a section with no title
====

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming reader SHALL read a line whose only content is two to six
   tildes as a heading with no title.

<a id="inline-content-in-a-title"></a>
### Inline content in a title


<a id="purpose-17"></a>
#### Purpose


The title of a heading is inline content: the shared shorthand and inline
constructs may appear in it.

<a id="syntax-17"></a>
#### Syntax


====
```text
~~ The *accuracy* of the _method_
```

====

<a id="implementation-notes-17"></a>
#### Implementation notes


1. A conforming reader SHALL read the title of a heading as inline content.

<a id="nesting-styles"></a>
## Nesting styles


<a id="what-a-nesting-style-is"></a>
### What a nesting style is


<a id="purpose-18"></a>
#### Purpose


A construct nests its body in one of two styles: the **delimiter style**, in
which braces delimit a body, and the **indentation style**, in which a colon
opens a body and an indented run is the body. The style is a configuration of
the current context.

<a id="syntax-18"></a>
#### Syntax


**The delimiter style**

====
```text
{
type: requirement <1>
obligation: normative

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** Delimiters are the default
====

**The indentation style**

====
```text
document {
  nesting: indentation <1>
}

requirement: <2>
  obligation: normative

  The mass fraction of moisture shall not exceed 15 %.
```

- **<1>** The document context selects the indentation style
- **<2>** A type value and a colon open a typed block; the indented run is its body
====

**A context-level override**

====
```text
{
type: requirement
nesting: indentation <1>

obligation: normative
}
```

- **<1>** The override applies to the body of this context
====

<a id="notes-10"></a>
#### Notes


The nesting style is a configuration at the current context: `nesting:
delimiters` or `nesting: indentation`. It is inherited by nested contexts and
may be overridden in any context. The two styles produce the same graph.

<a id="implementation-notes-18"></a>
#### Implementation notes


1. A conforming reader SHALL read the nesting style from the `nesting:`
   configuration of the current context and inherit it into nested contexts.
2. A conforming reader SHALL default the nesting style to `delimiters`.
3. A conforming reader SHALL produce the same graph from the two styles.

<a id="the-indentation-style"></a>
### The indentation style


<a id="purpose-19"></a>
#### Purpose


In the indentation style, a key or a type value followed by a colon opens a
body and an indented run is the body; a dedent ends it.

<a id="syntax-19"></a>
#### Syntax


**A colon-opened group**

====
```text
identifier: <1>
  docnumber: 17301
  edition: 2
```

- **<1>** A key ending with a colon opens a group
====

**A typed block**

====
```text
requirement: <1>
  obligation: normative
  id: req-moisture

  The mass fraction of moisture shall not exceed 15 %.
```

- **<1>** A type value and a colon open a typed block
====

**A nested component**

====
```text
requirement:
  obligation: normative

  verification: <1>
    method: inspection
```

- **<1>** A deeper indent nests a component; the class comes from the parent slot
====

**Content under a heading**

====
```text
~~ Scope
  type: iso-standard.section.scope

  This is the scope. <1>
```

- **<1>** The indented run is the content of the section
====

**Headings by indentation**

====
```text
~~ Scope <1>
  type: iso-standard.section.scope

  ~~ Physical characteristics <2>
    type: iso-standard.section.clause

    A nested clause.
```

- **<1>** A depth-2 heading
- **<2>** The deeper indent makes this section a child of the scope
====

**An inconsistent indent**

====
```text
identifier:
  docnumber: 17301
   edition: 2 <1>
```

- **<1>** A diagnostic: the indent of the body is inconsistent
====

<a id="notes-11"></a>
#### Notes


In the indentation style a heading's depth is inferred from its indent as well
as, optionally, from the tilde count. Blank lines inside an indented body do
not end it. Indentation is spaces; a tab in indentation is a diagnostic. In
code, text blocks and pseudocode content, indentation is content.

<a id="implementation-notes-19"></a>
#### Implementation notes


1. A conforming reader SHALL end an indented body at a dedent.
2. A conforming reader SHALL report an inconsistent indent and a tab in
   indentation as diagnostics.
3. A conforming reader SHALL infer the depth of a heading from its indent in
   the indentation style.

<a id="blocks"></a>
## Blocks


<a id="the-brace-block"></a>
### The brace block


<a id="purpose-20"></a>
#### Purpose


A brace block is a block delimited by a brace on its own line and the matching
closing brace. Its declaration head states its type and fills its slots.

<a id="syntax-20"></a>
#### Syntax


**A typed block**

====
```text
{
type: requirement <1>
obligation: normative

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** The declaration head begins the body
====

**A one-line block**

====
```text
{ type: note | The sample is drawn from the consignment. } <1>
```

- **<1>** A block whose declaration list and content are on one line
====

**A nested block**

====
```text
{
type: requirement
obligation: normative

verification {
  method: inspection
}
}
```

====

**An unclosed block**

====
```text
{
type: note

This note is never closed. <1>
```

- **<1>** A diagnostic: the block is unclosed
====

<a id="notes-12"></a>
#### Notes


The braces must be alone on their lines, except for a one-line block, which
starts with `{` and ends with `}` and holds a declaration list and content
separated by a bar.

<a id="implementation-notes-20"></a>
#### Implementation notes


1. A conforming reader SHALL open a block at a line whose only non-whitespace
   character is `{` and close the innermost open block at a line whose only
   non-whitespace character is `}`.
2. A conforming reader SHALL read a line in block position that starts with `{`
   and ends with `}` as a one-line block.
3. A conforming reader SHALL report an unclosed block as a diagnostic.

<a id="the-declaration-head-of-a-block"></a>
### The declaration head of a block


<a id="purpose-21"></a>
#### Purpose


The declaration head of a block is the run of declarations at the top of the
block body.

<a id="syntax-21"></a>
#### Syntax


====
```text
{
type: requirement
obligation: normative <1>
id: req-moisture

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** A slot of the requirement class
====

<a id="notes-13"></a>
#### Notes


A block whose declaration head contains no `type:` is an anonymous block or a
group; a group keyed by a class-valued slot is a component of its parent.

<a id="implementation-notes-21"></a>
#### Implementation notes


1. A conforming reader SHALL read the declaration head from the lines at the
   top of the block body and end it at the first blank line or first
   non-declaration line.

<a id="anonymous-blocks-and-groups"></a>
### Anonymous blocks and groups


<a id="purpose-22"></a>
#### Purpose


A block whose declaration head contains no declaration is an anonymous block
whose content is blocks. A group keyed by a class-valued slot name is a
component of its parent.

<a id="syntax-22"></a>
#### Syntax


**An anonymous block**

====
```text
{
First paragraph.

Second paragraph.
}
```

====

**A component group**

====
```text
verification {
  method: inspection
}
```

====

<a id="implementation-notes-22"></a>
#### Implementation notes


1. A conforming reader SHALL read an empty-head block as an anonymous block.
2. A conforming reader SHALL resolve a group keyed by a class-valued slot of
   its parent as a component.

<a id="paragraphs"></a>
### Paragraphs


<a id="purpose-23"></a>
#### Purpose


A paragraph is one or more lines of text that do not start another block.

<a id="syntax-23"></a>
#### Syntax


====
```text
This is a paragraph.

This is another paragraph, written on
two lines.
```

====

<a id="notes-14"></a>
#### Notes


The lines of a paragraph are joined into one text run; a hard break is a
backslash at the end of the line.

<a id="implementation-notes-23"></a>
#### Implementation notes


1. A conforming reader SHALL end a paragraph at a blank line and join its lines
   into one text run.

<a id="lists"></a>
### Lists


<a id="purpose-24"></a>
#### Purpose


A list is a sequence of list items introduced by a list marker: `* ` or `- `
for an unordered list, `1. ` for an ordered list.

<a id="syntax-24"></a>
#### Syntax


====
```text
* one
* two
  * nested one
  * nested two

1. first
2. second
```

====

**An anchored item**

====
```text
* [[item-scope]] item one <1>
* item two
```

- **<1>** The item carries the identifier `item-scope`
====

<a id="implementation-notes-24"></a>
#### Implementation notes


1. A conforming reader SHALL read a list item from a line beginning with a list
   marker followed by a space, nesting by indentation.
2. A conforming reader SHALL read the content of an item as inline content.

<a id="code-fences"></a>
### Code fences


<a id="purpose-25"></a>
#### Purpose


A code block is a block whose content is source code in a named language.

<a id="syntax-25"></a>
#### Syntax


====
```text
```ruby
puts "Hello, world."
```
```

====

<a id="notes-15"></a>
#### Notes


The content between the fences is verbatim. An unclosed fence is closed at the
end of the document and reported.

<a id="implementation-notes-25"></a>
#### Implementation notes


1. A conforming reader SHALL preserve the content of a code block byte for byte.

<a id="tables"></a>
### Tables


<a id="purpose-26"></a>
#### Purpose


A table is a block of type `table`. A row begins with a bar; cells are
separated by a bar.

<a id="syntax-26"></a>
#### Syntax


====
```text
{
type: table
header-rows: 1

| Defect | in husked rice | in milled rice |
| Extraneous matter: organic | 1,0 | 0,5 |
}
```

====

**Anchored cells and a title**

====
```text
{
type: table
header-rows: 1
id: tbl-defects <1>
title: Maximum limits of defects

| Defect | in husked rice |
| [[def-organic]] Extraneous matter: organic | 1,0 |
}
```

- **<1>** The table is anchored under its identifier
====

<a id="implementation-notes-26"></a>
#### Implementation notes


1. A conforming reader SHALL split a row into cells at unescaped bars and
   report a row whose cell count differs from the header row.
2. A conforming reader SHALL read a cell as inline content.

<a id="verbatim-and-raw"></a>
### Verbatim and raw


<a id="purpose-27"></a>
#### Purpose


A verbatim block is not interpreted. A raw block is text for one target,
passed through by that target's projection.

<a id="syntax-27"></a>
#### Syntax


====
```text
{
type: verbatim

The text is preserved: \{ not an interpolation \}
}

{
type: raw
target: html <1>

<span>ready-made markup</span>
}
```

- **<1>** The HTML projection passes the content through
====

<a id="implementation-notes-27"></a>
#### Implementation notes


1. A conforming reader SHALL preserve a verbatim block without interpretation
   and preserve a raw block with its target; a raw block without a target is a
   diagnostic.

<a id="declarations"></a>
## Declarations


<a id="the-declaration-line"></a>
### The declaration line


<a id="purpose-28"></a>
#### Purpose


A declaration is a line of the form `key: value`. The key is a dotted name; the
value is one of the value forms of this chapter.

<a id="syntax-28"></a>
#### Syntax


**Phrases and scalars**

====
```text
obligation: normative <1>
docnumber: 17301
language: "en" <2>
```

- **<1>** A phrase to the end of the line
- **<2>** A quoted string
====

**A colon in the value**

====
The first colon separates the key from the value.

```text
title: Cereals: rice and pulses <1>
```

- **<1>** The value is `Cereals: rice and pulses`
====

**A boolean**

====
```text
draft: true
numbered: false
```

====

**A key with no value**

====
In a declaration head, a key with no value opens a group or asserts a boolean
where the slot is boolean.

```text
document {
  toc: <1>
}
```

- **<1>** Asserts the boolean setting
====

<a id="implementation-notes-28"></a>
#### Implementation notes


1. A conforming reader SHALL split a declaration at its first colon.
2. A conforming reader SHALL strip surrounding whitespace from the value and
   preserve internal whitespace.

<a id="dotted-keys"></a>
### Dotted keys


<a id="purpose-29"></a>
#### Purpose


A dotted key addresses a key in a nested group. It is the same declaration as a
nested group.

<a id="syntax-29"></a>
#### Syntax


====
```text
identifier.docnumber: 17301 <1>
title.en: "Foreword" <2>
```

- **<1>** The same as a group `identifier { docnumber: 17301 }`
- **<2>** The same as `title { en: "Foreword" }`
====

<a id="implementation-notes-29"></a>
#### Implementation notes


1. A conforming reader SHALL treat a dotted key as a path through nested groups
   and normalize it to the group form.

<a id="groups"></a>
### Groups


<a id="purpose-30"></a>
#### Purpose


A group is a declaration whose value is a set of declarations. It is written
`key { … }`, or `key:` followed by an indented run in the indentation style.

<a id="syntax-30"></a>
#### Syntax


**A group**

====
```text
identifier {
  docnumber: 17301 <1>
  edition: 2
}
```

- **<1>** A declaration inside the group
====

**Nested groups**

====
```text
title {
  en: "Foreword" <1>
  fr: "Avant-propos"
}
```

- **<1>** A localized string held as a map of locale tags
====

**An indented group**

====
```text
identifier:
  docnumber: 17301
  edition: 2
```

====

<a id="notes-16"></a>
#### Notes


A group has no colon before its brace; a map value has a colon before its
brace. The colon is the visible difference between `identifier { … }` and
`identifier: { … }`.

<a id="implementation-notes-30"></a>
#### Implementation notes


1. A conforming reader SHALL read `key { … }` as a group of declarations.
2. A conforming reader SHALL read `key:` followed by an indented run as the
   same group in the indentation style.

<a id="text-blocks"></a>
### Text blocks


<a id="purpose-31"></a>
#### Purpose


A text block is a literal text value. It is written `key: |` followed by an
indented run of text; the indentation is removed, a blank line separates
paragraphs, and a dedent ends the block.

<a id="syntax-31"></a>
#### Syntax


**A text block**

====
```text
abstract: | <1>
  Rice is the seed of the grass species Oryza sativa.

  It is grown in wet and dry conditions.
```

- **<1>** The bar opens the text block; the indented run is the text
====

**A literal brace in a text block**

====
```text
note: |
  A literal closing brace: \}
```

====

**Inline content in a text block**

====
The shared shorthand, inline constructs and references are read.

```text
note: |
  A note with **strong** text and a reference { xref(#clause-1) }.
```

====

<a id="notes-17"></a>
#### Notes


A text block is content: the shared shorthand, inline constructs and references
inside it are read as inline content. A single-line text value may be written
as a quoted string.

<a id="implementation-notes-31"></a>
#### Implementation notes


1. A conforming reader SHALL read a text block from `key: |` and the indented
   run that follows, removing the common indentation.
2. A conforming reader SHALL read the text block as inline content.

<a id="expression-values"></a>
### Expression values


<a id="purpose-32"></a>
#### Purpose


An expression value is a declaration whose value is computed. It is written
`key: = expr`.

<a id="syntax-32"></a>
#### Syntax


**An expression value**

====
```text
docnumber: = iso-standard.meta.identifier.docnumber <1>
count: = sections where type ~= "*.clause" |> count
```

- **<1>** The expression follows the equals sign
====

**An expression value holding a template call**

====
```text
term: = term-entry(#paddy)
```

====

**An expression value holding an inline construct**

====
An inline construct is a node expression.

```text
label: = { type: strong | the label }
```

====

<a id="notes-18"></a>
#### Notes


An expression value is distinguished from a map value by the equals sign:
`key: { … }` is a map literal, `key: = { … }` is an expression whose result is
a node.

<a id="implementation-notes-32"></a>
#### Implementation notes


1. A conforming reader SHALL evaluate an expression value and use its result as
   the value of the declaration.
2. A conforming reader SHALL report a failing expression as a diagnostic naming
   the expression and the step.

<a id="lists-and-maps"></a>
### Lists and maps


<a id="purpose-33"></a>
#### Purpose


A list is an ordered sequence of values written in square brackets. A map is an
ordered set of key-value entries written in braces after a colon.

<a id="syntax-33"></a>
#### Syntax


====
```text
subjects: [rice, maize, wheat] <1>
thresholds: [0, 0.5, 1]
empty: []
coordinate: {x: 1, y: 2} <2>
```

- **<1>** A list literal
- **<2>** A map literal
====

**A localized string as a map**

====
```text
title: {
  en: "Scope"
  fr: "Domaine d'application"
}
```

====

<a id="notes-19"></a>
#### Notes


A map value has a colon before its brace; a group has no colon. A map has no
class; a record is an instance of a model class.

<a id="implementation-notes-33"></a>
#### Implementation notes


1. A conforming reader SHALL read a square-bracket value as a list and a
   colon-brace value as a map, preserving order.
2. A conforming reader SHALL distinguish a map from a group by the colon before
   the brace.

<a id="structural-keys"></a>
### Structural keys


<a id="purpose-34"></a>
#### Purpose


Three declaration keys are structural: `type`, which names the class of a
node; `id`, which gives it an identifier; and `nesting`, which configures the
nesting style of a context. Every other key is a slot declared by a model.

<a id="syntax-34"></a>
#### Syntax


**The structural keys**

====
```text
{
type: requirement <1>
id: req-moisture <2>
nesting: indentation <3>

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** The class of the node
- **<2>** The identifier of the node
- **<3>** The nesting style of this context
====

**Model slots are not keywords**

====
`surface`, `format`, `target`, `locale` and `title-from` are slots of the
classes that declare them, not keywords of the parser.

```text
{
type: math.formula
surface: asciimath <1>
projection: mathml
}
```

- **<1>** A slot of the math model
====

<a id="implementation-notes-34"></a>
#### Implementation notes


1. A conforming reader SHALL reserve only `type`, `id` and `nesting` as
   structural keys.
2. A conforming reader SHALL resolve every other key as a slot of the node's
   class.

<a id="values-and-literals"></a>
## Values and literals


<a id="numbers"></a>
### Numbers


<a id="purpose-35"></a>
#### Purpose


A number is an integer or a decimal. The decimal separator is the full stop;
the syntax is locale-neutral.

<a id="syntax-35"></a>
#### Syntax


====
```text
42
3.14159
6.022e23
-7
```

====

**A locale decimal**

====
A comma decimal is a projection of the locale profile, not a literal.

```text
1.4 <1>
```

- **<1>** Projected as `1,4` in a French document
====

<a id="notes-20"></a>
#### Notes


A number with a thousands separator is a diagnostic. A comma decimal is written
only by a projection.

<a id="implementation-notes-35"></a>
#### Implementation notes


1. A conforming reader SHALL read a number with the full stop as its decimal
   separator and SHALL NOT accept a comma decimal.

<a id="quantities-and-units"></a>
### Quantities and units


<a id="purpose-36"></a>
#### Purpose


A quantity is a number with a unit, optionally with an uncertainty and
significant figures.

<a id="syntax-36"></a>
#### Syntax


====
```text
mass: 2.5 µg <1>
moisture: 15 % <2>
temperature: 25 °C
gravity: 9.80665 m/s²
```

- **<1>** A unit symbol after a space
- **<2>** The percent is a unit
====

**An uncertainty**

====
```text
mass: 2.5 ± 0.1 µg <1>
```

- **<1>** The uncertainty is a quantity of the same unit
====

<a id="notes-21"></a>
#### Notes


A quantity carries its significant figures: the digits written in its literal.
An operation on incompatible dimensions is a diagnostic; a conversion is
explicit.

<a id="implementation-notes-36"></a>
#### Implementation notes


1. A conforming reader SHALL read a quantity as a number, a unit expression and
   an optional uncertainty.
2. A conforming reader SHALL preserve the significant figures of a quantity.

<a id="strings"></a>
### Strings


<a id="purpose-37"></a>
#### Purpose


A string is written as a phrase, a quoted string or a text block. A quoted
string may carry escapes.

<a id="syntax-37"></a>
#### Syntax


**Quoted strings and escapes**

====
```text
title: "Cereals and pulses" <1>
pattern: "^[0-9]{4}$"
quote: "He said \"hello\"." <2>
line: "first\nsecond" <3>
```

- **<1>** A quoted string
- **<2>** An escaped quote
- **<3>** An escaped newline
====

**A raw string**

====
```text
regex: r"^\d+\.\d+$" <1>
```

- **<1>** A raw string: no escapes are processed
====

<a id="notes-22"></a>
#### Notes


A phrase and a quoted string are both strings; the quoted form suppresses
interpolation. A text block is the multi-line form.

<a id="implementation-notes-37"></a>
#### Implementation notes


1. A conforming reader SHALL read a quoted string with the escapes `\"`, `\\`,
   `\n`, `\t`, `\r` and `\uXXXX`.
2. A conforming reader SHALL read `r"…"` as a raw string without escapes.

<a id="dates-times-and-intervals"></a>
### Dates, times and intervals


<a id="purpose-38"></a>
#### Purpose


A date, a time, a duration and an interval are ISO 8601 values.

<a id="syntax-38"></a>
#### Syntax


====
```text
revdate: 2016-05-01 <1>
created: 2016-05-01T09:00:00Z
year: 2016 <2>
month: 2016-05
period: P30D <3>
interval: 2016-01-01/2017-01-01 <4>
```

- **<1>** A day
- **<2>** A year
- **<3>** A duration
- **<4>** An interval
====

<a id="notes-23"></a>
#### Notes


A date states the precision at which it is written and does not gain another.

<a id="implementation-notes-38"></a>
#### Implementation notes


1. A conforming reader SHALL read a date, time, duration and interval as ISO
   8601 values and preserve their precision.

<a id="ranges"></a>
### Ranges


<a id="purpose-39"></a>
#### Purpose


A range is a sequence from a start to an end, inclusive (`..`) or exclusive
(`..<`).

<a id="syntax-39"></a>
#### Syntax


====
```text
1..10 <1>
1..<10 <2>
2016-01-01..2016-12-31
```

- **<1>** Both ends are included
- **<2>** The end is not included
====

<a id="implementation-notes-39"></a>
#### Implementation notes


1. A conforming reader SHALL read `..` as an inclusive and `..<` as an
   exclusive range.

<a id="references"></a>
### References


<a id="purpose-40"></a>
#### Purpose


A reference is written `#id` and points to the node carrying the identifier.

<a id="syntax-40"></a>
#### Syntax


====
```text
related: #clause-1 <1>
See { xref(#clause-7) }.
```

- **<1>** A reference as a value
====

**A path from a reference**

====
```text
title: = #clause-7.title <1>
```

- **<1>** A step from the referenced node
====

<a id="implementation-notes-40"></a>
#### Implementation notes


1. A conforming reader SHALL resolve a reference to the node carrying the
   identifier, and preserve and report an unresolved reference.

<a id="records-and-nodes"></a>
### Records and nodes


<a id="purpose-41"></a>
#### Purpose


A record is an instance of a model class. A node value is a node of the graph,
spliced into content or into a slot.

<a id="syntax-41"></a>
#### Syntax


**A record**

====
```text
identifier {
  docnumber: 17301
  edition: 2
}
```

====

**A node value**

====
```text
label: = { type: link, target: "https://www.iso.org" | the ISO website }
```

====

<a id="implementation-notes-41"></a>
#### Implementation notes


1. A conforming reader SHALL read a group whose slot type is a class as an
   instance of that class.
2. A conforming reader SHALL splice a node value as content or as a slot value.

<a id="formulas"></a>
### Formulas


<a id="purpose-42"></a>
#### Purpose


A formula is a semantic formula tree. It is written in a formula surface and
read into its model.

<a id="syntax-42"></a>
#### Syntax


====
```text
{
type: math.formula
surface: asciimath

t_90
}
```

====

**An inline formula**

====
```text
The time is { type: math.formula, surface: asciimath | t_90 }.
```

====

<a id="implementation-notes-42"></a>
#### Implementation notes


1. A conforming reader SHALL read a formula from its surface into its model and
   preserve its text.

<a id="locale-and-localized-values"></a>
### Locale and localized values


<a id="purpose-43"></a>
#### Purpose


The locale of a node is declared with `locale`. A localized value is a map from
locale tags to strings.

<a id="syntax-43"></a>
#### Syntax


**A locale**

====
```text
meta {
  locale: "ja-Hira" <1>
  revdate: 2016-05-01
}
```

- **<1>** A language and script locale tag
====

**A localized value**

====
```text
title: {
  en: "Scope"
  fr: "Domaine d'application"
  ja: "適用範囲"
}
```

====

**A localized text block**

====
```text
abstract: {
  en: |
    Rice is the seed of the grass species Oryza sativa.
  fr: |
    Le riz est la semence de l'espèce Oryza sativa.
}
```

====

**A conversion tag**

====
`tag` names an ISO 24229 conversion system where a value is a conversion.

```text
text: {
  ja: "東京"
  ja-Latn: "Tōkyō" <1>
}

tag: "UN:ja-Jpan:Latn:2017"
```

- **<1>** A transliteration variant
====

<a id="notes-24"></a>
#### Notes


Direction and script are derived from the locale tag. `tag` is used only for a
conversion system.

<a id="implementation-notes-43"></a>
#### Implementation notes


1. A conforming reader SHALL read `locale` as the locale of a node.
2. A conforming reader SHALL read a localized value as a map from locale tags
   to strings and resolve it in the locale of the node.

<a id="typed-constructs"></a>
## Typed constructs


<a id="type-values"></a>
### Type values


<a id="purpose-44"></a>
#### Purpose


A type value names the class of a node. Its first segment names the model; the
remaining segments are the class path in that model.

<a id="syntax-44"></a>
#### Syntax


**A type value**

====
```text
type: iso-standard.section.scope <1>
```

- **<1>** The model `iso-standard`; the class path `section.scope`
====

**A class name's spelling**

====
A class named `Scope` is spelled `scope`; `IsoIdentifier` is spelled
`iso-identifier`.

```text
type: rice.iso-identifier
```

====

**An unresolved type value**

====
```text
{
type: unknown.module.clause <1>

The content is preserved.
}
```

- **<1>** A diagnostic: no such type
====

<a id="notes-25"></a>
#### Notes


A type value whose first segment names no imported model is unresolved. A model
may declare an explicit spelling for a class whose case boundaries are
ambiguous.

<a id="implementation-notes-44"></a>
#### Implementation notes


1. A conforming reader SHALL resolve a type value by its first segment against
   the loaded models and walk the class path in that model.
2. A conforming reader SHALL apply the class-name case rule of the model and
   honour an explicit spelling declared by the model.
3. A conforming reader SHALL preserve and report a type value that does not
   resolve.

<a id="slot-first-components"></a>
### Slot-first components


<a id="purpose-45"></a>
#### Purpose


A class-valued slot is filled by a group keyed by the slot name. The class of
the component comes from the content model of the parent class; a `type:`
inside the component selects a class where the slot admits a union.

<a id="syntax-45"></a>
#### Syntax


**A slot-first component**

====
```text
{
type: requirement
obligation: normative

verification { <1>
  method: inspection
}
}
```

- **<1>** The slot `verification` is filled; its class comes from the parent
====

**A repeated slot**

====
```text
{
type: requirement
obligation: normative

verification { method: inspection }
verification { method: calculation }
}
```

====

**A union slot with an explicit type**

====
```text
{
type: requirement
obligation: normative

verification {
  type: test.calculation <1>
  method: calculation
}
}
```

- **<1>** The slot admits several classes; the type selects one
====

**A component with no slot**

====
```text
{
type: requirement
obligation: normative

nosuchslot { <1>
  method: inspection
}
}
```

- **<1>** A diagnostic: `nosuchslot` is not a slot of the requirement class
====

<a id="notes-26"></a>
#### Notes


The slot-first form is the canonical way to fill a model: the document writes
the slots the model declares. The type-path form (`type:
requirement.verification`) remains available where a slot is not named by the
parent or where a union must be selected.

<a id="implementation-notes-45"></a>
#### Implementation notes


1. A conforming reader SHALL resolve a group keyed by a class-valued slot of
   the parent class as a component filling that slot.
2. A conforming reader SHALL resolve the class of the component from the slot
   and select a union member when the component declares a `type:`.
3. A conforming reader SHALL report a group whose key names no slot of the
   parent as a diagnostic.

<a id="the-content-model"></a>
### The content model


<a id="purpose-46"></a>
#### Purpose


The content model of a class states the children its content requires and
admits. The model, not the syntax, decides what a section may contain.

<a id="syntax-46"></a>
#### Syntax


**A content model declaration**

====
```selm
profile rice {
  class Clause {
    role: section
    content: {
      requires: [title, statement]
      allows: [clause, note, table, formula, list]
    }
  }
}
```

====

**A child that is not allowed**

====
```text
~~ Scope
type: rice.scope

nosuchchild {
  type: rice.unknown-child <1>
}
```

- **<1>** A diagnostic: the child is not allowed
====

<a id="implementation-notes-46"></a>
#### Implementation notes


1. A conforming reader SHALL check the children of a node against the content
   model of its class.
2. A conforming reader SHALL report a missing required child and a child not
   allowed as diagnostics.

<a id="inline-constructs"></a>
## Inline constructs


<a id="the-shared-shorthand"></a>
### The shared shorthand


<a id="purpose-47"></a>
#### Purpose


The shared shorthand is the small set of inline spellings that AsciiDoc and
Markdown share. It is always available in inline content.

<a id="syntax-47"></a>
#### Syntax


====
```text
This is **strong** and this is _emphasised_. <1>
Use `print()` and H^2^O, and the symbol t~90~. <2>
~~strike~~ and ==highlight== <3>
```

- **<1>** Strong and emphasis
- **<2>** Code, superscript and subscript
- **<3>** Strike and highlight
====

**The shorthand set**

====
| Spelling | Meaning |
| --- | --- |
| `**text**` | strong |
| `_text_` | emphasis |
| `` `text` `` | code |
| `^text^` | superscript |
| `~text~` | subscript |
| `~~text~~` | strike |
| `==text==` | highlight |

====

<a id="notes-27"></a>
#### Notes


A shorthand expands to the inline construct of its type: `**text**` expands to
`{ type: strong | text }`.

<a id="implementation-notes-47"></a>
#### Implementation notes


1. A conforming reader SHALL read every shorthand of the shared set and expand
   it to an inline construct.

<a id="the-inline-construct"></a>
### The inline construct


<a id="purpose-48"></a>
#### Purpose


An inline construct is a typed inline node written
`{ type: … | content }`. The declaration list begins with `type:`; the content
after the bar is optional.

<a id="syntax-48"></a>
#### Syntax


**An inline construct**

====
```text
{ type: underline | this is underlined } <1>
{ type: index-term, term: "rice" } <2>
```

- **<1>** A typed inline with content
- **<2>** A typed inline with no content
====

**Several slots**

====
```text
{ type: ruby, annotation: とうきょう, locale: "ja-Hira" | 東京 }
```

====

**A literal bar**

====
```text
{ type: note | a \| b }
```

====

<a id="notes-28"></a>
#### Notes


The separator is the first top-level bar. The declaration list must begin with
`type:`; there is no bare type word.

<a id="implementation-notes-48"></a>
#### Implementation notes


1. A conforming reader SHALL read an inline construct from a brace-delimited
   declaration list beginning with `type:`, a bar and optional inline content.
2. A conforming reader SHALL read the content of an inline construct as inline
   content.

<a id="interpolation-2"></a>
### Interpolation


<a id="purpose-49"></a>
#### Purpose


An interpolation splices the value of an expression into content. It is written
`{ expr }`.

<a id="syntax-49"></a>
#### Syntax


====
```text
The symbol { math("t_90") } is the time for 90 % of the kernels. <1>
There are { sections where type ~= "*.clause" |> count } clauses. <2>
See { xref(#clause-7) }. <3>
```

- **<1>** A function call
- **<2>** An expression over the graph
- **<3>** A template call
====

<a id="notes-29"></a>
#### Notes


A braced span in content whose first declaration is `type:` is an inline
construct; otherwise it is an interpolation. An interpolation may contain
pipelines written with `|>`; the single bar is reserved for the inline
separator.

<a id="implementation-notes-49"></a>
#### Implementation notes


1. A conforming reader SHALL evaluate an interpolation and splice its result as
   content.
2. A conforming reader SHALL resolve a braced span in content by the `type:`
   rule.

<a id="the-brace-position"></a>
### The brace position


<a id="purpose-50"></a>
#### Purpose


A brace can begin a block, a group, a map, a text block, an expression value,
an inline construct or an interpolation. The position and the syntax decide
which.

<a id="syntax-50"></a>
#### Syntax


**The brace positions**

====
```text
{
type: note

A block.
}

identifier { docnumber: 17301 } <1>

coordinate: {x: 1, y: 2} <2>

abstract: |
  A text block.

label: = { type: strong | word } <3>

The { type: strong | word } is strong. <4>

There are { count(sections) } sections. <5>
```

- **<1>** After a key with no colon: a group
- **<2>** After a colon: a map
- **<3>** After `= `: an expression value
- **<4>** In content with a `type:` declaration: an inline construct
- **<5>** In content without a declaration: an interpolation
====

<a id="notes-30"></a>
#### Notes


The colon is the visible discriminator: `key { … }` is a group, `key: { … }`
is a map, `key: |` is a text block, `key: = …` is an expression value.

<a id="implementation-notes-50"></a>
#### Implementation notes


1. A conforming reader SHALL resolve a brace alone on a line as a block
   delimiter.
2. A conforming reader SHALL resolve a brace after a key without a colon as a
   group and after a colon as a map.
3. A conforming reader SHALL resolve a brace in content by the `type:` rule.

<a id="inline-nodes-of-the-document-model"></a>
### Inline nodes of the document model


<a id="purpose-51"></a>
#### Purpose


The document model declares inline nodes: the footnote, the link, the citation,
the ruby annotation and the index term. Each is an inline construct of a type
value.

<a id="syntax-51"></a>
#### Syntax


**A footnote**

====
```text
The moisture{ type: footnote | determined as in ISO 712 } is measured.
```

====

**A link**

====
```text
{ type: link, target: "https://www.iso.org", title: "ISO" | the ISO website }
```

====

**A citation**

====
```text
{ type: citation, target: #iso712, locality: "clause 4" | ISO 712 }
```

====

**An index term**

====
```text
Rice{ type: index-term, term: "rice" } is the seed of Oryza sativa.
```

====

<a id="implementation-notes-51"></a>
#### Implementation notes


1. A conforming reader SHALL resolve an inline node by its type value against
   the loaded vocabulary.

<a id="anchors-and-references"></a>
## Anchors and references


<a id="identifiers"></a>
### Identifiers


<a id="purpose-52"></a>
#### Purpose


An identifier is the name by which a reference finds a node. It is declared by
`id:` in a declaration head or by an anchor line before a construct.

<a id="syntax-52"></a>
#### Syntax


====
```text
{
type: requirement
id: req-moisture <1>

The mass fraction of moisture shall not exceed 15 %.
}
```

- **<1>** The node is anchored under `req-moisture`
====

**An anchor line**

====
```text
[[clause-7]] <1>
~~ Test report
type: iso-standard.section.clause
```

- **<1>** The anchor line gives the heading its identifier
====

<a id="notes-31"></a>
#### Notes


An identifier is unique in a document. `[[id]]` is the surface spelling of an
anchor for a construct that has no declaration head; `id:` is the canonical
spelling.

<a id="implementation-notes-52"></a>
#### Implementation notes


1. A conforming reader SHALL assign the identifier of a node from `id:` or its
   anchor line, and report a duplicate identifier.

<a id="cross-references"></a>
### Cross-references


<a id="purpose-53"></a>
#### Purpose


A cross-reference names a node and produces the reference text of that node. It
is written `xref(#id)`, with an optional locality and style.

<a id="syntax-53"></a>
#### Syntax


====
```text
See { xref(#clause-7) }.
See { xref(#iso712, locality: "clause 4") }.
See { xref(#clause-7, style: short) }.
```

====

**A cross-document reference**

====
A reference to an included document names the include alias and the anchor.

```text
See { xref(#annex-a#clause-7) }.
```

====

<a id="notes-32"></a>
#### Notes


The core reference is the `#` path; `xref`, the locality and the style are
model constructs over it. One reference grammar serves the document, its
includes and its citations.

<a id="implementation-notes-53"></a>
#### Implementation notes


1. A conforming reader SHALL resolve a cross-reference to the node carrying the
   identifier, including an included document's alias.
2. A conforming reader SHALL derive the reference text from the target, the
   locality and the style.

<a id="anchor-aliases"></a>
### Anchor aliases


<a id="purpose-54"></a>
#### Purpose


A node may carry further identifiers by which a reference finds it: aliases and
a source identifier.

<a id="syntax-54"></a>
#### Syntax


====
```text
~~ Test report
type: iso-standard.section.clause
id: clause-7
aliases: [test-report, clause-test-report] <1>
source-id: ISO17301-7 <2>
```

- **<1>** Additional identifiers
- **<2>** The identifier in the source document
====

<a id="implementation-notes-54"></a>
#### Implementation notes


1. A conforming reader SHALL resolve a reference by an identifier, an alias or a
   source identifier.

<a id="include"></a>
## Include


<a id="the-include-construct"></a>
### The include construct


<a id="purpose-55"></a>
#### Purpose


`include` includes the root instance of another document at the current
position.

<a id="syntax-55"></a>
#### Syntax


====
```text
include "clause6.sel" <1>
include "annexes/annex-a.sel" as annex-a <2>
```

- **<1>** The root instance takes the position of the include
- **<2>** The name binds the included document's anchors
====

<a id="notes-33"></a>
#### Notes


An include is resolved before evaluation. The included document is read by its
surface; its anchors enter the anchor table under the include name.

<a id="implementation-notes-55"></a>
#### Implementation notes


1. A conforming reader SHALL resolve an include before evaluation and add the
   included anchors under the include name.
2. A conforming reader SHALL report a missing include, an include cycle and a
   type mismatch as diagnostics.

<a id="expressions"></a>
## Expressions


<a id="primary-expressions"></a>
### Primary expressions


<a id="purpose-56"></a>
#### Purpose


A primary expression is a literal, a name or a parenthesised expression.

<a id="syntax-56"></a>
#### Syntax


====
```text
42
"text"
[1, 2, 3]
this
self <1>
parent
root
doc
modules
types
```

- **<1>** `this` and `self` are the current node
====

<a id="notes-34"></a>
#### Notes


Any other name resolves as a slot of the current node, a function of a loaded
module or a value of the vocabulary.

<a id="implementation-notes-56"></a>
#### Implementation notes


1. A conforming reader SHALL evaluate a literal to its value and a name by
   resolving it in the current context.
2. A conforming reader SHALL accept `this` and `self` as the current-node axis.

<a id="operators-and-precedence"></a>
### Operators and precedence


<a id="purpose-57"></a>
#### Purpose


Operators combine expressions. The precedence decides which operator binds an
operand first.

<a id="syntax-57"></a>
#### Syntax


**Arithmetic and comparison**

====
```text
1 + 2 * 3 <1>
a == b <2>
a in xs <3>
```

- **<1>** Multiplication binds first
- **<2>** Equality
- **<3>** Membership
====

**Type tests and ranges**

====
```text
type ~= "*.clause" <1>
t <: iso-standard.section <2>
1..10 <3>
```

- **<1>** A type pattern
- **<2>** A subtype test
- **<3>** A range
====

**Conditional, coalescing and match**

====
```text
a ?? "default" <1>
if this.has-children then count(sections) else 0 <2>
match kind { "clause" -> "Clause", "annex" -> "Annex", else -> kind } <3>
```

- **<1>** Nil coalescing
- **<2>** A conditional expression
- **<3>** A match expression
====

**The precedence table**

====
| Precedence | Operators |
| --- | --- |
| 1 | primary: literal, name, parenthesised expression, lambda |
| 2 | postfix: `.step`, `[index]`, `[? predicate]`, `?`, `?.step`, call |
| 3 | unary: `-`, `not` |
| 4 | `^` |
| 5 | `*`, `/`, `mod` |
| 6 | `+`, `-` |
| 7 | `..`, `..<` |
| 8 | `<:`, `~=` |
| 9 | `==`, `!=`, `<`, `<=`, `>`, `>=` |
| 10 | `in`, `not in` |
| 11 | `??` |
| 12 | `and` |
| 13 | `or` |
| 14 | `\|>` |
| 15 | `if … then … else …`, `match` |

====

<a id="notes-35"></a>
#### Notes


The pipeline `|>` is the only pipe. There is no single-bar filter: the bar is
reserved for the inline construct separator and the table cell. `match` has
`pattern -> result` arms and an optional `else`.

<a id="implementation-notes-57"></a>
#### Implementation notes


1. A conforming reader SHALL evaluate operators with this precedence and
   associativity.
2. A conforming reader SHALL require a boolean for `and`, `or`, `not` and every
   condition.

<a id="paths-and-axes"></a>
### Paths and axes


<a id="purpose-58"></a>
#### Purpose


A path walks the graph from an axis with steps: a slot name, an index, a
wildcard or a predicate.

<a id="syntax-58"></a>
#### Syntax


====
```text
this.sections <1>
self.sections <2>
parent.title <3>
root.meta.locale <4>
```

- **<1>** The `sections` slot of the current node
- **<2>** The same path through the alias `self`
- **<3>** The `title` slot of the parent
- **<4>** A path from the root
====

**Index and wildcard**

====
```text
sections[0] <1>
sections[-1] <2>
parent.* <3>
```

- **<1>** The first element
- **<2>** The last element
- **<3>** Every child of the parent
====

**A step from a reference**

====
```text
#clause-7.title
```

====

<a id="implementation-notes-58"></a>
#### Implementation notes


1. A conforming reader SHALL evaluate a path from its axis through its steps.
2. A conforming reader SHALL evaluate a step that names no existing slot as a
   diagnostic and a step that selects no node to an empty list.

<a id="predicates"></a>
### Predicates


<a id="purpose-59"></a>
#### Purpose


A predicate is a boolean expression that selects path nodes. It is written
`where` after a path, or `[? … ]` after a step.

<a id="syntax-59"></a>
#### Syntax


**A where predicate**

====
```text
sections where type ~= "*.clause" <1>
sections where obligation == "normative" <2>
```

- **<1>** Selects the clauses
- **<2>** Selects the normative nodes
====

**A bracket predicate**

====
```text
sections[? type ~= "*.clause"] <1>
```

- **<1>** The same predicate in the bracket form
====

**A predicate that is not boolean**

====
```text
sections[? count(sections)] <1>
```

- **<1>** A diagnostic: the predicate is a number
====

<a id="notes-36"></a>
#### Notes


`[i]` is an index and requires an integer; `[? … ]` is a predicate and requires
a boolean. The two forms are distinct.

<a id="implementation-notes-59"></a>
#### Implementation notes


1. A conforming reader SHALL evaluate a predicate for each node the step
   selects and keep the node when the predicate is true.
2. A conforming reader SHALL require an integer for an index and a boolean for
   a predicate.

<a id="pipelines"></a>
### Pipelines


<a id="purpose-60"></a>
#### Purpose


A pipeline chains operations left to right with `|>`.

<a id="syntax-60"></a>
#### Syntax


**A pipeline**

====
```text
sections |> count <1>
sections |> filter((s) -> s.obligation == "normative") |> count <2>
terms |> sort(by: "designation") |> map((t) -> t.designation) |> join(", ") <3>
```

- **<1>** One operation
- **<2>** A filter and a count
- **<3>** A sort, a map and a join
====

**A type as an operation**

====
A type name in a pipeline builds a typed inline node.

```text
"東京" |> ruby(annotation: "とうきょう") <1>
```

- **<1>** An inline node of type `ruby`
====

<a id="notes-37"></a>
#### Notes


A filter is a function applied in a pipeline. The single bar `|` is not an
operator: it is the inline construct separator and the table cell separator.

<a id="implementation-notes-60"></a>
#### Implementation notes


1. A conforming reader SHALL chain a pipeline left to right, passing the value
   on the left as the first argument of the operation on the right.
2. A conforming reader SHALL resolve an operation that is a type as a typed
   node constructor.

<a id="calls-and-lambdas"></a>
### Calls and lambdas


<a id="purpose-61"></a>
#### Purpose


A call applies a function to arguments. A lambda is an anonymous function value.

<a id="syntax-61"></a>
#### Syntax


====
```text
count(sections)
convert(2.5 µg, to: "g") <1>
round(3.14159, digits: 3)
```

- **<1>** A named argument
====

**A method call**

====
```text
xs.count()
s.split(",")
```

====

**A lambda**

====
```text
terms |> map((t) -> t.designation) |> join(", ")
sections |> filter((s) -> s.obligation == "normative")
```

====

<a id="implementation-notes-61"></a>
#### Implementation notes


1. A conforming reader SHALL check a call against the signature of the
   function.
2. A conforming reader SHALL report a call of the wrong arity or argument type
   as a diagnostic.

<a id="match"></a>
### Match


<a id="purpose-62"></a>
#### Purpose


A `match` expression selects a result by matching a value against patterns.

<a id="syntax-62"></a>
#### Syntax


====
```text
match kind {
  "clause" -> "Clause"
  "annex" -> "Annex"
  else -> kind
}
```

====

**A match on a type**

====
```text
match node {
  node <: iso-standard.section -> node.title
  else -> ""
}
```

====

<a id="implementation-notes-62"></a>
#### Implementation notes


1. A conforming reader SHALL evaluate a `match` expression by trying its arms
   in order and using `else` when no arm matches.
2. A conforming reader SHALL report a `match` with no matching arm and no
   `else` as a diagnostic.

<a id="strictness-and-the-result-algebra"></a>
### Strictness and the result algebra


<a id="purpose-63"></a>
#### Purpose


An expression is strict: a condition is a boolean, an unresolved step is a
diagnostic, and a step that selects nothing is an empty list.

<a id="syntax-63"></a>
#### Syntax


====
```text
if this.has-children then count(sections) else 0 <1>
if sections then 1 else 0 <2>
```

- **<1>** A boolean condition
- **<2>** A diagnostic: a list is not a boolean
====

**Result splicing**

====
```text
The document has { sections where type ~= "*.clause" |> count } clauses. <1>
See { #clause-7.title }. <2>
```

- **<1>** A scalar spliced as text
- **<2>** A node spliced as content
====

<a id="notes-38"></a>
#### Notes


`??` and `?.` handle nil explicitly; they apply to a value that evaluated to
nil, not to a name that does not exist.

<a id="implementation-notes-63"></a>
#### Implementation notes


1. A conforming reader SHALL require a boolean condition.
2. A conforming reader SHALL report an unresolved step, name or call as a
   diagnostic.
3. A conforming reader SHALL splice a node as content, a list elementwise and a
   scalar as text.

<a id="conformance-2"></a>
## Conformance


A conforming Selagraph reader SHALL:

- parse the lexical model, the document form, headings, nesting styles, blocks,
  declarations, values, typed constructs and inline constructs of this
  document;
- resolve the nesting style from the configuration of the current context;
- reserve only `type`, `id` and `nesting` as structural keys and resolve every
  other key as a model slot;
- resolve a type value by its first segment against the loaded models and walk
  its class path;
- read an inline construct by its `type:` declaration and an interpolation by
  its expression;
- evaluate expressions with the precedence and associativity of this document,
  with `|>` as the only pipe;
- require a boolean for every condition and an integer for every index;
- preserve and report a construct whose type value, name, filter, reference or
  expression does not resolve;
- read a profile requirement `require "<profile>/<version>"` and a `namespace`
  declaration of the preamble, and resolve the profile model into the
  vocabulary (Extension 12);
- produce the same graph from the two nesting styles.

<a id="bibliography"></a>
## Bibliography


- **Core 0** Selagraph Core 0, The model graph
- **Core II** Selagraph Core II, Models and evaluation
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
