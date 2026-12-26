# 12 — Resources and attachments

- **Series:** Selagraph 12
- **Status:** drafted — `sources/012/document.adoc`
- **Budget:** ~1,500 words
- **Depends on:** 11

## Scope

Files that travel with the document and are not document content:
attachments, images/media, data URIs, and their relationships.

## Clause outline

1. Attachment declarations — `attachment { path, id, description, embed,
   relationship }`; anchor; xref
2. Projection behaviour — embed in PDF; copy beside HTML; description;
   PDF/A & PDF/UA; `AFRelationship`; `Volatile`
3. Images and media — alt text; width/height/aspect scaling; media variants
   (`[altmedia]` per-output / media query); inline image; data URI
4. Resources — the resource set of a document; relationship to the document
   and to the projection

## Inputs

- audit gaps: `topics/sections/attachments.adoc` (attachment declaration,
  embed, PDF/A, PDF/UA, AFRelationship, Volatile, data URI),
  `topics/blocks/images.adoc` (alt text, scaling, media variants, data URI,
  inline image).
- "resources are declared and anchored, not content nodes".

## Open items

- attachment declaration syntax (self-closing block or inline)
- resource relationship vocabulary
- media-variant selection rules
