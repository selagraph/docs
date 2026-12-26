# 16 — Security, provenance, and trust

- **Series:** Selagraph 16
- **Status:** drafted — `sources/016/document.adoc`
- **Budget:** ~2,500 words
- **Depends on:** 4, 11

## Scope

Layered/hierarchical confidentiality, integrity and signed provenance on
the model-text-graph — the enprot (EPT) concepts as a Selagraph model.

## Clause outline

1. The security model — classification scoping; levels; nesting
   (`PUBLIC ⊃ CONFIDENTIAL ⊃ SECRET`); effective classification
2. Protection — `security.protected`, `security.stored` (content-addressed),
   `security.immutable` (+ `muted`)
3. Chain anchors — `security.chain-anchor` { parents, signer, timestamp,
   payload hash, signature }; the DAG; verify-chain
4. Capabilities — viewer, reader, decryptor, signer, verifier; union
5. Policy — trust roots, monotonic timestamps, per-WORD requirements,
   rules (condition → action), attribute predicates
6. Escrow, rotation, recovery (ML-KEM), OpenPGP recipients
7. Algorithms — AES-256-SIV/GCM/GCM-SIV; deterministic variants; SHA-3;
   Argon2/Scrypt/PBKDF2; ML-DSA, ML-KEM, composite; threshold (Confium)
8. Materialization views — full, protected, sanitized
9. Trust boundary — pure evaluation, keys as options, no I/O; isolation
10. EPT wire interop (RSD 12001)

## Inputs

- enprot concepts from `~/src/engyon/enprot`: EPT directives, WORD,
  TextTree, CAS, chain anchors, capabilities, policy, escrow, PQ, threshold,
  merge-friendly CONFLICT.
- `security` module types: protected/stored/immutable/chain-anchor/signature/
  escrow/policy/classification/capability/rule.
- security materialization views: full / protected / sanitized.
- purity: keys are input options, no I/O at evaluation.

## Open items

- the security-profile model syntax
- classification scoping and inheritance rules
- which enprot features stay out (merge driver syntax, etc.)
