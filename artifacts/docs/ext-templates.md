<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-templates/document.adoc · Extension 4 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-templates/ -->

# Selagraph Extension 4: Templates and views

**Extension 4** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-templates/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-templates/document.adoc)

**Foreword**

This document is the fourth of the Selagraph Extension documents. It specifies
the template-and-view extension point: how a model declares a typed constructor
for its instances and binds its types to default projections.

<a id="introduction"></a>
## Introduction


A template is a typed model constructor. It takes typed parameters and content
and returns a node of a model type. A template is not a text template: it does
not splice a string into a string, and it has no host-language semantics — no
HTML, no DOM, no events and no reactivity. Its result is a model node, and its
slots are model slots.

A view is the default projection of a type: the statement that a type of the
vocabulary is rendered, by default, by a named projection.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- states what a model may declare through the template and view extension
  point, and what it may not;
- specifies the template declaration: parameters, block parameters, named slots
  and the result type;
- specifies template calls and the splice of their result;
- specifies views and the `show:` declaration;
- specifies the type checking of calls and the diagnostics of a mismatch;
- specifies the bounds of recursion;
- gives a worked example of a template and a view.

<a id="conformance"></a>
### Conformance


A conforming processor SHALL check a template call against the parameter
types, the block parameter, the named slots and the arity of the template, and
SHALL report a mismatch as a diagnostic.

A conforming processor SHALL return a node of the declared model type, or a
list of such nodes, from a template.

A conforming processor SHALL NOT give a template any DOM, component, event or
host-language semantics.

A conforming processor SHALL resolve the view of a type and use its projection
as the default projection of the type.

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
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="template"></a>
### template


A typed model constructor: parameters and content produce a node of a model
type.

<a id="parameter"></a>
### parameter


A named input of a template, typed by a value type or a class.

<a id="block-parameter"></a>
### block parameter


A parameter whose value is the content supplied at the call site.

<a id="named-slot"></a>
### named slot


A slot of the template's result type that a call fills by name.

<a id="view"></a>
### view


The default projection of a type.

<a id="show"></a>
### show


The declaration that names the projection a view binds to a type.

<a id="the-extension-contract"></a>
## The extension contract


<a id="what-a-model-may-declare"></a>
### What a model may declare


<a id="purpose"></a>
#### Purpose


A model may declare templates and views for its own types. A document may
declare a template or a view locally.

<a id="syntax"></a>
#### Syntax


**A template in a model profile**

====
The model declares a template whose result type is one of its classes.

```selm
profile rice {
  template sample-entry(s: rice.sample) -> iso-standard.term { <1>
    term: s.id
    definition: s.moisture
  }
}
```

- **<1>** The template is a constructor of the `rice` model
====

**A view in a model profile**

====
The model binds one of its types to a default projection.

```selm
profile rice {
  view rice.sample {
    show: sample-html <1>
  }
}
```

- **<1>** The default projection of `rice.sample`
====

**A document-local template**

====
A document may declare a template in its own text.

```text
template term-entry(c: glossarist.concept) -> iso-standard.term {
  term: c.designation
  definition: c.definition
}
```

====

<a id="notes"></a>
#### Notes


A template declared in a document is scoped to the document. A template
declared in a model is available to every document that imports the model.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read a template and a view declared in a model
   profile.
2. A conforming processor SHALL read a template and a view declared in a
   document.

<a id="what-a-model-may-not-do"></a>
### What a model may not do


<a id="purpose-2"></a>
#### Purpose


A template is a model-to-model construct. It may not produce a rendering, a
component or a host-language construct.

<a id="syntax-2"></a>
#### Syntax


**A slot is a model slot**

====
The slots a template fills are the slots of its result class.

```selm
profile rice {
  template sample-entry(s: rice.sample) -> rice.entry {
    id: s.id <1>
    mass: s.mass
  }
}
```

- **<1>** `id` is a slot of the `rice.entry` class
====

**A host-language construct is not a template**

====
A template cannot declare an HTML element, a DOM node or an event handler.

```text
template div(s: rice.sample) -> html.div { <1>
  …
}
```

- **<1>** Not a template: `html.div` is not a model class of the vocabulary
====

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL require every slot a template fills to be a
   slot of its result class.
2. A conforming processor SHALL NOT give a template host-language semantics.

<a id="template-declarations"></a>
## Template declarations


<a id="the-declaration"></a>
### The declaration


<a id="purpose-3"></a>
#### Purpose


A template is declared with `template`, its parameters and its result type.

<a id="syntax-3"></a>
#### Syntax


**A template declaration**

====
The body of the template fills the slots of its result type.

```text
template term-entry(c: glossarist.concept) -> iso-standard.term { <1>
  term: c.designation
  definition: c.definition
}
```

- **<1>** The result type of the template
====

**A template with no parameters**

====
A template may take no parameters.

```text
template empty-entry() -> iso-standard.term {
  term: ""
  definition: ""
}
```

====

**A template whose body is an expression**

====
The body may be an expression that produces a node.

```text
template entry(c: glossarist.concept) -> iso-standard.term {
  { term-entry(c) }
}
```

====

<a id="notes-2"></a>
#### Notes


The body of a template is a content block or an expression. A content block
fills the slots of the declared type; an expression produces a node or a list
of nodes.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL read a template declaration with its
   parameters and its result type.
2. A conforming processor SHALL check the slots of the body against the result
   type.

<a id="parameters"></a>
### Parameters


<a id="purpose-4"></a>
#### Purpose


A parameter has a name and a type from the model layer. It may have a default.

<a id="syntax-4"></a>
#### Syntax


**A typed parameter**

====
The parameter is typed by a class of the vocabulary.

```text
template term-entry(c: glossarist.concept) -> iso-standard.term { … } <1>
```

- **<1>** `c` is a parameter of type `glossarist.concept`
====

**A default value**

====
A parameter may declare a default.

```text
template callout(kind: string, title: string = "") -> iso-standard.admonition {
  …
}
```

====

**Several parameters**

====
A template may take several parameters.

```text
template note(text: string, kind: string = "note") -> iso-standard.note { … }
```

====

<a id="notes-3"></a>
#### Notes


The default is used when the call does not supply the argument.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL read the name and type of every parameter.
2. A conforming processor SHALL use the default of a parameter when the call
   does not supply it.

<a id="block-parameters"></a>
### Block parameters


<a id="purpose-5"></a>
#### Purpose


A template may declare a block parameter: a parameter whose value is the content
supplied at the call site.

<a id="syntax-5"></a>
#### Syntax


**A block parameter**

====
The parameter of type `content` receives the content of the call.

```text
template callout(kind: string, body: content) -> iso-standard.admonition {
  kind: kind
  body: body <1>
}
```

- **<1>** The content supplied at the call site
====

**A call that supplies content**

====
The brace body after the argument list is the block parameter.

```text
{ callout("warning") { Do not exceed the stated dose. } }
```

====

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL read a block parameter of a template.
2. A conforming processor SHALL pass the content of the call site to the block
   parameter.

<a id="named-slots"></a>
### Named slots


<a id="purpose-6"></a>
#### Purpose


A template may name the slots of its result type. A call fills a named slot by
name.

<a id="syntax-6"></a>
#### Syntax


**A named slot**

====
The body names the slots of the result type.

```text
template clause(title: string, body: content) -> iso-standard.section.clause {
  title: title <1>
  body: body
}
```

- **<1>** `title` is a slot of the clause class
====

**A slot that does not exist**

====
A body declaration that names no slot of the result type is reported.

```text
template clause(title: string) -> iso-standard.section.clause {
  nosuch: title <1>
}
```

- **<1>** A diagnostic: `nosuch` is not a slot of the result type
====

<a id="notes-4"></a>
#### Notes


The named slots of the result are the slots of its model class; there are no
other slots.

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL report a named slot that is not a slot of the
   result type as a diagnostic.

<a id="the-result-type"></a>
### The result type


<a id="purpose-7"></a>
#### Purpose


The result of a template is a node of the declared model type, or a list of
nodes of that type.

<a id="syntax-7"></a>
#### Syntax


**A scalar result type**

====
The result is one node of the declared type.

```text
template entry(c: glossarist.concept) -> iso-standard.term { … } <1>
```

- **<1>** The result is an `iso-standard.term` node
====

**A list result**

====
A template may produce a list of nodes.

```text
template entries(cs: [glossarist.concept]) -> [iso-standard.term] {
  for c in cs {
    { term-entry(c) }
  }
}
```

====

**An unresolved result type**

====
A result type the vocabulary does not resolve is reported.

```text
template entry(c: glossarist.concept) -> iso-standrd.term { } <1>
```

- **<1>** A diagnostic: the type value does not resolve
====

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL return a node of the declared type, or a list
   of such nodes, from a template.
2. A conforming processor SHALL report an unresolved result type as a
   diagnostic.

<a id="template-calls"></a>
## Template calls


<a id="the-call"></a>
### The call


<a id="purpose-8"></a>
#### Purpose


A template is called by an interpolation or an inline construct. The arguments
fill the parameters; a brace body supplies the block parameter.

<a id="syntax-8"></a>
#### Syntax


**A call**

====
The argument fills the parameter.

```text
{ term-entry(#paddy) } <1>
```

- **<1>** The concept `paddy` is passed to the template
====

**A call with a block parameter**

====
The brace body follows the argument list.

```text
{ callout("warning") { Do not exceed the stated dose. } }
```

====

**A call in a value**

====
A call may fill a slot.

```text
term: = term-entry(#paddy)
```

====

<a id="notes-5"></a>
#### Notes


The result of a call is spliced as authored: it becomes part of the graph at
the position of the call and is validated as any node is validated.

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL evaluate a template call and splice its result
   as authored content.
2. A conforming processor SHALL validate the result as any node.

<a id="a-call-is-an-expression"></a>
### A call is an expression


<a id="purpose-9"></a>
#### Purpose


A call is an expression: it may stand wherever an expression may stand.

<a id="syntax-9"></a>
#### Syntax


**A call as a value of a declaration**

====
The call fills a slot value.

```text
subject: = term-entry(#paddy)
```

====

**A call as an argument of a function**

====
The result of a call may be passed to a function.

```text
count({ entries(#concepts) })
```

====

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL treat a template call as an expression.

<a id="views"></a>
## Views


<a id="the-view-declaration"></a>
### The view declaration


<a id="purpose-10"></a>
#### Purpose


A view binds a type to its default projection.

<a id="syntax-10"></a>
#### Syntax


**A view**

====
The view names the projection the type is rendered by by default.

```text
view math.formula {
  show: mathml <1>
}
```

- **<1>** The default projection of the formula type
====

**A view of a document-model class**

====
A view for a term type.

```text
view iso-standard.term {
  show: term-entry
}
```

====

**A view of an unresolved type**

====
A view declaration whose type or projection does not resolve is reported.

```text
view unknown.type {
  show: nosuchprojection <1>
}
```

- **<1>** A diagnostic: the projection does not resolve
====

<a id="notes-6"></a>
#### Notes


A view is a default, not a constraint: every declared projection of the type
remains available.

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming processor SHALL resolve the view of a type before a projection
   of that type runs.
2. A conforming processor SHALL use the projection named by `show:` as the
   default projection of the type.

<a id="view-and-output-directives"></a>
### View and output directives


<a id="purpose-11"></a>
#### Purpose


An output directive may select the projection of a target. The directive
overrides the default view for the nodes it names; the view remains the default
for the nodes it does not name.

<a id="syntax-11"></a>
#### Syntax


**An override in an output directive**

====
The output directive names another projection for the type.

```text
view math.formula {
  show: mathml
}

document {
  output {
    html {
      projection: { math.formula: svg } <1>
    }
  }
}
```

- **<1>** HTML output uses SVG for formulas
====

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming projection SHALL honour the projection an output directive
   names for the nodes it names.

<a id="type-checking-and-errors"></a>
## Type checking and errors


<a id="argument-types"></a>
### Argument types


<a id="purpose-12"></a>
#### Purpose


A call is checked against the parameter types of the template.

<a id="syntax-12"></a>
#### Syntax


**A wrong argument type**

====
An argument of another type than the parameter requires is a diagnostic.

```text
template term-entry(t: glossarist.concept) -> iso-standard.term { … }

{ term-entry(42) } <1>
```

- **<1>** A diagnostic: the parameter requires a concept, not a number
====

**A subclass argument**

====
A subclass satisfies a parameter typed by its superclass.

```text
template entry(t: glossarist.concept) -> iso-standard.term { … }

{ entry(#paddy) } <1>
```

- **<1>** Valid: a subclass value satisfies the parameter
====

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL check each argument against the type of its
   parameter.
2. A conforming processor SHALL report a value of another type as a diagnostic
   naming the parameter, the type required and the type found.

<a id="arity"></a>
### Arity


<a id="purpose-13"></a>
#### Purpose


A call supplies at least the required arguments and no more than the declared
parameters.

<a id="syntax-13"></a>
#### Syntax


**A missing required argument**

====
A call with a missing required argument is reported.

```text
{ term-entry() } <1>
```

- **<1>** A diagnostic: the parameter `t` is missing
====

**A surplus argument**

====
A call with more arguments than parameters is reported.

```text
{ term-entry(#paddy, #rice) } <1>
```

- **<1>** A diagnostic: the template has one parameter
====

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming processor SHALL check the arity of a call.

<a id="content-and-slots"></a>
### Content and slots


<a id="purpose-14"></a>
#### Purpose


A call supplies content to a template that declares a block parameter, and no
content to a template that declares none. A body declaration names a slot of the
result type.

<a id="syntax-14"></a>
#### Syntax


**Content to a template with no block parameter**

====
Content supplied to a template that declares no block parameter is a
diagnostic.

```text
{ term-entry(#paddy) { extra content } } <1>
```

- **<1>** A diagnostic: the template declares no block parameter
====

**A body that names no slot**

====
A body declaration that names no slot of the result type is a diagnostic.

```text
{ callout("warning") { nosuch: value } } <1>
```

- **<1>** A diagnostic: `nosuch` is not a slot of the result type
====

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming processor SHALL report content supplied to a template that
   declares no block parameter.
2. A conforming processor SHALL report a body declaration that names no slot of
   the result type.

<a id="recursion"></a>
## Recursion


<a id="self-referential-templates"></a>
### Self-referential templates


<a id="purpose-15"></a>
#### Purpose


A template may call itself. Recursion is bounded by the evaluation depth budget.

<a id="syntax-15"></a>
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

**The bound**

====
A recursion that passes the depth budget is a diagnostic.

```text
template loop(x) -> demo.node {
  { loop(x) } <1>
}
```

- **<1>** A diagnostic: the depth budget is exceeded
====

<a id="notes-7"></a>
#### Notes


A recursive template uses the loop object (`index`, `first`, `last`, `length`)
where it needs the position and the count of its iteration.

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL bound template recursion by the depth budget.
2. A conforming processor SHALL report a bound exceeded as a diagnostic naming
   the template and the depth.

<a id="a-worked-example"></a>
## A worked example


<a id="a-model-a-template-a-view-and-a-document"></a>
### A model, a template, a view and a document


<a id="purpose-16"></a>
#### Purpose


A worked example authors a model with a template and a view, and a document
that calls the template.

<a id="syntax-16"></a>
#### Syntax


**The model**

====
The model declares a class, a template and a view.

```selm
lml "1.0"

namespace rice {
  uri "https://example.org/ns/rice#"
  prefix "rice"
}

models rice {
  class Term {
    term: string
    definition: string
  }
}

profile rice {
  template term-entry(t: rice.term) -> rice.term {
    term: t.term
    definition: t.definition
  }

  view rice.term {
    show: term-html
  }
}
```

====

**The document**

====
The document calls the template and fills the classes.

```text
use rice

~~ Terms
type: iso-standard.section.terms

{ term-entry(#paddy) }

{
type: rice.term
id: paddy
term: paddy
definition: rice in the husk
}
```

====

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming processor SHALL check the call of the worked example against
   the template and resolve the view of the term type.

<a id="conformance-2"></a>
## Conformance


A conforming processor SHALL check a template call against the parameter types,
the block parameter, the named slots and the arity of the template, and SHALL
report a mismatch as a diagnostic.

A conforming processor SHALL return a node of the declared type, or a list of
such nodes, from a template.

A conforming processor SHALL splice a template result as authored content and
validate it as any node.

A conforming processor SHALL resolve the view of a type and use its projection
as the default projection of the type.

A conforming processor SHALL NOT interpret a template as a text template, a
component or an HTML construct, and SHALL NOT give any slot host-language
semantics.

A conforming processor SHALL bound template recursion by the depth budget and
report a bound exceeded as a diagnostic.

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 3** Selagraph Extension 3, Projections and output
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
