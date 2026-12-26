# 20 — Quantitative, temporal, and version semantics

- **Series:** Selagraph 20
- **Status:** drafted — `sources/020/document.adoc`
- **Budget:** ~9,000 words
- **Depends on:** 4

## Scope

The quantitative domains: mathematics, units, chemistry, dates and
calendars, versions.

## Clause outline

1. **Mathematics** — plurimath hub (asciimath via amath, latexmath, umath,
   mathml via mml, omml, openmath), semantic formula, evaluation, rendering
   (SVG via logifos), MathML 4 intent
2. **Units and quantities** — unitsdb, unitsml, asciiunits; dimension
   checking; conversions; uncertainty
3. **Chemistry** — asciichem (semantic model → MathML/SVG/HTML/LaTeX/CML),
   chemicalml (CML), chemomer (InChI)
4. **Dates and calendars** — ISO 8601-1/-2; the era model; h-CN date encoding
   (`h-CN.1..4`); GB/T era data
5. **Versions** — versionian (declarative version schemes)
6. **Date and number conversion profiles** — `date:[iso, fmt]`,
   `number:value[options]`, format profiles

## Inputs

- math: `~/src/plurimath/*`, openmath; logifos; fontisan.
- units: `~/src/unitsml/*`.
- chemistry: `~/src/asciichem/*`, `~/src/lutaml/chemicalml`.
- dates: `~/src/iso24229`? no — era: `~/src/hanology/era-data`, `era-js`;
  ISO 8601 repos.
- versions: versionian gem.
- audit: dates/numbers (`topics/inline-markup/semantic-elements.adoc`);
  date/number conversion profiles.

## Open items

- split into several documents if needed (math; units; chemistry; dates;
  versions)
