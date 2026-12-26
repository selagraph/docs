# 14 — Collections and multi-document composition

- **Series:** Selagraph 14
- **Status:** drafted — `sources/014/document.adoc`
- **Budget:** ~2,000 words
- **Depends on:** 9

## Scope

Several documents as one publication: the collection manifest, cross-
document references, embedded documents, collection outputs.

## Clause outline

1. Collection manifest — document id, file ref, attachment, level, title
2. Collection outputs — site, merged PDF/DOC, portfolio
3. Cross-document references — `docid#anchor`; locality; namespaced
   indirect xrefs `ns:container:locality`; bibliography suppression
4. Embedded documents — metadata inheritance; duplicate-clause skipping;
   sectionsplit; multilingual
5. Collection metadata

## Inputs

- audit gap: `topics/collections/configuration.adoc`,
  `topics/collections/cross-referencing.adoc`,
  `topics/collections/embedded.adoc`.
- the earlier include/embed design is folded here (see doc 9).
- collection manifest model; document addresses; embedded docs inheritance.

## Open items

- manifest model and its instance format
- cross-document address grammar
- relationship to the `include` construct (doc 9)
