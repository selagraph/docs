GOAL: complete the Selagraph specification series (24 documents) and deploy the site.

Repository: ~/src/selagraph/docs.
Read first: README.adoc; TODO/00-programme.md; every TODO/NN-*.md; sources/001/document.adoc (Concepts and design) and sources/002/document.adoc (Syntax). Match the house style of ~/src/mn/docs/sources/*/document.adoc — Metanorma AsciiDoc with :docnumber:, .Foreword, == Introduction, === Purpose and scope, === Conformance, == Normative references, == Terms and definitions, SHALL statements and .Example/[example] blocks.

Write every remaining document in sources/NNN/document.adoc for numbers 3–24 (one concern each, exactly as scoped in TODO/NN-*.md), the references R1–R6 and guides G1–G4, and the sample corpus (rice.sel as the reference document). Add each document to metanorma.yml when drafted; update TODO statuses. Ground each document in the design decisions recorded in the TODOs; use the source repos named in each TODO (e.g. ~/src/glossarist/concept-model, ~/src/relaton, ~/src/pubid, ~/src/unitsml, ~/src/plurimath, ~/src/hanology, ~/src/edoxen) rather than inventing models; do not invent presentation-first semantics. If a TODO says a document should be split, split it and add the new numbers.

Invariants: Selagraph is model-first — a document is a typed model-text-graph; vocabulary is data (LML); surfaces read the graph; projections write it; no HTML/XML/typography/layout semantics in the language; type values resolve by vocabulary, never by parser keyword; adopt only AsciiDoc∩Markdown shared syntax in the native syntax; no mixed concerns in one document; each document states its conformance.

Verify: bundle install && bundle exec metanorma site generate must succeed. Commit on a branch and open a PR; never commit to main; never bump versions or push tags. Merge to main triggers the Pages deploy via .github/workflows/generate.yml.

Do not stop until all 24 documents and the references/guides are drafted, the build is clean, and the PR is ready to merge for deployment.
