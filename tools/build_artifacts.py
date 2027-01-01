# SPDX-License-Identifier: MIT
"""Generate the machine-readable Selagraph specification artifacts.

Outputs (all relative to the repository root):
  artifacts/docs-index.json      documents, versions, sources and clause anchors
  artifacts/versions.json        edition, revision date, tags and URLs
  artifacts/diagnostics.json     the R3 diagnostics catalogue
  artifacts/diagnostics.yaml     the same catalogue in YAML
  artifacts/projection-matrix.json  the R4 projection matrix
  artifacts/selm.schema.json     JSON Schema for the JSON model-document form of .selm
  artifacts/selm.example.json    the sample model samples/models/rice.selm in that form
  artifacts/grammar/selagraph.ebnf, .abnf, .grammar.json  the R7 grammar artifact
  artifacts/docs/<id>.md         the Markdown twin of every specification document
  artifacts/README.md            the artifact catalogue
  llms.txt, llms-full.txt        the agent-readable index and full text

Usage:
  python3 tools/build_artifacts.py           write the artifacts
  python3 tools/build_artifacts.py --check   verify the checked-in artifacts
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import selm_json  # noqa: E402

EDITION = "1.0"
REVDATE = "2027-01-01"
STATUS = "published"
SITE_URL = "https://www.selagraph.org/docs/"
EDITION_URL = f"https://www.selagraph.org/docs/{EDITION}/"
SOURCE_URL = "https://github.com/selagraph/docs/blob/docs-v1.0/sources/{id}/document.adoc"
LICENSE = "CC-BY-4.0"

DOC_SUMMARIES = {
    "core-0": "The model graph: nodes, slots, edges, text as nodes, and the values and projections of the graph.",
    "core-1": "The language: lexical model, document form, declarations and values, typed and inline constructs, references, include and the expression language.",
    "core-2": "Models and evaluation: the model layer, document profile, evaluation, static checking, templates and views, validation and canonical serialization.",
    "ext-model": "Extension 1 — model import and vocabulary: model files, classes and slots, constraints, the document profile and the model registry.",
    "ext-surfaces": "Extension 2 — surfaces and data: surfaces, document surfaces, data blocks, inclusion and identity.",
    "ext-projections": "Extension 3 — projections and output: projections, materialization, output directives, JSON-LD and accessible projections.",
    "ext-templates": "Extension 4 — templates and views: typed model constructors and the default projection of a type.",
    "ext-rules": "Extension 5 — rules, derivation and validation: rules, assertions, the constraints checked and diagnostics.",
    "ext-types": "Extension 6 — types and values: values, conversions, message formatting and transliteration.",
    "ext-security": "Extension 7 — security, provenance and trust: classification, protection, chain anchors, capabilities and views.",
    "ext-annotation": "Extension 8 — annotation profiles: annotation layers, markers, entries and registries.",
    "ext-domains": "Extension 9 — domain models: the document, terminology, bibliography, quantities, governance and Cham models.",
    "ext-change": "Extension 10 — change, diff and review: semantic diff, merge, change sets and review annotations.",
    "ext-collection": "Extension 11 — collections and multi-document composition: collection manifests, members and cross-document references.",
    "ext-interchange": "Extension 12 — canonical LML profiles and interchange: the selm and primmel profiles, canonical LML and lossless round trips.",
    "r1": "R1 — syntax reference card: the sigils, keywords, type values, shorthand and media type.",
    "r2": "R2 — Rosetta: AsciiDoc, Markdown, RST and Selagraph side by side.",
    "r3": "R3 — diagnostics catalogue: every diagnostic code, meaning and fix.",
    "r4": "R4 — projection matrix: types, models, projections and targets.",
    "r5": "R5 — model library catalogue: the domain models, root classes and specs.",
    "r6": "R6 — glossary: the terms of the series and the document that defines each.",
    "r7": "R7 — grammar reference: the EBNF grammar, error recovery and the standalone grammar artifact.",
    "r8": "R8 — conformance suite: test cases, the suite layout, runner and conformance classes.",
    "g1": "G1 — coming from AsciiDoc, Markdown and RST: the shared syntax and migration walkthrough.",
    "g2": "G2 — a document in ten minutes: the running example.",
    "g3": "G3 — authoring a model in LML: classes, constraints, mappings, the document profile and .selm files.",
    "g4": "G4 — sample corpus: one sample per feature and the reference document rice.sel.",
    "g5": "G5 — the toolchain: parser artifact, formatter, validator, projector, converter, CLI, LSP, MCP, playground, file conventions and artifacts.",
    "g6": "G6 — canonical LML interchange and Primmel interoperability: the worked path through Extension 12.",
    "g7": "G7 — learning paths: guided entry points per persona (standards author, regulated documentation, knowledge model author, agent builder, migrator).",
    "g8": "G8 — coming from DITA and S1000D: construct mappings, what imports, what is lost and what remains XML-only.",
    "g9": "G9 — security guide: classification, protection, keys, views, chain anchors and the threat model.",
    "g10": "G10 — accessibility guide: accessible projections, WCAG 2.2 AA, PDF/UA and the ACR worksheet.",
    "g11": "G11 — localization guide: locale, localized values, messages, ruby, transliteration, XLIFF 2.2 and MF2.",
    "policy": "P1 — versioning, stability and change control: editions, revisions, status, stability policy, C ABI policy, errata and change requests.",
    "alignment": "A1 — standards alignment and roadmap: target ecosystems, interoperability commitments and roadmap.",
}

KIND_LABELS = {
    "core": "Core",
    "extension": "Extensions",
    "reference": "References",
    "guide": "Guides",
    "policy": "Policy and alignment",
    "alignment": "Policy and alignment",
}


# ---------------------------------------------------------------------------
# Manifest and document headers
# ---------------------------------------------------------------------------

def read_manifest() -> list[str]:
    text = (ROOT / "metanorma.yml").read_text(encoding="utf-8")
    sources = re.findall(r"^\s*-\s+(sources/[a-z0-9-]+/document\.adoc)\s*$", text, re.M)
    return sources


def parse_header(text: str) -> dict:
    lines = text.splitlines()
    header: dict = {}
    title = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("//"):
            i += 1
            continue
        if line.startswith("= ") and title is None:
            title = line[2:].strip()
            i += 1
            continue
        m = re.match(r"^:([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            header[m.group(1)] = m.group(2).strip()
            i += 1
            continue
        if line.strip() == "":
            break
        i += 1
    return {"title": title, "attrs": header}


def doc_kind(doc_id: str) -> str:
    if doc_id.startswith("core-"):
        return "core"
    if doc_id.startswith("ext-"):
        return "extension"
    if re.fullmatch(r"r\d+", doc_id):
        return "reference"
    if re.fullmatch(r"g\d+", doc_id):
        return "guide"
    if doc_id == "alignment":
        return "alignment"
    return doc_id


def slugify(title: str) -> str:
    text = title
    text = re.sub(r"pass:q\[(.*?)\]", r"\1", text)
    text = text.replace("`", "").replace("**", "").replace("*", "")
    text = re.sub(r"\[\[\[?[^\]]*\]?\]\]", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    if not text:
        text = "section"
    return text


def make_anchor(title: str, used: dict[str, int]) -> str:
    base = slugify(title)
    count = used.get(base, 0) + 1
    used[base] = count
    return base if count == 1 else f"{base}-{count}"


def extract_clauses(text: str, doc_id: str) -> list[dict]:
    clauses: list[dict] = []
    used: dict[str, int] = {}
    in_code = False
    in_table = False
    lines = text.splitlines()
    explicit_anchor: str | None = None
    for lineno, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped == "----":
            in_code = not in_code
            continue
        if in_code:
            continue
        if stripped == "|===":
            in_table = not in_table
            continue
        if in_table:
            continue
        m = re.match(r"^\[\[([A-Za-z0-9_.:-]+)\]\]$", stripped)
        if m:
            explicit_anchor = m.group(1)
            continue
        m = re.match(r"^(={2,6})\s+(.*)$", line)
        if m:
            level = len(m.group(1)) - 1
            raw_title = m.group(2).strip()
            title = clean_inline_text(raw_title)
            explicit_anchor = None
            anchor = make_anchor(title, used)
            clauses.append(
                {
                    "id": f"{doc_id}#{anchor}",
                    "anchor": anchor,
                    "title": title,
                    "level": level,
                    "line": lineno,
                }
            )
            continue
        if stripped:
            explicit_anchor = None
    return clauses


def clean_inline_text(text: str) -> str:
    text = re.sub(r"pass:q\[(.*?)\]", r"\1", text)
    text = text.replace("`", "").replace("**", "").replace("*", "")
    text = re.sub(r"\[\[\[?[^\]]*\]?\]\]", "", text)
    return text.strip()


def parse_documents() -> list[dict]:
    docs: list[dict] = []
    for source in read_manifest():
        path = ROOT / source
        text = path.read_text(encoding="utf-8")
        header = parse_header(text)
        attrs = header["attrs"]
        doc_id = Path(source).parent.name
        docs.append(
            {
                "id": doc_id,
                "docnumber": attrs.get("docnumber", doc_id),
                "title": header["title"] or attrs.get("title-main-en", doc_id),
                "title_main_en": attrs.get("title-main-en", header["title"] or doc_id),
                "kind": doc_kind(doc_id),
                "edition": attrs.get("edition"),
                "revdate": attrs.get("revdate"),
                "status": attrs.get("status"),
                "copyright_year": attrs.get("copyright-year"),
                "language": attrs.get("language", "en"),
                "license": LICENSE,
                "source": source,
                "markdown": f"artifacts/docs/{doc_id}.md",
                "site_url": f"{SITE_URL}{doc_id}/",
                "edition_url": f"{EDITION_URL}{doc_id}/",
                "source_url": SOURCE_URL.format(id=doc_id),
                "clauses": extract_clauses(text, doc_id),
            }
        )
    return docs


# ---------------------------------------------------------------------------
# AsciiDoc → Markdown twin conversion
# ---------------------------------------------------------------------------

CODE_MARK = "\x00CODE"


def inline_md(text: str) -> str:
    # Protect inline code spans (backtick runs) from the markup conversions.
    protected: list[str] = []

    def protect(match: re.Match) -> str:
        protected.append(match.group(0))
        return f"{CODE_MARK}{len(protected) - 1}\x00"

    text = re.sub(r"``+[^`]+``+|`[^`\n]+`", protect, text)

    text = re.sub(r"pass:q\[(.*?)\]", r"\1", text)
    text = re.sub(r"link:([^\s\[\]]+)\[([^\]]*)\]", lambda m: f"[{m.group(2) or m.group(1)}]({m.group(1)})", text)
    text = re.sub(r"image::([^\s\[\]]+)\[([^\]]*)\]", lambda m: f"![{m.group(2)}]({m.group(1)})", text)
    text = re.sub(r"image:([^\s\[\]]+)\[([^\]]*)\]", lambda m: f"![{m.group(2)}]({m.group(1)})", text)
    text = re.sub(r"footnote:\[([^\]]*)\]", lambda m: f" ({m.group(1)})", text)
    text = re.sub(r"<<([^,>]+)(?:,([^>]+))?>>", lambda m: f"[{m.group(2) or m.group(1).lstrip('#')}](#{m.group(1).lstrip('#')})", text)
    text = re.sub(r"\[\[\[([^,\]]+),([^\]]+)\]\]\]", lambda m: f"**{m.group(2)}**", text)
    text = re.sub(r"\[\[([A-Za-z0-9_.:-]+)\]\]", lambda m: f'<a id="{m.group(1)}"></a>', text)
    # AsciiDoc *strong* (single star) → Markdown **strong**.
    text = re.sub(r"(?<![*\w])\*([^*\s][^*\n]*?)\*(?![*\w])", r"**\1**", text)
    text = re.sub(r"\\([<*_`])", r"\1", text)

    for idx, code in enumerate(protected):
        # Escaped pipes inside table cells remain \| for Markdown.
        text = text.replace(f"{CODE_MARK}{idx}\x00", code)
    return text


def split_table_cells(line: str) -> list[str]:
    """Split an AsciiDoc table line into cell texts (unescaped `|` separates)."""
    cells: list[str] = []
    buf: list[str] = []
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if c == "\\" and i + 1 < n and line[i + 1] == "|":
            buf.append("\\|")
            i += 2
            continue
        if c == "|":
            cells.append("".join(buf))
            buf = []
            i += 1
            continue
        buf.append(c)
        i += 1
    cells.append("".join(buf))
    return cells


def parse_tables(text: str) -> list[dict]:
    """Parse AsciiDoc tables. Return [{ncols, has_header, rows, heading}]."""
    tables: list[dict] = []
    lines = text.splitlines()
    in_code = False
    pending_cols: int | None = None
    pending_header = False
    heading = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped == "----":
            in_code = not in_code
            i += 1
            continue
        if in_code:
            i += 1
            continue
        m = re.match(r"^==\s+(.*)$", line)
        if m:
            heading = clean_inline_text(m.group(1))
            i += 1
            continue
        m = re.match(r'^\[cols="([^"]*)"(?:,options="([^"]*)")?\]\s*$', stripped)
        if m:
            pending_cols = len(m.group(1).split(","))
            pending_header = "header" in (m.group(2) or "")
            i += 1
            continue
        if stripped == "[cols]" or stripped.startswith("[cols="):
            i += 1
            continue
        if stripped == "|===":
            body: list[str] = []
            i += 1
            while i < len(lines) and lines[i].strip() != "|===":
                body.append(lines[i])
                i += 1
            cells: list[str] = []
            for bline in body:
                if not bline.strip():
                    continue
                parts = split_table_cells(bline)
                if bline.lstrip().startswith("|"):
                    for part in parts[1:]:
                        cells.append(part.strip())
                else:
                    if cells:
                        first = parts[0].strip()
                        if first:
                            cells[-1] = (cells[-1] + " " + first).strip()
                        for part in parts[1:]:
                            cells.append(part.strip())
                    else:
                        for part in parts[1:]:
                            cells.append(part.strip())
            ncols = pending_cols
            if ncols is None and cells:
                ncols = len(cells)
            ncols = ncols or 1
            rows: list[list[str]] = []
            for idx in range(0, len(cells), ncols):
                chunk = cells[idx:idx + ncols]
                if len(chunk) < ncols:
                    chunk = chunk + [""] * (ncols - len(chunk))
                rows.append(chunk)
            tables.append(
                {
                    "ncols": ncols,
                    "has_header": pending_header,
                    "rows": rows,
                    "heading": heading,
                    "raw_cells": len(cells),
                }
            )
            pending_cols = None
            pending_header = False
            i += 1
            continue
        i += 1
    return tables


def markdown_twin(doc: dict, text: str) -> str:
    lines = text.splitlines()
    # Skip the document header: SPDX comment, title, attribute lines, blank.
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("//") or line.startswith("= ") or re.match(r"^:[A-Za-z0-9_-]+:", line) or not line.strip():
            i += 1
            if line.startswith("= ") and i < len(lines) and not lines[i].startswith(":"):
                # The title is the first non-attribute line after the header.
                break
            continue
        break
    # Advance past the attribute block.
    while i < len(lines) and (re.match(r"^:[A-Za-z0-9_-]+:", lines[i]) or not lines[i].strip()):
        i += 1
        if i < len(lines) and lines[i].startswith(":") :
            continue
        if i < len(lines) and not lines[i].strip():
            break

    out: list[str] = []
    out.append("<!-- SPDX-License-Identifier: CC-BY-4.0 -->")
    out.append(
        f"<!-- Source: {doc['source']} · {doc['docnumber']} · Edition {doc['edition']} · revdate {doc['revdate']} · {doc['status']} · {doc['site_url']} -->"
    )
    out.append("")
    out.append(f"# {doc['title']}")
    out.append("")
    out.append(
        f"**{doc['docnumber']}** · Edition {doc['edition']} · revdate {doc['revdate']} · status `{doc['status']}` · [specification]({doc['site_url']}) · [source](https://github.com/selagraph/docs/blob/main/{doc['source']})"
    )
    out.append("")

    in_code = False
    code_lang = "text"
    heading_anchors: dict[str, int] = {}
    pending_lang: str | None = None
    pending_table = False
    in_table = False
    table_cells: list[str] = []
    table_ncols = 1
    table_has_header = False

    def flush_table() -> None:
        nonlocal table_cells
        if not table_cells:
            return
        rows = []
        for idx in range(0, len(table_cells), table_ncols):
            chunk = table_cells[idx:idx + table_ncols]
            if len(chunk) < table_ncols:
                chunk = chunk + [""] * (table_ncols - len(chunk))
            rows.append(chunk)
        if not rows:
            table_cells = []
            return

        def md_cell(value: str) -> str:
            value = clean_inline_text_md(value)
            return value.replace("|", "\\|") if "\\|" not in value else value

        if table_has_header:
            header = rows[0]
            body_rows = rows[1:]
        else:
            header = [""] * table_ncols
            body_rows = rows
        out.append("| " + " | ".join(md_cell(c) for c in header) + " |")
        out.append("| " + " | ".join("---" for _ in header) + " |")
        for row in body_rows:
            out.append("| " + " | ".join(md_cell(c) for c in row) + " |")
        out.append("")
        table_cells = []

    def clean_inline_text_md(value: str) -> str:
        value = re.sub(r"\s+", " ", value).strip()
        # Keep escaped pipes intact; convert the inline markup of the cell.
        return inline_md(value)

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if in_code:
            if stripped == "----":
                in_code = False
                out.append("```")
                out.append("")
            else:
                out.append(line)
            i += 1
            continue
        if in_table:
            if stripped == "|===":
                in_table = False
                flush_table()
            elif stripped:
                parts = split_table_cells(line)
                if line.lstrip().startswith("|"):
                    for part in parts[1:]:
                        table_cells.append(part.strip())
                else:
                    if table_cells:
                        first = parts[0].strip()
                        if first:
                            table_cells[-1] = (table_cells[-1] + " " + first).strip()
                        for part in parts[1:]:
                            table_cells.append(part.strip())
            i += 1
            continue

        # Block attributes.
        m = re.match(r"^\[source(?:,([A-Za-z0-9_+-]+))?\]\s*$", stripped)
        if m:
            pending_lang = m.group(1) or "text"
            i += 1
            continue
        m = re.match(r'^\[cols="([^"]*)"(?:,options="([^"]*)")?\]\s*$', stripped)
        if m:
            table_ncols = len(m.group(1).split(","))
            table_has_header = "header" in (m.group(2) or "")
            pending_table = True
            i += 1
            continue
        if stripped == "[cols]" or stripped.startswith("[cols="):
            pending_table = True
            i += 1
            continue
        if stripped in ("[example]", "[bibliography]", "[NOTE]", "[quote]", "[literal]"):
            i += 1
            continue
        if stripped.startswith("[") and stripped.endswith("]") and not stripped.startswith("[["):
            # Other block attributes (roles, options).
            i += 1
            continue

        if stripped == "----":
            in_code = True
            code_lang = pending_lang or "text"
            pending_lang = None
            lang = "" if code_lang == "text" and False else code_lang
            out.append("```" + lang)
            i += 1
            continue
        if stripped == "|===":
            in_table = True
            table_cells = []
            if not pending_table:
                table_has_header = False
            pending_table = False
            i += 1
            continue

        if not stripped:
            out.append("")
            i += 1
            continue

        # Block title (.Caption).
        if re.match(r"^\.[^\s.]", line) and not line.startswith(".."):
            caption = line[1:].strip()
            out.append(f"**{inline_md(caption)}**")
            out.append("")
            i += 1
            continue

        # Heading.
        m = re.match(r"^(={2,6})\s+(.*)$", line)
        if m:
            level = len(m.group(1))
            title = m.group(2).strip()
            anchor = make_anchor(clean_inline_text(title), heading_anchors)
            out.append(f'<a id="{anchor}"></a>')
            out.append("#" * level + " " + inline_md(title))
            out.append("")
            i += 1
            continue

        # Anchor line.
        m = re.match(r"^\[\[([A-Za-z0-9_.:-]+)\]\]\s*$", stripped)
        if m:
            out.append(f'<a id="{m.group(1)}"></a>')
            out.append("")
            i += 1
            continue

        # Callout list.
        m = re.match(r"^<(\d+)>\s+(.*)$", line)
        if m:
            out.append(f"- **<{m.group(1)}>** {inline_md(m.group(2))}")
            i += 1
            continue

        # Unordered list.
        m = re.match(r"^(\s*)[*-]\s+(.*)$", line)
        if m and not stripped.startswith("---"):
            indent = m.group(1)
            out.append(f"{indent}- {inline_md(m.group(2))}")
            i += 1
            continue

        # Ordered list.
        m = re.match(r"^(\s*)(\d+)\.\s+(.*)$", line)
        if m:
            out.append(f"{m.group(1)}{m.group(2)}. {inline_md(m.group(3))}")
            i += 1
            continue

        out.append(inline_md(line))
        i += 1

    if in_table:
        flush_table()
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Artifacts: docs index, versions
# ---------------------------------------------------------------------------

def build_docs_index(docs: list[dict]) -> dict:
    return {
        "schema_version": "1.0",
        "generator": "tools/build_artifacts.py",
        "name": "selagraph-specifications",
        "edition": EDITION,
        "revdate": REVDATE,
        "status": STATUS,
        "license": LICENSE,
        "site_url": SITE_URL,
        "edition_url": EDITION_URL,
        "document_count": len(docs),
        "clause_count": sum(len(d["clauses"]) for d in docs),
        "documents": docs,
    }


def build_versions(docs: list[dict]) -> dict:
    return {
        "schema_version": "1.0",
        "generator": "tools/build_artifacts.py",
        "name": "selagraph-specifications",
        "edition": EDITION,
        "revdate": REVDATE,
        "status": STATUS,
        "license": LICENSE,
        "tags": {
            "docs": "docs-v1.0",
            "testsuite": "testsuite-v1.0",
            "models": "models-v1.0",
        },
        "urls": {
            "site": SITE_URL,
            "edition_snapshot": EDITION_URL,
            "errata_register": "https://github.com/selagraph/docs/blob/main/ERRATA.adoc",
            "source_at_edition": "https://github.com/selagraph/docs/blob/docs-v1.0/sources/{id}/document.adoc",
            "artifacts_at_edition": "https://github.com/selagraph/docs/tree/docs-v1.0/artifacts/",
            "policy": f"{SITE_URL}policy/",
        },
        "documents": [
            {
                "id": d["id"],
                "docnumber": d["docnumber"],
                "edition": d["edition"],
                "revdate": d["revdate"],
                "status": d["status"],
                "source": d["source"],
            }
            for d in docs
        ],
    }


# ---------------------------------------------------------------------------
# Artifacts: R3 diagnostics catalogue
# ---------------------------------------------------------------------------

def build_diagnostics(r3_text: str) -> dict:
    tables = parse_tables(r3_text)
    codes: list[dict] = []
    seen = set()
    for table in tables:
        if table["ncols"] != 3 or not table["rows"]:
            continue
        header = [clean_inline_text(c).strip() for c in table["rows"][0]]
        if header != ["Code", "Meaning", "Fix"]:
            continue
        for row in table["rows"][1:]:
            code = clean_inline_text(row[0]).strip()
            if not re.fullmatch(r"SG-[A-Za-z]+-\d{3}", code):
                continue
            if code in seen:
                continue
            seen.add(code)
            codes.append(
                {
                    "code": code,
                    "family": code.rsplit("-", 1)[0],
                    "meaning": " ".join(clean_inline_text(row[1]).split()),
                    "fix": " ".join(clean_inline_text(row[2]).split()),
                }
            )
    notes = {}
    if "SG-Ref-002" in seen:
        notes["SG-Ref-002"] = (
            "Requires a slot the model declares acyclic (Extension 1, Constraints); "
            "the reference engine documents the code as catalogued and not yet "
            "emitted (selagraph/selagraph-rs#134). See Selagraph P1."
        )
    return {
        "schema_version": "1.0",
        "generator": "tools/build_artifacts.py",
        "source": "sources/r3/document.adoc",
        "edition": EDITION,
        "revdate": REVDATE,
        "license": LICENSE,
        "count": len(codes),
        "codes": codes,
        "notes": notes,
    }


# ---------------------------------------------------------------------------
# Artifacts: R4 projection matrix
# ---------------------------------------------------------------------------

def build_projection_matrix(r4_text: str) -> dict:
    tables = parse_tables(r4_text)
    rows: list[dict] = []
    for table in tables:
        if table["ncols"] != 4 or not table["rows"]:
            continue
        header = [clean_inline_text(c).strip() for c in table["rows"][0]]
        if header[:2] != ["Type", "Model"]:
            continue
        for row in table["rows"][1:]:
            cells = [" ".join(clean_inline_text(c).split()) for c in row]
            if not cells[0]:
                continue
            rows.append(
                {
                    "category": table["heading"],
                    "type": cells[0],
                    "model": None if cells[1] in ("—", "-", "") else cells[1],
                    "projection": cells[2],
                    "target": None if cells[3] in ("—", "-", "") else cells[3],
                }
            )
    return {
        "schema_version": "1.0",
        "generator": "tools/build_artifacts.py",
        "source": "sources/r4/document.adoc",
        "edition": EDITION,
        "revdate": REVDATE,
        "license": LICENSE,
        "count": len(rows),
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Artifacts: JSON Schema for the .selm model document
# ---------------------------------------------------------------------------

def build_selm_schema() -> dict:
    nullable_string = {"type": ["string", "null"]}
    annotation = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "enum": ["since", "deprecated"]},
            "version": nullable_string,
            "replacement": nullable_string,
        },
        "required": ["name"],
        "additionalProperties": False,
    }
    meta = {
        "type": "object",
        "properties": {
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
        },
        "additionalProperties": False,
    }
    constraints = {
        "type": "object",
        "properties": {
            "type": {"type": "string"},
            "cardinality": {"type": ["string", "number", "null"]},
            "pattern": {"type": "string"},
            "default": {},
            "values": {"type": "array"},
            "acyclic": {},
            "minimum": {"type": "number"},
            "maximum": {"type": "number"},
            "exclusive-minimum": {"type": "number"},
            "exclusive-maximum": {"type": "number"},
            "multiple-of": {"type": "number"},
            "min-length": {"type": "integer"},
            "max-length": {"type": "integer"},
            "min-items": {"type": "integer"},
            "max-items": {"type": "integer"},
            "constant": {},
        },
        "additionalProperties": True,
    }
    slot = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "type": nullable_string,
            "cardinality": {"type": ["string", "number", "null"]},
            "collection": {"type": "boolean"},
            "derived": {"type": "boolean"},
            "derivation": {"type": "string"},
            "constraints": {"$ref": "#/$defs/constraints"},
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
        },
        "required": ["name"],
        "additionalProperties": False,
    }
    mapping = {
        "type": "object",
        "properties": {
            "format": nullable_string,
            "name": nullable_string,
            "pairs": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "wire": {"type": "string"},
                        "slot": {"type": "string"},
                    },
                    "required": ["wire", "slot"],
                    "additionalProperties": False,
                },
            },
        },
        "additionalProperties": False,
    }
    instance = {
        "type": "object",
        "properties": {
            "name": {"type": "string"},
            "slots": {"type": "object"},
        },
        "required": ["name"],
        "additionalProperties": False,
    }
    class_def = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "parent": nullable_string,
            "abstract": {"type": "boolean"},
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
            "slots": {"type": "array", "items": {"$ref": "#/$defs/slot"}},
            "mappings": {"type": "array", "items": {"$ref": "#/$defs/mapping"}},
            "instances": {"type": "array", "items": {"$ref": "#/$defs/instance"}},
        },
        "required": ["name"],
        "additionalProperties": False,
    }
    enum_def = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "values": {"type": "array", "items": {"type": "string"}},
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
        },
        "required": ["name", "values"],
        "additionalProperties": False,
    }
    namespace = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "uri": nullable_string,
            "prefix": nullable_string,
        },
        "required": ["name"],
        "additionalProperties": False,
    }
    model_def = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "version": nullable_string,
            "namespace": {"anyOf": [{"$ref": "#/$defs/namespace"}, {"type": "null"}]},
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
            "classes": {"type": "array", "items": {"$ref": "#/$defs/class"}},
            "enums": {"type": "array", "items": {"$ref": "#/$defs/enum"}},
            "mappings": {"type": "array", "items": {"$ref": "#/$defs/mapping"}},
            "instances": {"type": "array", "items": {"$ref": "#/$defs/instance"}},
        },
        "required": ["name"],
        "additionalProperties": False,
    }
    region = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "title": {"type": "object", "additionalProperties": {"type": ["string", "array", "object", "null"]}},
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
        },
        "required": ["name"],
        "additionalProperties": False,
    }
    content_model = {
        "type": "object",
        "properties": {
            "requires": {"type": "array", "items": {"type": "string"}},
            "allows": {"type": "array", "items": {"type": "string"}},
            "title": {"type": ["string", "object", "null"]},
        },
        "additionalProperties": True,
    }
    profile_class = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "parent": nullable_string,
            "abstract": {"type": "boolean"},
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
            "role": nullable_string,
            "content": {"$ref": "#/$defs/content_model"},
            "acyclic": {"type": "array", "items": {"type": "string"}},
            "kind": {},
            "nature": {},
            "layer": {},
            "attributes": {},
            "extra": {"type": "object"},
        },
        "required": ["name"],
        "additionalProperties": True,
    }
    profile = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
            "classes": {"type": "array", "items": {"$ref": "#/$defs/profile_class"}},
            "projections": {"type": "array", "items": {"type": "object"}},
            "functions": {"type": "array", "items": {"type": "object"}},
            "templates": {"type": "array", "items": {"type": "object"}},
            "views": {"type": "array", "items": {"type": "object"}},
            "assertions": {"type": "array", "items": {"type": "object"}},
            "surfaces": {"type": "array", "items": {"type": "object"}},
            "config": {"type": "object"},
            "meta": {"type": "object"},
            "shorthands": {"type": "object"},
        },
        "required": ["name"],
        "additionalProperties": False,
    }
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "https://www.selagraph.org/schemas/selm.schema.json",
        "title": "Selagraph model document (.selm)",
        "description": (
            "JSON Schema for the JSON model-document form of a Selagraph model file "
            "(.selm): the LML part (namespaces, models, classes, slots, enums, "
            "mappings, instances) and the Selagraph model extension (regions, "
            "profile blocks, documentation and annotations). The converter "
            "tools/selm_json.py produces this JSON form from a .selm file."
        ),
        "type": "object",
        "properties": {
            "lml": {
                "anyOf": [
                    {"type": "string", "const": "1.0"},
                    {"type": "null"},
                ]
            },
            "namespaces": {"type": "array", "items": {"$ref": "#/$defs/namespace"}},
            "models": {"type": "array", "items": {"$ref": "#/$defs/model"}},
            "regions": {"type": "array", "items": {"$ref": "#/$defs/region"}},
            "profiles": {"type": "array", "items": {"$ref": "#/$defs/profile"}},
            "documentation": {"type": "array", "items": {"type": "string"}},
            "annotations": {"type": "array", "items": {"$ref": "#/$defs/annotation"}},
        },
        "required": ["lml", "namespaces", "models", "regions", "profiles"],
        "additionalProperties": False,
        "$defs": {
            "annotation": annotation,
            "constraints": constraints,
            "slot": slot,
            "mapping": mapping,
            "instance": instance,
            "class": class_def,
            "enum": enum_def,
            "namespace": namespace,
            "model": model_def,
            "region": region,
            "content_model": content_model,
            "profile_class": profile_class,
            "profile": profile,
        },
    }


def build_selm_example() -> dict:
    text = (ROOT / "samples/models/rice.selm").read_text(encoding="utf-8")
    return selm_json.selm_to_json(text)


# ---------------------------------------------------------------------------
# Artifacts: standalone grammar (EBNF, ABNF, tree-sitter-shaped JSON)
# ---------------------------------------------------------------------------

TERMINAL_DESCRIPTIONS = {
    "NEWLINE": "A line ending: CR? LF (R7, Characters and lines).",
    "CR": "A carriage return.",
    "LF": "A line feed.",
    "EOF": "The end of the input.",
    "IDENT": "An identifier: one or more letters, digits, '_' or '-' (R7, Names and identifiers).",
    "INT": "An integer index: one or more digits.",
    "HEX": "A hexadecimal digit.",
    "NUMBER_UNIT": "A unit suffix of a quantity (R7, Literals).",
}
ABSTRACT_DESCRIPTIONS = {
    "abstract": "Resolved by the lexical layer of R7 (R7, Lexical model).",
    "non-ASCII-letter": "A non-ASCII letter (R7, Names and identifiers).",
    "text": "A text run (R7, Characters and lines).",
    "characters": "The characters of a line (R7, Characters and lines).",
    "cell": "A table cell (R7, The document).",
    "paragraph": "A paragraph (R7, The document).",
    "verbatim": "A verbatim block (R7, The document).",
    "phrase": "A phrase value (R7, Declarations and values).",
    "step": "A pipeline step (R7, Expressions).",
    "slot": "A slot name of an inline construct (R7, Inline constructs and references).",
    "inline-text": "Inline text (R7, Inline constructs and references).",
    "indented-line": "An indented line of a text block (R7, Declarations and values).",
    "pattern": "A match pattern (R7, Expressions).",
    "code-content": "The content of a code fence (R7, The document).",
}
ABSTRACT_TERMINALS = set(ABSTRACT_DESCRIPTIONS) - {"abstract"}
ABNF_EXTRA_RULES = {
    "NEWLINE": "[%x0D] %x0A",
    "CR": "%x0D",
    "LF": "%x0A",
    "EOF": "%x00",
    "IDENT": "1*(ALPHA / DIGIT / \"_\" / \"-\")",
    "INT": "1*DIGIT",
    "HEX": "1*(DIGIT / %x41-46 / %x61-66)",
    "NUMBER_UNIT": "1*VCHAR",
    "non-ASCII-letter": "%x80-D7FF / %xE000-10FFFF",
    "text": "1*char",
    "characters": "*char",
    "cell": "*char",
    "paragraph": "*char",
    "verbatim": "*char",
    "phrase": "*char",
    "step": "1*char",
    "slot": "name",
    "inline-text": "*char",
    "indented-line": "1*WSP *char",
    "pattern": "1*char",
    "code-content": "*char",
}
TS_TERMINAL_PATTERNS = {
    "NEWLINE": r"\r?\n",
    "CR": r"\r",
    "LF": r"\n",
    "EOF": r"\z",
    "IDENT": r"[A-Za-z0-9_-]+",
    "INT": r"[0-9]+",
    "HEX": r"[0-9A-Fa-f]",
    "NUMBER_UNIT": r"[^\s]+",
    "char": r"[\s\S]",
    "non-ASCII-letter": r"[\u0080-\uFFFF]",
    "text": r"[\s\S]+",
    "characters": r"[\s\S]*",
    "cell": r"[\s\S]*",
    "paragraph": r"[\s\S]*",
    "verbatim": r"[\s\S]*",
    "phrase": r"[\s\S]*",
    "step": r"[\s\S]+",
    "slot": r"[A-Za-z_][A-Za-z0-9_.-]*",
    "inline-text": r"[\s\S]*",
    "indented-line": r"[ \t][\s\S]*",
    "pattern": r"[\s\S]+",
    "code-content": r"[\s\S]*",
}


class EbnfError(Exception):
    pass


def tokenize_ebnf(rhs: str) -> list[tuple[str, str]]:
    tokens: list[tuple[str, str]] = []
    i = 0
    n = len(rhs)
    while i < n:
        c = rhs[i]
        if c.isspace():
            i += 1
            continue
        if c in "\"'":
            quote = c
            j = i + 1
            buf = []
            while j < n and rhs[j] != quote:
                if quote == '"' and rhs[j] == "\\" and j + 1 < n:
                    nxt = rhs[j + 1]
                    buf.append({"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\"}.get(nxt, nxt))
                    j += 2
                else:
                    buf.append(rhs[j])
                    j += 1
            if j >= n:
                raise EbnfError(f"unterminated string in {rhs!r}")
            tokens.append(("STRING", "".join(buf)))
            i = j + 1
            continue
        if rhs.startswith("...", i):
            tokens.append(("ELLIPSIS", "..."))
            i += 3
            continue
        if rhs.startswith("..", i):
            tokens.append(("RANGE", ".."))
            i += 2
            continue
        if c in "|?*+()[]":
            tokens.append(("PUNCT", c))
            i += 1
            continue
        m = re.match(r"[A-Za-z_][A-Za-z0-9_-]*", rhs[i:])
        if m:
            tokens.append(("IDENT", m.group(0)))
            i += m.end()
            continue
        raise EbnfError(f"unexpected character {c!r} in {rhs!r}")
    return tokens


class EbnfParser:
    def __init__(self, tokens: list[tuple[str, str]]):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else (None, None)

    def next(self):
        tok = self.peek()
        self.pos += 1
        return tok

    def parse(self):
        node = self.parse_alt()
        if self.pos != len(self.tokens):
            raise EbnfError(f"trailing tokens: {self.tokens[self.pos:]}")
        return node

    def parse_alt(self):
        items = [self.parse_seq()]
        while self.peek() == ("PUNCT", "|"):
            self.next()
            items.append(self.parse_seq())
        if len(items) == 1:
            return items[0]
        return {"kind": "alt", "items": items}

    def parse_seq(self):
        items = []
        while True:
            kind, value = self.peek()
            if kind is None or (kind == "PUNCT" and value in ("|", ")", "]")):
                break
            items.append(self.parse_postfix())
        if not items:
            return {"kind": "seq", "items": []}
        if len(items) == 1:
            return items[0]
        return {"kind": "seq", "items": items}

    def parse_postfix(self):
        node = self.parse_atom()
        kind, value = self.peek()
        if kind == "PUNCT" and value in ("?", "*", "+"):
            self.next()
            node = {"kind": {"?": "opt", "*": "star", "+": "plus"}[value], "item": node}
        return node

    def parse_atom(self):
        kind, value = self.next()
        if kind == "STRING":
            if self.peek() == ("RANGE", ".."):
                self.next()
                kind2, value2 = self.next()
                if kind2 != "STRING":
                    raise EbnfError("range endpoint is not a string")
                return {"kind": "range", "low": value, "high": value2}
            return {"kind": "lit", "value": value}
        if kind == "IDENT":
            return {"kind": "ref", "name": value}
        if kind == "ELLIPSIS":
            return {"kind": "ellipsis"}
        if kind == "PUNCT" and value == "(":
            node = self.parse_alt()
            if self.next() != ("PUNCT", ")"):
                raise EbnfError("expected )")
            return node
        if kind == "PUNCT" and value == "[":
            node = self.parse_alt()
            if self.next() != ("PUNCT", "]"):
                raise EbnfError("expected ]")
            return {"kind": "opt", "item": node}
        raise EbnfError(f"unexpected token {kind} {value!r}")


def extract_rule_blocks(r7_text: str) -> list[tuple[str, str]]:
    """Extract the EBNF productions from the [source,text] grammar blocks of R7.

    A production begins with a rule name (a terminal class in upper case, a
    nonterminal in lower case) and `=`, and ends with `;`. A block whose only
    production is the notation example `name = expression ;` is skipped.
    """
    blocks = re.findall(r"\[source,text\]\n----\n(.*?)\n----", r7_text, re.S)
    rules: list[tuple[str, str]] = []
    for block in blocks:
        block_rules: list[tuple[str, str]] = []
        cur_name = None
        cur = ""
        for line in block.splitlines():
            m = re.match(r"^([A-Za-z][A-Za-z0-9_-]*)\s*=\s*(.*)$", line)
            if m:
                if cur_name is not None:
                    raise SystemExit(f"unterminated grammar rule {cur_name}")
                cur_name = m.group(1)
                cur = m.group(2)
            elif cur_name is not None:
                cur += " " + line.strip()
            else:
                if not line.strip():
                    continue
                # Not a grammar block.
                cur_name = None
                cur = ""
                block_rules = []
                break
            if cur.rstrip().endswith(";"):
                rhs = " ".join(cur.rstrip()[:-1].split())
                block_rules.append((cur_name, rhs))
                cur_name = None
                cur = ""
        if cur_name is not None:
            raise SystemExit(f"unterminated grammar rule {cur_name}")
        if len(block_rules) == 1 and block_rules[0] == ("name", "expression"):
            continue
        rules.extend(block_rules)
    return rules


def grammar_ast(r7_text: str) -> tuple[dict[str, dict], list[str]]:
    """Return {rule: ast} and the rule order; later definitions win."""
    rules: dict[str, dict] = {}
    order: list[str] = []
    for name, rhs in extract_rule_blocks(r7_text):
        if name == "char" and "UNICODE scalar" in rhs:
            ast = {"kind": "prose", "text": "any UNICODE scalar value except NEWLINE"}
        else:
            try:
                ast = EbnfParser(tokenize_ebnf(rhs)).parse()
            except EbnfError as exc:
                raise SystemExit(f"grammar rule {name}: {exc}")
        if name in rules:
            order.remove(name)
        rules[name] = ast
        order.append(name)
    return rules, order


EBNF_PREC = {
    "alt": 1,
    "seq": 2,
    "opt": 3,
    "star": 3,
    "plus": 3,
    "lit": 4,
    "range": 4,
    "ref": 4,
    "ellipsis": 4,
    "prose": 4,
}


def ebnf_render(node: dict, parent_prec: int = 0) -> str:
    kind = node["kind"]
    if kind == "seq":
        text = " ".join(ebnf_render(x, 2) for x in node["items"])
    elif kind == "alt":
        text = " | ".join(ebnf_render(x, 1) for x in node["items"])
    elif kind == "opt":
        text = "[" + ebnf_render(node["item"], 0) + "]"
    elif kind == "star":
        text = ebnf_render(node["item"], 3) + "*"
    elif kind == "plus":
        text = ebnf_render(node["item"], 3) + "+"
    elif kind == "lit":
        value = node["value"].replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t")
        text = f'"{value}"'
    elif kind == "range":
        text = f'"{node["low"]}".."{node["high"]}"'
    elif kind == "ref":
        text = node["name"]
    elif kind == "ellipsis":
        text = "..."
    elif kind == "prose":
        text = node["text"]
    else:
        raise EbnfError(f"unknown AST node {kind}")
    if EBNF_PREC[kind] < parent_prec:
        return "(" + text + ")"
    return text


def abnf_literal(value: str) -> str:
    parts: list[str] = []
    run = ""
    for ch in value:
        code = ord(ch)
        if 0x20 <= code <= 0x7E and ch not in '"\\':
            run += ch
        else:
            if run:
                parts.append('%s"' + run + '"')
                run = ""
            parts.append(f"%x{code:02X}")
    if run:
        parts.append('%s"' + run + '"')
    return " ".join(parts) if parts else '""'


ABNF_PREC = {"alt": 1, "seq": 2, "opt": 3, "star": 3, "plus": 3,
             "lit": 4, "range": 4, "ref": 4, "ellipsis": 4, "prose": 4}
ABNF_CHAR_CLASS = "%x00-09 / %x0B-0C / %x0E-10FFFF"


def abnf_render(node: dict, parent_prec: int = 0) -> str:
    kind = node["kind"]
    if kind == "seq":
        text = " ".join(abnf_render(x, 2) for x in node["items"])
    elif kind == "alt":
        text = " / ".join(abnf_render(x, 1) for x in node["items"])
    elif kind == "opt":
        text = "[" + abnf_render(node["item"], 0) + "]"
    elif kind == "star":
        text = "*" + abnf_render(node["item"], 3)
    elif kind == "plus":
        text = "1*" + abnf_render(node["item"], 3)
    elif kind == "lit":
        text = abnf_literal(node["value"])
    elif kind == "range":
        low, high = ord(node["low"]), ord(node["high"])
        text = f"%x{low:02X}-{high:02X}"
    elif kind == "ref":
        text = node["name"]
    elif kind == "ellipsis":
        text = "code-content"
    elif kind == "prose":
        text = "char"
    else:
        raise EbnfError(f"unknown AST node {kind}")
    if ABNF_PREC[kind] < parent_prec:
        return "(" + text + ")"
    return text


def ts_render(node: dict) -> dict:
    kind = node["kind"]
    if kind == "seq":
        if len(node["items"]) == 1:
            return ts_render(node["items"][0])
        return {"type": "SEQ", "members": [ts_render(x) for x in node["items"]]}
    if kind == "alt":
        return {"type": "CHOICE", "members": [ts_render(x) for x in node["items"]]}
    if kind == "opt":
        return {"type": "CHOICE", "members": [ts_render(node["item"]), {"type": "BLANK"}]}
    if kind == "star":
        return {"type": "REPEAT", "content": ts_render(node["item"])}
    if kind == "plus":
        return {"type": "REPEAT1", "content": ts_render(node["item"])}
    if kind == "lit":
        return {"type": "STRING", "value": node["value"]}
    if kind == "range":
        low, high = node["low"], node["high"]
        return {"type": "PATTERN", "value": f"[{low}-{high}]"}
    if kind == "ref":
        return {"type": "SYMBOL", "name": node["name"]}
    if kind == "ellipsis":
        return {"type": "PATTERN", "value": TS_TERMINAL_PATTERNS["code-content"]}
    if kind == "prose":
        return {"type": "PATTERN", "value": TS_TERMINAL_PATTERNS["char"]}
    raise EbnfError(f"unknown AST node {kind}")


def build_grammar(r7_text: str) -> dict[str, str]:
    rules, order = grammar_ast(r7_text)
    header = (
        "; Selagraph grammar (standalone artifact)\n"
        f"; Extracted from Selagraph R7, Grammar reference, Edition {EDITION}, rev. {REVDATE}\n"
        "; Generated by tools/build_artifacts.py; R7 governs where this artifact and R7 differ.\n"
    )
    ebnf_lines = [header, ""]
    for name in order:
        ebnf_lines.append(f"{name} = {ebnf_render(rules[name])} ;")
    ebnf_lines.append("")
    ebnf = "\n".join(ebnf_lines)

    abnf_header = (
        "; Selagraph grammar in ABNF (RFC 5234; RFC 7405 case-sensitive literals)\n"
        f"; Extracted from Selagraph R7, Edition {EDITION}, rev. {REVDATE}. R7 governs.\n"
        "; The grammar is over Unicode scalar values. Terminals and abstract\n"
        "; nonterminals are listed in the header of selagraph.grammar.json; those\n"
        "; marked abstract are resolved by the lexical layer of R7.\n"
    )
    abnf_lines = [abnf_header, ""]
    for name in order:
        if name == "char" and rules[name]["kind"] == "prose":
            expr = ABNF_CHAR_CLASS
        else:
            expr = abnf_render(rules[name])
        abnf_lines.append(f"{name} = {expr}")
        abnf_lines.append("")
    abnf_lines.append("; Terminals and abstract nonterminals")
    for name in sorted(ABNF_EXTRA_RULES):
        if name in rules:
            continue
        abnf_lines.append(f"{name} = {ABNF_EXTRA_RULES[name]}")
    abnf_lines.append("")
    abnf = "\n".join(abnf_lines)

    ts_rules: dict[str, dict] = {}
    for name in order:
        ts_rules[name] = ts_render(rules[name])
    for name, pattern in sorted(TS_TERMINAL_PATTERNS.items()):
        if name in ts_rules:
            continue
        ts_rules[name] = {"type": "PATTERN", "value": pattern}
    grammar_json = {
        "$schema": "https://tree-sitter.github.io/tree-sitter/assets/schemas/grammar.schema.json",
        "name": "selagraph",
        "word": "name",
        "edition": EDITION,
        "revdate": REVDATE,
        "source": "sources/r7/document.adoc",
        "rules": ts_rules,
        "terminals": {
            name: {
                "pattern": TS_TERMINAL_PATTERNS[name],
                "description": TERMINAL_DESCRIPTIONS.get(name) or ABSTRACT_DESCRIPTIONS.get(name, "Abstract terminal resolved by the lexical layer of R7."),
                "abstract": name in ABSTRACT_TERMINALS,
            }
            for name in sorted(TS_TERMINAL_PATTERNS)
        },
        "abstract_terminals": {
            name: ABSTRACT_DESCRIPTIONS[name]
            for name in sorted(ABSTRACT_DESCRIPTIONS)
            if name != "abstract"
        },
    }
    return {
        "artifacts/grammar/selagraph.ebnf": ebnf,
        "artifacts/grammar/selagraph.abnf": abnf,
        "artifacts/grammar/selagraph.grammar.json": json.dumps(grammar_json, indent=2, ensure_ascii=False) + "\n",
    }


# ---------------------------------------------------------------------------
# llms.txt and llms-full.txt
# ---------------------------------------------------------------------------

def build_llms(docs: list[dict], markdowns: dict[str, str]) -> dict[str, str]:
    by_kind: dict[str, list[dict]] = {}
    for doc in docs:
        by_kind.setdefault(doc["kind"], []).append(doc)
    lines = [
        "# Selagraph specifications",
        "",
        "> Selagraph is a model graph authoring language. A Selagraph document is a programmable model graph whose nodes are typed model instances; the text is a surface over the graph and every output is a projection of the graph.",
        "",
        f"Edition {EDITION}, revision {REVDATE}, status {STATUS}. License: CC-BY-4.0 (prose, samples, schemas); MIT (scripts).",
        "",
    ]
    sections = [
        ("Core", ["core"]),
        ("Extensions", ["extension"]),
        ("References", ["reference"]),
        ("Guides", ["guide"]),
        ("Policy and alignment", ["policy", "alignment"]),
    ]
    for label, kinds in sections:
        group = [doc for kind in kinds for doc in by_kind.get(kind, [])]
        if not group:
            continue
        lines.append(f"## {label}")
        lines.append("")
        for doc in group:
            summary = DOC_SUMMARIES.get(doc["id"], "")
            lines.append(f"- [{doc['title']}]({doc['markdown']}): {summary}")
        lines.append("")
    lines.extend(
        [
            "## Machine-readable artifacts",
            "",
            "- [Diagnostics catalogue](artifacts/diagnostics.json): every diagnostic code, family, meaning and fix (R3).",
            "- [Diagnostics catalogue (YAML)](artifacts/diagnostics.yaml): the same catalogue in YAML.",
            "- [Projection matrix](artifacts/projection-matrix.json): the R4 type, model, projection and target rows.",
            "- [Docs index](artifacts/docs-index.json): documents, editions, clause anchors and Markdown twins.",
            "- [Versions](artifacts/versions.json): the edition, revision date, tags and versioned URLs.",
            "- [SELM JSON Schema](artifacts/selm.schema.json): JSON Schema (draft 2020-12) for the JSON model-document form of a .selm file.",
            "- [SELM example](artifacts/selm.example.json): samples/models/rice.selm in that form.",
            "- [Grammar (EBNF)](artifacts/grammar/selagraph.ebnf), [grammar (ABNF)](artifacts/grammar/selagraph.abnf) and [grammar (tree-sitter-shaped JSON)](artifacts/grammar/selagraph.grammar.json).",
            "- [Agent instructions](AGENTS.md) and the [Selagraph agent skill](skills/selagraph/SKILL.md).",
            "- [Full text](llms-full.txt): the full text of the series in Markdown.",
            "",
            "## Errata and policy",
            "",
            "- [Errata register](ERRATA.adoc)",
            "- [Versioning, stability and change control](sources/policy/document.adoc)",
            "- [Standards alignment and roadmap](sources/alignment/document.adoc)",
            "- [IANA media type dossier](iana/README.adoc)",
            "",
        ]
    )
    llms = "\n".join(lines)

    full_parts = [
        "# Selagraph specifications — full text",
        "",
        f"Edition {EDITION}, revision {REVDATE}, status {STATUS}. License: CC-BY-4.0.",
        "",
    ]
    for doc in docs:
        full_parts.append("---")
        full_parts.append("")
        full_parts.append(markdowns[doc["id"]].rstrip())
        full_parts.append("")
    full = "\n".join(full_parts) + "\n"
    return {"llms.txt": llms, "llms-full.txt": full}


# ---------------------------------------------------------------------------
# artifacts/README.md
# ---------------------------------------------------------------------------

def build_artifacts_readme(docs: list[dict]) -> str:
    lines = [
        "<!-- SPDX-License-Identifier: CC-BY-4.0 -->",
        "# Selagraph specification artifacts",
        "",
        f"Edition {EDITION}, revision {REVDATE}, status {STATUS}.",
        "Generated by `tools/build_artifacts.py` from the specification sources; do not edit by hand.",
        "Run `python3 tools/build_artifacts.py --check` to verify the checked-in artifacts match the sources.",
        "",
        "| File | Content |",
        "|---|---|",
        "| `docs-index.json` | the documents, editions, sources, Markdown twins and clause anchors |",
        "| `versions.json` | the edition, revision date, tags and versioned URLs |",
        "| `diagnostics.json` / `diagnostics.yaml` | the R3 diagnostics catalogue (code, family, meaning, fix) |",
        "| `projection-matrix.json` | the R4 projection matrix rows |",
        "| `selm.schema.json` | JSON Schema (draft 2020-12) for the JSON model-document form of a `.selm` file |",
        "| `selm.example.json` | `samples/models/rice.selm` in that form |",
        "| `grammar/selagraph.ebnf` | the standalone EBNF grammar of R7 |",
        "| `grammar/selagraph.abnf` | the same grammar in ABNF (RFC 5234 / RFC 7405) |",
        "| `grammar/selagraph.grammar.json` | the grammar as a tree-sitter shaped JSON grammar |",
        f"| `docs/<id>.md` | the Markdown twin of each of the {len(docs)} specification documents |",
        "",
        "Also generated at the repository root: `llms.txt` (the agent-readable index) and",
        "`llms-full.txt` (the full text of the series in Markdown).",
        "",
        "## Document ids",
        "",
        "| Id | Document | Edition | Revdate | Status |",
        "|---|---|---|---|---|",
    ]
    for doc in docs:
        lines.append(
            f"| `{doc['id']}` | {doc['docnumber']}: {doc['title']} | {doc['edition']} | {doc['revdate']} | {doc['status']} |"
        )
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def build_all() -> dict[str, str]:
    manifest = read_manifest()
    docs = parse_documents()
    sources: dict[str, str] = {}
    for doc in docs:
        sources[doc["id"]] = (ROOT / doc["source"]).read_text(encoding="utf-8")

    outputs: dict[str, str] = {}
    index = build_docs_index(docs)
    outputs["artifacts/docs-index.json"] = json.dumps(index, indent=2, ensure_ascii=False) + "\n"
    outputs["artifacts/versions.json"] = json.dumps(build_versions(docs), indent=2, ensure_ascii=False) + "\n"

    diagnostics = build_diagnostics(sources["r3"])
    outputs["artifacts/diagnostics.json"] = json.dumps(diagnostics, indent=2, ensure_ascii=False) + "\n"
    try:
        import yaml  # type: ignore
    except ImportError as exc:  # pragma: no cover
        raise SystemExit(
            "PyYAML is required to generate artifacts/diagnostics.yaml; "
            "install tools/requirements.txt"
        ) from exc
    yaml_text = yaml.safe_dump(
        diagnostics,
        sort_keys=False,
        allow_unicode=True,
        default_flow_style=False,
        width=1000,
    )
    outputs["artifacts/diagnostics.yaml"] = yaml_text

    outputs["artifacts/projection-matrix.json"] = (
        json.dumps(build_projection_matrix(sources["r4"]), indent=2, ensure_ascii=False) + "\n"
    )
    outputs["artifacts/selm.schema.json"] = json.dumps(build_selm_schema(), indent=2, ensure_ascii=False) + "\n"
    outputs["artifacts/selm.example.json"] = json.dumps(build_selm_example(), indent=2, ensure_ascii=False) + "\n"

    outputs.update(build_grammar(sources["r7"]))

    markdowns: dict[str, str] = {}
    for doc in docs:
        md = markdown_twin(doc, sources[doc["id"]])
        markdowns[doc["id"]] = md
        outputs[f"artifacts/docs/{doc['id']}.md"] = md

    outputs.update(build_llms(docs, markdowns))
    outputs["artifacts/README.md"] = build_artifacts_readme(docs)
    return outputs


def main(argv: list[str]) -> int:
    check = "--check" in argv
    outputs = build_all()
    if check:
        problems = []
        for rel, content in outputs.items():
            path = ROOT / rel
            if not path.exists():
                problems.append(f"missing: {rel}")
            elif path.read_text(encoding="utf-8") != content:
                problems.append(f"out of date: {rel}")
        if problems:
            print("artifacts are out of date; run python3 tools/build_artifacts.py", file=sys.stderr)
            for problem in problems:
                print("  " + problem, file=sys.stderr)
            return 1
        # Every file under artifacts/ should be generated.
        generated = set(outputs)
        for path in sorted((ROOT / "artifacts").rglob("*")):
            if path.is_file():
                rel = str(path.relative_to(ROOT))
                if rel not in generated:
                    print(f"unexpected file under artifacts/: {rel}", file=sys.stderr)
                    return 1
        for rel in ("llms.txt", "llms-full.txt"):
            if not (ROOT / rel).exists():
                print(f"missing: {rel}", file=sys.stderr)
                return 1
        print(f"ok: {len(outputs)} artifacts match the sources")
        return 0
    written = 0
    for rel, content in outputs.items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written += 1
    print(f"wrote {written} artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
