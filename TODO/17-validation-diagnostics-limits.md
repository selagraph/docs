# 17 — Validation, diagnostics, and limits

- **Series:** Selagraph 17
- **Status:** drafted — `sources/017/document.adoc`
- **Budget:** ~4,500 words
- **Depends on:** 4, 7

## Scope

How a document is checked: validation constraints, diagnostics (codes,
paths, provenance), normalizations, implementation limits, round-trip.

## Clause outline

1. **Validation** — required slot; cardinality; type; permitted values;
   pattern; reference validity (acyclic chains); known type
2. **Diagnostics** — code, path (`this.path`), slot, value, constraint;
   stable codes; messages that teach; suggestions; no silent loss; an
   unresolved expression is a diagnostic
3. **Normalizations** — paragraph reflow; metadata nesting; constructor-form
   term → field form; derived content → authored content
4. **Limits** — implementation limits stated as limits; budgets
   (`steps, iterations, depth, output`)
5. **Round-trip** — graph equality; semantic equivalence; loss reports

## Inputs

- earlier design: validation constraints from the model; diagnostic fields;
  `this.path`.
- normalizations from Selagraph 1 ed.4.
- limits clause from Selagraph 1 ed.4.
- budgets (doc 7); round-trip graph equality.
- audit findings: diagnostics model & catalogue.

## Open items

- diagnostic codes catalogue (Reference R3)
- formal normalizations list for the new syntax
- what a "conforming document" is
