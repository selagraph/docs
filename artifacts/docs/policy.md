<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/policy/document.adoc · P1 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/policy/ -->

# Selagraph P1: Versioning, stability and change control

**P1** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/policy/) · [source](https://github.com/selagraph/docs/blob/main/sources/policy/document.adoc)

**Foreword**

This document states how the Selagraph specifications are versioned and
frozen, what stability a reader may rely on in the 1.x series, how an erratum
or a change request is raised and decided, and how a published edition is
cited by URL. It is the policy document of the Selagraph series, published
with Edition 1.0.

<a id="introduction"></a>
## Introduction


A specification that is cited in procurement, audits and implementations must
answer four questions: which revision is being cited, what may change without
notice, where a correction is reported, and how an implementation declares
which revision it conforms to.

Edition 1.0 of the Selagraph series is frozen with the revision date
2027-01-01. This document states the rules of that freeze: the metadata every
document carries, the stability promise attached to each artifact of the
series (the language, model files, the conformance suite, the diagnostics
catalogue, the C ABI, the CLI and the machine-readable artifacts), the errata
and change-request process, and the versioned URLs of a published edition. It
also records the implementation boundary of the edition: every diagnostic code
of R3 is emitted by the reference engine, and the C ABI macro and policy are
implemented by the reference engine and bind the runtime bindings.

<a id="purpose-and-scope"></a>
### Purpose and scope


This document:

- specifies the edition, revision and status metadata of a publication and the
  lifecycle of a status;
- specifies the stability policy of the language, the models, the conformance
  suite, the diagnostics catalogue, the C ABI, the CLI and the machine-readable
  artifacts;
- specifies the C ABI version macro, exported function and compatibility
  rules;
- specifies the errata and change-request process and the versioned URLs of a
  published edition;
- records the implementation boundary of the freeze.

This document is normative for the Selagraph series. Where a stability rule
concerns a repository outside this one (the engine, the runtimes, the
conformance suite, the model library, the website), the rule is the contract
that repository is expected to meet; the repository that implements it records
the implementation in its own history.

<a id="conformance"></a>
### Conformance


A published Selagraph edition SHALL carry an edition number, a revision date
and a status on every document of the edition.

A conforming maintainer SHALL apply the stability rules of this document when
accepting a change into the 1.x series.

A conforming implementation SHALL declare the edition and the conformance class
of the suite (R8) it conforms to, and SHALL report the ABI major version it
binds (`SELAGRAPH_ABI_VERSION`).

<a id="editions-revisions-and-status"></a>
## Editions, revisions and status


<a id="the-edition-and-the-revision-date"></a>
### The edition and the revision date


The publication of the series is identified by two values:

Edition:: the major publication of the whole series: `1.0` for the first frozen
edition. An edition changes only when a change is not backwards-compatible
(**Change classes**).
Revision date:: the date of the latest publication of the edition, carried as
`:revdate:` in the header of every document of the series. Edition 1.0 carries
`:revdate: 2027-01-01`.

Every document of the series carries the same edition, revision date and status
in its document header:

```asciidoc
// SPDX-License-Identifier: CC-BY-4.0
= Selagraph Core I: The language
:docnumber: Core I
:edition: 1.0
:revdate: 2027-01-01
:copyright-year: 2027
:status: published
```


An erratum revises the revision date of the affected documents and of the
errata register (`ERRATA.adoc`); it does not change the edition. An edition
number `1.0` with an erratum revision is cited as `1.0 (rev. 2027-xx-xx)`: the
edition identifies the frozen content, the revision date identifies the
publication that includes the errata.

<a id="status"></a>
### Status


The `:status:` metadata of a document is one of:

| Status | Meaning |
| --- | --- |
| `working-draft` | a draft not yet frozen; a change may alter meaning without an edition change |
| `published` | frozen content of an edition; changes follow this policy |
| `superseded` | replaced by a later edition; retained for citation |
| `withdrawn` | withdrawn by the maintainers; retained for citation with a note |


Edition 1.0 is `published`. Its documents are frozen: no change is made to a
published document except an erratum (revision date) or a new edition
(**Change classes**).

<a id="versioned-urls-and-tags"></a>
### Versioned URLs and tags


A frozen edition is citable by a stable URL and by an immutable source tag.
The maintainers use these conventions:

| Object | Versioned reference |
| --- | --- |
| Specification site (current) | `https://www.selagraph.org/docs/` |
| Edition snapshot | `https://www.selagraph.org/docs/1.0/` |
| Document in the edition | `https://www.selagraph.org/docs/1.0/<document-id>/` |
| Source at the edition tag | `https://github.com/selagraph/docs/blob/docs-v1.0/sources/<document-id>/document.adoc` |
| Errata register | `https://github.com/selagraph/docs/blob/main/ERRATA.adoc` |
| Conformance suite at the edition tag | `https://github.com/selagraph/testsuite/tree/testsuite-v1.0` |
| Model library at the edition tag | `https://github.com/selagraph/selagraph-models/tree/models-v1.0` |
| Machine-readable artifacts | `https://github.com/selagraph/docs/tree/docs-v1.0/artifacts/` |


A document id is the directory name of the source (`core-0`, `core-1`,
`core-2`, `ext-model`, …, `r1`–`r8`, `g1`–`g11`, `policy`, `alignment`).

The tag names above are the names the maintainers apply when an edition is
published: `docs-v1.0` in `selagraph/docs`, `testsuite-v1.0` in
`selagraph/testsuite`, and `models-v1.0` in `selagraph/selagraph-models`. An
erratum publishes a new revision date under the same edition; a new edition
gets a new tag (`docs-v1.1`, `docs-v2.0`). Creating a tag and publishing the
edition snapshot are maintainer actions and are not part of a pull request.

<a id="stability-policy"></a>
## Stability policy


The 1.x series keeps the following promise: a document, model, conformance
case, ABI caller or CLI invocation that works with Edition 1.0 continues to
work with every later 1.x revision. Additions are allowed; removals and
changes of meaning are not.

<a id="change-classes"></a>
### Change classes


Every change is classified before it is accepted:

| Class | Examples | Effect on the edition |
| --- | --- | --- |
| Editorial | a typo, a broken link, an example corrected without changing a rule | errata revision date; no edition change |
| Erratum | a statement that contradicts another statement of the series, or a correction that restores the intended meaning | errata revision date and an entry in `ERRATA.adoc`; no edition change |
| Additive | a new optional construct declared by a model, a new diagnostic code, a new CLI flag or verb, a new projection target, a new artifact field | next 1.x revision (or edition minor); backwards-compatible |
| Breaking | a construct, code, verb, field, function or ABI symbol removed or renamed, or its meaning changed; a document valid under 1.0 read differently | new edition (`2.0`); never in 1.x |


<a id="the-language"></a>
### The language


Core I, Core II and Extensions 1–12 are stable in 1.x:

- every construct of syntax v2 reads as specified in Edition 1.0, and a
  document that is valid under Edition 1.0 produces the same graph and the
  same diagnostics under every 1.x revision;
- the grammar (R7) is closed to change: a new semantic type is a model
  declaration (Extension 1) or a surface (Extension 2), not a grammar change;
- additions in 1.x are optional constructs declared by models, new model
  library models, new pure functions, new projection targets and new
  diagnostic codes;
- removing a construct, narrowing an accepted document, reinterpreting an
  existing construct or requiring a new declaration for an existing document is
  a breaking change (edition 2.0);
- an implementation declares the edition it conforms to; a processor that
  implements a subset reports the diagnostics of the clauses it does not
  support rather than inventing a behaviour.

<a id="model-files-and-the-model-library"></a>
### Model files and the model library


A model file (`.selm`) declares its version in its `models` opener:
`models Name version "<major>.<minor>.<patch>"`. Model versions follow
semantic versioning within the edition:

- additive changes (a new class, a new optional slot, a new mapping, a new
  region or projection) increment the minor version;
- a clarification that does not change the accepted documents increments the
  patch version;
- a breaking change increments the major version, and a new edition of the
  model is published under a new registry version directory;
- a deprecated declaration (`@deprecated` with its replacement) remains valid
  through the 1.x series and is not removed while a document in the model
  register uses it (Core II, **Model versioning and deprecation**).

A model imported by a document resolves through the model registry and the
lockfile (`selagraph.lock`), which records the version and the SHA3-256
checksum; a changed checksum is `SG-Model-002`. The standard model library at
`selagraph/selagraph-models` carries the tag `models-v1.0` for Edition 1.0.

<a id="the-conformance-suite"></a>
### The conformance suite


The conformance suite (R8) is the executable specification. Its stability
rules are:

- the suite edition follows the specification edition; the manifest declares
  the edition and the documents it exercises;
- a test identifier (`<document>/<clause>/<nnn>`) is never reused for a
  different expectation; a case whose expectation was wrong is corrected with
  an erratum entry, not silently replaced;
- the conformance classes (`reader`, `evaluator`, `validator`, `projector`,
  `engine`) are cumulative and only grow: a case is added to a class, never
  moved out of it in 1.x;
- the case schema and the suite gate (`tools/validate.py`) accept the cases of
  the edition; a new required field is additive and optional for older cases;
- the published suite is tagged `testsuite-v1.0` for Edition 1.0.

<a id="diagnostic-codes"></a>
### Diagnostic codes


The diagnostic catalogue (R3) is stable in 1.x:

- a code names one kind of diagnostic and is never reused for another kind;
- a code is never removed; a diagnostic kind that is no longer raised is kept
  in the catalogue with a note;
- new codes are added to their family and to the catalogue; a processor SHALL
  NOT invent a code outside the families of R3;
- every catalogued code is emitted by the reference engine of the edition.

R3 catalogues 98 codes and the reference engine of Edition 1.0 implements all
98. The model construct that declares a forbidden cycle is the `acyclic`
constraint of Extension 1 (**Constraints**): a profile class block declares
`acyclic: [<slot>, …]`, the `acyclic` attribute of the `selm::Class` class of
the Selagraph profile (Extension 12), and Extension 5 (*The constraints
checked*) requires the diagnostic when a chain that follows such a slot
revisits a node. The reference engine reads the declaration and reports
`SG-Ref-002` (**A reference chain is cyclic where the model forbids a cycle**),
naming the repeated node; a slot name that is not a slot of the class is
`SG-Model-004`. A model that declares no `acyclic` slot admits every reference
chain, including a bidirectional one. There is no exception to full emission of
the catalogue.

<a id="the-c-abi"></a>
### The C ABI


The C ABI (`selagraph-ffi`, the shared library every runtime binds) declares
its major version with a compile-time macro in its header
`selagraph-ffi/include/selagraph.h` and reports it at run time:

```c
/* The major version of the C ABI. Bumped only on an incompatible ABI change. */
#define SELAGRAPH_ABI_VERSION 1

/* The major version of the C ABI the library implements. */
unsigned int selagraph_abi_version(void);
```


`SELAGRAPH_ABI_VERSION` is an integer constant: `1` for the ABI of Edition 1.0.
It is the major version of the C ABI and is independent of the engine release:
`selagraph_version()` returns the version string of the engine release, which
follows its own release versioning and may change in any 1.x revision without
an ABI change, and `selagraph --abi-version` prints the ABI major while
`selagraph --version` prints the release version. The engine crate exposes the
same major as its `ABI_VERSION` constant; the FFI build reads the header macro
so the compiled library and the header cannot drift apart, and
`selagraph_abi_version()` returns the major the library was compiled with.

| ABI major | Edition | Policy |
| --- | --- | --- |
| `1` | Edition 1.0 and every 1.x revision | additive in 1.x: exports and existing fields keep their symbol, type and meaning; new exports, fields and diagnostic fields may be added |


The ABI compatibility rules for a fixed `SELAGRAPH_ABI_VERSION` are:

- an exported function keeps its symbol, its parameter types and its return
  type; a new function may be added;
- a result string is JSON; an existing field of a JSON result keeps its name,
  its type and its meaning, and new fields may be added (a caller ignores a
  field it does not know);
- a diagnostic object keeps the fields `code`, `path`, `slot`, `value`,
  `message`, `span` (and any other field its documented shape names); new
  fields may be added;
- the ownership rule is stable: a returned string is freed by
  `selagraph_string_free`, and the string returned by `selagraph_version()` is
  static and never freed;
- the exports of the WebAssembly build follow the same version and the same
  rules;
- removing or renaming a function or a field, changing a parameter or return
  type, or changing the meaning of an existing field or JSON result is an
  incompatible change: it increments `SELAGRAPH_ABI_VERSION` and is released
  as a new ABI major, with the runtime bindings (Python, Ruby, TypeScript)
  updated in the same release;
- the runtime bindings declare the `SELAGRAPH_ABI_VERSION` they bind and
  refuse a library whose major differs.

The macro, the exported function and this policy are implemented in the engine
repository (`selagraph/selagraph-rs`), which owns the header and records the
ABI policy and the ABI major in its release documentation; the macro and the
compiled library are checked against each other at build time. An additive
change — a new export, a new field of a JSON result or a new diagnostic field —
keeps the same ABI major.

<a id="the-cli"></a>
### The CLI


The command line (`selagraph-cli`) is stable in 1.x:

- every verb of Edition 1.0 (including `parse`, `check`, `fmt`, `diff`, `merge`,
  `review`, `protect`, `verify-chain`, `evaluate`, `materialize`, `project`,
  `render`, `convert`, `matrix`, `round-trip`, `lock`, `new`, `repl`,
  `explain`, `test`, `lsp`, `mcp`, `completions`, `help`) remains available
  with its documented options and its exit status;
- a new verb, option or output target may be added;
- the exit status is stable: `0` on success, `1` when a diagnostic is
  reported or a comparison differs, and a non-zero status (`2`) for a usage
  error such as a missing required option;
- `--format json` and the JSON of `project`, `materialize`, `evaluate`,
  `protect` and `verify-chain` keep their field names and meaning; new fields
  may be added; `--format sarif` produces SARIF 2.1.0;
- removing or renaming a verb or an option, changing an exit status, or
  changing the meaning of an output field is a breaking change (edition 2.0);
- the language server and the MCP server negotiate protocol versions as
  specified in G5; a tool or resource added in 1.x is additive, and an
  existing tool name and schema keep their meaning.

<a id="machine-readable-artifacts"></a>
### Machine-readable artifacts


The generated artifacts of this repository (`artifacts/`, `llms.txt`,
`llms-full.txt`) are versioned with the edition:

- each JSON artifact carries a `schema_version` and the edition and revision
  date of its source (`edition`, `revdate`);
- within a `schema_version`, fields may be added and the order of an array that
  has no stated order may change; a field is never removed or re-typed;
- a breaking change to an artifact shape increments the `schema_version` and
  the edition;
- the generator script (`tools/build_artifacts.py`) and the checked-in
  artifacts are verified by CI (`--check`): the artifacts are the deterministic
  output of the specification sources of the same commit.

<a id="the-media-type-and-suffixes"></a>
### The media type and suffixes


`application/selagraph` and the structured syntax suffix `+sel` (RFC 6838,
RFC 6839) denote a Selagraph document encoded in UTF-8; the file suffixes
`.sel`, `.selm` and `.lml` are those of G5 (**File conventions**). The registration
dossier in `iana/` records the registration status and the owner-approval
boundary (`iana/submission-record.yaml`); no external submission (IANA, GitHub
Linguist, editor registries or standards liaison) is made without the owner's
prior approval, and the owner supplies the named contact required by IANA.
Once a media type or suffix is registered, its meaning is fixed and may change
only with a new edition. The change controller is the Selagraph maintainers.

<a id="errata-and-change-requests"></a>
## Errata and change requests


<a id="reporting-an-erratum"></a>
### Reporting an erratum


An erratum is a defect in a published document: a contradiction, an example
that does not follow the stated rule, a broken reference, or a statement that
does not say what the rest of the series says. An erratum is reported as an
issue on `selagraph/docs` with the label `errata` (the repository's issue
template records the document, the clause, the statement and the correction).

The maintainers triage the report and classify it by the change classes of this
document. An accepted erratum:

1. corrects the source document and any affected example;
2. adds an entry to `ERRATA.adoc`: the edition, the affected document and
   clause, the correction, and the new revision date;
3. sets the revision date of the corrected documents and of the edition to the
   publication date of the erratum;
4. is carried into the next 1.x revision and the next edition.

An erratum never changes a rule: a report that would change a rule is a change
request, not an erratum.

<a id="requesting-a-change"></a>
### Requesting a change


A change request is reported as an issue on `selagraph/docs` with the label
`change-request`. The issue states the document and clause, the problem, the
proposed change, the change class (**Change classes**), the affected artifacts
(language, model, conformance suite, C ABI, CLI, artifacts) and, where the
change adds a behaviour, the conformance case that tests it.

An accepted change follows its class:

- an editorial change or an erratum is published as a revision date;
- an additive change is accepted into the next 1.x revision; it adds its
  conformance case and, where it adds a diagnostic, updates R3 and the
  diagnostics artifact;
- a breaking change needs a new edition and the maintainers' approval; the
  branch that implements it is not merged into the 1.x series.

A pull request that changes a specification source carries the change class in
its description and updates the affected conformance cases, the errata register
or this policy when the change requires it.

<a id="security-reports"></a>
### Security reports


A security defect in a Selagraph implementation is reported privately to the
maintainers through the repository's private vulnerability reporting channel,
not as a public issue. A security defect in a specification (for example, a
construct that cannot be processed safely) is reported with the label
`security`; the maintainers decide on the advisory and on the disclosure.

<a id="the-freeze-and-its-publication"></a>
### The freeze and its publication


The publication of an edition is a maintainer action:

1. the maintainers confirm that the revision date of the edition is fixed and
   that every document carries the edition, revision date and status of
   **Editions, revisions and status**;
2. the generated artifacts are regenerated and `tools/build_artifacts.py
   --check` and `tools/check_docs.py` pass in CI;
3. the maintainers create the edition tags (`docs-v1.0`, `testsuite-v1.0`,
   `models-v1.0`) and publish the edition snapshot under the versioned URL;
4. the errata register is opened for the edition.

The edition tag, the release notes and the site deployment are maintainer
actions; an ordinary pull request does not create a tag, publish a release or
change the edition number.

<a id="where-to-go-next"></a>
## Where to go next


- Selagraph R3, Diagnostics catalogue — the codes and their fixes.
- Selagraph R7, Grammar reference — the grammar and its artifacts.
- Selagraph R8, Conformance suite — the executable specification and the
  classes of conformance.
- Selagraph G5, The toolchain — the CLI, the C ABI and the file conventions.
- `ERRATA.adoc` — the errata register of the edition.

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 5** Selagraph Extension 5, Rules, derivation and validation
- **R3** Selagraph R3, Diagnostics catalogue
- **R7** Selagraph R7, Grammar reference
- **R8** Selagraph R8, Conformance suite
- **G5** Selagraph G5, The toolchain
