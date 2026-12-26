# 13 — Namespaces, IRIs, and the semantic graph

- **Series:** Selagraph 13
- **Status:** drafted — `sources/013/document.adoc`
- **Budget:** ~2,500 words
- **Depends on:** 4

## Scope

The RDF/JSON-LD face of the model-text-graph: namespaces, IRIs, prefix
bindings, `same-as`, and projection to JSON-LD/RDF.

## Clause outline

1. **Namespaces** — a namespace is a named vocabulary: prefix, base IRI,
   terms; every module is a namespace; external vocabularies importable
2. **Prefixes** — `prefixes { alias: namespace }`, `prefixes { alias: "iri" }`;
   aliases; conflicts diagnostic
3. **IRI assignment** — default IRI (namespace + name), explicit `iri:`,
   `same-as:` (CURIE), `extends` → rdfs:subClassOf, values → skos/owl
4. **Projection to JSON-LD/RDF** — `@type` from type value; `@id` from `id`;
   property IRI; `@language`; typed literals; references `@id`; `@list`;
   `@graph`; generated `@context`
5. **Importing external namespaces** — a JSON-LD context; an ontology —
   terms → properties/types, `@type: @id`, `@container: @language`
6. **Canonicalization** — RDFC-1.0 for hashing/signing
7. **Alignment** — glossarist is the superset of SKOS; SKOS is a projection

## Inputs

- earlier design: namespace import → assign → reuse; prefix; IRI;
  same-as; JSON-LD/RDF materialization; context.
- "glossarist is a superset of SKOS" → canonical namespace glossarist;
  SKOS is a projection/alignment only.
- `glossarist` ships its own OWL/SHACL/JSON-LD context.
- external vocabularies: SKOS, DCTERMS, FOAF, schema.org as alignment only.

## Open items

- the namespace declaration syntax in the model
- IRI default spelling (local name casing)
- JSON-LD context generation from prefixes
