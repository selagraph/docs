<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- Source: sources/ext-security/document.adoc · Extension 7 · Edition 1.0 · revdate 2027-01-01 · published · https://www.selagraph.org/docs/ext-security/ -->

# Selagraph Extension 7: Security, provenance and trust

**Extension 7** · Edition 1.0 · revdate 2027-01-01 · status `published` · [specification](https://www.selagraph.org/docs/ext-security/) · [source](https://github.com/selagraph/docs/blob/main/sources/ext-security/document.adoc)

**Foreword**

This document is the seventh of the Selagraph Extension documents. It specifies
the security extension point: classification, protection, signed chain anchors,
capabilities, policy and the materialization views by which a protected
document is projected.

<a id="introduction"></a>
## Introduction


A document may carry content of different classifications, may be protected so
that only a holder of a capability can read it, and may carry a record of who
signed it and when. The security layer is a model: its constructs are typed
nodes of the graph, and its guarantees are those of the encryption and signature
systems the model names.

The concepts are the layered confidentiality and signed provenance of the
Engyon protection model: classification scoping, protected and stored content,
immutable content, chain anchors in a directed acyclic graph, capabilities,
policy rules, key escrow and rotation, post-quantum algorithms and threshold
signatures.

<a id="purpose-and-scope"></a>
### Purpose and scope


This specification:

- states the security extension contract;
- specifies classification, its levels and its effective classification;
- specifies protection: protected, stored and immutable content;
- specifies chain anchors and chain verification;
- specifies capabilities and policy;
- specifies the algorithms, escrow and rotation;
- specifies the materialization views: full, protected and sanitized;
- specifies the trust boundary of a pure evaluation.

<a id="conformance"></a>
### Conformance


A conforming security processor SHALL compute the effective classification of
every node by the scoping rules of this document.

A conforming security processor SHALL verify a chain anchor against its parents,
its signer and its payload hash before accepting it.

A conforming security processor SHALL NOT read a key from a file, a device or
the network during evaluation; keys are options.

<a id="how-to-read-this-document"></a>
### How to read this document


Each construct is presented in four subsections: Purpose, Syntax, Notes and
Implementation notes.

<a id="normative-references"></a>
## Normative references


<a id="normative-references-2"></a>
## Normative references


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 3** Selagraph Extension 3, Projections and output
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue

<a id="terms-and-definitions"></a>
## Terms and definitions


<a id="classification"></a>
### classification


A level assigned to content: public, internal, confidential or secret.

<a id="effective-classification"></a>
### effective classification


The classification a node has after the scoping rules are applied.

<a id="protected-content"></a>
### protected content


Content that is encrypted at rest and readable only with a capability.

<a id="stored-content"></a>
### stored content


Content held by its content address, a hash of its content.

<a id="immutable-content"></a>
### immutable content


Content that no change may alter.

<a id="chain-anchor"></a>
### chain anchor


A signed record of a payload hash, its parents, its signer and its timestamp.

<a id="capability"></a>
### capability


A key or a right that enables an operation: viewer, reader, decryptor, signer,
verifier.

<a id="policy"></a>
### policy


The rules that state who may do what, under what condition and with what
effect.

<a id="materialization-view"></a>
### materialization view


The form in which a protected document is projected: full, protected or
sanitized.

<a id="the-extension-contract"></a>
## The extension contract


<a id="what-a-model-may-declare"></a>
### What a model may declare


<a id="purpose"></a>
#### Purpose


A model may declare security classes: classifications, protections, anchors,
capabilities and policies.

<a id="syntax"></a>
#### Syntax


**Security declarations**

====
The model declares a classification enum and the protection classes.

```lml
enum Classification { <1>
  value public
  value internal
  value confidential
  value secret
}

class Protected {
  recipients: string [0..*]
  algorithm: string
}
```

- **<1>** The classification levels of the model
====

**A policy declaration**

====
The model declares a policy rule.

```lml
class PolicyRule {
  condition: string
  action: string
}
```

====

<a id="implementation-notes"></a>
#### Implementation notes


1. A conforming processor SHALL read the security classes a model declares.

<a id="what-a-model-may-not-change"></a>
### What a model may not change


<a id="purpose-2"></a>
#### Purpose


A model may not change the cryptographic algorithms or the scoping rules of this
document.

<a id="syntax-2"></a>
#### Syntax


**An algorithm**

====
The algorithm is named by the model and checked against the admitted set.

```text
{
type: security.protected
algorithm: aes-256-gcm <1>
}
```

- **<1>** An admitted algorithm
====

**An inadmissible algorithm**

====
An algorithm not listed in this document is a diagnostic.

```text
{
type: security.protected
algorithm: des <1>
}
```

- **<1>** A diagnostic: the algorithm is not admitted
====

<a id="implementation-notes-2"></a>
#### Implementation notes


1. A conforming processor SHALL admit the algorithms of this document and SHALL
   report another algorithm as a diagnostic (`SG-Security-005`).

<a id="the-security-declaration-surface"></a>
## The security declaration surface


<a id="the-reserved-slots-and-options"></a>
### The reserved slots and options


<a id="purpose-3"></a>
#### Purpose


The security layer is carried by the graph: its declarations are reserved slot
names of a node, and the inputs of evaluation are options.

<a id="syntax-3"></a>
#### Syntax


**The security slots**

====
| Slot | Meaning |
| --- | --- |
| `classification` | the classification level of a node |
| `security.immutable` | the node's content cannot change |
| `security.muted` | the node's content produces no output; it is held by address |
| `security.protected` | the protection of the node: `recipients`, `algorithm`, `deterministic` |
| `security.stored` | the content address of the node: `algorithm`, `address`, `muted` |
| `security.chain-anchor` | a signed anchor: `id`, `parents`, `signer`, `timestamp`, `payload-hash`, `signature` |
| `security.key` | a key declaration: `name`, `method`, `kdf` |
| `security.cert` | a cert declaration: `name`, `sha3-256` |
| `security.threshold` | a threshold: `group`, `k`, `n` |
| `security.declassify-at` | a timed declassification: `time`, `notary` |
| `security.policy` | the policy rules: `trust-root`, `monotonic-timestamps`, `rule` |
| `security.escrow` | an escrow: `holder`, `algorithm` |
| `security.rotation` | a rotation: `predecessor`, `successor` |

====

<a id="notes"></a>
#### Notes


The security slots are read by the security layer regardless of the classes a
model declares; a model may declare matching classes and slots (Extension 1),
and the security layer treats the reserved names as its own. The evaluation
options are `view` (`full`, `protected`, `sanitized`), `capabilities` (grants
by capability and holder), `keys` (key material by name) and `now` (the
evaluation instant); the content store is an option of the host. None of them
is read from a file, a device or the network during evaluation.

<a id="implementation-notes-3"></a>
#### Implementation notes


1. A conforming processor SHALL read the reserved slots of this clause as the
   declarations of the security layer.
2. A conforming processor SHALL accept the view, capabilities, keys, instant
   and store only as evaluation options.

<a id="classification-2"></a>
## Classification


<a id="levels-and-scoping"></a>
### Levels and scoping


<a id="purpose-4"></a>
#### Purpose


Content carries a classification. The levels are ordered; a scope applies to the
subtree of the node that declares it.

<a id="syntax-4"></a>
#### Syntax


**A classification**

====
A node declares its classification.

```text
{
type: clause
classification: confidential <1>

The clause is confidential.
}
```

- **<1>** The classification of the node
====

**A scope**

====
A document declares a classification scope.

```text
security {
  classification: internal <1>
  levels: [public, internal, confidential, secret]
}
```

- **<1>** The default level of the scope
====

**A nested scope**

====
A scope applies to the subtree of the node that declares it.

```text
{
type: clause
classification: confidential

{
type: note

The note inherits the confidential level. <1>
}
}
```

- **<1>** The child takes the effective level of its parent
====

<a id="notes-2"></a>
#### Notes


The levels are ordered: public ⊂ internal ⊂ confidential ⊂ secret.

<a id="implementation-notes-4"></a>
#### Implementation notes


1. A conforming processor SHALL read the classification of a node and the scope
   of a document.

<a id="effective-classification-2"></a>
### Effective classification


<a id="purpose-5"></a>
#### Purpose


The effective classification of a node is the highest of its own level, the
effective level of its parent and the default level of its scope.

<a id="syntax-5"></a>
#### Syntax


**An inherited level**

====
A child of a confidential node is confidential.

```text
{
type: clause
classification: confidential

{
type: note

This note is confidential. <1>
}
}
```

- **<1>** The effective level of the note is confidential
====

**A lowered level**

====
A child that declares a lower level than its parent is reported and takes the
level of its parent.

```text
{
type: clause
classification: confidential

{
type: note
classification: public <1>

This note is still confidential.
}
}
```

- **<1>** A diagnostic: the child attempts to lower its parent's classification
====

<a id="implementation-notes-5"></a>
#### Implementation notes


1. A conforming processor SHALL compute the effective classification of a node
   from its own level, its ancestors and its scope.
2. A conforming processor SHALL report a node that declares a level lower than
   its parent's effective level as `SG-Type-009`; the node takes its parent's
   effective level.

<a id="protection"></a>
## Protection


<a id="protected-content-2"></a>
### Protected content


<a id="purpose-6"></a>
#### Purpose


Protected content is encrypted; it is unreadable without a decryptor capability.

<a id="syntax-6"></a>
#### Syntax


**Protected content**

====
The node declares its protection and its recipients.

```text
{
type: clause
security.protected { <1>
  recipients: [alice, bob]
  algorithm: aes-256-gcm
}

The clause is encrypted.
}
```

- **<1>** The protection of the node
====

**A reader without a capability**

====
A processor without a decryptor capability sees the ciphertext.

```text
materialize(document, view: "protected") <1>
```

- **<1>** Protected content remains encrypted
====

<a id="implementation-notes-6"></a>
#### Implementation notes


1. A conforming processor SHALL read a protection declaration and encrypt the
   content with the named algorithm, delegating the cryptographic operation to
   the Engyon protection library (enprot).
2. A protection that names no admitted algorithm is `SG-Security-005`; a
   deterministic protection with an algorithm that is not synthetic-IV is
   `SG-Security-002`; a protection whose key material is not available as an
   option is `SG-Security-011`.

<a id="stored-and-immutable-content"></a>
### Stored and immutable content


<a id="purpose-7"></a>
#### Purpose


Stored content is held by its content address; immutable content is content that
no change may alter.

<a id="syntax-7"></a>
#### Syntax


**Stored content**

====
The node names the algorithm and the address of its content.

```text
security.stored {
  algorithm: sha3-256
  address: "b94d27b9934d3e08…"
}
```

====

**Immutable and muted content**

====
Immutable content cannot change; muted content produces no output.

```text
{
type: draft-note
security.immutable: <1>
security.muted: <2>

The note is preserved and produces no output.
}
```

- **<1>** The content cannot change
- **<2>** The content produces no output
====

<a id="notes-3"></a>
#### Notes


A content address that does not match the content retrieved is a diagnostic.

<a id="implementation-notes-7"></a>
#### Implementation notes


1. A conforming processor SHALL verify a content address against the content it
   retrieves; a mismatch is `SG-Security-003`.
2. A conforming processor SHALL NOT alter immutable content and SHALL NOT emit
   muted content.
3. A content address that is not 64 lowercase hexadecimal characters is
   `SG-Security-009`.

<a id="chain-anchors"></a>
## Chain anchors


<a id="the-anchor"></a>
### The anchor


<a id="purpose-8"></a>
#### Purpose


A chain anchor records that a payload had a given hash at a given time, signed
by a given signer.

<a id="syntax-8"></a>
#### Syntax


**A chain anchor**

====
The anchor names its parents, its signer, its timestamp and its signature.

```text
security.chain-anchor {
  id: anchor-3
  parents: [anchor-1, anchor-2]
  signer: alice
  timestamp: 2026-12-27T10:00:00Z
  payload-hash: "sha3-256:…"
  signature: "ml-dsa:…"
}
```

====

**The chain**

====
The anchors form a directed acyclic graph.

```text
anchor-1 → anchor-3 ← anchor-2
```

====

<a id="implementation-notes-8"></a>
#### Implementation notes


1. A conforming processor SHALL read a chain anchor with its parents, its
   signer, its timestamp, its payload hash and its signature.

<a id="verification"></a>
### Verification


<a id="purpose-9"></a>
#### Purpose


`verify-chain` verifies the chain ending at an anchor.

<a id="syntax-9"></a>
#### Syntax


**A verification**

====
The chain is verified against its parents, its signer, its payload hash and the
monotonic timestamps.

```text
verify-chain(anchor-3)
```

====

**A failed verification**

====
A chain that fails verification is reported at the failing anchor.

```text
verify-chain(anchor-3) <1>
```

- **<1>** A diagnostic: the signature does not verify
====

<a id="notes-4"></a>
#### Notes


The chain terminates at a trust root of the policy.

<a id="implementation-notes-9"></a>
#### Implementation notes


1. A conforming processor SHALL verify each anchor's signature, payload hash,
   parents and monotonic timestamps.
2. A conforming processor SHALL report a failed verification at the failing
   anchor as `SG-Security-007`.

<a id="capabilities-and-policy"></a>
## Capabilities and policy


<a id="capabilities"></a>
### Capabilities


<a id="purpose-10"></a>
#### Purpose


A capability is a key or a right that enables an operation.

<a id="syntax-10"></a>
#### Syntax


**The capabilities**

====
The capabilities of the model.

| Capability | Enables |
| --- | --- |
| viewer | reading the document's structure and its unprotected content |
| reader | reading protected content as plaintext |
| decryptor | decrypting protected content |
| signer | signing an anchor |
| verifier | verifying a signature |

====

**A capability grant**

====
The capabilities granted to a holder are the union of those its keys and its
group memberships grant.

```text
capabilities: {
  reader: [alice, bob]
  signer: [alice]
}
```

====

<a id="implementation-notes-10"></a>
#### Implementation notes


1. A conforming processor SHALL read the capabilities granted to a holder as
   the union of its grants.
2. A view that requires a capability the holder does not have is
   `SG-Security-006`; it does not emit protected content.

<a id="policy-rules"></a>
### Policy rules


<a id="purpose-11"></a>
#### Purpose


A policy states the rules of the document's security: a condition and an
action.

<a id="syntax-11"></a>
#### Syntax


**A policy rule**

====
The rule states a condition and an action.

```text
security.policy {
  trust-root: [alice, bob]
  monotonic-timestamps: true

  rule {
    when: this.classification == "secret" <1>
    then: require: [reader: alice] <2>
  }
}
```

- **<1>** A boolean condition over the node
- **<2>** The action of the rule
====

**A per-WORD requirement**

====
A requirement is evaluated per unit of content.

```text
rule {
  when: this.classification in ["confidential", "secret"]
  then: require: [decryptor: alice]
}
```

====

<a id="notes-5"></a>
#### Notes


A rule condition is a boolean expression over the node's attributes.

<a id="implementation-notes-11"></a>
#### Implementation notes


1. A conforming processor SHALL evaluate a policy rule with a boolean
   condition.
2. A conforming processor SHALL require a capability where a rule requires it.

<a id="algorithms-escrow-and-rotation"></a>
## Algorithms, escrow and rotation


<a id="the-admitted-algorithms"></a>
### The admitted algorithms


<a id="purpose-12"></a>
#### Purpose


The model admits the algorithms of this document and no others.

<a id="syntax-12"></a>
#### Syntax


**The algorithms**

====
The admitted algorithms.

| Purpose | Algorithms |
| --- | --- |
| Content encryption | AES-256-GCM, AES-256-SIV, AES-256-GCM-SIV |
| Hashing | SHA-3-256, SHA-3-512 |
| Key derivation | Argon2id, Scrypt, PBKDF2 |
| Signatures | ML-DSA, composite signatures |
| Key encapsulation | ML-KEM, composite KEM |
| Threshold | threshold signatures and threshold decryption |

====

**An inadmissible algorithm**

====
An algorithm not listed is a diagnostic.

```text
{
type: security.protected
algorithm: des <1>
}
```

- **<1>** A diagnostic: the algorithm is not admitted
====

<a id="implementation-notes-12"></a>
#### Implementation notes


1. A conforming processor SHALL admit the algorithms of this table.
2. A conforming processor SHALL report another algorithm as a diagnostic.

<a id="escrow-and-rotation"></a>
### Escrow and rotation


<a id="purpose-13"></a>
#### Purpose


An escrow is a copy of a key held for recovery; a rotation replaces a key and
rewraps the content key.

<a id="syntax-13"></a>
#### Syntax


**An escrow**

====
The escrow names its holder and its algorithm.

```text
security.escrow {
  holder: "escrow@example.org"
  algorithm: ml-kem-768
}
```

====

**A rotation**

====
A rotation declares its predecessor and its successor.

```text
security.rotation {
  predecessor: key-2025
  successor: key-2026
}
```

====

<a id="implementation-notes-13"></a>
#### Implementation notes


1. A conforming processor SHALL read an escrow and a rotation declaration.

<a id="materialization-views"></a>
## Materialization views


<a id="the-views"></a>
### The views


<a id="purpose-14"></a>
#### Purpose


A protected document materializes in one of three views: full, protected or
sanitized.

<a id="syntax-14"></a>
#### Syntax


**The full view**

====
The document as authored, available only to a holder of the required
capabilities.

```text
materialize(document, view: "full")
```

====

**The protected view**

====
All content with protected content still encrypted.

```text
materialize(document, view: "protected")
```

====

**The sanitized view**

====
All unprotected content, with protected content removed.

```text
materialize(document, view: "sanitized")
```

====

<a id="notes-6"></a>
#### Notes


A projection that names no view of a protected document does not silently
produce protected content.

<a id="implementation-notes-14"></a>
#### Implementation notes


1. A conforming processor SHALL produce the full, protected and sanitized
   materialization views.

<a id="the-trust-boundary"></a>
### The trust boundary


<a id="purpose-15"></a>
#### Purpose


Evaluation is pure: keys and capabilities are options, and no key is read from a
file, a device or the network.

<a id="syntax-15"></a>
#### Syntax


**Keys as options**

====
The keys are passed as options of the evaluation.

```text
evaluate(document, modules, inputs: {
  capabilities: [reader: alice]
  keys: [alice: "…"]
}, options: { view: "full" })
```

====

**A processor without a verifier capability**

====
A processor without a verifier capability performs no verification.

```text
verify-chain(anchor-3) <1>
```

- **<1>** No verification is performed without the key
====

<a id="implementation-notes-15"></a>
#### Implementation notes


1. A conforming processor SHALL read keys and capabilities only as evaluation
   options.
2. A conforming processor SHALL NOT read a key from a file, a device or the
   network.

<a id="group-keys-and-key-declarations"></a>
## Group keys and key declarations


<a id="key-declarations-and-group-keys"></a>
### Key declarations and group keys


<a id="purpose-16"></a>
#### Purpose


A key is a named configuration that states how a key is obtained and used; a
group key is a shared confidentiality group. The document declares the keys and
certificates it uses before it uses them — the key and certificate
declarations of the Engyon protected text.

<a id="syntax-16"></a>
#### Syntax


**Key declarations**

====
```text
security.key {
  name: deputies <1>
  method: passphrase <2>
  kdf: argon2id
}

security.cert {
  name: alice
  sha3-256: "7725ad485a8ebde9…"
}
```

- **<1>** A group name the classification scope names
- **<2>** A passphrase, a key file, a hardware module or an identity provider
====

**Key methods**

====
```text
method: passphrase
method: key-file
method: hardware          # smartcard or hardware security module
method: identity-provider # an online key server or an identity provider
```

====

<a id="notes-7"></a>
#### Notes


A key is a declaration, not a secret: it states how the host obtains the
material outside evaluation; during evaluation the material is an option under
the key name (Core II), never a file, a device or a network read. A key is
forgotten by `unkey`. A key must be declared before it is used.

<a id="implementation-notes-16"></a>
#### Implementation notes


1. A conforming processor SHALL read a key declaration and SHALL report a use
   of an undeclared key as `SG-Security-001`.
2. A conforming processor SHALL NOT read key material from a file, a device or
   the network during evaluation.
3. An incomplete declaration, an unadmitted key method or an invalid cert hash
   is `SG-Security-009` or `SG-Security-003` respectively.

<a id="threshold-and-timed-declassification"></a>
### Threshold and timed declassification


<a id="purpose-17"></a>
#### Purpose


A group key may require k of n members to decrypt or to sign (a threshold),
and content may be declassified at a declared time by a trusted party.

<a id="syntax-17"></a>
#### Syntax


**A threshold**

====
```text
security.threshold {
  group: deputies
  k: 2
  n: 3
}
```

====

**A timed declassification**

====
```text
security.declassify-at {
  time: 2030-01-01
  notary: "notary@example.org"
}
```

====

<a id="notes-8"></a>
#### Notes


A threshold signature or decryption is valid when k of n members contribute. A
timed declassification takes effect at the declared instant; before it the
content is protected, after it the content is a public view.

<a id="implementation-notes-17"></a>
#### Implementation notes


1. A conforming processor SHALL read a threshold and a timed declassification;
   a threshold outside `1 <= k <= n` or a malformed instant is
   `SG-Security-009`.
2. A conforming processor SHALL apply a declassification only at or after the
   declared time; applying it earlier is `SG-Security-004`.

<a id="deterministic-encryption-and-content-addresses"></a>
## Deterministic encryption and content addresses


<a id="deterministic-encryption"></a>
### Deterministic encryption


<a id="purpose-18"></a>
#### Purpose


Deterministic authenticated encryption produces the same ciphertext for the same
plaintext and key, so that an encrypted graph can be compared, diffed and
hashed.

<a id="syntax-18"></a>
#### Syntax


====
```text
security.protected {
  algorithm: aes-256-siv <1>
  deterministic: true
}
```

- **<1>** A synthetic-IV mode of operation
====

<a id="notes-9"></a>
#### Notes


Only a synthetic-IV algorithm may be declared deterministic. A deterministic
encryption of the same plaintext under the same key yields byte-identical
ciphertext; the canonical serialization (Core II) is its input.

<a id="implementation-notes-18"></a>
#### Implementation notes


1. A conforming processor SHALL reject a deterministic protection with an
   algorithm that is not synthetic-IV as `SG-Security-002`.
2. A conforming processor SHALL produce identical ciphertext for identical
   inputs under deterministic encryption.

<a id="content-addressed-storage-and-muted-content"></a>
### Content-addressed storage and muted content


<a id="purpose-19"></a>
#### Purpose


A protected or muted node may be held in content-addressed storage: its address
is the hash of its content, and the node carries the address rather than the
content.

<a id="syntax-19"></a>
#### Syntax


**Muted content by address**

====
```text
security.stored {
  algorithm: sha3-256
  address: "9f2c…"
  muted: true <1>
}
```

- **<1>** The content is fetched by address on demand
====

<a id="notes-10"></a>
#### Notes


A content address is unambiguous: the hash alone specifies the content. A
transparency log records an anchor (a chain anchor) and may serve the content
by address.

<a id="implementation-notes-19"></a>
#### Implementation notes


1. A conforming processor SHALL resolve a content address only through a
   declared store.
2. A conforming processor SHALL verify the content against its address before
   use; a mismatch is `SG-Security-003`.

<a id="conflict-resolution-in-a-protected-document"></a>
## Conflict resolution in a protected document


<a id="conflicts"></a>
### Conflicts


<a id="purpose-20"></a>
#### Purpose


Two edits to the same protected node produce a conflict that holds both sides
and is resolved by a declared policy.

<a id="syntax-20"></a>
#### Syntax


====
```text
{
type: conflict
id: conflict-1
target: #clause-7
ours: { … }
theirs: { … }
resolution: manual <1>
}
```

- **<1>** manual, ours or theirs
====

<a id="notes-11"></a>
#### Notes


A conflict is a node of the graph; resolving it records the resolution and
keeps the conflict. A protected document merges its plaintext graph (Extension
10, **Change, diff and review**).

<a id="implementation-notes-20"></a>
#### Implementation notes


1. A conforming processor SHALL record a conflict with both sides.
2. A conforming processor SHALL NOT resolve a conflict without a stated policy.

<a id="the-merge-driver"></a>
### The merge driver


<a id="purpose-21"></a>
#### Purpose


A protected document merges through the merge driver of Extension 10: the
three-way merge records the changes of both sides, and a conflict inside
protected content records both ciphertext sides and is never silently
resolved.

<a id="syntax-21"></a>
#### Syntax


**A merge of a protected document**

====
The merge driver runs the three-way merge over the document's graph; a
protected node that changed on both sides is a conflict of ciphertext sides.

```text
merge(base: #base, ours: #ours, theirs: #theirs) <1>
```

- **<1>** The merged graph, with a conflict for each protected node changed on both sides
====

<a id="notes-12"></a>
#### Notes


The merge driver compares the canonical serialization (Core II) of the
protected content, so the ciphertext of an unchanged protected node is the
same on both sides. A conflict records `ours` and `theirs` as the ciphertext
of the two sides; in the Engyon protected text the conflict is a `CONFLICT`
directive. A conflict inside protected content is never resolved without a
stated policy (Extension 10, **Three-way merge**).

<a id="implementation-notes-21"></a>
#### Implementation notes


1. A conforming processor SHALL merge a protected document through the
   three-way merge driver of Extension 10.
2. A conforming processor SHALL record both sides of a change made on both
   sides, and both ciphertext sides of a conflict inside protected content.
3. A conforming processor SHALL NOT resolve a conflict inside protected
   content without a stated policy.

<a id="a-worked-example"></a>
## A worked example


<a id="a-protected-document"></a>
### A protected document


<a id="purpose-22"></a>
#### Purpose


A worked example declares a classification scope, a protected clause and a chain
anchor.

<a id="syntax-22"></a>
#### Syntax


**The document**

====
The document carries its scope, its protected clause and its anchor.

```text
use security

security {
  classification: internal <1>
  levels: [public, internal, confidential, secret]
}

security.cert {
  name: alice
  sha3-256: "…"
}

security.cert {
  name: bob
  sha3-256: "…"
}

~~ Restricted clause
type: demo.section

{
type: clause
classification: confidential <2>
security.protected {
  recipients: [alice, bob]
  algorithm: aes-256-gcm
}

The moisture content shall not exceed 15 %.
}

security.chain-anchor {
  id: anchor-1
  parents: []
  signer: alice
  timestamp: 2026-12-27T10:00:00Z
  payload-hash: "sha3-256:…"
  signature: "ml-dsa:…"
}
```

- **<1>** The classification scope of the document
- **<2>** The classification of the clause
====

<a id="implementation-notes-22"></a>
#### Implementation notes


1. A conforming processor SHALL read the worked example, compute the effective
   classification of its clause and verify its anchor.

<a id="conformance-2"></a>
## Conformance


A conforming security processor SHALL compute the effective classification of a
node from its own level, its ancestors and its scope, and SHALL report a child
that attempts to lower its parent's classification.

A conforming security processor SHALL read protected, stored and immutable
content, and SHALL verify a content address against the content it retrieves.

A conforming security processor SHALL verify a chain anchor against its parents,
its signer, its payload hash and the monotonic timestamps, and SHALL report a
failed verification at the failing anchor.

A conforming security processor SHALL read capabilities and policy rules and
SHALL require a boolean condition for a rule.

A conforming security processor SHALL admit the algorithms of this document and
SHALL report another algorithm as a diagnostic.

A conforming security processor SHALL produce the full, protected and sanitized
materialization views, and SHALL NOT read any key except as an evaluation
option.

A diagnostic of this extension uses its stable code: `SG-Type-009` for a
lowered classification, `SG-Security-001` for an undeclared key,
`SG-Security-002` for a non-synthetic-IV deterministic protection,
`SG-Security-003` for a content address mismatch, `SG-Security-004` for an
early declassification, `SG-Security-005` for an inadmissible algorithm,
`SG-Security-006` for a missing capability, `SG-Security-007` for a failed
chain anchor and `SG-Security-009` for an invalid declaration.

<a id="bibliography"></a>
## Bibliography


- **Core I** Selagraph Core I, The language
- **Core II** Selagraph Core II, Models and evaluation
- **Extension 1** Selagraph Extension 1, Model import and vocabulary
- **Extension 3** Selagraph Extension 3, Projections and output
- **R1** Selagraph R1, Syntax reference card
- **R3** Selagraph R3, Diagnostics catalogue
