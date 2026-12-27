# 10 — Code, pseudocode, and verbatim

- **Series:** Selagraph 10
- **Status:** drafted — `sources/010/document.adoc`
- **Budget:** ~1,500 words
- **Depends on:** 2

## Scope

Blocks whose content is not parsed as markup: source code, pseudocode,
verbatim and raw output passthrough, and inline constructs inside verbatim.

## Clause outline

1. Source-code blocks — `{ type: code, lang: ruby, line-numbers: true,
   highlight: true … }`; content verbatim; line numbering; syntax
   highlighting (per projection)
2. Pseudocode — indentation is content semantics; inline markup and math
   allowed; no auto-highlighting
3. Verbatim and raw — `type: raw`; per-target passthrough (`target: html`);
   escapes
4. Inline constructs inside verbatim — delimited inline constructs
   (`{{{ … }}}`) to mark identifiers
5. Conformance

## Inputs

- audit gaps: `topics/blocks/source.adoc` (language, line numbering,
  inline markup inside code via delimiters), `topics/blocks/pseudocode.adoc`
  (leading indentation preserved, inline markup + math allowed),
  `topics/blocks/passthroughs.adoc` (`pass-format:html[…]`, `++++`).
- `code` block: language, line numbers; the shared ``` ``` ``` fence.
- pseudocode: leading whitespace is content; proportional font (projection).

## Open items

- exact code-block declaration slots
- the verbatim inline delimiter (`{{{ … }}}`) design
- raw passthrough targets
