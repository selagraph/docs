# 15 — Language, script, and transliteration

- **Series:** Selagraph 15
- **Status:** drafted — `sources/015/document.adoc`
- **Budget:** ~2,500 words
- **Depends on:** 4

## Scope

The language layer: language codes, script codes, conversion-system
codes, localized values and variants, title delegation, transliteration,
ruby, direction, and locale formatting profiles.

## Clause outline

1. ISO 639 languages, ISO 15924 scripts, ISO 24229 conversion systems —
   typed code values; validation against the registers; the ISO 24229
   four-segment code `authority:sourceSpelling:targetSpelling:identifying`
2. `lang:`, `script:`, `tag:` declarations; language of the document
3. Localized values — `LocalizedString`; `lang.<code>` groups;
   `lang { en { … } fr { … } }`
4. Localization variants — `[lang: …, script: …, tag: …]`; tag alignment;
   adjacency; `translates:` relation; fallback chain
5. Title delegation — localized titles from the model region; override
6. Transliteration — `transliterate(text, to:, scheme:)`; ISO 24229
   conversion system; transliteration registry
7. Ruby annotations — `{ type: ruby, annotation:, lang:, script:, type: }`;
   double-sided
8. Direction and layout — direction from script; vertical layout
9. Locale formatting — numbers, dates, lists; punctuation tradition and
   variant; number-localization profile

## Inputs

- required: ISO 15924, ISO 639, ISO 24229 support (typed in the language).
- iso24229 workspace: register (7 ISO 19135-style item classes),
  iso24229-data, iso639-data, iso15924-data; the 4-segment code.
- earlier design: lang/script/tag; LocalizedString; localized variants;
  title delegation; transliteration; ruby; direction.
- audit: punctuation/locale profiles (`topics/languages.adoc`).

## Open items

- how ISO 24229 codes are typed and validated
- the localization variant model
- the locale/formatting profile model
