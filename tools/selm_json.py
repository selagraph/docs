# SPDX-License-Identifier: MIT
"""Parse a Selagraph model file (.selm) into its JSON model-document form.

The JSON form is the structural view of a .selm file used by the
machine-readable artifacts: namespaces, models, classes and slots, enums,
mappings, instances, regions and the document profile. It is validated by
artifacts/selm.schema.json.

The parser is deliberately small and tolerant: it reads the LML declarations
and the Selagraph model extension documented in Extension 1 and G3, and skips
a construct it does not interpret instead of failing the whole file. The
normative grammar of the LML part is LutaML LML; this converter is a tooling
aid for the artifacts, not a second parser for the language.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass
class Token:
    kind: str  # IDENT, STRING, REGEX, NUMBER, CARD, PUNCT, DOC, ANN
    value: object
    line: int


IDENT_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_.\-]*")
NUMBER_RE = re.compile(r"-?\d+(?:\.\d+)?")
CARD_RE = re.compile(r"\d+\.\.[0-9n*]+")
ANN_RE = re.compile(r"^@([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$")
PUNCT = "{}[](),:<>=@"


def _tokenize_line(line: str, lineno: int) -> list[Token]:
    out: list[Token] = []
    i = 0
    n = len(line)
    last_ident = ""
    while i < n:
        c = line[i]
        if c in " \t\r":
            i += 1
            continue
        if c == "/" and i + 1 < n and line[i + 1] == "/":
            break
        if c == '"':
            j = i + 1
            buf = []
            while j < n and line[j] != '"':
                if line[j] == "\\" and j + 1 < n:
                    nxt = line[j + 1]
                    buf.append({"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\"}.get(nxt, nxt))
                    j += 2
                else:
                    buf.append(line[j])
                    j += 1
            out.append(Token("STRING", "".join(buf), lineno))
            i = j + 1
            continue
        if c == "'" and i + 1 < n and line[i + 1] == "r" or (c == "r" and i + 1 < n and line[i + 1] == '"'):
            start = i
            j = line.find('"', i) + 1
            k = line.find('"', j)
            if k == -1:
                k = n
            out.append(Token("STRING", line[j:k], lineno))
            i = k + 1
            continue
        if c == "/" and last_ident == "pattern":
            j = i + 1
            buf = []
            while j < n and line[j] != "/":
                if line[j] == "\\" and j + 1 < n:
                    buf.append(line[j])
                    buf.append(line[j + 1])
                    j += 2
                else:
                    buf.append(line[j])
                    j += 1
            out.append(Token("REGEX", "".join(buf), lineno))
            i = j + 1
            continue
        m = CARD_RE.match(line, i)
        if m:
            out.append(Token("CARD", m.group(0), lineno))
            i = m.end()
            continue
        m = NUMBER_RE.match(line, i)
        if m:
            out.append(Token("NUMBER", m.group(0), lineno))
            i = m.end()
            continue
        m = IDENT_RE.match(line, i)
        if m:
            value = m.group(0)
            out.append(Token("IDENT", value, lineno))
            last_ident = value
            i = m.end()
            continue
        if line.startswith("->", i):
            out.append(Token("PUNCT", "->", lineno))
            i += 2
            continue
        if c in PUNCT:
            out.append(Token("PUNCT", c, lineno))
            i += 1
            continue
        # Any other character (operator, symbol, ellipsis) is kept as a token
        # so a function body or a constraint value can be skipped tolerantly.
        out.append(Token("PUNCT", c, lineno))
        i += 1
    return out


def _parse_annotation(text: str) -> dict:
    text = text.strip()
    version = None
    replacement = None
    # e.g. "@since: \"1.0\"" or "@deprecated: \"1.1\", replacement: rice.limit"
    m = re.match(r'^"([^"]*)"', text)
    if m:
        version = m.group(1)
    else:
        m = re.match(r"^([^,\s]+)", text)
        if m:
            version = m.group(1)
    m = re.search(r"replacement\s*:\s*([A-Za-z_][A-Za-z0-9_.\-]*)", text)
    if m:
        replacement = m.group(1)
    return {"version": version, "replacement": replacement}


def tokenize(text: str) -> list[Token]:
    tokens: list[Token] = []
    pending_docs: list[str] = []
    pending_anns: list[tuple[str, str]] = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        stripped = raw.strip()
        if stripped.startswith("///"):
            pending_docs.append(stripped[3:].strip())
            continue
        if stripped.startswith("@"):
            m = ANN_RE.match(stripped)
            if m:
                pending_anns.append((m.group(1), m.group(2)))
                continue
        line_tokens = _tokenize_line(raw, lineno)
        if not line_tokens:
            continue
        for doc in pending_docs:
            tokens.append(Token("DOC", doc, lineno))
        pending_docs = []
        for name, rest in pending_anns:
            tokens.append(Token("ANN", (name, rest), lineno))
        pending_anns = []
        tokens.extend(line_tokens)
    for doc in pending_docs:
        tokens.append(Token("DOC", doc, 0))
    return tokens


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    def peek(self, offset: int = 0) -> Token | None:
        idx = self.pos + offset
        if 0 <= idx < len(self.tokens):
            return self.tokens[idx]
        return None

    def peek_value(self, offset: int = 0):
        tok = self.peek(offset)
        return tok.value if tok is not None else None

    def next(self) -> Token | None:
        tok = self.peek()
        if tok is not None:
            self.pos += 1
        return tok

    def accept(self, value: str) -> bool:
        tok = self.peek()
        if tok is not None and tok.value == value and tok.kind == "PUNCT":
            self.pos += 1
            return True
        return False

    def accept_ident(self, value: str) -> bool:
        tok = self.peek()
        if tok is not None and tok.value == value and tok.kind == "IDENT":
            self.pos += 1
            return True
        return False

    def collect_meta(self) -> tuple[list[str], list[dict]]:
        docs: list[str] = []
        anns: list[dict] = []
        while True:
            tok = self.peek()
            if tok is None:
                break
            if tok.kind == "DOC":
                docs.append(tok.value)
                self.pos += 1
            elif tok.kind == "ANN":
                name, rest = tok.value
                ann = _parse_annotation(rest)
                ann["name"] = name
                anns.append(ann)
                self.pos += 1
            else:
                break
        return docs, anns

    def skip_balanced(self, open_tok: str, close_tok: str) -> None:
        if not self.accept(open_tok):
            return
        depth = 1
        while depth > 0:
            tok = self.peek()
            if tok is None:
                return
            self.pos += 1
            if tok.value == open_tok:
                depth += 1
            elif tok.value == close_tok:
                depth -= 1

    def parse(self) -> dict:
        doc: dict = {
            "lml": None,
            "namespaces": [],
            "models": [],
            "regions": [],
            "profiles": [],
            "documentation": [],
            "annotations": [],
        }
        docs, anns = self.collect_meta()
        doc["documentation"].extend(docs)
        doc["annotations"].extend(anns)
        while self.peek() is not None:
            docs, anns = self.collect_meta()
            tok = self.peek()
            if tok is None:
                break
            if tok.kind != "IDENT":
                self.pos += 1
                continue
            word = tok.value
            if word == "lml":
                self.pos += 1
                nxt = self.peek()
                if nxt is not None and nxt.kind == "STRING":
                    doc["lml"] = nxt.value
                    self.pos += 1
                elif nxt is not None:
                    doc["lml"] = nxt.value
                    self.pos += 1
            elif word == "namespace":
                ns = self.parse_namespace()
                if ns:
                    doc["namespaces"].append(ns)
            elif word == "models":
                model = self.parse_models(docs, anns)
                if model:
                    doc["models"].append(model)
            elif word == "region":
                region = self.parse_region(docs, anns)
                if region:
                    doc["regions"].append(region)
            elif word == "profile":
                profile = self.parse_profile(docs, anns)
                if profile:
                    doc["profiles"].append(profile)
            else:
                self.pos += 1
        return doc

    # -- declarations -----------------------------------------------------

    def parse_namespace(self) -> dict | None:
        self.pos += 1  # namespace
        tok = self.peek()
        if tok is None:
            return None
        name = str(tok.value)
        self.pos += 1
        ns: dict = {"name": name, "uri": None, "prefix": None}
        tok = self.peek()
        if tok is not None and tok.kind == "STRING":
            ns["uri"] = tok.value
            self.pos += 1
            while True:
                tok = self.peek()
                if tok is None:
                    break
                if tok.kind == "IDENT" and tok.value == "prefix":
                    self.pos += 1
                    nxt = self.peek()
                    if nxt is not None:
                        ns["prefix"] = nxt.value
                        self.pos += 1
                elif tok.kind == "IDENT" and tok.value == "uri":
                    self.pos += 1
                    nxt = self.peek()
                    if nxt is not None:
                        ns["uri"] = nxt.value
                        self.pos += 1
                else:
                    break
            return ns
        if self.accept("{"):
            while True:
                tok = self.peek()
                if tok is None:
                    break
                if tok.value == "}":
                    self.pos += 1
                    break
                if tok.kind == "IDENT" and tok.value in ("uri", "prefix"):
                    key = tok.value
                    self.pos += 1
                    nxt = self.peek()
                    if nxt is not None:
                        ns[key] = nxt.value
                        self.pos += 1
                else:
                    self.pos += 1
        return ns

    def parse_models(self, docs: list[str], anns: list[dict]) -> dict | None:
        self.pos += 1  # models
        tok = self.peek()
        if tok is None:
            return None
        name = str(tok.value)
        self.pos += 1
        model: dict = {
            "name": name,
            "version": None,
            "namespace": None,
            "documentation": docs,
            "annotations": anns,
            "classes": [],
            "enums": [],
            "mappings": [],
            "instances": [],
        }
        while True:
            tok = self.peek()
            if tok is None or tok.value == "{":
                break
            if tok.kind == "IDENT" and tok.value == "version":
                self.pos += 1
                nxt = self.peek()
                if nxt is not None:
                    model["version"] = nxt.value
                    self.pos += 1
            elif tok.kind == "IDENT" and tok.value == "namespace":
                ns = self.parse_namespace()
                if ns:
                    model["namespace"] = ns
            else:
                self.pos += 1
        if not self.accept("{"):
            return model
        while True:
            mdocs, manns = self.collect_meta()
            tok = self.peek()
            if tok is None:
                break
            if tok.value == "}":
                self.pos += 1
                break
            if tok.kind != "IDENT":
                self.pos += 1
                continue
            word = tok.value
            if word == "namespace":
                ns = self.parse_namespace()
                if ns:
                    model["namespace"] = ns
            elif word == "abstract" and self.peek_value(1) == "class":
                self.pos += 1
                model["classes"].append(self.parse_class(mdocs, manns, abstract=True))
            elif word == "class":
                model["classes"].append(self.parse_class(mdocs, manns))
            elif word == "enum":
                model["enums"].append(self.parse_enum(mdocs, manns))
            elif word == "mapping":
                model["mappings"].append(self.parse_mapping())
            elif word == "instance":
                model["instances"].append(self.parse_instance())
            else:
                self.pos += 1
        return model

    def parse_class(self, docs: list[str], anns: list[dict], abstract: bool = False) -> dict:
        if self.peek_value() == "abstract":
            self.pos += 1
            abstract = True
        self.pos += 1  # class
        tok = self.peek()
        name = str(tok.value) if tok is not None else ""
        self.pos += 1
        cls: dict = {
            "name": name,
            "parent": None,
            "abstract": abstract,
            "documentation": docs,
            "annotations": anns,
            "slots": [],
            "mappings": [],
            "instances": [],
        }
        if self.accept("<"):
            tok = self.peek()
            if tok is not None:
                cls["parent"] = tok.value
                self.pos += 1
        if not self.accept("{"):
            return cls
        while True:
            mdocs, manns = self.collect_meta()
            tok = self.peek()
            if tok is None:
                break
            if tok.value == "}":
                self.pos += 1
                break
            if tok.kind != "IDENT":
                self.pos += 1
                continue
            word = tok.value
            if word == "attribute":
                cls["slots"].append(self.parse_attribute(mdocs, manns))
            elif word == "derive":
                self.pos += 1
                ntok = self.peek()
                sname = str(ntok.value) if ntok is not None else ""
                if ntok is not None:
                    self.pos += 1
                self.accept(":")
                ttok = self.peek()
                stype = str(ttok.value) if ttok is not None else "String"
                if ttok is not None and ttok.value not in ("}",):
                    self.pos += 1
                slot = {
                    "name": sname,
                    "type": stype,
                    "cardinality": None,
                    "collection": False,
                    "derived": True,
                    "constraints": {},
                    "documentation": mdocs,
                    "annotations": manns,
                }
                # The derivation body, where present, is kept as a raw string.
                remainder = []
                depth = 0
                while True:
                    nxt = self.peek()
                    if nxt is None:
                        break
                    if nxt.value == "}" and depth == 0:
                        break
                    if nxt.kind == "IDENT" and depth == 0 and nxt.value in (
                        "attribute", "derive", "mapping", "instance", "class", "enum",
                    ):
                        break
                    if nxt.value == "{":
                        depth += 1
                    elif nxt.value == "}":
                        depth -= 1
                    remainder.append(str(nxt.value))
                    self.pos += 1
                if remainder:
                    slot["derivation"] = " ".join(remainder)
                cls["slots"].append(slot)
            elif word == "mapping":
                cls["mappings"].append(self.parse_mapping())
            elif word == "instance":
                cls["instances"].append(self.parse_instance())
            else:
                self.pos += 1
        return cls

    def parse_attribute(self, docs: list[str], anns: list[dict]) -> dict:
        self.pos += 1  # attribute
        ntok = self.peek()
        name = str(ntok.value) if ntok is not None else ""
        if ntok is not None:
            self.pos += 1
        slot: dict = {
            "name": name,
            "type": None,
            "cardinality": None,
            "collection": False,
            "constraints": {},
            "documentation": docs,
            "annotations": anns,
        }
        if self.accept(","):
            ttok = self.peek()
            if ttok is not None and ttok.value != "{":
                slot["type"] = ttok.value
                self.pos += 1
        elif self.accept(":"):
            ttok = self.peek()
            if ttok is not None and ttok.value != "{":
                slot["type"] = ttok.value
                self.pos += 1
        elif self.peek_value() == "{":
            # Block form: `attribute name { type String cardinality 1 }`.
            pass
        if self.peek() is not None and self.peek().kind == "CARD":
            slot["cardinality"] = self.peek().value
            self.pos += 1
        if self.peek_value() == "[":
            # `[0..*]` cardinality after the type.
            self.pos += 1
            parts = []
            while self.peek() is not None and self.peek_value() != "]":
                parts.append(str(self.peek_value()))
                self.pos += 1
            self.accept("]")
            card = "".join(parts).rstrip(",")
            if card:
                slot["cardinality"] = card
        if self.peek_value() == "{":
            constraints = self.parse_constraint_block()
            slot["constraints"].update(constraints)
            if constraints.get("type") is not None and slot["type"] is None:
                slot["type"] = constraints.get("type")
        card = slot.get("cardinality")
        if isinstance(card, str) and ("*" in card or card in ("0..n", "1..n", "0..*", "1..*")):
            slot["collection"] = True
        return slot

    def parse_constraint_block(self) -> dict:
        constraints: dict = {}
        self.accept("{")
        while True:
            tok = self.peek()
            if tok is None:
                break
            if tok.value == "}":
                self.pos += 1
                break
            if tok.kind != "IDENT":
                self.pos += 1
                continue
            key = str(tok.value)
            self.pos += 1
            if self.peek_value() in (":", "="):
                self.pos += 1
            val = self.parse_scalar_or_collection()
            if key in ("cardinality", "type", "pattern", "default", "minimum", "maximum",
                       "min-length", "max-length", "min-items", "max-items", "multiple-of",
                       "constant", "acyclic"):
                constraints[key] = val
            elif key in ("values",):
                constraints["values"] = val if isinstance(val, list) else [val]
            else:
                constraints[key] = val
        return constraints

    def parse_scalar_or_collection(self):
        tok = self.peek()
        if tok is None:
            return None
        if tok.value == "[":
            return self.parse_list()
        if tok.value == "{":
            return self.parse_generic_map()
        self.pos += 1
        return tok.value

    def parse_list(self) -> list:
        items: list = []
        self.accept("[")
        while True:
            tok = self.peek()
            if tok is None:
                break
            if tok.value == "]":
                self.pos += 1
                break
            if tok.value == ",":
                self.pos += 1
                continue
            if tok.kind == "IDENT" and self.peek_value(1) == "(":
                items.append(self.parse_call())
            else:
                self.pos += 1
                items.append(tok.value)
        return items

    def parse_call(self) -> str:
        name = str(self.peek_value())
        self.pos += 1
        self.accept("(")
        args = []
        depth = 1
        while depth > 0:
            tok = self.peek()
            if tok is None:
                break
            self.pos += 1
            if tok.value == "(":
                depth += 1
                args.append("(")
            elif tok.value == ")":
                depth -= 1
                if depth > 0:
                    args.append(")")
            else:
                args.append(str(tok.value))
        return f"{name}({''.join(args).strip()})"

    def parse_generic_map(self) -> dict:
        result: dict = {}
        self.accept("{")
        while True:
            tok = self.peek()
            if tok is None:
                break
            if tok.value == "}":
                self.pos += 1
                break
            if tok.kind not in ("IDENT", "STRING", "NUMBER"):
                self.pos += 1
                continue
            key = str(tok.value)
            self.pos += 1
            if self.peek_value() in (":", "="):
                self.pos += 1
            nxt = self.peek()
            if nxt is None:
                result[key] = None
                break
            if nxt.value == "}":
                result[key] = None
                continue
            if nxt.value == "{":
                result[key] = self.parse_generic_map()
            elif nxt.value == "[":
                result[key] = self.parse_list()
            elif nxt.kind == "IDENT" and self.peek_value(1) == "(":
                result[key] = self.parse_call()
            else:
                self.pos += 1
                result[key] = nxt.value
        return result

    def parse_enum(self, docs: list[str], anns: list[dict]) -> dict:
        self.pos += 1  # enum
        tok = self.peek()
        name = str(tok.value) if tok is not None else ""
        if tok is not None:
            self.pos += 1
        enum: dict = {
            "name": name,
            "values": [],
            "documentation": docs,
            "annotations": anns,
        }
        if not self.accept("{"):
            return enum
        while True:
            vdocs, _vanns = self.collect_meta()
            tok = self.peek()
            if tok is None:
                break
            if tok.value == "}":
                self.pos += 1
                break
            if tok.kind == "IDENT" and tok.value == "value":
                self.pos += 1
                nxt = self.peek()
                if nxt is not None:
                    enum["values"].append(nxt.value)
                    self.pos += 1
            else:
                self.pos += 1
        return enum

    def parse_mapping(self) -> dict:
        self.pos += 1  # mapping
        fmt = None
        name = None
        tok = self.peek()
        if tok is not None and tok.kind == "IDENT":
            fmt = tok.value
            self.pos += 1
            nxt = self.peek()
            if nxt is not None and nxt.kind == "IDENT" and nxt.value != "map":
                name = nxt.value
                self.pos += 1
        pairs: list[dict] = []
        if self.accept("{"):
            while True:
                tok = self.peek()
                if tok is None:
                    break
                if tok.value == "}":
                    self.pos += 1
                    break
                if tok.kind == "IDENT" and tok.value == "map":
                    self.pos += 1
                    wtok = self.peek()
                    if wtok is None:
                        break
                    wire = str(wtok.value)
                    self.pos += 1
                    # optional `,`; optional `to:`
                    while self.peek_value() in (",", "to", ":"):
                        self.pos += 1
                    stok = self.peek()
                    slot = str(stok.value) if stok is not None else ""
                    if stok is not None:
                        self.pos += 1
                    pairs.append({"wire": wire, "slot": slot})
                else:
                    self.pos += 1
        return {"format": fmt, "name": name, "pairs": pairs}

    def parse_instance(self) -> dict:
        self.pos += 1  # instance
        tok = self.peek()
        name = str(tok.value) if tok is not None else ""
        if tok is not None:
            self.pos += 1
        slots: dict = {}
        if self.accept("{"):
            while True:
                tok = self.peek()
                if tok is None:
                    break
                if tok.value == "}":
                    self.pos += 1
                    break
                if tok.kind != "IDENT":
                    self.pos += 1
                    continue
                key = str(tok.value)
                self.pos += 1
                if self.peek_value() in (":", "="):
                    self.pos += 1
                if self.peek_value() == "{":
                    slots[key] = self.parse_generic_map()
                elif self.peek_value() == "[":
                    slots[key] = self.parse_list()
                else:
                    nxt = self.peek()
                    if nxt is not None:
                        slots[key] = nxt.value
                        self.pos += 1
        else:
            self.pos += 1
        return {"name": name, "slots": slots}

    def parse_region(self, docs: list[str], anns: list[dict]) -> dict | None:
        self.pos += 1  # region
        tok = self.peek()
        if tok is None:
            return None
        name = str(tok.value)
        self.pos += 1
        region: dict = {"name": name, "title": {}, "documentation": docs, "annotations": anns}
        if self.accept("{"):
            while True:
                tok = self.peek()
                if tok is None:
                    break
                if tok.value == "}":
                    self.pos += 1
                    break
                if tok.kind == "IDENT" and tok.value == "title":
                    self.pos += 1
                    if self.peek_value() in (":", "="):
                        self.pos += 1
                    if self.peek_value() == "{":
                        region["title"] = self.parse_generic_map()
                    else:
                        val = self.parse_scalar_or_collection()
                        region["title"] = val if isinstance(val, dict) else {"en": val}
                else:
                    self.pos += 1
        return region

    def parse_profile(self, docs: list[str], anns: list[dict]) -> dict | None:
        self.pos += 1  # profile
        tok = self.peek()
        if tok is None:
            return None
        name = str(tok.value)
        self.pos += 1
        profile: dict = {
            "name": name,
            "documentation": docs,
            "annotations": anns,
            "classes": [],
            "projections": [],
            "functions": [],
            "templates": [],
            "views": [],
            "assertions": [],
            "surfaces": [],
            "config": {},
            "meta": {},
            "shorthands": {},
        }
        if not self.accept("{"):
            return profile
        while True:
            mdocs, manns = self.collect_meta()
            tok = self.peek()
            if tok is None:
                break
            if tok.value == "}":
                self.pos += 1
                break
            if tok.kind != "IDENT":
                self.pos += 1
                continue
            word = tok.value
            if word == "class" or (word == "abstract" and self.peek_value(1) == "class"):
                profile["classes"].append(self.parse_profile_class(mdocs, manns))
            elif word == "projection":
                profile["projections"].append(self.parse_named_block("projection"))
            elif word == "fn":
                profile["functions"].append(self.parse_callable("fn"))
            elif word == "template":
                profile["templates"].append(self.parse_callable("template"))
            elif word == "view":
                profile["views"].append(self.parse_named_block("view"))
            elif word == "assert":
                self.pos += 1
                if self.peek_value() in (":", "="):
                    self.pos += 1
                expr = None
                msg = None
                if self.peek() is not None:
                    expr = self.peek().value
                    self.pos += 1
                if self.peek() is not None and self.peek().kind == "IDENT" and self.peek().value == "message":
                    self.pos += 1
                    if self.peek_value() in (":", "="):
                        self.pos += 1
                    if self.peek() is not None:
                        msg = self.peek().value
                        self.pos += 1
                profile["assertions"].append({"expression": expr, "message": msg})
            elif word == "surface":
                profile["surfaces"].append(self.parse_named_block("surface"))
            elif word == "config":
                self.pos += 1
                if self.peek_value() == "{":
                    profile["config"] = self.parse_generic_map()
            elif word == "meta":
                self.pos += 1
                if self.peek_value() == "{":
                    profile["meta"] = self.parse_generic_map()
            elif word == "shorthand":
                self.pos += 1
                ntok = self.peek()
                if ntok is not None:
                    key = str(ntok.value)
                    self.pos += 1
                    if self.peek_value() in (":", "="):
                        self.pos += 1
                    val = self.peek().value if self.peek() is not None else None
                    if self.peek() is not None:
                        self.pos += 1
                    profile["shorthands"][key] = val
            else:
                self.pos += 1
        return profile

    def parse_profile_class(self, docs: list[str], anns: list[dict]) -> dict:
        abstract = False
        if self.peek_value() == "abstract":
            self.pos += 1
            abstract = True
        self.pos += 1  # class
        tok = self.peek()
        name = str(tok.value) if tok is not None else ""
        if tok is not None:
            self.pos += 1
        cls: dict = {
            "name": name,
            "parent": None,
            "abstract": abstract,
            "documentation": docs,
            "annotations": anns,
        }
        if self.accept("<"):
            nxt = self.peek()
            if nxt is not None:
                cls["parent"] = nxt.value
                self.pos += 1
        if self.accept("{"):
            fields: dict = {}
            pending_docs, pending_anns = [], []
            while True:
                d, a = self.collect_meta()
                pending_docs.extend(d)
                pending_anns.extend(a)
                tok = self.peek()
                if tok is None:
                    break
                if tok.value == "}":
                    self.pos += 1
                    break
                if tok.kind != "IDENT":
                    self.pos += 1
                    continue
                key = str(tok.value)
                self.pos += 1
                if self.peek_value() in (":", "="):
                    self.pos += 1
                if self.peek_value() == "{":
                    val = self.parse_generic_map()
                elif self.peek_value() == "[":
                    val = self.parse_list()
                elif self.peek().kind == "IDENT" and self.peek_value(1) == "(":
                    val = self.parse_call()
                else:
                    nxt = self.peek()
                    val = nxt.value if nxt is not None else None
                    if nxt is not None:
                        self.pos += 1
                if key == "content" and isinstance(val, dict):
                    cls["content"] = val
                elif key == "acyclic":
                    cls["acyclic"] = val if isinstance(val, list) else [val]
                elif key in ("role", "kind", "nature", "layer", "attributes"):
                    cls[key] = val
                else:
                    cls.setdefault("extra", {})[key] = val
            if "acyclic" not in cls:
                cls["acyclic"] = []
            if "content" not in cls:
                cls["content"] = {}
            if "role" not in cls:
                cls["role"] = None
        return cls

    def parse_named_block(self, kind: str) -> dict:
        self.pos += 1  # keyword
        tok = self.peek()
        name = str(tok.value) if tok is not None and tok.kind == "IDENT" else None
        if name is not None:
            self.pos += 1
        fields: dict = {}
        if self.peek_value() == "{":
            fields = self.parse_generic_map()
        result: dict = {"name": name}
        result.update(fields)
        return result

    def parse_callable(self, kind: str) -> dict:
        self.pos += 1  # fn / template
        tok = self.peek()
        name = str(tok.value) if tok is not None else None
        if tok is not None and tok.kind == "IDENT":
            self.pos += 1
        signature = []
        if self.peek_value() == "(":
            self.skip_balanced("(", ")")
        if self.peek_value() == "->":
            self.pos += 1
            if self.peek() is not None:
                self.pos += 1
        if self.peek_value() == "{":
            self.skip_balanced("{", "}")
        return {"name": name, "signature": " ".join(signature) if signature else None}


def selm_to_json(text: str) -> dict:
    """Convert the text of a .selm model file to its JSON model-document form."""
    parser = Parser(tokenize(text))
    doc = parser.parse()
    return _clean(doc)


def _clean(value):
    """Drop empty annotation fields and normalise dictionaries deterministically."""
    if isinstance(value, dict):
        out = {}
        for key in sorted(value.keys()) if _sorted_keys(value) else value.keys():
            item = _clean(value[key])
            if key == "annotations" and isinstance(item, list):
                item = [
                    {k: v for k, v in ann.items() if v is not None}
                    for ann in item
                ]
            out[key] = item
        return out
    if isinstance(value, list):
        return [_clean(item) for item in value]
    return value


def _sorted_keys(value: dict) -> bool:
    # Keep the semantic declaration order at the top level and in model
    # structures; generic constraint maps and maps are keyed by name.
    return set(value.keys()).issubset({"en", "fr", "ja", "de", "es", "it", "ar", "zh", "ru"})


if __name__ == "__main__":
    import json
    import sys

    if len(sys.argv) != 2:
        print("usage: selm_json.py <file.selm>", file=sys.stderr)
        sys.exit(2)
    text = open(sys.argv[1], encoding="utf-8").read()
    print(json.dumps(selm_to_json(text), indent=2, ensure_ascii=False))
