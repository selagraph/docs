# SPDX-License-Identifier: MIT
"""Validate the Selagraph specification repository.

Checks:
  * the license files, the SPDX headers and the NOTICE license matrix;
  * the document metadata (edition, revision date, status) and the manifest;
  * the artifacts (present, parseable, schema valid, grammar closed);
  * the guides and their runnable examples, persona learning paths and links;
  * internal references (sources, samples, artifacts, IANA dossiers).

With --org-licenses, query the GitHub API for the license of every Selagraph
repository of the NOTICE matrix (advisory unless --strict-org is given).
With --selagraph <bin>, run `check` over the guide example documents.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_EDITION = "1.0"
EXPECTED_REVDATE = "2027-01-01"
EXPECTED_STATUS = "published"
EXPECTED_COPYRIGHT_YEAR = "2027"

ORG_REPOS = [
    ("selagraph/selagraph", "CC-BY-4.0 content / MIT code"),
    ("selagraph/docs", "CC-BY-4.0 / MIT"),
    ("selagraph/selagraph.github.io", "CC-BY-4.0 content / MIT code"),
    ("selagraph/testsuite", "CC-BY-4.0"),
    ("selagraph/selagraph-rs", "MIT"),
    ("selagraph/selagraph-py", "MIT"),
    ("selagraph/selagraph-ruby", "MIT"),
    ("selagraph/selagraph-ts", "MIT"),
    ("selagraph/selagraph-models", "MIT"),
    ("selagraph/tree-sitter-selagraph", "MIT"),
    ("selagraph/vscode-selagraph", "MIT"),
]

PERSONAS = [
    ("Standards author", "standards author"),
    ("Regulated documentation team", "regulated documentation"),
    ("Knowledge model author", "knowledge model author"),
    ("Agent builder", "agent builder"),
    ("Developer-docs migrator", "developer-docs migrator"),
]

GUIDE_EXAMPLES = {
    "g8": ["samples/guides/dita-migration.sel", "samples/guides/s1000d-migration.sel"],
    "g9": ["samples/guides/security-guide.sel"],
    "g10": ["samples/guides/accessibility-guide.sel"],
    "g11": ["samples/guides/localization-guide.sel"],
}


class Problems:
    def __init__(self) -> None:
        self.items: list[str] = []

    def add(self, message: str) -> None:
        self.items.append(message)

    def check(self, condition: bool, message: str) -> None:
        if not condition:
            self.add(message)


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def check_licenses(p: Problems) -> None:
    for name, needle in [
        ("LICENSE", "Attribution 4.0 International"),
        ("LICENSE-MIT", "MIT License"),
        ("NOTICE", "SPDX-License-Identifier"),
    ]:
        path = ROOT / name
        p.check(path.exists(), f"missing license file: {name}")
        if path.exists():
            body = path.read_text(encoding="utf-8")
            p.check(needle in body, f"{name}: expected {needle!r}")
            p.check("CC-BY-4.0" in body or "MIT" in body, f"{name}: no SPDX identifier")

    readme = read("README.adoc")
    p.check("CC-BY-4.0" in readme and "MIT" in readme and "SPDX" in readme, "README.adoc: license/SPDX section missing")
    notice = read("NOTICE") if (ROOT / "NOTICE").exists() else ""
    for repo, _ in ORG_REPOS:
        p.check(repo in notice or repo == "selagraph/docs", f"NOTICE: license matrix does not name {repo}")

    scripts = sorted((ROOT / "tools").glob("*.py"))
    p.check(len(scripts) >= 3, "tools/: expected the generator and validator scripts")
    for script in scripts:
        first = script.read_text(encoding="utf-8").splitlines()[0] if script.exists() else ""
        p.check(first == "# SPDX-License-Identifier: MIT", f"{script.relative_to(ROOT)}: missing MIT SPDX header")

    for source in sorted((ROOT / "sources").glob("*/document.adoc")):
        first = source.read_text(encoding="utf-8").splitlines()[0]
        p.check(
            first == "// SPDX-License-Identifier: CC-BY-4.0",
            f"{source.relative_to(ROOT)}: missing CC-BY-4.0 SPDX header",
        )
    for md in sorted((ROOT / "artifacts/docs").glob("*.md")):
        first = md.read_text(encoding="utf-8").splitlines()[0]
        p.check(
            first == "<!-- SPDX-License-Identifier: CC-BY-4.0 -->",
            f"{md.relative_to(ROOT)}: missing CC-BY-4.0 SPDX header",
        )
    for artifact in ["artifacts/docs-index.json", "artifacts/versions.json", "artifacts/diagnostics.json", "artifacts/projection-matrix.json"]:
        if (ROOT / artifact).exists():
            data = json.loads(read(artifact))
            p.check(data.get("license") == "CC-BY-4.0", f"{artifact}: license field is not CC-BY-4.0")

    if (ROOT / "iana/submission-record.yaml").exists():
        record = read("iana/submission-record.yaml")
        for key in ["status: not-submitted", "license", "owner_approval_required: true"]:
            p.check(key in record, f"iana/submission-record.yaml: missing {key!r}")


def parse_manifest() -> list[str]:
    text = read("metanorma.yml")
    return re.findall(r"^\s*-\s+(sources/[a-z0-9-]+/document\.adoc)\s*$", text, re.M)


def parse_header(text: str) -> dict:
    out = {}
    for line in text.splitlines():
        m = re.match(r"^:([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            out[m.group(1)] = m.group(2).strip()
        elif line.startswith("= "):
            out["_title"] = line[2:].strip()
        elif line.strip() == "" and "docnumber" in out:
            break
    return out


def check_documents(p: Problems) -> list[dict]:
    manifest = parse_manifest()
    files = sorted(str(x.relative_to(ROOT)) for x in (ROOT / "sources").glob("*/document.adoc"))
    p.check(len(manifest) == len(set(manifest)), "metanorma.yml: duplicate source entries")
    p.check(set(manifest) == set(files), f"metanorma.yml and sources/ differ: missing={sorted(set(files)-set(manifest))} extra={sorted(set(manifest)-set(files))}")

    docs = []
    for source in manifest:
        text = read(source)
        doc_id = Path(source).parent.name
        header = parse_header(text)
        docs.append({"id": doc_id, "source": source, "header": header, "text": text})
        p.check(header.get("edition") == EXPECTED_EDITION, f"{source}: :edition: is {header.get('edition')!r}, expected {EXPECTED_EDITION!r}")
        p.check(header.get("revdate") == EXPECTED_REVDATE, f"{source}: :revdate: is {header.get('revdate')!r}, expected {EXPECTED_REVDATE!r}")
        p.check(header.get("status") == EXPECTED_STATUS, f"{source}: :status: is {header.get('status')!r}, expected {EXPECTED_STATUS!r}")
        p.check(header.get("copyright-year") == EXPECTED_COPYRIGHT_YEAR, f"{source}: :copyright-year: is {header.get('copyright-year')!r}")
        p.check(bool(header.get("docnumber")), f"{source}: missing :docnumber:")
        p.check(bool(header.get("_title")), f"{source}: missing document title")
        p.check(":mn-document-class: ribose" in text, f"{source}: not a ribose-flavor document")
        if doc_id.startswith("core-") or doc_id.startswith("ext-") or doc_id in ("policy", "alignment"):
            p.check("=== Conformance" in text, f"{source}: no Conformance section")

    # New documents of this edition must be present in the manifest.
    for doc_id in ["policy", "alignment", "g7", "g8", "g9", "g10", "g11", "g12"]:
        p.check(any(d["id"] == doc_id for d in docs), f"sources/{doc_id}/document.adoc is not in metanorma.yml")

    # Clause anchors of the docs index.
    index_path = ROOT / "artifacts/docs-index.json"
    if index_path.exists():
        index = json.loads(index_path.read_text(encoding="utf-8"))
        p.check(index.get("document_count") == len(docs), "artifacts/docs-index.json: document count differs from the manifest")
        p.check(index.get("edition") == EXPECTED_EDITION, "artifacts/docs-index.json: edition")
        for entry in index.get("documents", []):
            anchors = [c["anchor"] for c in entry.get("clauses", [])]
            p.check(len(anchors) == len(set(anchors)), f"docs-index: duplicate anchor in {entry['id']}")
            p.check(bool(entry.get("clauses")), f"docs-index: {entry['id']} has no clause anchors")
            md_path = ROOT / entry["markdown"]
            p.check(md_path.exists(), f"docs-index: missing Markdown twin {entry['markdown']}")
            if md_path.exists():
                md_ids = set(re.findall(r'id="([^"]+)"', md_path.read_text(encoding="utf-8")))
                missing_anchors = [c["anchor"] for c in entry.get("clauses", []) if c["anchor"] not in md_ids]
                p.check(not missing_anchors, f"docs-index: anchors not in {entry['markdown']}: {missing_anchors[:5]}")
    return docs


def check_artifacts(p: Problems) -> None:
    required = [
        "artifacts/docs-index.json",
        "artifacts/versions.json",
        "artifacts/diagnostics.json",
        "artifacts/diagnostics.yaml",
        "artifacts/projection-matrix.json",
        "artifacts/selm.schema.json",
        "artifacts/selm.example.json",
        "artifacts/grammar/selagraph.ebnf",
        "artifacts/grammar/selagraph.abnf",
        "artifacts/grammar/selagraph.grammar.json",
        "artifacts/README.md",
        "llms.txt",
        "llms-full.txt",
        "AGENTS.md",
        "skills/selagraph/SKILL.md",
        "ERRATA.adoc",
    ]
    for rel in required:
        p.check((ROOT / rel).exists(), f"missing required file: {rel}")

    # The generator must agree with the checked-in artifacts.
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools/build_artifacts.py"), "--check"],
        capture_output=True,
        text=True,
    )
    p.check(result.returncode == 0, "artifacts out of date: " + (result.stderr.strip() or result.stdout.strip()))

    # Diagnostics and matrix counts.
    if (ROOT / "artifacts/diagnostics.json").exists():
        diag = json.loads(read("artifacts/diagnostics.json"))
        r3_codes = set(re.findall(r"^\| (SG-[A-Za-z]+-\d{3}) \|", read("sources/r3/document.adoc"), re.M))
        p.check(diag.get("count") == len(diag.get("codes", [])), "diagnostics.json: count does not match codes")
        p.check(diag.get("count") == len(r3_codes), f"diagnostics.json: {diag.get('count')} codes vs {len(r3_codes)} in R3")
        p.check(diag.get("count") == 98, f"diagnostics.json: expected 98 catalogued codes, got {diag.get('count')}")
        p.check(diag.get("notes") == {}, f"diagnostics.json: unexpected exception notes {diag.get('notes')!r}")
        r3 = read("sources/r3/document.adoc")
        for stale in ["does not yet emit", "unemitted", "not yet emitted", "justified exception"]:
            p.check(stale not in r3, f"sources/r3/document.adoc: stale provisional wording {stale!r}")
    if (ROOT / "artifacts/projection-matrix.json").exists():
        matrix = json.loads(read("artifacts/projection-matrix.json"))
        p.check(matrix.get("count") == len(matrix.get("rows", [])), "projection-matrix.json: count does not match rows")
        p.check(matrix.get("count", 0) > 0, "projection-matrix.json: empty")

    # Validate the .selm JSON Schema and the example.
    try:
        import jsonschema  # type: ignore
    except Exception:
        jsonschema = None
    if (ROOT / "artifacts/selm.schema.json").exists():
        schema = json.loads(read("artifacts/selm.schema.json"))
        if jsonschema is not None:
            try:
                jsonschema.Draft202012Validator.check_schema(schema)
            except Exception as exc:
                p.add(f"selm.schema.json: invalid JSON Schema: {exc}")
            if (ROOT / "artifacts/selm.example.json").exists():
                example = json.loads(read("artifacts/selm.example.json"))
                try:
                    jsonschema.validate(example, schema)
                except Exception as exc:
                    p.add(f"selm.example.json: does not validate: {exc}")
        p.check("$defs" in schema and "models" in schema.get("properties", {}), "selm.schema.json: missing model definitions")

    # Grammar validation: EBNF rules match R7; ABNF and grammar JSON are closed.
    if (ROOT / "artifacts/grammar/selagraph.grammar.json").exists():
        grammar = json.loads(read("artifacts/grammar/selagraph.grammar.json"))
        p.check(grammar.get("name") == "selagraph", "grammar JSON: name")
        rules = grammar.get("rules", {})
        symbols: set[str] = set()

        def walk(node):
            if isinstance(node, dict):
                if node.get("type") == "SYMBOL":
                    symbols.add(node["name"])
                for value in node.values():
                    walk(value)
            elif isinstance(node, list):
                for value in node:
                    walk(value)

        walk(rules)
        p.check(not (symbols - set(rules)), f"grammar JSON: undefined symbols {sorted(symbols - set(rules))}")
        p.check("document" in rules and "expr" in rules, "grammar JSON: core rules missing")

        ebnf = read("artifacts/grammar/selagraph.ebnf")
        ebnf_rules = set(re.findall(r"^([A-Za-z][A-Za-z0-9_-]*) = ", ebnf, re.M))
        r7 = read("sources/r7/document.adoc")
        p.check(len(ebnf_rules) >= 70, f"EBNF: only {len(ebnf_rules)} rules")
        p.check("expr" in ebnf_rules and "document" in ebnf_rules and "letter" in ebnf_rules, "EBNF: missing rules")
        # Every rule of the grammar JSON comes from an EBNF rule or a terminal pattern.
        terminals = set(grammar.get("terminals", {}))
        p.check(not (set(rules) - ebnf_rules - terminals), f"grammar JSON: extra rules {sorted(set(rules) - ebnf_rules - terminals)}")

        abnf = read("artifacts/grammar/selagraph.abnf")
        defs = re.findall(r"^([A-Za-z][A-Za-z0-9_-]*) =", abnf, re.M)
        p.check(len(defs) == len(set(defs)), "ABNF: duplicate rule definitions")
        defined = set(defs) | {"ALPHA", "DIGIT", "VCHAR", "WSP"}
        refs: set[str] = set()
        for line in abnf.splitlines():
            line = line.split(";", 1)[0].strip()
            if "=" not in line:
                continue
            rhs = line.split("=", 1)[1]
            rhs = re.sub(r'%[sdxb]?"[^"]*"', " ", rhs)
            rhs = re.sub(r"%x[0-9A-Fa-f.-]+", " ", rhs)
            refs |= set(re.findall(r"\b[A-Za-z][A-Za-z0-9_-]*\b", rhs))
        p.check(not (refs - defined), f"ABNF: undefined rules {sorted(refs - defined)}")


def check_guides(p: Problems) -> None:
    g7 = read("sources/g7/document.adoc")
    g7_sections = re.split(r"^== ", g7, flags=re.M)
    for heading, _persona in PERSONAS:
        section = next((s for s in g7_sections if s.startswith(heading)), None)
        p.check(section is not None, f"G7: missing persona section {heading!r}")
        if section:
            p.check("Reading path" in section, f"G7: {heading}: no Reading path")
            p.check("samples/" in section, f"G7: {heading}: no sample reference")
            p.check(re.search(r"Selagraph (Core|G|R|Extension|P1|A1)", section) is not None, f"G7: {heading}: no document reference")

    for doc_id, examples in GUIDE_EXAMPLES.items():
        guide = read(f"sources/{doc_id}/document.adoc")
        for example in examples:
            p.check(example in guide, f"{doc_id}: does not reference its example {example}")
            p.check((ROOT / example).exists(), f"{doc_id}: example missing: {example}")
            p.check(example in read("sources/g4/document.adoc"), f"G4: does not list guide example {example}")

    guide_samples = sorted(str(x.relative_to(ROOT)) for x in (ROOT / "samples/guides").glob("*.sel"))
    p.check(len(guide_samples) >= 5, "samples/guides/: expected at least 5 examples")
    all_sources = "\n".join(read(str(x.relative_to(ROOT))) for x in sorted((ROOT / "sources").glob("*/document.adoc")))
    for sample in guide_samples:
        p.check(sample in all_sources, f"{sample}: not referenced by any guide or G4")
        # Relative model imports must resolve.
        for m in re.finditer(r"\buse\s+\S+\s+from\s+\"([^\"]+)\"", read(sample)):
            target = (ROOT / sample).parent / m.group(1)
            p.check(target.exists(), f"{sample}: model import not found: {m.group(1)}")
        # SPDX license of samples is recorded by NOTICE; no header is needed in the sample text.

    # G8/G10/G11 mapping content checks.
    g8 = read("sources/g8/document.adoc")
    for needle in ["DITA", "S1000D", "What imports", "What remains XML-only", "What is lost"]:
        p.check(needle in g8, f"G8: missing {needle!r}")
    g10 = read("sources/g10/document.adoc")
    for needle in ["WCAG 2.2", "PDF/UA", "SG-IO-005", "alt", "samples/guides/accessibility-guide.sel"]:
        p.check(needle in g10, f"G10: missing {needle!r}")
    g11 = read("sources/g11/document.adoc")
    for needle in ["XLIFF 2.2", "MessageFormat 2", "locale", "transliterate", "samples/guides/localization-guide.sel"]:
        p.check(needle in g11, f"G11: missing {needle!r}")
    g9 = read("sources/g9/document.adoc")
    for needle in ["security.protected", "verify-chain", "sanitized", "samples/guides/security-guide.sel"]:
        p.check(needle in g9, f"G9: missing {needle!r}")
    g12 = read("sources/g12/document.adoc")
    for needle in [
        "mn-document-class",
        "bibdata",
        "iso-standard.section.scope",
        "math.formula",
        "include \"",
        "metanorma compile",
        "file:metanorma+selagraph",
        "loss:",
        "metanorma/metanorma#2199",
        "metanorma/metanorma#2202",
        "metanorma/mxg#127",
        "metanorma/mxg#128",
        "metanorma/mxg#129",
        "selagraph/selagraph-models#13",
        "selagraph/selagraph-models#14",
    ]:
        p.check(needle in g12, f"G12: missing {needle!r}")


def check_links(p: Problems) -> None:
    documents = [
        "README.adoc",
        "AGENTS.md",
        "ERRATA.adoc",
        "sources/policy/document.adoc",
        "sources/alignment/document.adoc",
        "sources/g7/document.adoc",
        "sources/g8/document.adoc",
        "sources/g9/document.adoc",
        "sources/g10/document.adoc",
        "sources/g11/document.adoc",
        "sources/g12/document.adoc",
        "sources/g5/document.adoc",
        "sources/r7/document.adoc",
        "sources/r1/document.adoc",
        "iana/README.adoc",
        "skills/selagraph/SKILL.md",
    ]
    patterns = [
        (r"(?:^|[^<\w/])(sources/[a-z0-9-]+/document\.adoc)", "source"),
        (r"(?:^|[^<\w/])(samples/[A-Za-z0-9_./-]+\.(?:selm|sel|yaml|csv|json|xsd|adoc))", "sample"),
        (r"(?:^|[^<\w/])(artifacts/[A-Za-z0-9_./-]+(?:\.(?:json|yaml|md|ebnf|abnf))|artifacts/grammar/|artifacts/docs/)", "artifact"),
        (r"(?:^|[^<\w/])(skills/selagraph/SKILL\.md|AGENTS\.md|ERRATA\.adoc|llms\.txt|llms-full\.txt|LICENSE-MIT|NOTICE|LICENSE)", "root file"),
        (r"(?:^|[^<\w/])(iana/[A-Za-z0-9_.-]+)", "iana"),
        (r"(?:^|[^<\w/])(samples/guides/)", "guide examples"),
    ]
    for rel in documents:
        path = ROOT / rel
        if not path.exists():
            p.add(f"missing document: {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        for pattern, label in patterns:
            for m in re.finditer(pattern, text):
                ref = m.group(1)
                if "<" in ref or "…" in ref or ref.endswith("-") or ref.endswith("."):
                    continue
                target = ROOT / ref
                if label == "source":
                    if not target.exists():
                        # A source path at the edition tag of a URL is still a document path.
                        p.add(f"{rel}: missing referenced source {ref}")
                elif label == "guide examples":
                    if not target.is_dir():
                        p.add(f"{rel}: missing referenced directory {ref}")
                elif label == "artifact" and ref.endswith("/"):
                    if not target.is_dir():
                        p.add(f"{rel}: missing referenced directory {ref}")
                else:
                    if not target.exists():
                        p.add(f"{rel}: missing referenced file {ref}")

    # R7 points at the standalone grammar artifact; G5 at the artifacts.
    p.check("artifacts/grammar/selagraph.ebnf" in read("sources/r7/document.adoc"), "R7: missing grammar artifact reference")
    p.check("artifacts/docs-index.json" in read("sources/g5/document.adoc"), "G5: missing artifacts reference")
    p.check("anthropic" not in read("AGENTS.md").lower(), "AGENTS.md: unexpected vendor reference")
    # README must link the guides, policy, alignment, IANA dossier and the
    # 2027 programme artifacts and model library.
    readme = read("README.adoc")
    for needle in ["sources/g6", "sources/g7", "sources/g8", "sources/g9", "sources/g10", "sources/g11", "sources/policy", "sources/alignment", "AGENTS.md", "llms.txt", "skills/selagraph", "iana/", "compliance-kits", "showcase", "programs", "selagraph-models"]:
        p.check(needle in readme, f"README.adoc: missing {needle}")
    # The IANA dossier must remain submission-ready but owner-gated and unsubmitted.
    record = read("iana/submission-record.yaml")
    for needle in [
        "status: not-submitted",
        "submitted: false",
        "owner_approval_required: true",
        "owner_approval:",
        "status: not-approved",
        "approved_by: null",
        "approved_date: null",
        "primary_contact: null",
        "email: null",
        "external_submissions:",
        "github-linguist",
        "nvim-treesitter",
        "helix",
        "zed",
        "standards-liaison",
        "https://www.selagraph.org/docs/documents/core-1/document.html",
        "https://www.selagraph.org/docs/documents/g5/document.html",
        "https://github.com/selagraph/selagraph-rs/releases/tag/selagraph-v0.0.22",
        "https://github.com/selagraph/selagraph-rs/releases/tag/selagraph-cli-v0.0.22",
        "docs-v1.0",
    ]:
        p.check(needle in record, f"iana/submission-record.yaml: missing {needle!r}")
    p.check("(not yet submitted" in read("iana/suffix-sel.txt"), "iana/suffix-sel.txt: registration date placeholder")
    for name in ["iana/application-selagraph.txt", "iana/suffix-sel.txt"]:
        text = read(name)
        for needle in [
            "https://www.selagraph.org/docs/documents/core-1/document.html",
            "https://www.selagraph.org/docs/documents/g5/document.html",
            "https://www.selagraph.org/docs/",
            "https://github.com/selagraph/selagraph-rs/releases/tag/selagraph-v0.0.22",
            "https://github.com/selagraph/selagraph-rs/releases/tag/selagraph-cli-v0.0.22",
            "named primary contact",
        ]:
            p.check(needle in text, f"{name}: missing {needle!r}")
    iana_readme = read("iana/README.adoc")
    for needle in ["Owner approval boundary", "Pre-submission checklist", "github-linguist/linguist", "not submitted", "0.0.22"]:
        p.check(needle in iana_readme, f"iana/README.adoc: missing {needle!r}")

    # Policy document must state the C ABI macro/function and the final
    # acyclic/SG-Ref-002 semantics; the provisional exception wording is gone.
    policy = read("sources/policy/document.adoc")
    for needle in ["SELAGRAPH_ABI_VERSION", "selagraph_abi_version", "selagraph --abi-version", "SG-Ref-002", "acyclic", "ERRATA.adoc", "docs-v1.0", "Change classes", "errata"]:
        p.check(needle in policy, f"P1 policy: missing {needle!r}")
    for stale in ["not yet emitted", "does not implement the `acyclic`", "prepared in Edition 1.0", "explicit exception"]:
        p.check(stale not in policy, f"P1 policy: stale provisional wording {stale!r}")
    for needle in ["SELAGRAPH_ABI_VERSION", "selagraph_abi_version", "ABI_VERSION"]:
        p.check(needle in read("sources/g5/document.adoc"), f"G5: missing {needle!r}")


def check_org_licenses(p: Problems, strict: bool) -> bool:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    missing = []
    for repo, expected in ORG_REPOS:
        if repo == "selagraph/docs":
            continue
        url = f"https://api.github.com/repos/{repo}"
        req = urllib.request.Request(url)
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("User-Agent", "selagraph-docs-license-gate")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        try:
            with urllib.request.urlopen(req, timeout=20) as response:
                data = json.load(response)
            license_info = data.get("license") or {}
            spdx = license_info.get("spdx_id")
            if spdx in (None, "NOASSERTION"):
                missing.append((repo, "no detected license file"))
            else:
                print(f"license ok: {repo} -> {spdx} (expected {expected})")
        except Exception as exc:  # network or auth failure: advisory
            print(f"license check skipped: {repo}: {exc}")
    for repo, reason in missing:
        print(f"license MISSING: {repo} ({reason})")
    if missing:
        print("Add a LICENSE file (and SPDX metadata) in those repositories; see NOTICE for the matrix.")
        return not strict
    return True


def check_guide_examples(p: Problems, binary: str) -> None:
    samples = sorted(str(x.relative_to(ROOT)) for x in (ROOT / "samples/guides").glob("*.sel"))
    for sample in samples:
        result = subprocess.run([binary, "check", sample], cwd=ROOT, capture_output=True, text=True)
        if result.returncode != 0:
            p.add(f"selagraph check {sample} failed: {(result.stdout + result.stderr).strip()[:300]}")


def main(argv: list[str]) -> int:
    p = Problems()
    strict_org = "--strict-org" in argv
    check_licenses(p)
    check_documents(p)
    check_artifacts(p)
    check_guides(p)
    check_links(p)

    if "--org-licenses" in argv:
        if not check_org_licenses(p, strict_org):
            p.add("org license gate: some repositories lack a license file")

    binary = os.environ.get("SELAGRAPH_BIN")
    if "--selagraph" in argv:
        binary = argv[argv.index("--selagraph") + 1]
    if binary:
        if Path(binary).exists() or subprocess.run(["which", binary], capture_output=True).returncode == 0:
            check_guide_examples(p, binary)
        else:
            p.add(f"selagraph binary not found: {binary}")

    if p.items:
        print(f"check_docs: {len(p.items)} problem(s)", file=sys.stderr)
        for item in p.items:
            print("  - " + item, file=sys.stderr)
        return 1
    print("ok: licenses, documents, artifacts, guides and links are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
