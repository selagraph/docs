# 24 — Tooling

- **Series:** Selagraph 24
- **Status:** drafted — `sources/024/document.adoc`
- **Budget:** ~6,000 words
- **Depends on:** 2, 3

## Scope

The implementations and the authoring tools: runtime and engine, CLI,
language server, formatter, conversion and migration.

## Clause outline

1. **Runtime and engine** — the engine (ceradoc-rs), runtimes (Ruby, Python,
   TypeScript, Rust), bindings; one engine behind every runtime
2. **CLI** — `check`, `eval`, `materialize --to …`, `query`, `transform`,
   `render`, `test`, `fmt`, `repl`, `convert`
3. **Language server and editors** — completion of type values / slots /
   anchors; hover from `model.describe`; diagnostics; go-to-definition
4. **Formatter** — the canonical formatter
5. **Conversion and migration** — from AsciiDoc / Markdown / RST; from
   the edition-4 syntax; migration from `rice.sel`

## Inputs

- earlier design: CLI verbs; LSP; formatter; conversion.
- the engine: `~/src/ceradoc-rs`, `~/src/ceradoc` (Ruby spoke).
- the selagraph org repos: `docs`, `selagraph`, `.github`, infrastructure.

## Open items

- CLI grammar and common flags
- LSP capability list
- the formatter's canonical rules
