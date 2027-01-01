<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-surfaces/document.adoc · Extension 2 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-surfaces/ -->

# Selagraph Extension 2: Surfaces and data

**Extension 2** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-surfaces/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-surfaces/document.adoc)

**Foreword**

This document is the second of the Selagraph Extension documents. It specifies
the surface extension point: how a text form reads into the model graph
and writes from it, how the ASCII surfaces of the domain models are written,
how data enters a document, and how a document includes another.

<a id="introduction"></a>
## Introduction


A surface is a text form with a parse and a render operation, bound to a type.
The native Selagraph syntax is one surface; AsciiDoc, Markdown,
reStructuredText and CHAM are document surfaces over the same model; the ASCII
surfaces of the domain models — asciimath, asciiunits, asciichem, a pubid
string, Mermaid, PlantUML — read compact text forms into model instances.

Data enters a document in the same way: a data block declares its type and its
format and is read into instances of the type from JSON, YAML, canonical LML,
TOML or a table. Inclusion brings the root instance of another document into the graph.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- states the surface contract: a parse and a render bound to a type;
- specifies the document surfaces and the ASCII surfaces;
- specifies data blocks, their formats (including canonical LML 1.0) and the wire mappings;
- specifies inclusion and embedding;
- specifies identity: the identity a model instance may carry;
- gives a worked example of a surface and a data block.

<a id="conformance"></a>
### Conformance


A conforming surface SHALL be a parse/render pair bound to a type, and SHALL
parse the text form it claims into the model graph and render it back to
the same graph.

A conforming processor SHALL read a data block in every format this document
names, according to the mapping the model declares.

A conforming processor SHALL resolve an include before evaluation and SHALL
report a missing include, an include cycle or a type mismatch as a diagnostic.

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
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 6** Selagraph Extension 6, Types and values
- **Extension 9** Selagraph Extension 9, Domain models
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="surface"></a>
### surface


A text form with a parse and a render operation, bound to a type.

<a id="parse"></a>
### parse


The operation that reads a surface text into a model instance.

<a id="render"></a>
### render


The operation that writes a model instance back into a surface text.

<a id="document-surface"></a>
### document surface


A surface that reads a whole document: the native syntax, AsciiDoc, Markdown,
reStructuredText or CHAM.

<a id="ascii-surface"></a>
### ASCII surface


A compact ASCII text form of a model, such as asciimath, asciiunits,
asciichem, a pubid string, Mermaid or PlantUML.

<a id="data-block"></a>
### data block


A block whose type, format and content are read into instances of its type.

<a id="wire-mapping"></a>
### wire mapping


The binding declared by a model from a slot to its name in a wire format.

<a id="inclusion"></a>
### inclusion


The inclusion of the root instance of another document at a position in the
graph.

<a id="embedding"></a>
### embedding


Inclusion where the included document is a document instance filling a slot of
a class.

<a id="identity"></a>
### identity


A value that identifies a model instance externally, such as an InChI, a DOI, a
pubid or a URN.

<a id="the-surface-contract"></a>
## The surface contract


<a id="what-a-surface-is"></a>
### What a surface is


<a id="purpose"></a>
#### Purpose


A surface is a parse and a render bound to a type. Its parse reads the surface
syntax into a model instance of the type; its render writes an instance back
into the surface syntax.

<a id="syntax"></a>
#### Syntax


**A surface in use**

====
A formula is written in the asciimath surface and read into the math model.

```text
{
type: math.formula
surface: asciimath <1>
t_90 = (0.5 (x - mu)^2) / sigma
}
```

- **<1>** The surface names the text form
====

**A surface declaration**

====
A model declares its surface with a parse and a render.

```selm
profile math {
  surface asciimath {
    parse: ... <1>
    render: ... <2>
  }
}
```

- **<1>** Reads the surface into the model
- **<2>** Writes the model into the surface
====

<a id="notes"></a>
#### Notes


A parse has no effect; a render is a function of the instance and the surface
options. Both are pure.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming surface SHALL declare the type it reads and writes.
2. A conforming surface SHALL be pure in both directions.

<a id="declaring-a-surface"></a>
### Declaring a surface


<a id="purpose-2"></a>
#### Purpose


A surface is declared in the document profile of a model. Its grammar is a
grammar artifact.

<a id="syntax-2"></a>
#### Syntax


**A surface declaration**

====
The declaration names the surface, its type and its operations.

```selm
profile math {
  surface asciimath {
    parse: asciimath-parse
    render: asciimath-render
  }
}
```

====

**A surface with options**

====
A surface may read options from its block.

```text
{
type: math.formula
surface: asciimath
numbered: true <1>

t_90
}
```

- **<1>** An option of the surface
====

<a id="notes-2"></a>
#### Notes


A surface whose grammar does not compile is unavailable, and a diagnostic names
it.

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL read a surface declaration of a model.
2. A conforming processor SHALL report a surface that cannot be compiled as a
   diagnostic.

<a id="round-trip"></a>
### Round trip


<a id="purpose-3"></a>
#### Purpose


A surface round-trips when its parse, render and parse again produce the same
graph.

<a id="syntax-3"></a>
#### Syntax


**A round trip**

====
Parse, render and parse again; the two graphs are equal.

```text
parse(text) → graph
render(graph) → text
parse(text) → graph
```

====

<a id="notes-3"></a>
#### Notes


A surface that parses a text to an instance and renders the instance to a
different text has a different graph on the second parse; the difference is a
surface defect.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming surface SHALL round-trip to the same graph.
2. A conforming processor SHALL report a surface that does not round-trip.

<a id="document-surfaces"></a>
## Document surfaces


<a id="the-native-syntax"></a>
### The native syntax


<a id="purpose-4"></a>
#### Purpose


The native Selagraph syntax is the primary document surface. It reads into the
model graph and writes from it.

<a id="syntax-4"></a>
#### Syntax


**The native syntax**

====
A document in the native syntax.

```text
use iso-standard

= Rice

~~ Scope
type: iso-standard.section.scope

This document specifies minimum requirements for rice.
```

====

<a id="notes-4"></a>
#### Notes


The native syntax is specified in Selagraph Core I.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL read and write the native syntax.

<a id="asciidoc-markdown-and-restructuredtext"></a>
### AsciiDoc, Markdown and reStructuredText


<a id="purpose-5"></a>
#### Purpose


AsciiDoc, Markdown and reStructuredText are document surfaces over the same
model that the native syntax writes. A document in any of the three reads into
the same graph as the equivalent native document.

<a id="syntax-5"></a>
#### Syntax


**An AsciiDoc document**

====
A document written in AsciiDoc is read through its surface.

```text
include "chapter.adoc"
```

====

**A Markdown document**

====
A document written in Markdown is read through its surface.

```text
include "readme.md"
```

====

**A reStructuredText document**

====
A document written in reStructuredText is read through its surface.

```text
include "guide.rst"
```

====

<a id="notes-5"></a>
#### Notes


The constructs the three syntaxes share are the shared shorthand of the native
syntax (Selagraph Core I). Everything else is read by the surface as a
construct of the model.

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL read a document through the surface its file
   extension or its `surface` declaration names.
2. A conforming processor SHALL map a construct of a document surface to a
   class of the document model.

<a id="cham"></a>
### CHAM


<a id="purpose-6"></a>
#### Purpose


CHAM, the Classical Han with Annotations Markup, is a document surface for
classical Han texts with annotations.

<a id="syntax-6"></a>
#### Syntax


**A CHAM document**

====
A CHAM text is read through its surface.

```text
include "analects.cham"
```

====

<a id="notes-6"></a>
#### Notes


CHAM is specified in Selagraph Extension 8.

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL read a CHAM document through its surface.

<a id="ascii-surfaces"></a>
## ASCII surfaces


<a id="asciimath"></a>
### asciimath


<a id="purpose-7"></a>
#### Purpose


The asciimath surface reads a formula from its ASCII text into the math model.

<a id="syntax-7"></a>
#### Syntax


**A formula in asciimath**

====
The formula is written in the asciimath surface.

```text
{
type: math.formula
surface: asciimath
t_90 = (0.5 (x - mu)^2) / sigma
}
```

====

**An inline formula**

====
A formula may be an inline construct.

```text
The time is { type: math.formula, surface: asciimath | t_90 }.
```

====

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL read a formula from the asciimath surface into
   the math model.

<a id="asciiunits"></a>
### asciiunits


<a id="purpose-8"></a>
#### Purpose


The asciiunits surface reads a quantity with its unit from its ASCII text.

<a id="syntax-8"></a>
#### Syntax


**A quantity in asciiunits**

====
The quantity is written in the asciiunits surface.

```text
{
type: units.quantity
surface: asciiunits
2.5 ± 0.1 µg
}
```

====

<a id="notes-7"></a>
#### Notes


The unit symbols and their dimensions are declared by the units model
(Selagraph Extension 6).

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL read a quantity from the asciiunits surface.

<a id="asciichem"></a>
### asciichem


<a id="purpose-9"></a>
#### Purpose


The asciichem surface reads a chemical substance from its ASCII text into the
chemistry model.

<a id="syntax-9"></a>
#### Syntax


**A substance in asciichem**

====
The substance is written in the asciichem surface.

```text
{
type: chem.substance
surface: asciichem
H2O
}
```

====

<a id="notes-8"></a>
#### Notes


The chemical model is specified in Selagraph Extension 6.

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL read a substance from the asciichem surface.

<a id="a-pubid-string"></a>
### A pubid string


<a id="purpose-10"></a>
#### Purpose


The pubid surface reads a document identifier from its string into the pubid
model.

<a id="syntax-10"></a>
#### Syntax


**An identifier as a string**

====
The identifier is written as a string and parsed into the pubid model.

```text
identifier: "ISO 17301-1:2016" <1>
```

- **<1>** The string is parsed into the pubid model
====

**An identifier as a model**

====
The identifier may be written as a model instance.

```text
identifier: {
  type: pubid.iso
  docnumber: 17301
  partnumber: 1
  edition: 2
}
```

====

<a id="notes-9"></a>
#### Notes


A string that does not parse is a diagnostic naming the string and the
flavour.

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming processor SHALL parse an identifier string into the pubid
   model and SHALL write an instance to its string.

<a id="mermaid-and-plantuml"></a>
### Mermaid and PlantUML


<a id="purpose-11"></a>
#### Purpose


The Mermaid and PlantUML surfaces read a diagram from its text into the diagram
model.

<a id="syntax-11"></a>
#### Syntax


**A Mermaid diagram**

====
The diagram is written in the Mermaid surface.

```text
{
type: diagram
surface: mermaid
kind: sequence

sequenceDiagram
  participant A as Author
  participant M as Model
  A->>M: declare
  M-->>A: resolve
}
```

====

**A PlantUML diagram**

====
The diagram is written in the PlantUML surface.

```text
{
type: diagram
surface: plantuml
kind: class

@startuml
class Concept
class Designation
Concept "1" -- "*" Designation
@enduml
}
```

====

<a id="notes-10"></a>
#### Notes


The diagram model is specified in Selagraph Extension 9.

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming processor SHALL read a diagram from the Mermaid and PlantUML
   surfaces into the diagram model.

<a id="data-blocks-and-formats"></a>
## Data blocks and formats


<a id="a-data-block"></a>
### A data block


<a id="purpose-12"></a>
#### Purpose


A data block is a block whose type and format are declared, and whose content
is read as data.

<a id="syntax-12"></a>
#### Syntax


**A JSON data block**

====
The block declares its type and its format; the content is JSON.

```text
{
type: rice.sample
format: json <1>

{ "id": "sample-1", "mass": "2.5 µg", "moisture": "15 %" }
}
```

- **<1>** The content is read as JSON through the mapping of the type
====

**A YAML data block**

====
The same type read from YAML.

```text
{
type: rice.sample
format: yaml

id: sample-2
mass: 3.1 µg
moisture: 14 %
}
```

====

**An unsupported format**

====
A format the processor does not support is reported.

```text
{
type: rice.sample
format: ini <1>

id = sample-3
}
```

- **<1>** A diagnostic: unsupported data format
====

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL read a data block in JSON, YAML, LML and TOML.
2. A conforming processor SHALL report an unsupported format as a diagnostic.

<a id="the-canonical-lml-format"></a>
### The canonical LML format


<a id="purpose-13"></a>
#### Purpose


A data block of `format: lml` is canonical LML 1.0 (Extension 12): instances of
classes of the loaded models and of the required profiles, read through the
canonical LML mapping.

<a id="syntax-13"></a>
#### Syntax


**A canonical LML data block**

====
The block declares its type and the `lml` format; its content is canonical LML.

```text
{
type: rice.sample
format: lml <1>

instance rice::Sample "sample-1" {
  mass = "2.5 µg"
}
}
```

- **<1>** The content is read as canonical LML 1.0
====

**A profile instance in a data block**

====
An instance of a class of a required profile is read and preserved.

```text
{
type: primmel.requirement
format: lml

instance primmel::Requirement "req-001" {
  statement = "The mass fraction of moisture shall not exceed 15 %."
}
}
```

====

<a id="notes-11"></a>
#### Notes


The canonical LML data block is the same form the canonical LML export writes
(Extension 12, **Canonical LML export**): its import and export reach the fixed
point. The manifest of every profile whose class the block names is validated,
and a construct of a foreign profile is preserved losslessly; its executable
semantics are delegated or refused (`SG-Profile-004`, `SG-Profile-003`).

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming processor SHALL read a `format: lml` data block as canonical LML
   1.0 and resolve the classes it names against the loaded vocabulary.
2. A conforming processor SHALL validate the profile manifest of a profile whose
   class the block names and SHALL preserve a foreign profile construct without
   loss.
3. A conforming processor SHALL report a canonical LML data block that does not
   import to the same graph on a round trip (a proposed diagnostic; no shipped
   code).

<a id="the-table-format"></a>
### The table format


<a id="purpose-14"></a>
#### Purpose


A data block of `format: table` is a table whose header row names the slots of
the type. Each row after the header row is an instance of the type.

<a id="syntax-14"></a>
#### Syntax


**A table data block**

====
The header row names the slots; each row is an instance.

```text
{
type: rice.definition
format: table

| term | definition | source |
| paddy | rice in the husk | ISO 7301 |
| husked rice | rice after removal of the husk | ISO 7301 |
}
```

====

**A header that names no slot**

====
A header cell that names no slot of the type is reported.

```text
{
type: rice.definition
format: table

| term | description | source |
| paddy | rice in the husk | ISO 7301 |
}
```

====

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming processor SHALL read the header row of a table data block as
   the slot names of the type.
2. A conforming processor SHALL report a header cell that names no slot as a
   diagnostic.

<a id="data-from-a-file"></a>
### Data from a file


<a id="purpose-15"></a>
#### Purpose


Data may be declared from a file with `data`.

<a id="syntax-15"></a>
#### Syntax


**Data from a file**

====
The file is read in its format and bound to a name.

```text
data limits from "limits.yaml" as limit-set <1>
```

- **<1>** The binding is available to expressions
====

**A missing file**

====
A file that cannot be read is reported.

```text
data limits from "no-such-file.yaml" <1>
```

- **<1>** A diagnostic: the file cannot be read
====

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL read a `data` declaration and bind its value.
2. A conforming processor SHALL report a file that cannot be read as a
   diagnostic.

<a id="wire-mappings"></a>
## Wire mappings


<a id="the-mapping"></a>
### The mapping


<a id="purpose-16"></a>
#### Purpose


A mapping binds a slot to the name it takes in a wire format. A data block read
in a format uses the mapping of the type for that format.

<a id="syntax-16"></a>
#### Syntax


**A mapping declaration**

====
The mapping binds the slots of a class to their JSON names.

```lml
mapping json Sample {
  map "mass", to: mass
  map "moistureContent", to: moisture
}
```

====

**A wire name that is unmapped**

====
A wire name that is not mapped to a slot is reported.

```text
{
type: rice.sample
format: json

{ "weight": "2.5 µg" } <1>
}
```

- **<1>** A diagnostic: `weight` names no slot of the type
====

<a id="notes-12"></a>
#### Notes


A slot with no mapping for the format takes its name as written.

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming processor SHALL use the mapping a model declares for a wire
   format.
2. A conforming processor SHALL report an unmapped wire name as a diagnostic.

<a id="inclusion-and-embedding"></a>
## Inclusion and embedding


<a id="include"></a>
### Include


<a id="purpose-17"></a>
#### Purpose


`include` includes the root instance of another document at the current
position.

<a id="syntax-17"></a>
#### Syntax


**An include**

====
The root instance of the included document takes the position of the include.

```text
~~ Scope
type: iso-standard.section.scope

include "clause6.sel"
```

====

**An include with a name**

====
The name binds the included document's anchors.

```text
include "annexes/annex-a.sel" as annex-a <1>
```

- **<1>** An anchor `clause-7` of the included document is written `#annex-a#clause-7`
====

<a id="notes-13"></a>
#### Notes


An include is resolved before evaluation.

<a id="implementation-notes-17"></a>
#### Implementation notes


1. A conforming processor SHALL resolve an include before evaluation.
2. A conforming processor SHALL add the anchors of an included document to the
   anchor table, under the include name when one is given.

<a id="embedding-2"></a>
### Embedding


<a id="purpose-18"></a>
#### Purpose


Embedding is inclusion where the included document is a document instance
filling a slot of a class.

<a id="syntax-18"></a>
#### Syntax


**An embedded document**

====
The embedded document fills a slot of its container.

```text
{
type: iso-standard.annex
title: Test report

{
type: iso-standard.embedded-document
include "test-report.sel"
}
}
```

====

**An inherited field**

====
An embedding document may inherit a declared field from its container.

```text
{
type: iso-standard.embedded-document
include "test-report.sel"
inherit: [locale] <1>
}
```

- **<1>** The embedded document takes the locale of its container
====

<a id="implementation-notes-18"></a>
#### Implementation notes


1. A conforming processor SHALL read an embedded document as a document
   instance filling a slot.
2. A conforming processor SHALL apply the inherited fields of an embedded
   document, `locale` among them.

<a id="resolution-and-diagnostics"></a>
### Resolution and diagnostics


<a id="purpose-19"></a>
#### Purpose


An include that cannot be read, a cycle of includes, or a root instance whose
type does not fit the position is a diagnostic.

<a id="syntax-19"></a>
#### Syntax


**A missing include**

====
A missing file is reported.

```text
include "no-such-file.sel" <1>
```

- **<1>** A diagnostic: the file cannot be read
====

**An include cycle**

====
Two documents that include each other form a cycle.

```text
include "a.sel" <1>
```

- **<1>** A diagnostic when `a.sel` includes this document
====

**A type mismatch**

====
A root instance whose type does not fit the position is reported.

```text
{
type: requirement
obligation: normative

include "note.sel" <1>
}
```

- **<1>** A diagnostic: the root of `note.sel` is not a requirement
====

<a id="implementation-notes-19"></a>
#### Implementation notes


1. A conforming processor SHALL report a missing include, an include cycle and
   a type mismatch as diagnostics.
2. A conforming processor SHALL preserve a mismatched include as text.

<a id="identity-2"></a>
## Identity


<a id="the-identity-of-an-instance"></a>
### The identity of an instance


<a id="purpose-20"></a>
#### Purpose


A model instance may carry an identity: a value that identifies it outside the
document and makes it citable.

<a id="syntax-20"></a>
#### Syntax


**An InChI identity**

====
A substance carries its InChI.

```text
{
type: chem.substance
identity: "InChI=1S/H2O/h1H2" <1>
}
```

- **<1>** The identity makes the substance citable
====

**A DOI identity**

====
A publication carries its DOI.

```text
{
type: relaton.bibliographic-item
identity: "10.1000/xyz123"
}
```

====

**A pubid identity**

====
A standard carries its pubid.

```text
{
type: pubid.iso
identity: "ISO 17301-1:2016"
}
```

====

<a id="notes-14"></a>
#### Notes


An identity that does not resolve is preserved and reported.

<a id="implementation-notes-20"></a>
#### Implementation notes


1. A conforming processor SHALL read the identity of a model instance.
2. A conforming processor SHALL preserve and report an identity that does not
   resolve.

<a id="data-with-a-schema"></a>
## Data with a schema


<a id="a-data-block-with-a-schema"></a>
### A data block with a schema


<a id="purpose-21"></a>
#### Purpose


A data block may name a schema — JSON Schema, XML Schema (XSD), RELAX NG or a
LutaML model — and its content is validated against it. The schema is imported
as a model, so a JSON, YAML or XML data block fills typed instances.

<a id="syntax-21"></a>
#### Syntax


**A JSON data block with a schema**

====
```text
{
type: rice.sample
format: json
schema: "schemas/sample.xsd" <1>

{ "mass": "2.5 µg", "moisture": "15 %" }
}
```

- **<1>** A schema of the data: JSON Schema, XSD, RELAX NG or a LutaML model
====

**An XML data block**

====
```text
{
type: rice.sample
format: xml
schema: "schemas/sample.xsd"

<sample><mass>2.5 µg</mass><moisture>15 %</moisture></sample>
}
```

====

**An invalid value**

====
A value that violates the schema is a diagnostic naming the slot and the
constraint.

```text
{
type: rice.sample
format: json
schema: "schemas/sample.xsd"

{ "mass": "2.5 µg", "moisture": 15 } <1>
}
```

- **<1>** A diagnostic: the schema requires a string with a unit
====

<a id="notes-15"></a>
#### Notes


The `schema:` slot names the schema of the data. The schema is imported to a
model (Extension 1): a class per type, a slot per element or property, a
constraint per restriction. A data block whose schema the document does not
declare uses the class named by its `type`; where the type declares none, the
block is the diagnostic `SG-Schema-003`.

A value that violates the schema is the diagnostic `SG-Schema-001`, naming the
slot and the constraint; a schema that cannot be imported is `SG-Schema-002`.

<a id="implementation-notes-21"></a>
#### Implementation notes


1. A conforming processor SHALL import the named schema as a model and SHALL
   validate the data of the block against it.
2. A conforming processor SHALL report a value that violates the schema as the
   diagnostic `SG-Schema-001` naming the slot and the constraint.
3. A conforming processor SHALL report a schema it cannot import as the
   diagnostic `SG-Schema-002`.
4. A conforming processor SHALL report a data block whose schema the document
   does not declare and whose type declares none as the diagnostic
   `SG-Schema-003`.

<a id="round-trip-classes-and-loss-reports"></a>
## Round-trip classes and loss reports


<a id="round-trip-classes"></a>
### Round-trip classes


<a id="purpose-22"></a>
#### Purpose


A surface round-trips a class of constructs when parse, render and parse again
produce the same graph. This document names three classes.

<a id="syntax-22"></a>
#### Syntax


**The classes**

====
```text
lossless     parse(render(graph)) equals graph, with no loss report
lossy        parse(render(graph)) equals graph after a declared loss report
normalized   parse(render(graph)) equals graph after normalization
```

====

**Declared classes per surface**

====
Each document surface declares the class of the constructs it reads and, for a
lossy construct, the loss its loss report names.

| Surface | Construct | Class | Loss named |
| --- | --- | --- | --- |
| AsciiDoc | headings, paragraphs, lists, tables and code blocks | lossless | — |
| AsciiDoc | inline formatting roles with no graph equivalent | lossy | the role and the text it formatted |
| Markdown | headings of depth one to six, paragraphs, lists and code | lossless | — |
| Markdown | a heading of depth beyond six | lossy | the heading and its excess depth |
| Markdown | raw HTML | normalized | the raw block is kept as a raw block |
| reStructuredText | directives with a model construct (note, warning, code) | lossless | — |
| reStructuredText | interpreted text roles with no graph equivalent | lossy | the role and the text it interpreted |
| DOCX | paragraph styles with a model construct (heading, quote, code) | lossless | — |
| DOCX | styles with no model equivalent | normalized | the style name and its formatting are kept as an annotation |
| DOCX | tracked changes and comments | lossy | the change, its author and its date |

====

<a id="notes-16"></a>
#### Notes


A surface declares the class it holds for each construct it reads. The round
trip (Core II, **Round trip**) produces a **loss report** naming every difference
between the graph before and the graph after. AsciiDoc, Markdown,
reStructuredText and DOCX are the document surfaces with declared classes.

<a id="implementation-notes-22"></a>
#### Implementation notes


1. A conforming surface SHALL declare its round-trip class.
2. A conforming surface SHALL produce a loss report for every difference.

<a id="resources-and-attachments"></a>
## Resources and attachments


<a id="a-resource"></a>
### A resource


<a id="purpose-23"></a>
#### Purpose


A **resource** is a file or a value that travels with a document and is not a
content node: an image, a data file, a stylesheet, a font.

<a id="syntax-23"></a>
#### Syntax


**A resource declaration**

====
The resource is declared once and named by its identifier.

```text
resource grain-png {
  path: "img/grain.png"
  media-type: "image/png" <1>
  description: "Rice grain"
}
```

- **<1>** The media type of the resource
====

<a id="notes-17"></a>
#### Notes


A node that uses a resource refers to it by its identifier: an image node, a
data block. A resource whose path does not exist is a diagnostic.

<a id="implementation-notes-23"></a>
#### Implementation notes


1. A conforming processor SHALL read a resource declaration and SHALL resolve a
   reference to it.
2. A conforming processor SHALL report a missing resource as a diagnostic.

<a id="an-attachment"></a>
### An attachment


<a id="purpose-24"></a>
#### Purpose


An **attachment** is a resource declared with a path, an identifier, a
description and a relationship to the document or to a node.

<a id="syntax-24"></a>
#### Syntax


**An attachment**

====
```text
{
type: attachment
id: att-1
path: "data/samples.csv"
description: "Measured moisture samples"
relationship: source <1>
}
```

- **<1>** The relationship of the attachment to the document
====

<a id="notes-18"></a>
#### Notes


An attachment is carried by a projection that keeps attachments (Core 0,
**projection**); a projection that does not drops the attachment set and reports
it as a loss (Extension 2, **Round-trip classes and loss reports**).

<a id="implementation-notes-24"></a>
#### Implementation notes


1. A conforming processor SHALL read an attachment with its path, identifier,
   description and relationship.
2. A conforming processor SHALL report an attachment whose path does not exist
   as a diagnostic.

<a id="a-worked-example"></a>
## A worked example


<a id="a-document-with-a-surface-and-a-data-block"></a>
### A document with a surface and a data block


<a id="purpose-25"></a>
#### Purpose


A worked example shows a document that reads a formula surface, a table data
block and an included document.

<a id="syntax-25"></a>
#### Syntax


**The document**

====
The document uses three surfaces of this extension.

```text
use math
use rice
use units

~~ Method
type: rice.limit

The time is { type: math.formula, surface: asciimath | t_90 }.
The moisture shall not exceed { type: units.quantity, surface: asciiunits | 2.5 ± 0.1 µg }.

{
type: rice.definition
format: table

| term | definition | source |
| paddy | rice in the husk | ISO 7301 |
}

include "annex-a.sel" as annex-a
```

====

<a id="notes-19"></a>
#### Notes


Every construct of the example is read by a surface or a data block into the
same graph.

<a id="implementation-notes-25"></a>
#### Implementation notes


1. A conforming processor SHALL read the worked example into one graph.

<a id="conformance-2"></a>
## Conformance


A conforming surface SHALL be a parse/render pair bound to a type, and SHALL
parse the text form it claims into the model graph and render it back to
the same graph.

A conforming processor SHALL support the document surfaces and the ASCII
surfaces of this document, and the data formats JSON, YAML, LML, TOML and
table.

A conforming processor SHALL read a data block according to the wire mapping the
model declares for its format; a `format: lml` data block is canonical LML 1.0
(Extension 12).

A conforming processor SHALL resolve includes before evaluation, add included
anchors under the include name, and report a missing include, an include cycle
or a type mismatch as a diagnostic.

A conforming processor SHALL preserve an include or a data block whose type or
format does not resolve, with its text, and report it.

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 6** Selagraph Extension 6, Types and values
- **Extension 9** Selagraph Extension 9, Domain models
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
