# 19 — Knowledge semantics

- **Series:** Selagraph 19
- **Status:** drafted — `sources/019/document.adoc`
- **Budget:** ~6,500 words
- **Depends on:** 4

## Scope

The knowledge-side domain models: terminology, bibliography, identifiers,
code lists.

## Clause outline

1. **Terminology** — glossarist concept model (`Concept`, `Designation` +
   `NormativeStatus`, `DetailedDefinition`, `ConceptSource`, `LocalizedConcept`,
   `RelatedConcept`, partitive relations, concept systems)
2. **Bibliography** — Relaton `BibliographicItem`, `Citation`,
   `DocumentIdentifier`, `Contributor`; citation styles (`relaton-models/
   citation`: ISO 690, APA, MLA, Chicago, JIS …)
3. **Identifiers** — pubid (all flavours; parse ↔ fill; URN; subset match;
   `typed_stage`, `stage`, `number`, `part`, `edition`)
4. **Code lists** — genericode
5. **Concept mentions and symbol sort** — `{{term}}` mentions, concept
   collections, ordering

## Inputs

- concept model: `~/src/glossarist/concept-model/models/concepts/*.lutaml`.
- relaton: `~/src/relaton/relaton-models/relaton/models/*.lml`.
- pubid: `~/src/pubid/pubid` (`lib/pubid/**`, `schema/`, `data/`).
- `genericode` gem.
- "glossarist ⊃ SKOS": glossarist is the canonical namespace; SKOS is a
  projection (doc 13).

## Open items

- the terminology/bibliography relationship to document semantics (doc 18)
- citation locality value type
