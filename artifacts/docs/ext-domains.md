<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-domains/document.adoc · Extension 9 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-domains/ -->

# Selagraph Extension 9: Domain models

**Extension 9** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-domains/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-domains/document.adoc)

**Foreword**

This document is the ninth of the Selagraph Extension documents. It specifies
the domain-model extension point: the models that supply the document, knowledge,
quantitative, visual and governance semantics, and how a domain model is
declared.

<a id="introduction"></a>
## Introduction


The vocabulary of Selagraph is data. A domain model is a model, written in
LML, that supplies the classes of one domain of semantics: the document model,
the terminology model, the bibliographic model, the unit model, the diagram
model, the governance model. A document imports the domain models it uses and
types its nodes by value from their vocabulary.

This extension point is where Selagraph's semantics live. The language itself
declares no document keyword: a clause, a requirement, a figure, a term, a
decision are classes of domain models, and the grammar knows none of them.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- states the domain-model extension contract;
- specifies the document semantics: structure, requirements, change, index,
  table of contents, footnotes, tables, figures, numbering, boilerplate,
  mentions, links and citations;
- specifies the knowledge semantics: terminology, bibliography, identifiers
  and code lists;
- specifies the quantitative, temporal and version semantics: mathematics,
  units, chemistry, dates and versions;
- specifies the visual semantics: diagrams, vector, raster, matrix, fonts and
  geospatial features;
- specifies the governance semantics: meetings and decisions;
- specifies how a domain model is declared and tested.

<a id="conformance"></a>
### Conformance


A conforming processor SHALL resolve a domain class by its type value against
the domain model.

A conforming processor SHALL NOT recognise a domain construct by a keyword of
its parser.

A conforming processor SHALL preserve and report a domain class that does not
resolve.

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
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 6** Selagraph Extension 6, Types and values
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="domain-model"></a>
### domain model


A model that supplies the classes of one domain of semantics.

<a id="document-model"></a>
### document model


The model of a document: its classes, slots, content models and regions.

<a id="requirement"></a>
### requirement


A normative statement with an obligation and, optionally, a verification.

<a id="index-term"></a>
### index term


A term that points at a position of the document and appears in the index.

<a id="concept"></a>
### concept


A unit of knowledge: a class of objects, described by a definition and
identified by a designation.

<a id="bibliographic-item"></a>
### bibliographic item


A reference to a publication: its identifiers, title, contributors, dates and
extent.

<a id="pubid"></a>
### pubid


The structured identifier of a document or a standard, of a flavour.

<a id="decision"></a>
### decision


The formal outcome of a meeting: a resolution, a declaration, a statement or an
action.

<a id="the-extension-contract"></a>
## The extension contract


<a id="what-a-domain-model-provides"></a>
### What a domain model provides


<a id="purpose"></a>
#### Purpose


A domain model provides classes, slots, constraints, regions and projections for
one domain of semantics.

<a id="syntax"></a>
#### Syntax


**A document-model class**

====
The domain model declares a class with its slots in the LML part of its model
file, and its document profile gives the class a block role.

```selm
models requirement {
  enum Obligation {
    value normative
    value informative
  }

  class Requirement {
    obligation: Obligation
    statement: string
    verification: Verification [0..1]
  }
}

profile requirement {
  class Requirement {
    role: block
  }
}
```

====

**A domain class in a document**

====
The document types a block by the class.

```text
{
type: requirement
obligation: normative

The mass fraction of moisture shall not exceed 15 %.
}
```

====

**A domain projection**

====
The domain model declares the projection of its classes.

```selm
profile iso-standard {
  projection html { target: "html" }
}
```

====

<a id="notes"></a>
#### Notes


The domain model is imported like any other model; its classes are type values.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read the classes, slots, constraints, regions
   and projections a domain model declares.

<a id="what-a-domain-model-may-not-change"></a>
### What a domain model may not change


<a id="purpose-2"></a>
#### Purpose


A domain model may not change the grammar of the language or the meaning of a
value kind.

<a id="syntax-2"></a>
#### Syntax


**A type value**

====
The document names a domain class by its type value; the parser knows no
keyword of the domain.

```text
{
type: requirement
obligation: normative
}
```

====

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL NOT recognise a domain construct by a parser
   keyword.
2. A conforming processor SHALL NOT let a domain model change the syntax of the
   language.

<a id="document-semantics"></a>
## Document semantics


<a id="the-document-model"></a>
### The document model


<a id="purpose-3"></a>
#### Purpose


The document model declares the classes of a document: its clauses, annexes,
foreword, introduction, glossary, bibliography, index and their prefatory
order.

<a id="syntax-3"></a>
#### Syntax


**The document model**

====
A document uses the classes of the document model.

```text
use iso-standard

= Rice

~~ Scope
type: iso-standard.section.scope

The scope.
```

====

**A clause and an annex**

====
The document model declares the clause and annex classes.

```text
~~ Test report
type: iso-standard.section.clause

The report.

~~ Annex A
type: iso-standard.section.annex

The annex.
```

====

**An out-of-order section**

====
The document model declares the order of the prefatory sections.

```text
~~ Scope
type: iso-standard.section.scope

~~ Foreword
type: iso-standard.section.foreword <1>

The foreword.
```

- **<1>** A diagnostic: a foreword precedes the scope
====

<a id="notes-2"></a>
#### Notes


The document model declares the prefatory order, the obligations and the
required content of a section.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL resolve the document classes by their type
   values.
2. A conforming processor SHALL check the prefatory order and the obligations
   of the document model.

<a id="requirements-and-conformance-tests"></a>
### Requirements and conformance tests


<a id="purpose-4"></a>
#### Purpose


A requirement is a typed node: a normative statement, its obligation and,
optionally, a verification.

<a id="syntax-4"></a>
#### Syntax


**A requirement**

====
The requirement names its obligation and its identifier.

```text
{
type: requirement
obligation: normative
id: req-moisture

The mass fraction of moisture shall not exceed 15 %.
}
```

====

**A verification**

====
A requirement may carry its verification.

```text
{
type: requirement
obligation: normative

The mass fraction of moisture shall not exceed 15 %.

{
type: requirement.verification

Determine the mass fraction of moisture in accordance with ISO 712.
}
}
```

====

**A conformance test**

====
A conformance test verifies a requirement.

```text
{
type: conformance-test
verifies: #req-moisture

Determine the mass fraction of moisture in accordance with ISO 712.
}
```

====

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL read a requirement with its obligation, its
   identifier and its verification.
2. A conforming processor SHALL read a conformance test and its `verifies`
   reference.

<a id="change-and-review"></a>
### Change and review


<a id="purpose-5"></a>
#### Purpose


A reviewer annotation states a proposed change. A change set is a group of
machine-readable changes; a revision history is a table of the versions of a
document.

<a id="syntax-5"></a>
#### Syntax


**A reviewer annotation**

====
The annotation names its kind, its reviewer, its date and its visibility.

```text
{
type: annotation.change
kind: substitution
from: "the mass fraction of moisture"
to: "the mass fraction of moisture, determined in accordance with ISO 712"
by: alice
date: 2026-12-20
visibility: [author, editor]
}
```

====

**A machine-readable change**

====
The change records an action, a path, a replacement and a numbering.

```text
{
type: change
action: replace
path: "document.clause[7].requirement[2]"
replacement: "The mass fraction of moisture shall not exceed 14 %."
numbering: 3
}
```

====

<a id="notes-3"></a>
#### Notes


A change set whose path does not resolve against the document is a diagnostic;
it is preserved and reported.

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL read a reviewer annotation and a change.
2. A conforming processor SHALL report a change whose path does not resolve as
   a diagnostic.

<a id="index"></a>
### Index


<a id="purpose-6"></a>
#### Purpose


The index is a section class of the document model; an index term is a node
that points at a position of the document.

<a id="syntax-6"></a>
#### Syntax


**An index term**

====
The term points at its position.

```text
Rice{ type: index-term, term: "rice" | } is the seed of Oryza sativa. <1>
```

- **<1>** The term is rendered at its position and indexed
====

**Subterms and hidden terms**

====
A term may have levels and a hidden form.

```text
Rice{ type: index-term, term: "rice", secondary: "husked", tertiary: "milling" | }

Husking{ type: index-term, term: "husking", hidden: true | } removes the husk.
```

====

**A range term**

====
A range term spans a range of the document.

```text
{ type: index-range, term: "testing", start: true | }
The test is performed on a sample of 100 grains.
{ type: index-range, term: "testing", end: true | }
```

====

**See and see-also**

====
A term may refer to another term.

```text
{ type: index-term, term: "husking", see: "milling" | }
{ type: index-term, term: "husking", see-also: "milling" | }
```

====

**An index section**

====
The index section is placed after the bibliography.

```text
~~ Index
type: index.index
```

====

<a id="notes-4"></a>
#### Notes


An index entry lists the locators of the output being produced; the locator is
a property of the projection and not of the index term.

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL read index terms with their levels, see,
   see-also, hidden and rich forms, ranges and the index section.
2. A conforming processor SHALL report an unclosed range term as a diagnostic.

<a id="table-of-contents"></a>
### Table of contents


<a id="purpose-7"></a>
#### Purpose


A table of contents is a typed node of the document model.

<a id="syntax-7"></a>
#### Syntax


**A table of contents**

====
The document declares whether it has a table of contents and its depth.

```text
document {
  toc: <1>
  sectnumlevels: 7 <2>
}
```

- **<1>** The document has a table of contents
- **<2>** Sections are numbered to seven levels
====

**A table-of-contents node**

====
The table of contents may be a typed node.

```text
{
type: toc
levels: 3
}
```

====

**A list of tables**

====
The document model declares lists of figures, tables and recommendations.

```text
{
type: list-of
of: table
}
```

====

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL implement the table of contents and the lists
   of figures, tables and recommendations.

<a id="footnotes-forms-admonitions-tables-figures"></a>
### Footnotes, forms, admonitions, tables, figures


<a id="purpose-8"></a>
#### Purpose


The document model declares the inline and block apparatus of a document.

<a id="syntax-8"></a>
#### Syntax


**A footnote**

====
The footnote is an inline node.

```text
The moisture{ type: footnote | determined as in ISO 712 } is measured.
```

====

**A form**

====
A form is a block of form controls.

```text
{
type: form
{
type: form.label
for: name

Full name
}
{
type: form.input
name: name
required: true
}
}
```

====

**An admonition**

====
The admonition names its kind.

```text
{
type: admonition
kind: warning

Do not exceed the stated dose.
}
```

====

**A table**

====
The table declares its header rows and its title.

```text
{
type: table
header-rows: 1
title: Maximum limits of defects

| Defect | in husked rice | in milled rice |
| Extraneous matter: organic | 1,0 | 0,5 |
}
```

====

**A figure**

====
The figure carries its image and its alternative text.

```text
{
type: figure
id: fig-grain
title: Rice grain structure

{
type: image
path: "figures/grain.svg"
alt: "A rice grain in longitudinal section"
}
}
```

====

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL read footnotes, forms, admonitions, tables and
   figures as nodes of the document model.

<a id="numbering-and-title-variants"></a>
### Numbering and title variants


<a id="purpose-9"></a>
#### Purpose


A section may set its number and its title explicitly.

<a id="syntax-9"></a>
#### Syntax


**A manual number**

====
The number overrides the derived number.

```text
~~ Test report
type: iso-standard.section.clause
number: 7
```

====

**An unnumbered section**

====
The section takes no number.

```text
~~ Scope
type: iso-standard.section.scope
unnumbered: true
```

====

**A discrete heading**

====
A heading without content, in the position it is written.

```text
~~ Note
type: iso-standard.section.clause
discrete: true
```

====

<a id="notes-5"></a>
#### Notes


A numbered projection derives the number of a section from its position unless
a manual number is declared.

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL read the number and title variants of a
   section.

<a id="boilerplate-concepts-links-and-citations"></a>
### Boilerplate, concepts, links and citations


<a id="purpose-10"></a>
#### Purpose


The document model declares the boilerplate and the linking classes of a
document.

<a id="syntax-10"></a>
#### Syntax


**Boilerplate**

====
A document declares its copyright and licence.

```text
{
type: copyright
year: 2026
holder: Selagraph
}
```

====

**A concept mention**

====
A mention names a concept of the terminology model.

```text
The { type: concept-mention, concept: paddy | paddy } is the rice in the husk.
```

====

**A link**

====
The link names its target and its text.

```text
{ type: link, target: "https://www.iso.org", title: "ISO" | the ISO website }
```

====

**A citation**

====
The citation points at a bibliography entry.

```text
{ type: citation, target: #iso712, locality: "clause 4" | ISO 712 }
```

====

**A cross-reference**

====
The reference derives its text from the target, the locality and the style.

```text
{ xref(#clause-7, locality: "Table 3", style: short) }
```

====

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming processor SHALL read the boilerplate, concept mentions, links,
   citations and cross-references of the document model.
2. A conforming processor SHALL derive the reference text from the target, the
   locality and the style.

<a id="knowledge-semantics"></a>
## Knowledge semantics


<a id="terminology"></a>
### Terminology


<a id="purpose-11"></a>
#### Purpose


The terminology model is the glossarist concept model: concepts, designations,
definitions, sources and relations.

<a id="syntax-11"></a>
#### Syntax


**A concept**

====
The concept has a designation, a definition and a relation.

```text
{
type: glossarist.concept
id: paddy
designation { text: paddy, locale: "en", status: preferred } <1>
definition {
  text: rice in the husk
  source: #iso7301
}
related { type: broader, concept: #rice } <2>
}
```

- **<1>** The designation has a language and a normative status
- **<2>** The relation names its kind and the related concept
====

**A term in a document**

====
The concept is the content of a terms section.

```text
~~ Terms
type: iso-standard.section.terms

{
type: glossarist.concept
id: paddy
designation { text: paddy, locale: "en", status: preferred }
definition { text: rice in the husk, source: #iso7301 }
}
```

====

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a term by the concept model.
2. A conforming processor SHALL report a designation, a definition source or a
   relation that does not resolve as a diagnostic.

<a id="bibliography"></a>
### Bibliography


<a id="purpose-12"></a>
#### Purpose


The bibliographic model is the Relaton model: bibliographic items, citations,
document identifiers and contributors.

<a id="syntax-12"></a>
#### Syntax


**A bibliographic item**

====
The item declares its identifier, its title and its contributors.

```text
{
type: relaton.bibliographic-item
id: iso712
identifier { docnumber: 712, edition: 2009 }
title: Cereals and cereal products — Determination of moisture content
contributor { name: ISO/TC 34, role: technical-committee }
date: 2009
}
```

====

**A citation in a style**

====
The citation names its style.

```text
{ type: citation, target: #iso712, style: iso690 | }
```

====

<a id="notes-6"></a>
#### Notes


The citation styles are the citation models of relaton-models: ISO 690, APA,
MLA, Chicago and JIS. A style is a projection of the citation.

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a citation by the bibliographic model.
2. A conforming processor SHALL render a citation in the citation styles of
   this document.

<a id="identifiers"></a>
### Identifiers


<a id="purpose-13"></a>
#### Purpose


The identifier model is the pubid model: the structured identifier of a
document or a standard, in every flavour.

<a id="syntax-13"></a>
#### Syntax


**An identifier as a model**

====
The identifier is filled field by field.

```text
{
type: pubid.iso
docnumber: 17301
partnumber: 1
edition: 2
stage: 30
typed-stage: stage-30
}
```

====

**An identifier parsed from a string**

====
The identifier is written as a string and parsed.

```text
identifier: "ISO 17301-1:2016" <1>
```

- **<1>** The string is parsed into the model of its flavour
====

**A subset match**

====
A matcher gives only some of the fields.

```text
match: { docnumber: 17301 }
```

====

<a id="notes-7"></a>
#### Notes


A string that does not parse is a diagnostic naming the string and the flavour.
An identifier has a URN form: the identifier written as a URN of its flavour.

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming processor SHALL parse an identifier from its string and write it
   to its string, its URN and its subset match.
2. A conforming processor SHALL report an identifier that does not parse.

<a id="code-lists-and-symbol-sort"></a>
### Code lists and symbol sort


<a id="purpose-14"></a>
#### Purpose


A code list is a set of coded values with their descriptions. Concepts,
symbols and abbreviations are ordered by the sort key of their designation.

<a id="syntax-14"></a>
#### Syntax


**A code list**

====
The code list declares its entries.

```text
{
type: genericode.code-list
id: rice-defect

{
type: genericode.entry
code: 1.0
description: "Extraneous matter: organic"
}
}
```

====

**A sorted collection**

====
The collection declares its sort and its locale.

```text
{
type: glossarist.concept-collection
sort: collation
locale: "en" <1>
}
```

- **<1>** The locale whose collation sorts the collection
====

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming processor SHALL read a code list and its entries.
2. A conforming processor SHALL sort a collection by the sort of the locale.

<a id="quantitative-temporal-and-version-semantics"></a>
## Quantitative, temporal and version semantics


<a id="mathematics"></a>
### Mathematics


<a id="purpose-15"></a>
#### Purpose


The math model is the plurimath model: a hub that reads a formula from its
surfaces and renders it into its targets.

<a id="syntax-15"></a>
#### Syntax


**The surfaces of a formula**

====
The surfaces and the targets of the math model.

```text
{
type: math.formula
surface: asciimath <1>
projection: mathml <2>

t_90 = (0.5 (x - mu)^2) / sigma
}
```

- **<1>** The surface the formula is written in
- **<2>** The target the formula is projected to
====

<a id="notes-8"></a>
#### Notes


The surfaces are asciimath, latexmath, umath, mathml, omml and openmath. The
semantic formula is the one representation from which every rendering is
produced.

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL read a formula from each surface and produce
   the semantic formula.
2. A conforming processor SHALL render a formula to its targets.

<a id="units-and-quantities"></a>
### Units and quantities


<a id="purpose-16"></a>
#### Purpose


The units model is the unitsdb data and the unitsml model: units, dimensions
and quantities.

<a id="syntax-16"></a>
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

**A conversion**

====
The conversion names its target unit.

```text
convert(2.5 µg, to: "g")
```

====

<a id="notes-9"></a>
#### Notes


The units model declares the dimension of a unit; an operation on incompatible
dimensions is a diagnostic.

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming processor SHALL check the dimension of an operation on
   quantities.
2. A conforming processor SHALL convert a quantity only on an explicit
   conversion.

<a id="chemistry"></a>
### Chemistry


<a id="purpose-17"></a>
#### Purpose


The chemistry model is the asciichem and chemicalml models, with chemomer for
identity.

<a id="syntax-17"></a>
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

**An InChI identity**

====
The substance carries its identity.

```text
{
type: chem.substance
identity: "InChI=1S/H2O/h1H2"
}
```

====

<a id="implementation-notes-17"></a>
#### Implementation notes


1. A conforming processor SHALL read a substance from the asciichem surface and
   materialize it to CML and InChI.

<a id="dates-and-calendars"></a>
### Dates and calendars


<a id="purpose-18"></a>
#### Purpose


Dates and calendars are the ISO 8601 model and the era model.

<a id="syntax-18"></a>
#### Syntax


**An era**

====
An era is a named period with a start and an end.

```text
{
type: era.era
id: heisei
name: Heisei
start: 1989-01-08
end: 2019-04-30
}
```

====

**A date in an era**

====
The date resolves to its ISO 8601 date through the era data.

```text
{ type: date.han, era: "Heisei", year: 1, month: 1, day: 8 | }
```

====

<a id="implementation-notes-18"></a>
#### Implementation notes


1. A conforming processor SHALL read ISO 8601 dates, eras and era dates.

<a id="versions"></a>
### Versions


<a id="purpose-19"></a>
#### Purpose


A version is a value of the versionian model: a version string parsed by a
declarative version scheme.

<a id="syntax-19"></a>
#### Syntax


**A version scheme**

====
The scheme declares how a version string is parsed and compared.

```lml
class VersionScheme {
  id: string
  pattern: string
  order: string [0..*]
}
```

====

**A version value**

====
The version names its scheme and its value.

```text
{
type: version
scheme: semver
value: "1.2.3"
}
```

====

<a id="implementation-notes-19"></a>
#### Implementation notes


1. A conforming processor SHALL parse a version under its scheme and order two
   versions of the same scheme.

<a id="visual-semantics"></a>
## Visual semantics


<a id="diagrams"></a>
### Diagrams


<a id="purpose-20"></a>
#### Purpose


The diagram model is etassia: a common representation of a diagram with the
Mermaid and PlantUML surfaces and an SVG projection.

<a id="syntax-20"></a>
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

<a id="notes-10"></a>
#### Notes


The diagram model is independent of the surface it was read from: a diagram
read from Mermaid and the same diagram read from PlantUML are equal when their
nodes and edges are equal.

<a id="implementation-notes-20"></a>
#### Implementation notes


1. A conforming processor SHALL read a diagram from the Mermaid and PlantUML
   surfaces and render the diagram model to SVG.

<a id="vector-raster-matrix-and-claricle"></a>
### Vector, raster, matrix and claricle


<a id="purpose-21"></a>
#### Purpose


The visual models extend a document with vector, raster and matrix values.

<a id="syntax-21"></a>
#### Syntax


**A vector graphic**

====
The vector graphic is written in the EKM surface.

```text
{
type: vector.graphic
surface: ekm
…
}
```

====

**A matrix symbol**

====
The matrix symbol is a value of the matrix model.

```text
{
type: matrix.symbol
kind: qr
value: "https://www.selagraph.org"
}
```

====

<a id="notes-11"></a>
#### Notes


The visual models are eikogram for vector graphics, eikopixel for raster
images, eikomatrix for matrix symbols and claricle for the visual hub.

<a id="implementation-notes-21"></a>
#### Implementation notes


1. A conforming processor SHALL read a vector, a raster and a matrix symbol and
   render it to the target its model declares.

<a id="fonts-and-geospatial-features"></a>
### Fonts and geospatial features


<a id="purpose-22"></a>
#### Purpose


A font is a directive of an output projection. A geospatial feature is a value
of the GML model.

<a id="syntax-22"></a>
#### Syntax


**A font directive**

====
The document names the fonts of a target.

```text
document {
  output {
    pdf {
      font {
        family: "Source Serif"
        role: body
      }
    }
  }
}
```

====

**A GML feature**

====
The feature carries its geometry and its properties.

```text
{
type: gml.feature
id: lake-biwa
geometry: "POLYGON((…))"
properties {
  name: Lake Biwa
  type: lake
}
}
```

====

<a id="notes-12"></a>
#### Notes


A font is not document content: the document does not embed a font, and a font
that does not resolve is a diagnostic.

<a id="implementation-notes-22"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a font directive through the font
   model.
2. A conforming processor SHALL read a geospatial feature and materialize it to
   GML.

<a id="governance-semantics"></a>
## Governance semantics


<a id="the-edoxen-model"></a>
### The edoxen model


<a id="purpose-23"></a>
#### Purpose


The governance model is the edoxen model: meetings, agendas, minutes, motions,
voting and decisions.

<a id="syntax-23"></a>
#### Syntax


**A meeting**

====
The meeting declares its body, its dates and its venue.

```text
{
type: edoxen.meeting
id: cipm-2026
body: #cipm
date-range { start: 2026-03-10, end: 2026-03-11 }
venue { type: physical, place: Sèvres }
}
```

====

**An agenda and minutes**

====
The agenda item and its minutes section.

```text
{
type: edoxen.agenda
{
type: edoxen.agenda-item
number: 4
topic: #topic-mise-en-pratique
}
}
```

====

**A motion and its voting**

====
The voting records its counts and its records.

```text
{
type: edoxen.voting
counts { in-favour: 18, against: 1, abstain: 2 }
record { person: #person-a, vote: in-favour }
}
```

====

<a id="notes-13"></a>
#### Notes


A voting count that does not equal the sum of its records, where records are
complete, is a diagnostic.

<a id="implementation-notes-23"></a>
#### Implementation notes


1. A conforming processor SHALL read a meeting, its agenda, items, minutes and
   sections.
2. A conforming processor SHALL read motions, voting, counts and vote records.

<a id="decisions-and-resolutions"></a>
### Decisions and resolutions


<a id="purpose-24"></a>
#### Purpose


A decision is the formal outcome of a meeting. Its kind is a decision kind; one
of the kinds is `resolution`.

<a id="syntax-24"></a>
#### Syntax


**A decision**

====
The decision names its kind, its date, its approval and its relations.

```text
{
type: edoxen.decision
id: resolution-2026-1
kind: resolution <1>
date: 2026-03-11
title: Adoption of the framework for rice quality
approved-by: #cipm-2026
decision-relation { type: supersedes, decision: #resolution-2025-3 }
}
```

- **<1>** The kind of the decision
====

**An action**

====
The decision assigns an action.

```text
{
type: edoxen.action
actor: #person-a
task: Publish the framework
}
```

====

<a id="notes-14"></a>
#### Notes


The `Decision` class is the resolution. The superseded `resolution_type` slot is
reported with a diagnostic naming `DecisionKind` as the replacement.

<a id="implementation-notes-24"></a>
#### Implementation notes


1. A conforming processor SHALL implement a decision with its decision kind,
   its date, its approval, its relations and its actions.
2. A conforming processor SHALL report a use of the superseded
   `resolution_type` with the replacement it names.

<a id="profile-extensions"></a>
### Profile extensions


<a id="purpose-25"></a>
#### Purpose


A body or a conference adds its own fields to the governance model with a
profile extension.

<a id="syntax-25"></a>
#### Syntax


**An extension class**

====
The extension declares its slots without changing the edoxen model.

```lml
class CipmMeeting < edoxen.meeting {
  cipm-session: number
}
```

====

**An extension slot in a document**

====
The document fills the extension slot.

```text
{
type: cipm.meeting
id: cipm-2026
cipm-session: 112
}
```

====

<a id="implementation-notes-25"></a>
#### Implementation notes


1. A conforming processor SHALL support a profile extension through
   `MeetingExtension`.

<a id="declaring-a-domain-model"></a>
## Declaring a domain model


<a id="the-model-file"></a>
### The model file


<a id="purpose-26"></a>
#### Purpose


A domain model is a model file with its namespace, its classes and its profile.

<a id="syntax-26"></a>
#### Syntax


**A domain model**

====
A domain model declares a namespace, a class, a region and a projection.

```selm
lml "1.0"

namespace demo {
  uri "https://example.org/ns/demo#"
  prefix "demo"
}

models demo {
  class Entry {
    title: string
    body: string
  }
}

region demo.entry.title {
  title: { en: "Entry" }
}

profile demo {
  class Entry {
    role: block
  }

  projection demo-html { target: "html" }
}
```

====

**A document that uses it**

====
The document imports the model and fills its class.

```text
use demo from "models/demo.selm"

{
type: demo.entry
title: A demo entry
body: The content of the entry.
}
```

====

<a id="implementation-notes-26"></a>
#### Implementation notes


1. A conforming processor SHALL read a domain model and resolve its classes,
   regions and projections.

<a id="testing-a-domain-model"></a>
### Testing a domain model


<a id="purpose-27"></a>
#### Purpose


A domain model is tested by a document that fills its classes and passes
validation.

<a id="syntax-27"></a>
#### Syntax


**A conformance document**

====
The document fills every class of the domain model.

```text
use demo from "models/demo.selm"

{
type: demo.entry
title: A demo entry
body: The content of the entry.
}

assert count(entries) >= 1
```

====

<a id="implementation-notes-27"></a>
#### Implementation notes


1. A conforming processor SHALL report every violation of a domain-model
   constraint.

<a id="a-worked-example"></a>
## A worked example


<a id="a-document-across-three-domains"></a>
### A document across three domains


<a id="purpose-28"></a>
#### Purpose


A worked example combines the document, quantitative and governance domains in
one document.

<a id="syntax-28"></a>
#### Syntax


**The document**

====
A requirement, a formula and a decision in one graph.

```text
use iso-standard
use math
use edoxen

~~ Scope
type: iso-standard.section.scope

{
type: requirement
obligation: normative
id: req-moisture

The mass fraction of moisture shall not exceed 15 %.
}

~~ Formula
type: iso-standard.section.clause

{
type: math.formula
surface: asciimath
projection: mathml

t_90
}

{
type: edoxen.decision
id: resolution-2026-1
kind: resolution
date: 2026-03-11
title: Adoption of the framework for rice quality
}
```

====

<a id="implementation-notes-28"></a>
#### Implementation notes


1. A conforming processor SHALL resolve every class of the worked example
   against its domain model and read the document into one graph.

<a id="conformance-2"></a>
## Conformance


A conforming processor SHALL resolve a domain class by its type value against
the domain model, and SHALL NOT recognise a domain construct by a keyword of
its parser.

A conforming processor SHALL implement the document, knowledge, quantitative,
visual and governance classes of this document.

A conforming processor SHALL report a violation of a domain constraint as a
diagnostic with a code, a path, a slot, a value and a constraint.

A conforming processor SHALL preserve and report a domain class that does not
resolve.

<a id="bibliography-2"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **Extension 6** Selagraph Extension 6, Types and values
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
