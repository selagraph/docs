<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-change/document.adoc · Extension 10 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-change/ -->

# Selagraph Extension 10: Change, diff and review

**Extension 10** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-change/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-change/document.adoc)

**Foreword**

This document is the tenth of the Selagraph Extension documents. It specifies
how two model graphs are compared and merged, and how a change to a graph is
recorded, applied and reviewed.

<a id="introduction"></a>
## Introduction


A Selagraph document is a model graph (Core 0). Its unit of review is the
**change**: an addition, a removal, a move or a modification of a node or of a
slot. Because the graph is typed, the diff of two documents is the typed diff of
their graphs, not the line diff of their text: a node is matched by its
identifier, a slot is compared by its name, and a change is a value that a
document, a review annotation and a change set can refer to.

The **semantic diff** of two graphs is a list of change operations. A *three-way
merge* combines two graphs against a common base. A **change set** groups changes
as one proposal. A **review annotation** attaches a statement to a node or to a
change and carries its resolution (open, accepted, rejected, resolved).

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- specifies the semantic diff of two model graphs and its change operations;
- specifies the canonical form of a diff as a value;
- specifies the three-way merge of two graphs against a base;
- specifies the change set and its application;
- specifies the review annotation and its resolution;
- specifies the conformance requirements on a diff, merge and review processor.

<a id="conformance"></a>
### Conformance


A conforming diff processor SHALL compare two graphs by node identity and by
slot name, not by text position.

A conforming diff processor SHALL produce a diff whose order is deterministic:
changes appear in graph order, and the order of two runs over the same inputs
is the same.

A conforming merge processor SHALL NOT discard a change from either side
without recording it.

A conforming processor SHALL preserve a change whose application fails as a
diagnostic.

A conforming processor SHALL serialize a diff to the canonical diff form of
this document.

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
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **Extension 7** Selagraph Extension 7, Security, provenance and trust
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="semantic-diff"></a>
### semantic diff

the list of change operations between two model graphs, derived from node
identity and slot names.

<a id="change-operation"></a>
### change operation

one addition, removal, move or modification of a node or of a slot.

<a id="change-set"></a>
### change set

a group of change operations proposed, applied or rejected as one unit.

<a id="three-way-merge"></a>
### three-way merge

the combination of two graphs, ours and theirs, against a common base.

<a id="conflict"></a>
### conflict

a pair of changes to the same node or slot that the merge cannot combine.

<a id="review-annotation"></a>
### review annotation

a statement attached to a node or a change, with a resolution state.

<a id="semantic-diff-2"></a>
## Semantic diff


<a id="the-diff"></a>
### The diff


<a id="purpose"></a>
#### Purpose


A **semantic diff** compares two graphs that share a root type and produces the
list of change operations between them.

<a id="syntax"></a>
#### Syntax


**A diff of two graphs**

====
A diff compares the same root type in two documents.

```text
diff(a, b) <1>
```

- **<1>** A diff value: the ordered list of change operations from `a` to `b`
====

**Change operations**

====
A change operation names its kind, its target and its values.

```text
node-added    target: #clause-7
node-removed  target: #clause-8
slot-changed  target: #clause-7 slot: obligation from: recommended to: normative
content-changed target: #clause-7
```

====

<a id="notes"></a>
#### Notes


Two nodes are matched by their identifier when they carry one; nodes without
an identifier are matched by type and position in graph order. A slot is
compared by its name; a collection slot is compared by list order of its
elements. Derived content is compared as authored content unless the diff
names it derived.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming diff processor SHALL match nodes by identifier, and nodes
   without an identifier by type and graph position.
2. A conforming diff processor SHALL record for every change the target node,
   the slot where applicable, the value before and the value after.

<a id="the-canonical-diff"></a>
### The canonical diff


<a id="purpose-2"></a>
#### Purpose


A diff is a value and has a canonical serialization: the form used for review,
archiving and hashing.

<a id="syntax-2"></a>
#### Syntax


**A canonical diff**

====
```text
{
diff: [
  { kind: node-added, target: #clause-7, type: iso-standard.section.clause }
  { kind: slot-changed, target: #clause-7, slot: obligation, from: recommended, to: normative }
]
base: #rev-1
result: #rev-2
}
```

====

<a id="notes-2"></a>
#### Notes


Changes are ordered in graph order of the result graph, then by the kind of
operation and the slot name. The canonical diff is locale-neutral and carries no
whitespace that depends on a formatter.

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL serialize a diff in the canonical diff form.
2. A conforming processor SHALL produce the same canonical diff for the same
   two graphs.

<a id="three-way-merge-2"></a>
## Three-way merge


<a id="the-merge"></a>
### The merge


<a id="purpose-3"></a>
#### Purpose


A **three-way merge** combines two graphs, ours and theirs, against a common
base graph. A change made on one side only is applied; a change made on both
sides to the same node or slot is a conflict.

<a id="syntax-3"></a>
#### Syntax


**A merge**

====
```text
merge(base: #base, ours: #ours, theirs: #theirs) <1>
```

- **<1>** The merged graph, or a conflict list
====

**A conflict**

====
A conflict holds both sides and is never silently resolved.

```text
{
type: conflict
id: conflict-1
target: #clause-7
slot: obligation
ours: recommended
theirs: normative
}
```

====

<a id="notes-3"></a>
#### Notes


A conflict is a node of the result graph. A policy may resolve a conflict
(ours, theirs, both); without a policy the merge is incomplete and reports the
conflicts. A node removed on one side and changed on the other is a conflict.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming merge processor SHALL apply a change made on one side only.
2. A conforming merge processor SHALL record a conflict with both sides and
   SHALL NOT discard either value.
3. A conforming merge processor SHALL apply a resolution policy only where the
   document or the caller supplies one.

<a id="change-set-and-review"></a>
## Change set and review


<a id="the-change-set"></a>
### The change set


<a id="purpose-4"></a>
#### Purpose


A **change set** is a group of change operations that is proposed, applied or
rejected as one unit.

<a id="syntax-4"></a>
#### Syntax


**A change set**

====
```text
{
type: change-set
id: cs-1
title: Tighten the moisture obligation
changes: [#change-1, #change-2] <1>
}
```

- **<1>** The changes of the set, applied together or not at all
====

<a id="notes-4"></a>
#### Notes


A change set whose changes do not apply together is a diagnostic and is not
partially applied. Applying a change set produces a new graph; the proposal
remains a value.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL apply a change set atomically or report why
   it cannot.
2. A conforming processor SHALL record the author and the date of a change
   set.

<a id="review-annotation-2"></a>
### Review annotation


<a id="purpose-5"></a>
#### Purpose


A **review annotation** attaches a review statement to a node or to a change and
carries its resolution state.

<a id="syntax-5"></a>
#### Syntax


**A review annotation**

====
```text
review(name: ISO, date: 20170101) { <1>
  target: #change-1
  state: open
  text: The obligation should stay recommended.
}
```

- **<1>** The reviewer and the date
====

**States**

====
The resolution of an annotation is one of four states.

```text
state: open <1>
state: accepted
state: rejected
state: resolved
```

- **<1>** An unresolved annotation
====

<a id="notes-5"></a>
#### Notes


An annotation attached to a change follows the change: accepting the
annotation accepts the change, and rejecting it records why. Resolving an
annotation records the resolution and keeps the annotation in the graph.

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL read a review annotation as a node with a
   target, a state, a text, a reviewer and a date.
2. A conforming processor SHALL report a state outside the four states as a
   diagnostic.

<a id="conformance-2"></a>
## Conformance


A conforming processor SHALL compute a semantic diff by node identity and slot
name, produce the canonical diff form, merge without silent loss, apply a
change set atomically, and read a review annotation with its resolution state.

<a id="bibliography"></a>
## Bibliography


<a id="bibliography-2"></a>
## Bibliography


- **Core 0** Selagraph Core 0, The model graph
- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **Extension 7** Selagraph Extension 7, Security, provenance and trust
