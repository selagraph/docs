# 07 — Evaluation and control

- **Series:** Selagraph 7
- **Status:** drafted — `sources/007/document.adoc`
- **Budget:** ~9,000 words
- **Depends on:** 5, 6

## Scope

How a document is evaluated: modes, contexts, scoping, control and
bindings, rules and derivation, assertions, introspection, purity and
budgets, caching.

## Clause outline

1. **Modes** — `mode: markup` (default) / `mode: interpretive`
2. **The evaluator** — pure function (document, modules, options) → model
3. **Contexts** — the immutable stack: document → module → section → block →
   annotation; lexical scoping; name resolution; shadowing
4. **Control and bindings** — `let` (immutable, block-scoped), `fn`,
   `template`, `view`; `for x in xs [where p] { … }`, `repeat n [as i] { … }`,
   `when cond { … }`; loop object (`index`, `first`, `last`, `length`);
   `limit`, `offset`, `reversed`
5. **Rules and derivation** — `rule name { for … { product } }`; depth bound;
   splice as authored; declaration order
6. **Assertions** — `assert <expr>`; evaluated after rules; failure naming
   the assertion
7. **Introspection** — `types.available`, `modules.loaded`, `this.path`,
   `this.type`, `model.describe(<type>)`, `model.slot/subtypes/functions/regions`,
   `refs`, `backrefs`, `resolve(#id)`, `type_of`, `x <: T`
8. **Purity, determinism, budgets** — no I/O, clock, randomness; limits
   `{ steps, iterations, depth, output }`; exceeding = diagnostic
9. **Caching and the dependency graph** — cache key `(document, modules,
   inputs, options)`; order-independent, visible dependency graph

## Inputs

- ed.4 evaluation clauses: axes, predicate, result algebra, contexts,
  introspection, rules, assertions, purity.
- new control: `let` immutable block-scoped; no outer-scope mutation; no
  increment/decrement; no signals/effects; static dependency graph;
  `forloop`-style loop object with limit/offset/reversed.
- budgets (MiniJinja `fuel` lesson), no arbitrary cap (Liquid's 50).
- `rule` example; `assert count(sections[type ~= "*.section.scope"]) == 1`.
- evaluation is pure function; derived content spliced as authored.

## Open items

- context stack frame representation
- expression-level diagnostics naming convention
- cache key declaration surface
