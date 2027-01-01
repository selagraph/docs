<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-rules/document.adoc · Extension 5 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-rules/ -->

# Selagraph Extension 5: Rules, derivation and validation

**Extension 5** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-rules/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-rules/document.adoc)

**Foreword**

This document is the fifth of the Selagraph Extension documents. It specifies
the extension point of rules, derivation and validation: how a document or a
model derives content from its own graph, asserts properties of it, and reports
what violates a constraint.

<a id="introduction"></a>
## Introduction


A Selagraph document computes over its own model. A **rule** derives content
from a selection of nodes; the product of a rule is a **derivation**, spliced into
the graph at the position of the rule. An **assertion** states a property the
document must have. **Validation** checks a document against its models and
reports each violation as a diagnostic.

This extension point is how a model adds behaviour beyond types: a module
declares rules that derive the content of its document classes, assertions that
state the properties of its documents, and diagnostics that report what breaks
them.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- specifies rules and derivation: declaration, selection, splice, declaration
  order and recursion bound;
- specifies assertions: evaluation after the rules and the diagnostics of a
  failure;
- specifies validation: the constraints checked and the diagnostics reported;
- specifies how a module extends a document with rules and assertions;
- gives a worked example of a rule, an assertion and a validation report.

<a id="conformance"></a>
### Conformance


A conforming processor SHALL evaluate rules in declaration order and splice
their derivations as authored content.

A conforming processor SHALL evaluate assertions after the rules and report a
false assertion as a diagnostic naming the assertion.

A conforming processor SHALL check a document against its models and report
every diagnostic with a stable code, a path, a slot, a value and a constraint.

A conforming processor SHALL preserve a value that fails validation.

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
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="rule"></a>
### rule


A derivation declared in a document that produces content from a selection of
nodes.

<a id="derivation"></a>
### derivation


The product of a rule, spliced into the graph as authored content.

<a id="assertion"></a>
### assertion


A document statement that must hold for the document to be valid.

<a id="validation"></a>
### validation


The checking of a node, its slots and its references against the model that
types it.

<a id="diagnostic"></a>
### diagnostic


A report of a violation: a code, a path, a slot, a value, a constraint, a
message and a suggestion.

<a id="normalization"></a>
### normalization


A transformation of a graph that preserves its meaning and adopts a canonical
form.

<a id="budget"></a>
### budget


A declared limit on steps, iterations, depth or output.

<a id="rules"></a>
## Rules


<a id="the-rule-declaration"></a>
### The rule declaration


<a id="purpose"></a>
#### Purpose


A rule names a derivation. It walks a selection of nodes with `for` and
produces content.

<a id="syntax"></a>
#### Syntax


**A rule**

====
The rule names itself and derives an entry for each abbreviation section.

```text
rule abbreviations { <1>
  for s in sections[? type ~= "*.abbreviation"] {
    term: s.term
    definition: s.definition
  }
}
```

- **<1>** The name of the rule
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

**A rule with a guard**

====
A rule may derive content under a condition.

```text
rule notes {
  for s in sections {
    if s.obligation == "normative" {
      {
      type: note

      This clause is normative.
      }
    }
  }
}
```

====

<a id="notes"></a>
#### Notes


A rule is not a template: a rule reads the graph and produces content; a
template takes typed parameters and returns a model node (Selagraph Extension
4).

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read a rule declaration with its name and its
   body.
2. A conforming processor SHALL evaluate a rule over the selection its `for`
   names.

<a id="selection-and-splice"></a>
### Selection and splice


<a id="purpose-2"></a>
#### Purpose


A rule selects nodes by a path and a predicate. The content the rule produces is
spliced into the graph as authored content.

<a id="syntax-2"></a>
#### Syntax


**Selection**

====
The selection is a path with a predicate.

```text
rule normative-clauses {
  for s in sections[? type ~= "*.clause"] where s.obligation == "normative" { <1>
    { type: note | a normative clause }
  }
}
```

- **<1>** The rule visits the normative clauses only
====

**Splice as authored**

====
The derivation is parsed and typed as if it were written at the splice point.

```text
rule toc {
  for s in sections[? type ~= "*.clause"] {
    ~~ { s.title }
    type: iso-standard.section.clause
  }
}
```

====

**A splice before an earlier node**

====
A rule cannot splice into a node that precedes it.

```text
rule early {
  for s in sections {
    { … }
  }
}

~~ Scope
type: iso-standard.section.scope
```

====

<a id="notes-2"></a>
#### Notes


The place of a splice is the position of the rule in the document. A derivation
is validated as authored content.

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL parse and type a derivation as authored content
   at the position of its splice.
2. A conforming processor SHALL validate a derivation as any node.
3. A conforming processor SHALL report a splice into a preceding node as a
   diagnostic.

<a id="order-and-recursion"></a>
### Order and recursion


<a id="purpose-3"></a>
#### Purpose


Rules are evaluated in declaration order. A rule that derives from its own
product is bounded by the depth budget.

<a id="syntax-3"></a>
#### Syntax


**A recursive rule**

====
A rule may derive content that another rule reads; the recursion is bounded.

```text
rule outline {
  for s in sections {
    {
    type: outline.entry
    title: s.title
    }

    rule outline <1>
  }
}
```

- **<1>** A diagnostic when the derivation passes the depth budget
====

**The depth budget**

====
The budget bounds the depth of a recursive derivation.

```text
limits {
  depth: 100
}
```

====

<a id="notes-3"></a>
#### Notes


A rule cannot splice in another document.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL evaluate rules in declaration order.
2. A conforming processor SHALL bound a recursive derivation by the depth
   budget and report a bound exceeded as a diagnostic.

<a id="assertions"></a>
## Assertions


<a id="assertions-2"></a>
### Assertions


<a id="purpose-4"></a>
#### Purpose


An assertion states a property of the document. It is evaluated after the
rules, against the evaluated graph.

<a id="syntax-4"></a>
#### Syntax


**An assertion**

====
The assertion names a property of the document.

```text
assert count(sections[? type ~= "*.section.scope"]) == 1 <1>
assert count(terms) > 0
```

- **<1>** The scope is unique
====

**A failing assertion**

====
A false assertion is a diagnostic naming the assertion as written.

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

<a id="notes-4"></a>
#### Notes


An assertion is not a substitute for validation: a model constraint is enforced
whether or not the document asserts it.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL evaluate assertions after the rules.
2. A conforming processor SHALL report a false assertion and a non-boolean
   assertion as diagnostics naming the assertion as written and its location.

<a id="assertions-in-a-model"></a>
### Assertions in a model


<a id="purpose-5"></a>
#### Purpose


A module may declare the assertions that every document of its vocabulary must
carry.

<a id="syntax-5"></a>
#### Syntax


**An assertion declared by a module**

====
The module states the property its documents must have.

```selm
profile iso-standard {
  assert: "count(sections[? type ~= '*.section.scope']) == 1" <1>
}
```

- **<1>** A property of every document of the `iso-standard` vocabulary
====

**A document assertion**

====
A document may add assertions of its own.

```text
assert count(terms) > 0 <1>
```

- **<1>** An assertion of this document
====

<a id="notes-5"></a>
#### Notes


A module assertion is checked in every document that imports the module.

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL check the assertions a module declares in every
   document that imports the module.

<a id="validation-2"></a>
## Validation


<a id="the-constraints-checked"></a>
### The constraints checked


<a id="purpose-6"></a>
#### Purpose


Validation checks a node against the model that types it.

<a id="syntax-6"></a>
#### Syntax


**A missing required slot**

====
A required slot the node does not fill is reported.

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

**An invalid child**

====
A child that the content model of the parent does not admit is reported.

```text
~~ Scope
type: rice.scope

{
type: rice.unknown-child <1>

A child the class does not admit.
}
```

- **<1>** A diagnostic: the child is not allowed
====

**A cyclic reference where the model forbids a cycle**

====
A model class declares its reference slot acyclic; a chain that revisits a
node is reported.

```selm
profile rice {
  class Concept {
    acyclic: [broader] <1>
  }
}
```

- **<1>** The model forbids a cycle through `broader` (Extension 1, **Constraints**)
====

<a id="notes-6"></a>
#### Notes


Validation happens after evaluation and before any projection. A value that
fails validation is preserved as authored; no diagnostic removes content.

A reference chain is cyclic when, following a slot the model declares acyclic
(Extension 1, **Constraints**), the chain revisits a node; the diagnostic is
`SG-Ref-002` and names the repeated node. A model that declares no acyclic slot
admits every reference chain, including a bidirectional one (Core II,
**References and back-references**); an include cycle is `SG-Surface-004` and a
chain-anchor cycle is `SG-Security-007`.

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming validator SHALL check the required slots, the cardinalities,
   the types, the permitted values, the patterns, the content model and the
   references of every node.
2. A conforming validator SHALL validate a derived node as an authored node.
3. A conforming validator SHALL preserve a value that fails validation.
4. A conforming validator SHALL report a reference chain that revisits a node
   by following an acyclic slot as the diagnostic `SG-Ref-002`, naming the
   repeated node.

<a id="the-fields-of-a-diagnostic"></a>
### The fields of a diagnostic


<a id="purpose-7"></a>
#### Purpose


A diagnostic reports a violation: a code, a path, a slot, a value, a constraint,
a message and a suggestion.

<a id="syntax-7"></a>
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

**Stable codes**

====
The code names a kind of diagnostic and is never reused for another kind.

```text
SG-Lex-001
SG-Type-001
SG-Ref-001
SG-Unresolved-001
SG-Eval-001
SG-Surface-001
SG-IO-001
```

====

<a id="notes-7"></a>
#### Notes


A message states what failed and what would resolve it. The `suggestion`
field carries the first candidate that would satisfy the constraint.

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming validator SHALL give every diagnostic a stable code, a path, a
   slot, a value and a constraint.
2. A conforming validator SHALL include a suggestion where a candidate exists.

<a id="normalizations"></a>
### Normalizations


<a id="purpose-8"></a>
#### Purpose


A normalization transforms a graph into a canonical form without changing its
meaning.

<a id="syntax-8"></a>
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

<a id="notes-8"></a>
#### Notes


A normalization is never lossy: a run that cannot be normalized without losing
content is left as authored and reported.

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor MAY apply the normalizations of this document.
2. A conforming processor SHALL report every normalization it applies.
3. A conforming processor SHALL NOT apply a lossy normalization.

<a id="a-worked-example"></a>
## A worked example


<a id="a-model-that-derives-and-validates"></a>
### A model that derives and validates


<a id="purpose-9"></a>
#### Purpose


A worked example declares a validation rule in a model and a derivation rule in
a document.

<a id="syntax-9"></a>
#### Syntax


**The block**

====
The block is written to satisfy the model and is validated against it.

```text
{
type: rice.sample
id: sample-1
mass: 2.5 µg
moisture: 15 %
}
```

====

**The rule**

====
The rule derives a summary table from the samples.

```text
rule sample-summary {
  for s in samples {
    {
    type: table
    header-rows: 1

    | Sample | Moisture |
    | { s.id } | { s.moisture } |
    }
  }
}
```

====

**The assertion**

====
The assertion checks that every sample has a mass.

```text
assert count(samples[? has-mass]) == count(samples)
```

====

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL evaluate the derived table as authored content
   and validate the samples against the model.

<a id="conformance-2"></a>
## Conformance


A conforming processor SHALL evaluate rules in declaration order and splice
their derivations as authored content.

A conforming processor SHALL validate a derivation as an authored node.

A conforming processor SHALL evaluate assertions after the rules and report a
false assertion and a non-boolean assertion as diagnostics naming the
assertion.

A conforming processor SHALL validate every node against its class and report
every diagnostic with a stable code, a path, a slot, a value and a constraint.

A conforming processor SHALL preserve a value that fails validation.

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
