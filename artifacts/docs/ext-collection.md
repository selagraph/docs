<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-collection/document.adoc · Extension 11 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-collection/ -->

# Selagraph Extension 11: Collections and multi-document composition

**Extension 11** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-collection/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-collection/document.adoc)

**Foreword**

This document is the eleventh of the Selagraph Extension documents. It
specifies the collection: several documents composed into one publication, its
member manifest, the cross-document reference and the publication projection.

<a id="introduction"></a>
## Introduction


A Selagraph document is a model graph (Core 0). A **collection** composes several
documents into one publication: a **collection manifest** declares the member
documents, their roles and their order, and a document of the collection may
refer to an anchor of another by a **cross-document reference**. A collection is
itself a document — a model graph — and projects to one publication.

The manifest is data: the `collection` and `member` blocks of the collection
document fill a model, and the publication projection reads them.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- specifies the collection and its manifest;
- specifies a member: its file, identifier, title, role and level;
- specifies the order of the members and the roles a member may take;
- specifies the cross-document reference;
- specifies the publication projection and its diagnostics;
- specifies the conformance of a collection processor.

<a id="conformance"></a>
### Conformance


A conforming collection processor SHALL read a collection as one model graph
whose members are declared in the manifest.

A conforming collection processor SHALL resolve a cross-document reference to
the anchor of the named member document, and SHALL report a reference to a
member or an anchor that does not exist as a diagnostic.

A conforming collection processor SHALL preserve the order of the members its
manifest declares.

<a id="how-to-read-this-document"></a>
### How to read this document


Each construct is presented in four subsections: Purpose, Syntax, Notes and
Implementation notes.

<a id="normative-references"></a>
## Normative references


<a id="normative-references-2"></a>
## Normative references


- **Core 0** Selagraph Core 0, The model graph
- **Core I** Selagraph Core I, The language
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="collection"></a>
### collection

several documents composed into one publication: a model graph whose manifest
declares its members.

<a id="collection-manifest"></a>
### collection manifest

the declaration of a collection: its member documents, their roles and their
order.

<a id="member"></a>
### member

one document of a collection, declared with a file, an identifier, a title, a
role and a level.

<a id="cross-document-reference"></a>
### cross-document reference

a reference from one document of a collection to an anchor of another, written
`docid#anchor`.

<a id="the-collection"></a>
## The collection


<a id="a-collection"></a>
### A collection


<a id="purpose"></a>
#### Purpose


A **collection** is a document that declares its members; it is the root of the
manifest and projects to one publication.

<a id="syntax"></a>
#### Syntax


**A collection**

====
A collection document imports the collection model and fills it.

```text
use collection

~~ Selagraph specifications
type: collection.collection
id: selagraph-specs

collection {
  id: selagraph-specs <1>
  title: { en: "Selagraph specifications" } <2>
  copyright-year: 2026
  publisher: Selagraph
  language: en
}
```

- **<1>** The identifier of the collection
- **<2>** The title as a localized value
====

<a id="notes"></a>
#### Notes


A collection with no member is an empty publication and is not an error. Two
collections that declare the same identifier in one document are a diagnosis:
the identifier is ambiguous.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read the collection block with its identifier,
   title, copyright year, publisher and language.
2. A conforming processor SHALL report a duplicate collection identifier as a
   diagnostic.

<a id="a-member"></a>
### A member


<a id="purpose-2"></a>
#### Purpose


A **member** declares one document of the collection: its file, its identifier,
its title, its role and its level.

<a id="syntax-2"></a>
#### Syntax


**A member**

====
```text
member {
  id: 1 <1>
  file: "sources/001/document.adoc" <2>
  title: Concepts and design
  role: main <3>
  level: 0
}
```

- **<1>** The identifier and the order of the member
- **<2>** The document of the member
- **<3>** The role of the member in the publication
====

**Roles**

====
```text
role: main
role: annex
role: backmatter
role: preface
```

====

<a id="notes-2"></a>
#### Notes


The identifier orders the members: a collection appears in its manifest order
and not in the order the files are read. A member whose file does not exist,
or whose file reads to a document whose root type is not a document, is a
diagnostic.

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL read a member with its identifier, file, title,
   role and level.
2. A conforming processor SHALL order the members by their declared order and
   SHALL report a duplicate member identifier as a diagnostic.
3. A conforming processor SHALL report a missing member file as a diagnostic.

<a id="cross-document-references"></a>
## Cross-document references


<a id="the-reference"></a>
### The reference


<a id="purpose-3"></a>
#### Purpose


A **cross-document reference** names a member document by its identifier and an
anchor inside it: `docid#anchor`.

<a id="syntax-3"></a>
#### Syntax


**A cross-document reference**

====
```text
See { xref(#001#clause-7) }. <1>
See { xref(#002#table-3) }.
```

- **<1>** Member 001, anchor `clause-7`
====

<a id="notes-3"></a>
#### Notes


The reference resolves in the collection the document belongs to. A reference
whose member is not declared in the manifest, or whose anchor the member does
not carry, is a diagnostic. A member without the anchor is preserved and
reported.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a cross-document reference to the
   anchor of the member document in the collection.
2. A conforming processor SHALL report an unresolved member or anchor as a
   diagnostic.

<a id="the-publication-projection"></a>
## The publication projection


<a id="one-publication"></a>
### One publication


<a id="purpose-4"></a>
#### Purpose


A collection projects to one publication: the members in manifest order, one
table of contents, continuous numbering and one page flow.

<a id="syntax-4"></a>
#### Syntax


**Project a collection**

====
```sh
selagraph render collection.sel --target html --out out/
```

====

<a id="notes-4"></a>
#### Notes


The publication projection is a projection of the collection graph (Extension
3): the members are read into the graph, the manifest order is the document
order, and a numbering policy names how the sections of the members are
numbered in the publication. A member that fails validation does not remove the
other members from the publication; its diagnostics are reported.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL project a collection to the document order of
   its manifest.
2. A conforming processor SHALL emit one table of contents and one page flow
   for a publication.

<a id="a-worked-example"></a>
## A worked example


<a id="a-collection-of-three-documents"></a>
### A collection of three documents


====
```text
use collection

~~ Selagraph specifications
type: collection.collection
id: selagraph-specs

collection {
  id: selagraph-specs
  title: { en: "Selagraph specifications" }
  copyright-year: 2026
  publisher: Selagraph
  language: en
}

member { id: 1, file: "sources/core-0/document.adoc", title: Core 0, role: main, level: 0 }
member { id: 2, file: "sources/core-1/document.adoc", title: Core I, role: main, level: 0 }
member { id: 3, file: "sources/ext-model/document.adoc", title: Extension 1, role: annex, level: 0 }
```

====

<a id="conformance-2"></a>
## Conformance


A conforming processor SHALL read a collection manifest, order its members by
the declared order, resolve cross-document references, project the collection
to one publication, and report every unresolved member or anchor as a
diagnostic.

<a id="bibliography"></a>
## Bibliography


<a id="bibliography-2"></a>
## Bibliography


- **Core 0** Selagraph Core 0, The model graph
- **Core I** Selagraph Core I, The language
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **R3** Selagraph R3, Diagnostics catalogue
