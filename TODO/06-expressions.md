# 06 — Expressions, paths, and filters

- **Series:** Selagraph 6
- **Status:** drafted — `sources/006/document.adoc`
- **Budget:** ~3,000 words
- **Depends on:** 5

## Scope

The expression language: operators, precedence, paths and axes, predicates,
filters, function calls. SOTA strictness: booleans, no truthiness, fail-fast
unresolved.

## Clause outline

1. The expression grammar — literals, prefixes, postfix, precedence
2. Operators — `+ - * / % ^`, unary `-` / `not`, comparisons
   `== != < <= > >=`, `in`, `~=` (type pattern), `<:` (subtype), ranges
   `..` / `..<`, `??`, `?.`, `if … then … else …`
3. Paths and axes — `this`, `parent`, `root`, `doc`, `modules`, `types`;
   `.step`, `[index]`, predicate `[ … ]`; `*` wildcard; `#id` reference
4. Predicates — `sections[type ~= "*.clause"]`, comparisons against literal
   or path, `where`
5. Filters and pipelines — `expr | filter`, `expr |> pipeline`,
   chaining left-to-right
6. Function calls — `name(args)`; named args `name: value`; built-ins
   (`count sum min max join split format unit convert round sigfigs
   date duration transliterate …`); methods
7. Lambdas — `(x) -> expr`
8. Strictness — conditions are boolean; no truthiness coercion; unresolved
   step is a diagnostic; no silent empty result
9. Result algebra — node, list, scalar; node splices as content

## Inputs

- operators list; precedence; `~=`, `<:`, `??`, `?.`, ranges.
- axes and predicates, from Selagraph 1 ed.4 evaluation clause:
  `sections[type ~= "*.clause"]`, `count(sections[...])`,
  `types.available`, `model.describe(t)`, `this.path`, `this.type`.
- filters `|` (Liquid-inspired) accept a type name as filter to build a
  typed inline node: `{ text | underline }`, `{ "東京" | ruby(...) }`;
  `|>` pipeline.
- strict truthiness: only true/false booleans.
- unresolved -> diagnostic naming the expression and the step.

## Open items

- the exact operator precedence table
- `%` (percent unit) vs modulo (`mod`)
- whether `|` filter and inline-construct separator are disambiguated by
  declaration syntax
