<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-projections/document.adoc · Extension 3 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-projections/ -->

# Selagraph Extension 3: Projections and output

**Extension 3** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-projections/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-projections/document.adoc)

**Foreword**

This document is the third of the Selagraph Extension documents. It specifies
the projection extension point: how a model declares the outputs a type
projects to, how an instance is materialized into a wire format, and how a
document's output directives configure a projection.

<a id="introduction"></a>
## Introduction


Everything produced from a Selagraph document is a projection. A projection is
a pure function from the graph, a target and options to an output
representation. HTML, PDF, JSON-LD, SVG, a formula rendering and an attachment
set are each a projection.

A projection is a **materialization** when it returns an instance of a model in a
wire format the model declares; it is a **rendering** when it produces a
presentation. Which projection exists for which type is declared by the model
and not by the language.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- states the projection contract: a pure function from an instance, a target
  and options to an output;
- specifies projection declarations, chaining and unknown targets;
- specifies materialization, wire mappings and the projection matrix;
- specifies escaping;
- specifies output directives: targets, fonts, page flow and styling hooks;
- specifies the view as the default projection of a type.

<a id="conformance"></a>
### Conformance


A conforming projection SHALL be a pure function of the instance, the target and
the options, and SHALL be deterministic.

A conforming projection SHALL escape its own output syntax and SHALL NOT depend
on the document to escape for it.

A conforming processor SHALL report an unknown target and an unresolved
directive as diagnostics.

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
- **Extension 4** Selagraph Extension 4, Templates and views
- **Extension 9** Selagraph Extension 9, Domain models
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="projection"></a>
### projection


A pure function from an instance, a target and options to an output
representation.

<a id="materialization"></a>
### materialization


A projection to an instance of a model in a wire format the model declares.

<a id="target"></a>
### target


The name of an output form, such as `html`, `pdf`, `xml`, `json`, `svg`,
`jsonld` or `rxl`.

<a id="projection-declaration"></a>
### projection declaration


A declaration of a model that names a projection and the targets it serves.

<a id="output-directive"></a>
### output directive


The `output` declaration of a document that states a target and its options.

<a id="font-rule"></a>
### font rule


A declaration in an output directive naming a font family, style, weight, size
and role, per script or language.

<a id="page-flow"></a>
### page flow


The break, orientation and keep declarations a paged projection honours.

<a id="styling-hook"></a>
### styling hook


A `class`, `role` or `span` value a document attaches to a node for a
projection to style.

<a id="view"></a>
### view


The default projection of a type.

<a id="canonical-lml-export"></a>
### canonical LML export


The materialization of a model graph to canonical LML 1.0 bytes: a deterministic
projection with a fixed point and a loss report (Extension 12).

<a id="the-projection-contract"></a>
## The projection contract


<a id="what-a-projection-is"></a>
### What a projection is


<a id="purpose"></a>
#### Purpose


A projection is a pure function from an instance, a target and options to an
output representation.

<a id="syntax"></a>
#### Syntax


**The projection function**

====
A projection takes an instance, a target and options and produces an output.

```text
project(instance, target, options) -> output <1>
```

- **<1>** The same arguments produce the same output
====

**A formula projection**

====
A formula is projected to MathML and to SVG.

```text
{
type: math.formula
surface: asciimath
projection: mathml <1>

t_90
}
```

- **<1>** The target of the projection
====

<a id="notes"></a>
#### Notes


A projection is deterministic: the same instance, target and options produce the
same output.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming projection SHALL be a pure function of the instance, the target
   and the options.
2. A conforming projection SHALL be deterministic.

<a id="declaring-a-projection"></a>
### Declaring a projection


<a id="purpose-2"></a>
#### Purpose


A model declares a projection in its document profile.

<a id="syntax-2"></a>
#### Syntax


**A projection declaration**

====
The declaration names the projection and the target it serves.

```selm
profile math {
  projection mathml { target: "mathml" } <1>
  projection svg { target: "svg" }
}
```

- **<1>** The target the projection serves
====

**A projection of a document model class**

====
A projection declared for a class projects its instances and the instances of
its subclasses.

```selm
profile iso-standard {
  projection clause-html { target: "html" }
}
```

====

<a id="notes-2"></a>
#### Notes


A projection is a function of its model's instances only.

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL read a projection declaration of a model.
2. A conforming projection SHALL project the instances of its class and of its
   subclasses.

<a id="chaining-projections"></a>
### Chaining projections


<a id="purpose-3"></a>
#### Purpose


A projection chains: the output of one projection may be the input of another.

<a id="syntax-3"></a>
#### Syntax


**A projection chain**

====
A formula is projected to MathML and the MathML to an HTML fragment.

```text
formula → mathml → html-fragment <1>
```

- **<1>** Each step is a projection of the value the previous step produced
====

<a id="notes-3"></a>
#### Notes


The chain runs left to right and each step is a projection of the same instance
or of the value the previous step produced.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL chain projections left to right.

<a id="unknown-targets"></a>
### Unknown targets


<a id="purpose-4"></a>
#### Purpose


A target that no projection and no output directive declares is a diagnostic.

<a id="syntax-4"></a>
#### Syntax


**An unknown target**

====
A projection asked for a target it does not serve is reported.

```text
materialize(sample, to: "htmk") <1>
```

- **<1>** A diagnostic: unknown target
====

<a id="notes-4"></a>
#### Notes


A projection asked for a target it does not serve does not return an empty
output; it reports the target.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL report an unknown target as a diagnostic naming
   the target and the instance.

<a id="materialization-2"></a>
## Materialization


<a id="wire-formats"></a>
### Wire formats


<a id="purpose-5"></a>
#### Purpose


A materialization is a projection to an instance of a model in a wire format
the model declares.

<a id="syntax-5"></a>
#### Syntax


**A materialization**

====
An instance is materialized in the JSON mapping the model declares.

```text
materialize(bibliographic-item, to: "json") <1>
```

- **<1>** The JSON mapping of the bibliographic model
====

**Wire formats**

====
The wire formats a model may declare.

| Format | Mapping |
| --- | --- |
| `xml` | xml |
| `key_value` | key_value |
| `yaml` | yaml |
| `json` | json |
| `toml` | toml |
| `lml` | canonical LML 1.0 (Extension 12, **Canonical LML export**) |

====

**A node with no mapping**

====
A node whose type declares no mapping for the target is reported.

```text
materialize(sample, to: "xml") <1>
```

- **<1>** A diagnostic when `sample` declares no XML mapping
====

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL materialize an instance in every mapping its
   schema declares.
2. A conforming processor SHALL report a node whose type declares no mapping
   for the target as a diagnostic.

<a id="canonical-lml-export-2"></a>
### Canonical LML export


<a id="purpose-6"></a>
#### Purpose


Canonical LML export is the materialization of a model graph to canonical LML
1.0 bytes: a deterministic projection with a fixed point and a loss report
(Extension 12).

<a id="syntax-6"></a>
#### Syntax


**A canonical LML export**

====
A whole document is exported to canonical LML through the LML interchange
surface.

```sh
selagraph export document.sel <1>
```

- **<1>** The canonical LML export of the whole document; `selagraph import` reads it back
====

The legacy-compatible `project --target lml` wire form stays available; it is
not the canonical LML export.

**An exported instance**

====
```lml
instance grain::Sample "sample-1" {
  id = "sample-1"
  mass = "2.5 µg"
}
```

====

**An export with a loss report**

====
A projection that cannot carry a value reports the loss instead of dropping it.

```text
project(document, target: "lml", report: loss) <1>
```

- **<1>** The loss report names every declaration the export could not carry
====

**A foreign profile instance exported unchanged**

====
A Primmel instance exported by Selagraph stays a `primmel:` instance.

```lml
instance primmel::Requirement "req-001" {
  statement = "The mass fraction of moisture shall not exceed 15 %."
}
```

====

<a id="notes-5"></a>
#### Notes


The export writes the `lml "1.0"` prologue, the `require` and namespace
declarations, the models the graph uses and the instances of the graph in
canonical order. Every class of every loaded model, including a class of a
profile model, materializes to canonical LML; a foreign profile instance is
exported unchanged and not reinterpreted.

The export is a projection in the sense of this document: a pure function of
the graph, the target and the options. It reaches a fixed point: export, import
and export again yield the same bytes, and import, export and import again
yield the same graph. Source spans, insignificant whitespace and
non-documentation comments are not part of the graph and are not exported;
every declaration, value, localized value, reference and documentation the
graph carries is preserved. A loss is reported; a round trip that does not
reach the fixed point or an export that drops a declaration is reported by the
round-trip and loss reports (proposed diagnostics, not yet shipped codes — see
the roadmap note in R3).

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL provide canonical LML export through its LML
   interchange surface (`selagraph export`, the LML interchange API and the C
   ABI and wasm entry points); `project --target lml` keeps its legacy-compatible
   instance-text form.
2. A conforming processor SHALL emit the prologue, the `require` and namespace
   declarations, the models and the instances in canonical order.
3. A conforming processor SHALL reach the fixed point of export, import and
   export, and SHALL report a round trip that does not.
4. A conforming processor SHALL report a loss in the export and SHALL NOT
   silently drop a declaration.

<a id="the-projection-matrix"></a>
### The projection matrix


<a id="purpose-7"></a>
#### Purpose


The projection matrix names, for each type, the projections its model declares
and the targets they serve.

<a id="syntax-7"></a>
#### Syntax


**A projection matrix entry**

====
A row of the matrix names a type, a projection and a target.

```text
math.formula → mathml → "mathml" <1>
math.formula → svg → "svg"
```

- **<1>** A formula projects to MathML and to SVG
====

**The matrix is data**

====
The matrix is generated from the projection declarations of the loaded models.

```text
matrix = [projection of model for model in loaded]
```

====

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL generate the projection matrix from the
   projection declarations of the loaded models.
2. A conforming processor SHALL NOT rely on a fixed table of the language.

<a id="the-json-ld-projection"></a>
## The JSON-LD projection


<a id="the-context-and-the-typed-tree"></a>
### The context and the typed tree


<a id="purpose-8"></a>
#### Purpose


A JSON-LD projection writes a view of the graph as JSON-LD: the loaded models'
namespaces bind in `@context`, every node carries its class as a compact IRI,
its identifier as `@id` and its locale as `@language`, and its slots and
content are the keys `slots` and `content`.

<a id="syntax-8"></a>
#### Syntax


**A JSON-LD projection**

====
A document with one typed node projects to one JSON-LD object.

```text
{
  "@context": {
    "relaton": "https://www.selagraph.org/ns/relaton#"
  },
  "@type": "document",
  "slots": {},
  "content": [
    {
      "@type": "relaton:bibliographic-item",
      "@id": "iso712",
      "slots": {
        "title": "Rice"
      },
      "content": []
    }
  ]
}
```

====

<a id="notes-6"></a>
#### Notes


The context binds a prefix to a namespace IRI for every loaded model. The
prefix is the model namespace's declared `prefix`, else its namespace name,
else the module name; the IRI is its declared `uri`, else the default
namespace base `https://www.selagraph.org/ns/<module>#`. A type value segment
that names no loaded model binds the same way under its own name.

A node's `@type` is the compact IRI `prefix:class-path`, where `class-path` is
the part of the type value after its first segment. A node whose type value
names no model carries the type value unchanged. `@id` and `@language` appear
where the node declares an identifier and a locale; an `@id` that is not an
absolute IRI is a relative reference resolved against the document base.

The `slots` object writes the node's slots in name order; the `content` array
writes its content in graph order. A slot value and a content value project as
their JSON form: a text as a string, a number as a JSON number, a quantity as
its rendered text, a boolean as a JSON boolean, `nil` as `null`, a localized
value as an object of locale tag to text, a list as an array, a map as an
object of key to value, a reference as `#id`, an expression as `= expr`, and a
nested node as a node object with the same members.

A JSON-LD projection is a view, not a canonical form: the graph is the
authoritative form (Core 0, **Selagraph and the semantic web**). The context is
written once on the root and not repeated on nested nodes; a loss report names
that context (Core II, **Round trip**).

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL emit one JSON object whose `@context` binds
   every loaded model's prefix to its namespace IRI and whose root members are
   the root node's members.
2. A conforming processor SHALL emit `@type` as the compact IRI of the node's
   class, `@id` where the node carries an identifier and `@language` where it
   carries a locale.
3. A conforming processor SHALL emit `slots` in name order and `content` in
   graph order, with the value forms of this clause.
4. The output SHALL be deterministic: the same graph and options produce the
   same JSON bytes.

<a id="escaping"></a>
## Escaping


<a id="the-projection-escapes-its-syntax"></a>
### The projection escapes its syntax


<a id="purpose-9"></a>
#### Purpose


The projection is responsible for the syntax it writes. An HTML projection
escapes for HTML; a LaTeX projection escapes for LaTeX; a JSON projection
escapes for JSON.

<a id="syntax-9"></a>
#### Syntax


**The projection escapes**

====
The text of a node is content; the projection encodes it for its target.

```text
A formula is a < b. <1>
```

- **<1>** An HTML projection writes `a is a &lt; b`; the document is not escaped by hand
====

<a id="notes-7"></a>
#### Notes


The language has no markup syntax and no escaping of its own beyond its own
surface.

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming projection SHALL escape its output for its own syntax.
2. A conforming projection SHALL NOT rely on the document to escape.

<a id="raw-passthrough"></a>
### Raw passthrough


<a id="purpose-10"></a>
#### Purpose


The language has no raw HTML and no HTML semantics. A `raw` block is text
attributed to a target; the projection for that target passes it through.

<a id="syntax-10"></a>
#### Syntax


**A raw block for one target**

====
The raw block names the target that passes its content through.

```text
{
type: raw
target: html <1>

<span>ready-made markup</span>
}
```

- **<1>** The HTML projection passes it through; other projections do not render it
====

<a id="notes-8"></a>
#### Notes


Raw content is text of the graph, not a construct of the language.

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming projection SHALL pass through a raw block whose target matches
   its own target, and SHALL NOT render a raw block of another target.

<a id="output-directives"></a>
## Output directives


<a id="targets"></a>
### Targets


<a id="purpose-11"></a>
#### Purpose


An output directive is the document's declaration of a target and its options.
It is the one place where presentation options are written.

<a id="syntax-11"></a>
#### Syntax


**An output directive**

====
The document declares the options of each target.

```text
document {
  output {
    pdf {
      font {
        family: "Source Serif"
        role: body
      }
    }
    site {
      font {
        family: "Source Sans"
        role: body
      }
    }
  }
}
```

====

**An unknown target**

====
A directive for a target no projection knows is reported.

```text
document {
  output {
    paper { <1>
      …
    }
  }
}
```

- **<1>** A diagnostic: unknown target
====

<a id="notes-9"></a>
#### Notes


The options are read only by the projection of that target.

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming processor SHALL read an output directive for every target it
   recognises.
2. A conforming processor SHALL report a directive for an unknown target as a
   diagnostic.

<a id="fonts"></a>
### Fonts


<a id="purpose-12"></a>
#### Purpose


A font directive names the fonts a projection uses. Fonts are options of a
projection, not document content.

<a id="syntax-12"></a>
#### Syntax


**A font rule**

====
A font rule names the family, style, weight, size and role.

```text
font {
  family: "Source Serif" <1>
  style: normal
  weight: 400
  size: 10pt
  role: body <2>
}
```

- **<1>** The font family
- **<2>** The role the font applies to
====

**A font for a script or a locale**

====
A font rule may apply to a script or to a locale.

```text
font {
  family: "Noto Serif CJK JP"
  role: body
  script.jpne: true <1>
  locale.ja: true <2>
}
```

- **<1>** Applies to the script named by the ISO 15924 code
- **<2>** Applies to the locale whose language is named by the ISO 639 code
====

**An unresolved font**

====
A font that does not resolve is reported by the font model.

```text
font {
  family: "No Such Font" <1>
  role: body
}
```

- **<1>** A diagnostic: the family does not resolve
====

<a id="notes-10"></a>
#### Notes


The document does not embed a font. A font that does not resolve is a
diagnostic naming the declaration; fonts are options and changing a font
changes the projection and not the document.

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a font directive through the font
   model.
2. A conforming processor SHALL report an unresolved font as a diagnostic.

<a id="page-flow-2"></a>
### Page flow


<a id="purpose-13"></a>
#### Purpose


A paged projection honours page-flow declarations on a node; a screen
projection ignores them.

<a id="syntax-13"></a>
#### Syntax


**A page break**

====
A node may break before it to the next page or column.

```text
{
type: clause
break: page <1>

The clause begins on a new page.
}
```

- **<1>** A page break before the node
====

**Orientation and keep**

====
A node may set the orientation of the page and keep its lines together.

```text
{
type: annex
orientation: landscape <1>
keep: with-next <2>
}
```

- **<1>** The orientation of the page from the node
- **<2>** Keep the node with the next node
====

**Page flow on a screen projection**

====
A screen projection ignores a page-flow declaration silently.

```text
{
type: clause
break: page
}
```

====

<a id="notes-11"></a>
#### Notes


A declaration is honoured by a paged projection and ignored by a screen
projection.

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming paged projection SHALL honour the page-flow declarations of
   this section.
2. A conforming screen projection SHALL ignore them.

<a id="styling-hooks"></a>
### Styling hooks


<a id="purpose-14"></a>
#### Purpose


A node may carry a styling hook: a `class`, a `role` or a `span` naming a
category. A projection may style a node by its hook.

<a id="syntax-14"></a>
#### Syntax


**A styling hook**

====
The node carries a class and a role.

```text
{
type: requirement
class: safety <1>
role: emphasized <2>

The device shall be earthed.
}
```

- **<1>** A class the projection may style
- **<2>** A role the projection may style
====

**A projection that does not know the hook**

====
A projection that does not know the hook renders the node without styling.

```text
{
type: requirement
class: unknown-hook
}
```

====

<a id="notes-12"></a>
#### Notes


Style values are honoured per projection: a class honoured by PDF is ignored
by a projection that does not use it.

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming projection SHALL honour the styling hooks it declares.
2. A conforming projection SHALL render a node with an unknown hook without
   styling.

<a id="views"></a>
## Views


<a id="the-view-is-the-default-projection"></a>
### The view is the default projection


<a id="purpose-15"></a>
#### Purpose


A view binds a type to its default projection.

<a id="syntax-15"></a>
#### Syntax


**A view**

====
The view names the projection that renders the type by default.

```text
view math.formula {
  show: mathml <1>
}
```

- **<1>** The default projection of the formula type
====

**An overridden view**

====
An output directive may select another projection for the nodes it names.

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

- **<1>** The HTML projection uses SVG for formulas
====

<a id="notes-13"></a>
#### Notes


A view is a default, not a constraint: every declared projection of the type
remains available.

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming projection SHALL use the view of a type as the default
   projection of the type.
2. A conforming output directive MAY override the default projection for the
   nodes it names.

<a id="accessible-projections"></a>
### Accessible projections


<a id="purpose-16"></a>
#### Purpose


A projection to an accessible target preserves the structure and the meaning of
the graph: a document projects to tagged PDF/UA and to semantic HTML with the
roles of the graph, and a required alternative text is a constraint of the
content model.

<a id="syntax-16"></a>
#### Syntax


**A figure with alternative text**

====
```text
~~ Scope
type: iso-standard.section.scope

{
type: figure
id: fig-1
alt: "Moisture loss in hulling" <1>

! grain.png
}
```

- **<1>** The alternative text of the figure
====

<a id="notes-14"></a>
#### Notes


A class may require `alt` for a media node: the content model constraint
(Extension 1) makes the text a required slot. A media node (`figure`, `image`
or `media`) without a non-empty `alt` is the diagnostic `SG-IO-005`, naming
the slot `alt` and the node path. An accessible projection maps the roles of
the graph to the semantics of the target: headings to headings, lists to
lists, tables to tables with header cells and a caption.

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming accessible projection SHALL emit the structure of the graph as
   the structure of the target.
2. A conforming processor SHALL report a media node without a non-empty
   alternative text as the diagnostic `SG-IO-005` naming the slot `alt` and
   the node path.

<a id="a-worked-example"></a>
## A worked example


<a id="a-model-with-two-projections"></a>
### A model with two projections


<a id="purpose-17"></a>
#### Purpose


A worked example declares two projections of one class and a view that selects
the default.

<a id="syntax-17"></a>
#### Syntax


**The model**

====
The model declares the projections and the view.

```selm
profile demo {
  projection demo-card { target: "html" }
  projection demo-json { target: "json" }

  view demo.sample {
    show: demo-card
  }
}
```

====

**The document**

====
The document fills the class and configures an output directive.

```text
use demo

{
type: demo.sample
id: sample-1
mass: 2.5 µg
}

document {
  output {
    html {
      projection: { demo.sample: demo-json }
    }
  }
}
```

====

<a id="implementation-notes-17"></a>
#### Implementation notes


1. A conforming processor SHALL resolve both projections of the worked model
   and use the view as the default projection.

<a id="conformance-2"></a>
## Conformance


A conforming projection SHALL be a pure function of the instance, the target
and the options, and SHALL be deterministic.

A conforming projection SHALL declare the targets it serves and SHALL report an
unknown target as a diagnostic.

A conforming projection SHALL escape its output for its own syntax and SHALL
NOT depend on the document to escape.

A conforming processor SHALL read an output directive for every target it
recognises and SHALL report a directive for an unknown target as a diagnostic.

A conforming processor SHALL resolve a font directive through the font model
and SHALL report an unresolved font as a diagnostic.

A conforming paged projection SHALL honour the page-flow declarations of this
document; a screen projection SHALL ignore them.

A conforming projection SHALL use the view of a type as the default projection
of that type.

A conforming processor SHALL provide canonical LML export through its LML
interchange surface (`selagraph export`, the LML interchange API and the C ABI
and wasm entry points), export every class of every loaded model including a
profile model in canonical order, and reach the fixed point (Extension 12).

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 4** Selagraph Extension 4, Templates and views
- **Extension 9** Selagraph Extension 9, Domain models
- **Extension 12** Selagraph Extension 12, Canonical LML profiles and interchange
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
