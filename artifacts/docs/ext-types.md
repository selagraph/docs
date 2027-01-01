<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-types/document.adoc · Extension 6 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-types/ -->

# Selagraph Extension 6: Types and values

**Extension 6** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-types/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-types/document.adoc)

**Foreword**

This document is the sixth of the Selagraph Extension documents. It specifies
the types-and-values extension point: how a model adds value kinds, units, eras,
formulas and version schemes, and how every value is checked.

<a id="introduction"></a>
## Introduction


A Selagraph document is a graph of typed values. The value algebra defines the
value kinds a declaration, a slot or an expression may take. A model may extend
the algebra with the domain models: the units of a quantity, the eras of a
calendar, the formulas of mathematics, the schemes of a version.

This document specifies the value algebra, the literal forms, the units and
quantities, the dates and eras, the formulas and the version schemes, and the
strictness of type checking.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- specifies the value algebra and its literal forms;
- specifies quantities, units, dimensions, conversions and uncertainty;
- specifies dates, times, durations, intervals and eras;
- specifies formulas and their surfaces;
- specifies version schemes;
- specifies the type checking, strictness and equality of values.

<a id="conformance"></a>
### Conformance


A conforming processor SHALL implement every value kind of the value algebra
and SHALL check a value against the type of its slot or declaration.

A conforming processor SHALL NOT coerce a value to another type implicitly, and
SHALL NOT treat a non-boolean value as a condition.

A conforming processor SHALL preserve a value whose type, unit or name does not
resolve and SHALL report it as a diagnostic.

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
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="value"></a>
### value


A datum of the graph: the content of a slot, a declaration or an expression
result.

<a id="value-type"></a>
### value type


One of the kinds of value of the value algebra.

<a id="quantity"></a>
### quantity


A number with a unit, optionally with an uncertainty and significant figures.

<a id="dimension"></a>
### dimension


The dimension of a unit, derived from its unit expression.

<a id="uncertainty"></a>
### uncertainty


The uncertainty carried with a quantity.

<a id="significant-figures"></a>
### significant figures


The number of digits of a quantity that are meaningful.

<a id="formula"></a>
### formula


A semantic formula tree: a value of the math model.

<a id="era"></a>
### era


A named period of a calendar, with a start and an end.

<a id="version-scheme"></a>
### version scheme


A declarative scheme by which a version string is parsed, compared and
ordered.

<a id="conversion"></a>
### conversion


An explicit function from one value to another.

<a id="the-extension-contract"></a>
## The extension contract


<a id="what-a-model-may-add"></a>
### What a model may add


<a id="purpose"></a>
#### Purpose


A model may add value kinds, units, eras, formulas and version schemes to the
value algebra.

<a id="syntax"></a>
#### Syntax


**Units and eras**

====
The units model declares the units; the era model declares the eras.

```lml
lml "1.0"

namespace units {
  uri "https://example.org/ns/units#"
  prefix "units"
}

models units {
  class Quantity {
    value: number
    unit: Unit
  }

  class Unit {
    symbol: string
    dimension: string
  }
}
```

====

**A version scheme**

====
The version model declares a version scheme.

```lml
class VersionScheme {
  id: string
  pattern: string
  order: string [0..*]
}
```

====

<a id="notes"></a>
#### Notes


Every addition is data: a new unit, a new era, a new scheme. No addition
changes the grammar.

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read the value kinds, units, eras, formulas and
   version schemes a model declares.

<a id="what-a-model-may-not-change"></a>
### What a model may not change


<a id="purpose-2"></a>
#### Purpose


A model may not change the meaning of a value kind or the strictness of type
checking.

<a id="syntax-2"></a>
#### Syntax


**A value meaning**

====
A quantity is a value of the units model; a model cannot redefine it.

```text
mass: 2.5 µg <1>
```

- **<1>** A value of the units model, checked against it
====

**A truthiness**

====
A model cannot make a non-boolean a condition.

```text
if sections then 1 else 0 <1>
```

- **<1>** A diagnostic: `sections` is a list, not a boolean
====

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL NOT let a model change the meaning of a value
   kind.
2. A conforming processor SHALL require a boolean for every condition.

<a id="value-types"></a>
## Value types


<a id="the-value-algebra"></a>
### The value algebra


<a id="purpose-3"></a>
#### Purpose


Every value is one of the kinds of the value algebra.

<a id="syntax-3"></a>
#### Syntax


**The value kinds**

====
The value kinds of the algebra.

| Kind | Meaning |
| --- | --- |
| nil | the absence of a value, written `nil` |
| boolean | `true` or `false` |
| number | an integer or a decimal number |
| quantity | a number with a unit, optionally an uncertainty |
| string | a sequence of characters |
| date, time, datetime | an instant or a day, at a declared precision |
| duration | a length of time |
| interval | a span between two instants or dates |
| range | a sequence from a start to an end |
| list | an ordered sequence of values |
| ordered map | an ordered set of key-value entries |
| record | an instance of a model class |
| reference | a pointer to a node by identifier |
| type | a type value |
| function | a function value |
| projection | a projection value |
| formula | a semantic formula value |
| node | a node of the model graph |

====

<a id="notes-2"></a>
#### Notes


The kinds divide into scalar values, composite values and referential values.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL implement every value kind of this table.

<a id="numbers-and-quantities"></a>
### Numbers and quantities


<a id="purpose-4"></a>
#### Purpose


A number is an integer or a decimal. A quantity is a number with a unit,
optionally with an uncertainty and significant figures.

<a id="syntax-4"></a>
#### Syntax


**Numbers**

====
Integers, decimals and an exponent.

```text
42
3.14159
6.022e23
-7
```

====

**Quantities**

====
A number and a unit expression.

```text
15 %
1,4 mm
25 °C
9.80665 m/s²
100 mg/kg
```

====

**An uncertainty**

====
The uncertainty is written after a plus-or-minus sign.

```text
2.5 ± 0.1 µg <1>
```

- **<1>** The uncertainty is a quantity of the same unit
====

**A dimension mismatch**

====
An operation on incompatible dimensions is a diagnostic.

```text
2.5 µg + 1.4 mm <1>
```

- **<1>** A diagnostic: mass and length are incompatible
====

**A conversion**

====
A conversion is explicit and names its target unit.

```text
convert(2.5 µg, to: "g") <1>
```

- **<1>** The quantity is converted to grams
====

<a id="notes-3"></a>
#### Notes


A quantity carries its significant figures: the digits written in its literal.
A conversion preserves the significant figures of its input.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL check the dimension of every operation on
   quantities.
2. A conforming processor SHALL convert a quantity only on an explicit
   conversion.
3. A conforming processor SHALL preserve the significant figures of a quantity.

<a id="dates-intervals-and-eras"></a>
### Dates, intervals and eras


<a id="purpose-5"></a>
#### Purpose


A date, a time, a duration and an interval are ISO 8601 values. An era is a
named period of a calendar.

<a id="syntax-5"></a>
#### Syntax


**Dates and durations**

====
A date states the precision at which it is written.

```text
2016-05-01
2016-05-01T09:00:00Z
2016
2016-05
P30D
PT2H30M
```

====

**An interval**

====
An interval is two dates separated by a slash.

```text
2016-01-01/2017-01-01 <1>
2016-01-01/P1Y <2>
```

- **<1>** An interval of two dates
- **<2>** The same interval, the end given as a duration
====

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
A date may be expressed in an era and resolved to its ISO 8601 date.

```text
{ type: date.han, era: "Heisei", year: 1, month: 1, day: 8 | }
```

====

<a id="notes-4"></a>
#### Notes


A date does not gain a precision it was not written with.

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL read a date, time, duration and interval as
   ISO 8601 values.
2. A conforming processor SHALL resolve an era date through the era model.
3. A conforming processor SHALL preserve the precision of a date.

<a id="formulas"></a>
### Formulas


<a id="purpose-6"></a>
#### Purpose


A formula is a semantic formula tree, not a string. It is written in a formula
surface and read into its model.

<a id="syntax-6"></a>
#### Syntax


**A formula**

====
The formula is written in a surface of the math model.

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

**A projection of a formula**

====
A formula projects to MathML, to SVG and to LaTeX.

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

<a id="notes-5"></a>
#### Notes


The formula model and its surfaces are the extension point of mathematics
(Selagraph Extension 2 and Selagraph Extension 3).

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL read a formula from its surface into its model.
2. A conforming processor SHALL preserve the formula text alongside the
   instance.

<a id="versions"></a>
### Versions


<a id="purpose-7"></a>
#### Purpose


A version is a value of the versionian model: a version string parsed by a
declarative version scheme.

<a id="syntax-7"></a>
#### Syntax


**A version**

====
The version declares its scheme and its value.

```text
{
type: version
scheme: semver
value: "1.2.3"
}
```

====

**A version scheme**

====
A scheme declares how a version string is parsed and compared.

```lml
class VersionScheme {
  id: string
  pattern: string
  order: string [0..*]
}
```

====

**A comparison**

====
Two versions of the same scheme compare by their components.

```text
version("1.2.3") < version("1.3.0")
```

====

**A string that does not parse**

====
A version string that does not parse under its scheme is a diagnostic.

```text
{
type: version
scheme: semver
value: "one.two.three" <1>
}
```

- **<1>** A diagnostic: the value does not parse under `semver`
====

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL parse a version under its scheme.
2. A conforming processor SHALL order two versions of the same scheme only.

<a id="type-checking"></a>
## Type checking


<a id="value-types-and-model-classes"></a>
### Value types and model classes


<a id="purpose-8"></a>
#### Purpose


A slot, a declaration or a function parameter is either untyped or has a type:
a value type, a class, or a type expression.

<a id="syntax-8"></a>
#### Syntax


**A typed slot**

====
The slot is typed by a class of the vocabulary.

```lml
class Requirement {
  verification: Verification <1>
}
```

- **<1>** A slot typed by a class
====

**A collection type**

====
A slot may be typed by a list of a class.

```lml
class Document {
  sections: Section [0..*] <1>
}
```

- **<1>** A list of sections
====

**An optional type**

====
A slot may be optional.

```lml
class Document {
  summary: string [0..1] <1>
}
```

- **<1>** An optional string
====

<a id="notes-6"></a>
#### Notes


A value of a subclass satisfies a slot typed by its superclass.

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL check a value against the declared type of its
   slot or declaration.

<a id="strictness"></a>
### Strictness


<a id="purpose-9"></a>
#### Purpose


Every condition is a boolean. A non-boolean condition is a diagnostic; there is
no truthiness.

<a id="syntax-9"></a>
#### Syntax


**A boolean condition**

====
A condition is a boolean.

```text
if this.has-children then count(sections) else 0 <1>
```

- **<1>** A boolean condition
====

**A non-boolean condition**

====
A list is not a boolean.

```text
if sections then 1 else 0 <1>
```

- **<1>** A diagnostic: the condition is not a boolean
====

**An empty value is not false**

====
An empty string, a zero and an empty list are values, not false.

```text
"" ?? "default" <1>
0 ?? 1 <2>
[] ?? [1] <3>
```

- **<1>** `""` is not nil; the result is `""`
- **<2>** `0` is not nil; the result is `0`
- **<3>** `[]` is not nil; the result is `[]`
====

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL require a boolean for every condition.
2. A conforming processor SHALL NOT apply truthiness to a non-boolean.

<a id="equality"></a>
### Equality


<a id="purpose-10"></a>
#### Purpose


Two values are equal when they have the same type and the same content.

<a id="syntax-10"></a>
#### Syntax


**Equal values**

====
Two numbers, two strings and two quantities of the same unit are equal.

```text
1 == 1
"text" == "text"
2.5 µg == 2.5 µg
```

====

**Unequal values**

====
A number and a quantity are not equal even where the unit is of bound 1; a date
and a datetime are not equal.

```text
1 == 1 mm <1>
2016-05-01 == 2016-05-01T00:00:00Z <2>
```

- **<1>** False: a number is not a quantity
- **<2>** False: a date is not a datetime
====

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming processor SHALL compare values by type and content.

<a id="conversions"></a>
### Conversions


<a id="purpose-11"></a>
#### Purpose


There are no implicit conversions. A conversion is an explicit function that
names its source and its target.

<a id="syntax-11"></a>
#### Syntax


**An explicit conversion**

====
A conversion names its target.

```text
number("42") <1>
string(17301) <2>
convert(2.5 µg, to: "g") <3>
```

- **<1>** A string to a number
- **<2>** A number to a string
- **<3>** A quantity to another unit
====

**An impossible conversion**

====
A conversion that cannot be performed is a diagnostic.

```text
number("forty-two") <1>
```

- **<1>** A diagnostic: the string is not a number
====

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming processor SHALL NOT coerce a value implicitly.
2. A conforming processor SHALL report a conversion that cannot be performed
   as a diagnostic.

<a id="unresolved-values"></a>
## Unresolved values


<a id="preserving-an-unresolved-value"></a>
### Preserving an unresolved value


<a id="purpose-12"></a>
#### Purpose


A value whose type, unit or reference does not resolve is preserved and
reported.

<a id="syntax-12"></a>
#### Syntax


**An unresolved unit**

====
A quantity whose unit does not resolve is preserved.

```text
mass: 5 blorps <1>
```

- **<1>** A diagnostic: no such unit; the quantity is preserved
====

**An unresolved type**

====
A value whose type does not resolve is preserved.

```text
{
type: unknown.sample <1>

The content is preserved.
}
```

- **<1>** A diagnostic: no such type
====

<a id="notes-7"></a>
#### Notes


An unresolved value is never replaced by nil, an empty string or an empty list.

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL preserve an unresolved value with its authored
   text.
2. A conforming processor SHALL report an unresolved value as a diagnostic.

<a id="message-formatting"></a>
### Message formatting


<a id="purpose-13"></a>
#### Purpose


A localized value may be a **message**: a value that varies with the locale and
with a count or a selection. `plural` selects a variant by a number; `select`
selects a variant by a key.

<a id="syntax-13"></a>
#### Syntax


**A message with a plural**

====
```text
title: {
  en: message(plural(1) { one: "1 clause", other: "{n} clauses" }) <1>
  fr: message(plural(1) { one: "1 article", other: "{n} articles" })
}
```

- **<1>** The variant is chosen in the locale of the node
====

**A message with a select**

====
```text
obligation: message(select(obligation) { normative: "shall", recommended: "should" })
```

====

<a id="notes-8"></a>
#### Notes


A message is `message(plural(<n>) { <category>: "<text>", … })` or
`message(select(<key>) { <case>: "<text>", … })`. The variant is selected by the
locale of the node and by the selector value: `plural` by the count and
`select` by the value of the key. The categories of `plural` are the CLDR
plural categories of the locale (zero, one, two, few, many, other). `{n}` is
the number the variant is selected by; a `plural` message requires `other`,
and in a `select` message `other` is the fallback for a key that matches no
variant. A message nests: a variant may itself be a message.

Messages are resolved during evaluation: the evaluated graph carries the text
of the selected variant, and the authored text is preserved in the unauthored
graph. The locale of the node is its `locale`, inherited from the nearest
enclosing node that declares one, else the document's locale, else `en`.

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming processor SHALL select the variant by the locale of the node and
   the selector value, using the CLDR plural categories of the locale for
   `plural`.
2. A conforming processor SHALL substitute the number for `{n}` and evaluate a
   nested message in the same locale, replacing the message by the text of the
   selected variant in the evaluated graph; the authored text is preserved in
   the unauthored graph.
3. A conforming processor SHALL report a `plural` message without `other`, and
   a `select` message whose key matches no variant and has no `other`, as the
   diagnostic `SG-Type-002` naming the slot `other`.
4. A conforming processor SHALL report an unterminated message, selector,
   string or variant block as the diagnostic `SG-Lex-003`, and any other
   malformed message syntax as `SG-Lex-001`.
5. A conforming processor SHALL report a non-scalar or wrong-type selector as
   the diagnostic `SG-Type-011`.

<a id="transliteration"></a>
### Transliteration


<a id="purpose-14"></a>
#### Purpose


A text is converted from one script or spelling to another by a *conversion
system*: a scheme of the ISO 24229 registry. `transliterate` returns the
converted text.

<a id="syntax-14"></a>
#### Syntax


**A transliteration**

====
The text is converted to a target script by a named scheme.

```text
{ transliterate("東京", to: "Latn", scheme: "US:ja-Jpan:ja-Latn:2010") } <1>
```

- **<1>** The converted text: "Tōkyō"
====

**A conversion system code**

====
A conversion system code names a country, the source script, the target script
and a year.

```text
scheme: "US:ja-Jpan:ja-Latn:2010"
```

====

<a id="notes-9"></a>
#### Notes


A scheme that is unknown, or a target script the scheme does not convert to,
is a diagnostic. The converted text keeps the locale of the node unless the
call names another. The text and its scheme are preserved in the graph.

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming processor SHALL convert a text by the named conversion system
   and SHALL report an unknown scheme as a diagnostic.
2. A conforming processor SHALL preserve the text and the conversion system in
   the graph.

<a id="a-worked-example"></a>
## A worked example


<a id="a-document-of-quantities-dates-and-a-formula"></a>
### A document of quantities, dates and a formula


<a id="purpose-15"></a>
#### Purpose


A worked example exercises the value kinds of this extension.

<a id="syntax-15"></a>
#### Syntax


**The document**

====
The document declares a quantity, a date, a formula and a version.

```text
use units
use math

{
type: rice.sample
id: sample-1
mass: 2.5 ± 0.1 µg <1>
moisture: 15 %
revdate: 2016-05-01 <2>
}

{
type: math.formula
surface: asciimath
projection: mathml

t_90 <3>
}

{
type: version
scheme: semver
value: "1.2.3" <4>
}
```

- **<1>** A quantity with an uncertainty
- **<2>** A date at the precision of a day
- **<3>** A formula in the asciimath surface
- **<4>** A version of the semver scheme
====

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL read every value of the worked example and
   check it against its model.

<a id="conformance-2"></a>
## Conformance


A conforming processor SHALL implement every value kind of the value algebra and
the literal form of each.

A conforming processor SHALL check a value against the declared type of the
slot or declaration it fills.

A conforming processor SHALL NOT coerce values implicitly and SHALL NOT apply
truthiness to a non-boolean condition.

A conforming processor SHALL compare values by type and content.

A conforming processor SHALL preserve an unresolved value with its authored
text and report it as a diagnostic.

A conforming processor SHALL carry the precision of a date, the uncertainty of
a quantity and the significant figures written with a quantity.

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 2** Selagraph Extension 2, Surfaces and data
- **Extension 3** Selagraph Extension 3, Projections and output
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
