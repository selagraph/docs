# 05 — Values and types

- **Series:** Selagraph 5
- **Status:** drafted — `sources/005/document.adoc`
- **Budget:** ~3,000 words
- **Depends on:** 4

## Scope

The value algebra of Selagraph: what values exist, how they are written,
their types and how types are checked.

## Clause outline

1. The value algebra — nil, boolean, number, quantity (value + unit +
   uncertainty), string, date/time/duration/interval, range, list, ordered
   map, record, reference, type, function, projection
2. Literals — numbers, quantities/units (`15 %`, `1,4 mm`, `2.5 ± 0.1 µg`),
   ISO 8601 dates (`2016-05-01`, `P30D`, intervals), ranges (`1..10`),
   lists `[a, b]`, maps `{k: v}`, `#id` references
3. Quantities and units — units model (unitsdb/unitsml), dimensions,
   conversions, significant figures, uncertainty
4. Dates and times — ISO 8601; precision; intervals; durations; arithmetic
5. Formulas — the formula value (see doc 20 for the math model)
6. Types — value types from the model layer; type checking; strictness;
   no truthiness coercion; equality
7. Unresolved values — diagnostics, preservation, no silent empty
8. Coercion rules — none by default; explicit conversions

## Inputs

- earlier design: value algebra list; literals; `2.5 ± 0.1 µg`,
  `2016-05-01`, `2016-01-01/2017-01-01`, `P30D`, `1..10`, `[a, b]`,
  `{k: v}`, `#anchor`.
- numbers: quantity, unit, uncertainty, significant figures; locale-format
  rendering (dates/numbers); decimal separator (`1,4` in fr).
- strictness: conditions are boolean only; no `""`/`0` truthiness.
- type checking; gradual — model types at the boundary.
- no coercion.

## Open items

- record vs map semantics; ordered map
- the exact date/time/interval literal grammar
- how units/quantities reference the units model
