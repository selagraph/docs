# 18 — Document semantics

- **Series:** Selagraph 18
- **Status:** drafted — `sources/018/document.adoc`
- **Budget:** ~7,000 words
- **Depends on:** 4

## Scope

The semantics of a document: its structure, its apparatus, its
requirements and its changes. The basicdoc/standoc/ISO document model plus
the document-side apparatus needs found by the audit.

## Clause outline

1. **Document structure** — basicdoc / standoc / ISO document model;
   clauses, annexes, foreword, introduction, bibliography, concepts,
   symbols & abbreviations, extension container, prefatory order, obligations
2. **Requirements and conformance tests** — Metanorma requirements model,
   ModSpec (normative statements, conformance tests, URI identifiers)
3. **Change and review** — reviewer annotations (kind, from, to, by, date;
   visibility by stage); machine-readable changes (action, locality, path
   range, replacement, numbering); change sets; revision history
4. **Index** — index terms (primary/secondary/tertiary; rendered/hidden;
   rich-text; ranges; see/see-also; index section placement; automated index
   terms; per-output locators)
5. **ToC** — table of contents (per-output levels; manual `toc`; `type: toc`;
   lists of figures/tables/recommendations)
6. **Footnotes, forms, admonitions, tables, figures, images** — footnotes
   (inline, anchored, named/reused, table/figure-scoped numbering, hidden
   reference mark, title footnote); forms (form/input/label/select/option/
   textarea/button); admonitions (NOTE…DANGER, SAFETY PRECAUTION, type=);
   tables (key block, header rows, notes, source, alt/summary);
   figures (subfigures, tabular layout, key, source);
   images (alt text, scaling, media variants, data URI, inline)
7. **Numbering and title variants** — manual number, branch number,
   unnumbered, inline-header, variant-title, floating title, `[discrete]`
8. **Boilerplate and document relations** — copyright/license/legal
   statements; part-of, translated-from; identifiers, timestamps, URIs
9. **Concept mentions, anchor aliasing, links** — `{{term}}` mentions;
   anchor aliases and `source-id`; link target/title/style/resolve
10. **Citations and xrefs** — citation localities, xref styles,
    derived xref text

## Inputs

- Selagraph 3 (edition 4) architecture: the document semantics are a model.
- audit gap list and partial list (see `00-programme.md` and the audit).
- document model sources: basicdoc-models, standoc-models, metanorma-model-iso.
- Metanorma docs `topics/sections/*`, `topics/blocks/*`,
  `topics/inline-markup/*`, `topics/document-format/*`, `topics/metadata/*`.

## Open items

- this document is large; if it exceeds ~8,000 words split into
  "Document structure and apparatus" and "Requirements, change, and review"
- index syntax is designed (see design notes) and must be written here
- table/figure/image block types and declarations
