# 02 — Syntax

- **Series:** Selagraph 2
- **Status:** drafted — `sources/002/document.adoc`
- **Budget:** ~4,000 words
- **Depends on:** 1

## Scope

The native surface: the lexical model, the sigils, the document skeleton,
declarations, values, typed constructs, the inline construct, shorthand,
escaping, text blocks, anchors/references, include, prefixes, comments.

## Clause outline

1. Lexical model — line endings; names (segment: letter, digit, `_`, `-`;
   dotted names); literals; comments `//` (line-leading only); escapes `\`
2. Document form — shebang, preamble marker, title, blocks
3. Preamble — `mode:`, `use`, `prefixes`, module configuration,
   `<module>.meta`, `meta`, `document`, `data … from`, output directives
4. Headings — `~`×2–6 + space + title, depth = count; `{ blank }`;
   declaration head after the heading
5. Brace blocks — `{` alone on a line opens, `}` alone closes; declaration
   head at the top of the body; nesting; `type:` selects the kind
6. Declarations — `key: value`; dotted keys; group (`key { … }` or `key:` +
   indented); text value `key { text }`; expression value `key: { expr }`;
   no-value key
7. Values — phrase, quoted, `{ expr }`, text block, group, list `[ … ]`,
   map/record `{ … }`, reference `#id`
8. Typed constructs — type values `<module>.<type>[.<subtype>…]`; field
   lines fill slots; nested typed construct = component
9. Text blocks — paragraphs; lists (`*`, `-`, `1.`); code fence (``` ``` ```);
   tables (`type: table` rows `| … |`)
10. Inline — shared shorthand (see doc 4 for the shorthand declaration);
    the inline construct `{ declarations | content }`; interpolation
    `{ expr }`; escaping; position-based disambiguation of braces
11. Anchors and references — `id:`; `#id`; `xref(#id)`
12. Include — `include "<path>" [as name]`
13. Shorthand declarations — declared by the document profile (doc 4)
14. Conformance

## Inputs

- sigil table (final): `~` heading; lone `~` run is a fence; `:` declaration
  colon; `:sym` symbol; `prefix:local` CURIE; `{}` group/text/expression;
  `[ ]` list literal / declaration list; `( )` arguments; `#id` reference;
  `|` filter; `|>` pipeline; `->` transform; `..`/`..<` range; `<:` subtype;
  `~=` type match; `??`, `?.`; `//` comment; `\` escape; `*`/`1.` lists;
  `**bold**`, `_italic_`, `` `code` ``, `^sup^`, `~sub~`, `~~strike~~`,
  `==highlight==`; ` ``` ` code fence; `=` document title.
- braces: `{`/`}` block delimiters; the three positions of braces
  (block / group / expression) resolved by position.
- AsciiDoc fences are gone; multilevel fences replaced by nested braces.
- blocks: declaration head at top; no `[attr]` attribute lists; block
  title = `title:`, caption = `caption:`, anchor = `id:`.
- values: `key: phrase`; `key: "quoted"`; `key: { expr }`;
  `key { text }` (dedented, reflowed; `\}` escape); group; list/map.
- inline construct: `{ declarations | inline content }`; shorthand leading
  type word (`{ underline | text }`); declarations comma-separated.
- shorthand set (model-declared): `**strong**`, `_emphasis_`, `` `code` ``,
  `^sup^`, `~sub~`, `~~strike~~`, `==highlight==`.
- text value block dedent/reflow/escape rules; paragraph reflow normalization.
- include: `include "<path>" [as <name>]`; anchors `name#anchor`.
- `prefixes { alias: namespace }` / `alias: "iri"`.
- the shared-syntax rule: only AsciiDoc∩Markdown syntax adopted.
- the previous edition-4 syntax (in `archive/edition-4/001/document.adoc`)
  is the reference for what is replaced and why.

## Open items

- the exact inline-construct separator (`|`) vs filter `|` disambiguation
- whether `title:` / `caption:` are clauses of Syntax or of Document semantics
- the canonical escaping table
