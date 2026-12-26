# 03 — Grammar reference

- **Series:** Selagraph 3
- **Status:** drafted — `sources/003/document.adoc`
- **Budget:** ~2,000 words
- **Depends on:** 2

## Scope

The formal grammar: the PARG source of the native syntax, its two entry
points (`document`, `inline`), the rule layer, the sealed artifact and how
a grammar change is made. A machine artifact that accompanies Selagraph 2.

## Clause outline

1. The PARG source — grammar name, version, the single source of truth
2. The two entry points — `document` (block layer) and `inline`
3. The rule layer — terminals, block rules, state captures, inline rules
4. The sealed artifact — fields, entries, source/semantics hashes, checks
5. How a grammar change is made — edit source, recompile, re-seal, run the
   round-trip suite
6. Limits — the grammar captures form, not meaning

## Inputs

- the archived `archive/edition-4/002/document.adoc` (Selagraph 2: grammar
  reference) is the template; re-derive for the native syntax of Selagraph 2.
- two entries `document` and `inline`; capture `level` for headings; tilde
  fence state; table state; inline order (macro before emphasis).
- the grammar must be updated for: brace blocks, declaration heads, inline
  construct, no AsciiDoc fences.
- conformance: a conforming grammar SHALL compile from `.parg` and record
  source/semantics hashes; a stale artifact SHALL fail.

## Open items

- write the PARG source for the new syntax (edition 5)
- decide whether the grammar artifact stays `ceradoc/grammar/ceradoc-selagraph.parg`
- the grammar check workflow (rake task / spec)
