# 08 — Templates and views

- **Series:** Selagraph 8
- **Status:** drafted — `sources/008/document.adoc`
- **Budget:** ~2,000 words
- **Depends on:** 7

## Scope

Templates are typed model constructors (model → model), not text
templates. Views bind a type to its default rendering.

## Clause outline

1. The template declaration — `template name(params) -> type`; typed
   parameters; block parameters (children/slots); named slots
2. Template calls — `{ name(args) }` in content; a brace body supplies the
   block parameter
3. Typed results — the result is a node of a model type (or a list)
4. Views — `view T { … }`; `show:`; default rendering of a type
5. Type checking — arguments against parameter types; wrong type or slot or
   arity is a diagnostic
6. No host-language semantics — no HTML/component/DOM/JS; templates are
   model-to-model; slot = model slot
7. Recursion — bounded; depth; loop object

## Inputs

- template example:
  `template concept-entry(c: glossarist.concept) -> iso-standard.term { … }`
- typed params, typed slots/children, named slots, `view`, `show:`,
  template call `{ callout("warning") { text } }`.
- the rule that a template is a model constructor.
- no HTML slots / DOM / events / reactivity.
- static type checking of call arguments.
- template calls splice as authored.

## Open items

- exact slot syntax at the call site
- view selection: `show:` / `view` / output directives interaction
- recursion bounds
