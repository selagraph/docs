<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-annotation/document.adoc · Extension 8 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-annotation/ -->

# Selagraph Extension 8: Annotation profiles

**Extension 8** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-annotation/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-annotation/document.adoc)

**Foreword**

This document is the eighth of the Selagraph Extension documents. It specifies
the annotation extension point: the base annotation model, its CHAM profile for
Classical Han texts, and how a domain declares a profile of its own.

<a id="introduction"></a>
## Introduction


An annotation is a node attached to a target: a comment, a reading, a
translation, a variant, a cross-reference. Annotation semantics generalise the
annotation of a text over any domain: a base annotation model declares the
classes of an annotation, and a domain profile declares its kinds, its natures
and its registries.

CHAM — Classical Han with Annotations Markup — is the profile of the annotation
model for Classical Han texts. CHAM is a profile: the base annotation model is
extensible to other annotation domains.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- specifies the annotation extension contract;
- specifies the base annotation model: its classes and their semantics;
- specifies CHAM: file structure, frontmatter, text blocks, markers, entries,
  kinds, layers, sections, registries and cross-references;
- specifies how a domain declares a profile of its own.

<a id="conformance"></a>
### Conformance


A conforming processor SHALL resolve an annotation by the base annotation model
and a domain annotation by its profile.

A conforming processor SHALL read a CHAM text and its annotations, and SHALL
report an annotation whose target does not resolve as a diagnostic.

A conforming processor SHALL support a domain annotation profile that extends the
base annotation model with its own kinds, natures and registries.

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
- **Extension 9** Selagraph Extension 9, Domain models
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="annotation"></a>
### annotation


A node attached to a target that states something about it.

<a id="target"></a>
### target


The text or node an annotation refers to.

<a id="marker"></a>
### marker


An inline mark in the text that delimits an annotation target.

<a id="entry"></a>
### entry


The record of an annotation: its kind, its parameters and its value.

<a id="kind"></a>
### kind


The kind of an annotation; open in the base model and declared by a profile.

<a id="nature"></a>
### nature


The semantic nature of an annotation section in CHAM.

<a id="layer"></a>
### layer


One of the annotation layers of a profile.

<a id="registry"></a>
### registry


The data that defines the kinds, the natures and the named entities of a
profile.

<a id="profile"></a>
### profile


A domain's declaration of the kinds, natures and registries of its annotations.

<a id="the-extension-contract"></a>
## The extension contract


<a id="what-a-profile-declares"></a>
### What a profile declares


<a id="purpose"></a>
#### Purpose


A domain profile declares its kinds, its natures, its layers and its registries.
The base annotation model keeps the kind open.

<a id="syntax"></a>
#### Syntax


**A profile declaration**

====
The profile declares the kinds of its annotations.

```selm
namespace legal-annotation {
  uri "https://example.org/ns/legal#"
  prefix "legal-annotation"
}

profile legal-annotation {
  class Annotation < annotation.entry {
    kind: enum(order, precedent, dissent, holding) <1>
  }
  class Registry < annotation.registry { … } <2>
}
```

- **<1>** The kinds of the profile
- **<2>** The registry of the profile
====

**A registry**

====
The registry declares the named entities of the domain.

```text
{
type: legal-annotation.registry
id: cases
names: [Brown, Marbury, Miranda] <1>
}
```

- **<1>** The names the profile recognises
====

<a id="notes"></a>
#### Notes


The profile reuses the classes of the base model; it does not redefine them.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read the kinds, natures and registries a
   profile declares.

<a id="what-a-profile-may-not-change"></a>
### What a profile may not change


<a id="purpose-2"></a>
#### Purpose


A profile may not change the meaning of the base annotation classes or the
resolution of a target.

<a id="syntax-2"></a>
#### Syntax


**The base classes**

====
A profile extends a base class; it does not redefine `annotation.entry`.

```text
{
type: annotation.entry
target: #m1
kind: pron <1>
}
```

- **<1>** The kind is declared by the profile, not by the base model
====

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL keep the base annotation classes and their
   meaning in every profile.

<a id="the-base-annotation-model"></a>
## The base annotation model


<a id="the-text-and-the-text-block"></a>
### The text and the text block


<a id="purpose-3"></a>
#### Purpose


An annotation text is a text that carries annotations. A text block is a block
of the text: the unit to which annotations attach.

<a id="syntax-3"></a>
#### Syntax


**Annotation text and text block**

====
The text carries a text block with markers and entries.

```text
{
type: annotation.text
{
type: annotation.text-block
text: "子曰學而時習之"

{ type: annotation.marker, id: m1 | 學 }
{ type: annotation.entry, target: #m1, kind: pron | … }
}
}
```

====

<a id="notes-2"></a>
#### Notes


A blank line separates text blocks.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL read an annotation text and its text blocks.
2. A conforming processor SHALL read the markers and entries of a text block.

<a id="markers-and-targets"></a>
### Markers and targets


<a id="purpose-4"></a>
#### Purpose


A marker delimits an annotation target in the text.

<a id="syntax-4"></a>
#### Syntax


**A marker**

====
The marker names the span it delimits.

```text
子曰{1}學{/1}而時習之 <1>
```

- **<1>** The span between `{1}` and `{/1}` is the target of entries with target `1`
====

**An unresolved target**

====
An entry whose target does not resolve is reported.

```text
{1|pron|學而|xué ér}
{2|meaning|學習} <1>
```

- **<1>** A diagnostic when no marker `2` exists in the text
====

<a id="notes-3"></a>
#### Notes


An unclosed marker is a diagnostic naming the marker.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL read the markers of a text block and the target
   they delimit.
2. A conforming processor SHALL report an unclosed marker and an unresolved
   target as diagnostics.

<a id="entries-and-kinds"></a>
### Entries and kinds


<a id="purpose-5"></a>
#### Purpose


An annotation entry is the record of an annotation: its target, its kind, its
parameters and its bracket values.

<a id="syntax-5"></a>
#### Syntax


**An entry**

====
The entry names its target, its kind and its parameters.

```text
{1|pron|學而|xué ér} <1>
{1|meaning|學習}
{2|person|孔子|Confucius}
```

- **<1>** The target is `1`, the kind is `pron`, the parameters are the reading
====

**A kind not in the registry**

====
A kind the registry does not declare is a diagnostic.

```text
{1|nosuchkind|學而} <1>
```

- **<1>** A diagnostic: the kind is not in the registry
====

<a id="notes-4"></a>
#### Notes


The kinds are open in the base model: the base model declares that an annotation
has a kind, and a profile declares which kinds there are.

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL read an annotation entry with its target, its
   kind, its parameters and its bracket values.
2. A conforming processor SHALL report a kind that is not in the registry as a
   diagnostic.

<a id="layers-sections-and-natures"></a>
### Layers, sections and natures


<a id="purpose-6"></a>
#### Purpose


An annotation layer is a set of annotations a reader may show or hide
independently. An annotation section groups annotations by their nature.

<a id="syntax-6"></a>
#### Syntax


**A layer**

====
An annotation may belong to a layer.

```text
{
type: cham.annotation
target: #m1
kind: meaning
layer: commentator <1>
}
```

- **<1>** The layer of the annotation
====

**An annotation section**

====
A section groups the annotations of one nature.

```text
{
type: cham.annotation-section
nature: commentary <1>

…
}
```

- **<1>** The semantic nature of the section
====

**An override**

====
A layer may override an annotation of the layer below it.

```text
{
type: cham.annotation
target: #m1
kind: meaning
layer: commentator
overrides: #annotation-1 <1>
}
```

- **<1>** The overridden annotation is preserved
====

<a id="notes-5"></a>
#### Notes


An override is recorded in the layer; the overridden annotation is preserved.

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL read the layers and sections of an annotation
   text.
2. A conforming processor SHALL preserve an annotation that is overridden.

<a id="registries-and-hierarchy"></a>
### Registries and hierarchy


<a id="purpose-7"></a>
#### Purpose


A registry declares the kinds, natures and named entities of a profile. A
hierarchy declares the levels of a text.

<a id="syntax-7"></a>
#### Syntax


**The hierarchy**

====
A profile declares the levels of its text.

```text
{
type: annotation.hierarchy
levels: [book, piece, part, subordinate] <1>
}
```

- **<1>** The levels of the hierarchy, from the root down
====

**The hierarchy path**

====
A reference may name a target by its hierarchy path.

```text
{ type: cham.reference, target: "xue-er#1", kind: see-also | } <1>
```

- **<1>** The path names the piece and the marker
====

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL read the hierarchy of an annotation text.
2. A conforming processor SHALL resolve a reference by the hierarchy path of its
   target.

<a id="cham"></a>
## CHAM


<a id="the-file-structure"></a>
### The file structure


<a id="purpose-8"></a>
#### Purpose


CHAM is the profile of the annotation model for Classical Han texts. Its file
structure is a hierarchy: a book, its pieces, the parts of a piece and the
subordinate units.

<a id="syntax-8"></a>
#### Syntax


**A CHAM text**

====
The text is a tree of book, piece, part and subordinate nodes.

```text
{
type: cham.book
id: analects
title: 論語

{
type: cham.piece
id: xue-er
title: 學而

{
type: cham.part
id: xue-er-1

子曰學而時習之，不亦說乎。
}
}
}
```

====

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL read a CHAM text as a tree of its hierarchy
   levels.

<a id="frontmatter"></a>
### Frontmatter


<a id="purpose-9"></a>
#### Purpose


The frontmatter of a CHAM text declares its metadata: id, title, contributors,
date, genre, source and hierarchy.

<a id="syntax-9"></a>
#### Syntax


**The frontmatter**

====
The frontmatter declares the metadata of the text.

```text
{
type: cham.frontmatter
id: analects <1>
title: 論語
contributors: [孔子, 朱熹]
date: 前475
genre: classical
source: 四書章句集注
hierarchy: [book, piece, part]
}
```

- **<1>** The identifier of the text
====

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL read the frontmatter of a CHAM text.

<a id="text-blocks-and-markers"></a>
### Text blocks and markers


<a id="purpose-10"></a>
#### Purpose


The text of a CHAM text is a sequence of text blocks separated by blank lines.
An annotation target is delimited by an opening marker and a closing marker.

<a id="syntax-10"></a>
#### Syntax


**Markers in the text**

====
The marker identifier delimits the target.

```text
子曰{1}學{/1}而時習之，不亦說乎。 <1>
```

- **<1>** The span of marker `1` is 「學」
====

**An unclosed marker**

====
A marker that does not close before the end of the block is reported.

```text
子曰{1}學而時習之 <1>
```

- **<1>** A diagnostic: the marker is unclosed
====

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming processor SHALL read the markers of a CHAM text and report an
   unclosed marker as a diagnostic.

<a id="annotation-entries"></a>
### Annotation entries


<a id="purpose-11"></a>
#### Purpose


A CHAM annotation entry is the record of an annotation: its target, its kind,
its parameters and its bracket values.

<a id="syntax-11"></a>
#### Syntax


**Entries**

====
The entries of a CHAM text.

```text
{1|pron|學而|xué ér} <1>
{1|meaning|學習}
{2|person|孔子|Confucius}
```

- **<1>** An entry of the kind `pron`
====

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming processor SHALL read the annotation entries of a CHAM text.

<a id="the-kinds"></a>
### The kinds


<a id="purpose-12"></a>
#### Purpose


The CHAM profile declares the kinds of its annotations.

<a id="syntax-12"></a>
#### Syntax


**The kinds**

====
The annotation kinds of CHAM.

| Kind | Meaning |
| --- | --- |
| pron | a pronunciation of the target |
| meaning | the meaning of the target |
| person | a person named by the target |
| place | a place named by the target |
| event | an event described by the target |
| date | a date named by the target |
| allusion | an allusion the target makes |
| commentary | a commentary on the target |
| translation | a translation of the target |
| collation | a collation of the target with a witness |
| variant | a variant reading of the target |
| see-also | a cross-reference to another annotation |
| speaker | the speaker of a text |
| skqs-variant | a variant of the Siku Quanshu edition |

====

<a id="notes-6"></a>
#### Notes


A kind declares its parameters: the kind `pron` declares a reading and a
romanization; `person` a name and a Western form; `allusion` the source of the
allusion.

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL read the kinds declared by the CHAM profile and
   the parameters of each kind.
2. A conforming processor SHALL report a kind not in the registry as a
   diagnostic.

<a id="the-three-layers"></a>
### The three layers


<a id="purpose-13"></a>
#### Purpose


CHAM has three annotation layers: the author, the commentator and the editor. A
layer may override an annotation of the layer below.

<a id="syntax-13"></a>
#### Syntax


**The three layers**

====
An annotation of the commentator layer overrides an annotation of the author
layer.

```text
{
type: cham.annotation
target: #m1
kind: meaning
layer: commentator
overrides: #annotation-1
}
```

====

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming processor SHALL read the layers of a CHAM text and preserve an
   overridden annotation.

<a id="registries-and-textual-criticism"></a>
### Registries and textual criticism


<a id="purpose-14"></a>
#### Purpose


The CHAM registry is the data of the profile: its kinds, its natures and its
named entities. Textual criticism is the comparison of the variants of a text.

<a id="syntax-14"></a>
#### Syntax


**The registry**

====
The registry declares the kinds and the named entities.

```text
{
type: cham.registry
id: analects-registry
kinds: [pron, meaning, person, place, event, date, allusion] <1>
names: [孔子, 朱熹]
}
```

- **<1>** The kinds the registry declares
====

**A variant annotation**

====
A variant annotation records a reading of a witness.

```text
{ type: cham.annotation, target: #m1, kind: variant | 學 } <1>
```

- **<1>** A variant reading of the target
====

**A collation**

====
A collation annotation records the agreement of witnesses.

```text
{ type: cham.annotation, target: #m1, kind: collation, witnesses: [A, B] | 學 }
```

====

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming processor SHALL read the registries and the criticism
   annotations of a CHAM text.
2. A conforming processor SHALL report a name, a kind or a nature not in the
   registry as a diagnostic.

<a id="declaring-a-new-profile"></a>
## Declaring a new profile


<a id="kinds-an-open-enumeration"></a>
### Kinds: an open enumeration


<a id="purpose-15"></a>
#### Purpose


A domain declares its own kinds. The base model keeps the kind open; a profile
closes it to the enum its domain defines.

<a id="syntax-15"></a>
#### Syntax


**A new profile**

====
A legal annotation profile declares its kinds.

```selm
namespace legal-annotation {
  uri "https://example.org/ns/legal#"
  prefix "legal-annotation"
}

profile legal-annotation {
  class Annotation < annotation.entry {
    kind: enum(order, precedent, dissent, holding)
  }
}
```

====

**A document of the new profile**

====
A document uses a kind of the new profile.

```text
{
type: legal-annotation.annotation
target: #m1
kind: holding <1>
}
```

- **<1>** The kind is declared by the profile
====

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL read the kinds declared by a profile.
2. A conforming processor SHALL report a kind outside the profile's enum as a
   diagnostic.

<a id="natures-and-registries"></a>
### Natures and registries


<a id="purpose-16"></a>
#### Purpose


A profile declares its natures and its registries, and reuses the classes of the
base model.

<a id="syntax-16"></a>
#### Syntax


**A profile with a registry**

====
The profile declares its registry class and its natures.

```selm
profile legal-annotation {
  class Registry < annotation.registry {
    cases: [string]
  }
}
```

====

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming processor SHALL read the natures and registries of a profile.

<a id="a-worked-example"></a>
## A worked example


<a id="a-cham-text-with-a-profile"></a>
### A CHAM text with a profile


<a id="purpose-17"></a>
#### Purpose


A worked example reads a CHAM text with markers, entries, a layer override and
a reference.

<a id="syntax-17"></a>
#### Syntax


**The text**

====
The text exercises the constructs of the profile.

```text
use annotation
use cham

~~ 論語
type: cham.piece
id: xue-er

子曰{1}學{/1}而時習之，不亦說乎。

{1|pron|學而|xué ér}
{1|meaning|學習}

{
type: cham.annotation
target: #m1
kind: commentary
layer: commentator
overrides: #annotation-1
}

{ type: cham.reference, target: "xue-er#1", kind: see-also | }
```

====

<a id="implementation-notes-17"></a>
#### Implementation notes


1. A conforming processor SHALL read the worked CHAM text and resolve its
   targets and its reference.

<a id="conformance-2"></a>
## Conformance


A conforming processor SHALL implement the classes of the base annotation model
and SHALL keep `annotation.kind` open in the base model.

A conforming processor SHALL read a CHAM text: its hierarchy, frontmatter, text
blocks, markers, entries, sections, natures, layers, registries and
cross-references.

A conforming processor SHALL report an unclosed marker, a target that does not
resolve, a kind or nature not in the registry, and a cross-reference that
resolves to no target, as diagnostics.

A conforming processor SHALL support a domain annotation profile that extends
the base annotation model with its own kinds, natures and registries.

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 9** Selagraph Extension 9, Domain models
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
