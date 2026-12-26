# 11 — Projections and output

- **Series:** Selagraph 11
- **Status:** drafted — `sources/011/document.adoc`
- **Budget:** ~4,000 words
- **Depends on:** 4, 5

## Scope

Everything produced from the graph: projections, materialization, the
projection matrix, output directives (targets, fonts), page flow, styling.

## Clause outline

1. **Projection** — a pure function `(instance, target, options) → output`;
   `projection <name> { … }`; projections chain; unknown target is a
   diagnostic
2. **Materialization** — a thing found as an instance of a target model
   (mapping-declared); one instance → every mapping its schema declares
3. **The projection matrix** — type × target (math → MathML/SVG via
   logifos; diagram → SVG via etassia; chem → SVG; vector → PDF/EMF; etc.)
4. **Escaping** — the projection escapes for its own syntax; the language
   has no raw HTML and no HTML semantics; `raw` is text
5. **Output directives** — `document { output { pdf { … } site { … } } }`;
   targets; fonts (`font { family, style, weight, size, role, script.<code>,
   lang.<code> }`); Fontist/Fontisan resolution; fonts are options
6. **Page flow** — `break: page|column`, `orientation`, `keep:
   with-next|lines`, columns; paged projections act, screen projections ignore
7. **Styling hooks** — `class`, `role`, `span: category`, stylesheet
   selection, embedded `user-css`; style values honored per projection
8. **Views** — default renderer for a type (`view` / `show:`); see doc 8

## Inputs

- "models once entered can be materialized in different forms when needed":
  asciimath → MathML or SVG (via logifos) etc.
- projection matrix from the design; output directives & fonts (earlier
  design); fonts not embedded.
- audit: page flow (`topics/document-format/page-flow.adoc`); styling hooks
  (`topics/document-format/custom-styling.adoc`, `topics/blocks/attributes.adoc`);
  output formats & validation (`topics/output/*`).
- per-output differences (PDF page numbers, HTML nearest block).

## Open items

- the projection declaration syntax
- type × target matrix as a reference doc (R4)
- output directive grammar
