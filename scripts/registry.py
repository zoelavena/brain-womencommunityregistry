#!/usr/bin/env python3
"""The registry tool: checks every record against the schema, hands out IDs, exports tables.

Run from anywhere (no dependencies, Python 3.9+):
  python3 scripts/registry.py validate            check every record (the default)
  python3 scripts/registry.py next-id com|evt|rev print the next free ID for a table
  python3 scripts/registry.py export              write exports/<table>.jsonl, one file per future table
  python3 scripts/registry.py coverage            communities by region x focus area, to spot gaps

The schema lives in schema/SCHEMA.md and the controlled vocabulary in schema/vocabulary.md,
both as ```yaml blocks. This script reads them, so editing those files changes the rules.
Exit code is 1 when validate finds an error, so it can gate a commit.
"""
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = date.today()
EXAMPLES = "schema/examples"


# --------------------------------------------------------------------------------------
# A small YAML reader. Records use a deliberately plain subset of YAML (see SCHEMA.md):
# maps, lists, [flow lists], {flow maps}, quoted and plain scalars, comments. No anchors,
# no multi-line strings. Keeping to this subset is part of what makes migration easy.
# --------------------------------------------------------------------------------------
class YamlError(ValueError):
    pass


def _strip_comment(line):
    out, q, i = [], None, 0
    while i < len(line):
        ch = line[i]
        if q:
            if q == '"' and ch == "\\":
                out.append(line[i:i + 2])
                i += 2
                continue
            if ch == q:
                q = None
        elif ch in "\"'":
            prev = line[:i].rstrip()[-1:]
            if prev in ("", ":", "[", "{", ",", "-"):
                q = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
            break
        out.append(ch)
        i += 1
    return "".join(out).rstrip()


def _lines(text, first_line=1):
    out = []
    for n, raw in enumerate(text.split("\n"), first_line):
        lead = raw[: len(raw) - len(raw.lstrip())]
        if "\t" in lead:
            raise YamlError(f"line {n}: use spaces, not tabs, for indentation")
        s = _strip_comment(raw)
        if s.strip():
            out.append([len(s) - len(s.lstrip()), s.strip(), n])
    return out


def parse_yaml(text, first_line=1):
    lines = _lines(text, first_line)
    if not lines:
        return {}
    value, i = _block(lines, 0, lines[0][0])
    if i != len(lines):
        raise YamlError(f"line {lines[i][2]}: unexpected indentation")
    return value


def _is_item(text):
    return text == "-" or text.startswith("- ")


def _block(lines, i, ind):
    return _list(lines, i, ind) if _is_item(lines[i][1]) else _map(lines, i, ind)


KEY = re.compile(r"""^("(?:[^"\\]|\\.)*"|'[^']*'|[^\s"'\[\]{},:#][^:]*?)\s*:(?:\s+(.*))?$""")


def _key(text):
    m = KEY.match(text)
    if not m:
        return None
    k = m.group(1)
    if k[0] in "\"'":
        k = k[1:-1]
    return k.strip(), (m.group(2) or "").strip()


def _map(lines, i, ind):
    out = {}
    while i < len(lines) and lines[i][0] == ind:
        _, text, n = lines[i]
        if _is_item(text):
            raise YamlError(f"line {n}: a list item where a 'key: value' was expected")
        kv = _key(text)
        if kv is None:
            raise YamlError(f"line {n}: expected 'key: value'")
        k, rest = kv
        if k in out:
            raise YamlError(f"line {n}: duplicate key '{k}'")
        i += 1
        if rest:
            out[k] = _value(rest, n)
        elif i < len(lines) and lines[i][0] > ind:
            out[k], i = _block(lines, i, lines[i][0])
        elif i < len(lines) and lines[i][0] == ind and _is_item(lines[i][1]):
            out[k], i = _list(lines, i, ind)
        else:
            out[k] = None
    if i < len(lines) and lines[i][0] > ind:
        raise YamlError(f"line {lines[i][2]}: unexpected indentation")
    return out, i


def _list(lines, i, ind):
    out = []
    while i < len(lines) and lines[i][0] == ind and _is_item(lines[i][1]):
        _, text, n = lines[i]
        rest = text[1:].lstrip()
        if not rest:
            i += 1
            if i < len(lines) and lines[i][0] > ind:
                v, i = _block(lines, i, lines[i][0])
            else:
                v = None
            out.append(v)
            continue
        if rest[0] not in "\"'[{" and _key(rest):
            sub = ind + (len(text) - len(rest))
            lines[i] = [sub, rest, n]
            v, i = _map(lines, i, sub)
            out.append(v)
            continue
        out.append(_value(rest, n))
        i += 1
    if i < len(lines) and lines[i][0] > ind:
        raise YamlError(f"line {lines[i][2]}: unexpected indentation")
    return out, i


def _value(s, n):
    if s[0] in "|>":
        raise YamlError(f"line {n}: multi-line strings (| or >) aren't allowed; keep the value on one line")
    if s[0] in "&*!":
        raise YamlError(f"line {n}: anchors, aliases and tags aren't allowed")
    if s[0] in "[{":
        v, p = _flow(s, 0, n)
    elif s[0] in "\"'":
        v, p = _quoted(s, 0, n)
    else:
        if ": " in s or s.endswith(":"):
            raise YamlError(f"line {n}: put quotes around a value that contains ': '")
        return _plain(s)
    if s[p:].strip():
        raise YamlError(f"line {n}: unexpected text after the value: {s[p:].strip()!r}")
    return v


def _quoted(s, p, n):
    q, p, out = s[p], p + 1, []
    while p < len(s):
        ch = s[p]
        if q == '"' and ch == "\\" and p + 1 < len(s):
            out.append({"n": "\n", "t": "\t"}.get(s[p + 1], s[p + 1]))
            p += 2
            continue
        if ch == q:
            if q == "'" and s[p + 1:p + 2] == "'":
                out.append("'")
                p += 2
                continue
            return "".join(out), p + 1
        out.append(ch)
        p += 1
    raise YamlError(f"line {n}: unclosed quote")


def _skip(s, p):
    while p < len(s) and s[p] in " \t":
        p += 1
    return p


def _flow(s, p, n):
    close = "]" if s[p] == "[" else "}"
    out = {} if close == "}" else []
    p += 1
    while True:
        p = _skip(s, p)
        if p >= len(s):
            raise YamlError(f"line {n}: missing '{close}'")
        if s[p] == close:
            return out, p + 1
        if close == "}":
            k, p = _flow_item(s, p, n, ":")
            p = _skip(s, p)
            if p >= len(s) or s[p] != ":":
                raise YamlError(f"line {n}: expected ':' inside {{...}}")
            v, p = _flow_item(s, _skip(s, p + 1), n, ",}")
            out[str(k)] = v
        else:
            v, p = _flow_item(s, p, n, ",]")
            out.append(v)
        p = _skip(s, p)
        if p < len(s) and s[p] == ",":
            p += 1
        elif not (p < len(s) and s[p] == close):
            raise YamlError(f"line {n}: expected ',' or '{close}'")


def _flow_item(s, p, n, stop):
    if p < len(s) and s[p] in "[{":
        return _flow(s, p, n)
    if p < len(s) and s[p] in "\"'":
        return _quoted(s, p, n)
    q = p
    while q < len(s) and s[q] not in stop:
        q += 1
    return _plain(s[p:q].strip()), q


def _plain(s):
    if s in ("", "~", "null", "Null", "NULL"):
        return None
    if s in ("true", "True", "TRUE"):
        return True
    if s in ("false", "False", "FALSE"):
        return False
    if re.fullmatch(r"[-+]?\d+", s):
        return int(s)
    if re.fullmatch(r"[-+]?(\d+\.\d*|\.\d+)([eE][-+]?\d+)?", s):
        return float(s)
    return s


# --------------------------------------------------------------------------------------
# Loading the schema, the vocabulary and the records
# --------------------------------------------------------------------------------------
def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def yaml_blocks(rel):
    """Every ```yaml block in a markdown file, read as one YAML document."""
    text = read(rel)
    merged = {}
    for m in re.finditer(r"^```yaml[ \t]*\n(.*?)^```", text, re.S | re.M):
        first = text[: m.start(1)].count("\n") + 1
        block = parse_yaml(m.group(1), first)
        for k, v in block.items():
            if k in merged:
                raise YamlError(f"{rel}: '{k}' is defined twice")
            merged[k] = v
    return merged


def split_frontmatter(text):
    m = re.match(r"---[ \t]*\n(.*?\n)?---[ \t]*(\n|$)", text, re.S)
    if not m:
        return None, text
    return parse_yaml(m.group(1) or "", 2), text[m.end():]


class Record:
    def __init__(self, path, table, meta, body):
        self.path, self.table, self.meta, self.body = path, table, meta, body
        self.stem = os.path.splitext(os.path.basename(path))[0]


def load(schema, folders):
    """Records from the given {table: folder} map. Returns (records, parse_problems)."""
    records, problems = [], []
    for table, folder in folders.items():
        absdir = os.path.join(ROOT, folder)
        if not os.path.isdir(absdir):
            continue
        for name in sorted(os.listdir(absdir)):
            if not name.endswith(".md"):
                continue
            rel = os.path.join(folder, name)
            try:
                meta, body = split_frontmatter(read(rel))
            except YamlError as e:
                problems.append((rel, f"frontmatter: {e}"))
                continue
            if meta is None:
                problems.append((rel, "no frontmatter (the file must start with ---)"))
                continue
            if not isinstance(meta, dict):
                problems.append((rel, "frontmatter must be 'key: value' pairs"))
                continue
            records.append(Record(rel, table, meta, body))
    return records, problems


def registry_folders(schema):
    return {t: spec["folder"] for t, spec in schema["tables"].items()}


# --------------------------------------------------------------------------------------
# Validation
# --------------------------------------------------------------------------------------
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
WIKILINK = re.compile(r"^\[\[([^\]|#]+)(?:\|[^\]]+)?\]\]$")
PRIVACY = [
    (re.compile(r"(?<![\w.])@[A-Za-z0-9_]{2,}"), "an @handle"),
    (re.compile(r"(?<![\w/])u/[A-Za-z0-9_-]{3,}"), "a Reddit username"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "an email address"),
    (re.compile(r"\(?\b\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}\b"), "a phone number"),
]


def as_date(v):
    if not isinstance(v, str) or not DATE.match(v):
        return None
    try:
        return date.fromisoformat(v)
    except ValueError:
        return None


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, path, msg):
        self.errors.append((path, msg))

    def warn(self, path, msg):
        self.warnings.append((path, msg))


def check_value(spec, value, where, vocab, schema, rep, path, ids):
    kind = spec["type"]
    m = re.fullmatch(r"list<(\w+)>", kind)
    if m:
        if not isinstance(value, list):
            rep.err(path, f"{where}: should be a list")
            return
        if spec.get("min") and len(value) < spec["min"]:
            rep.err(path, f"{where}: needs at least {spec['min']} item(s)")
        seen = set()
        for k, item in enumerate(value):
            key = json.dumps(item, sort_keys=True)
            if m.group(1) != "object" and key in seen:
                rep.err(path, f"{where}: '{item}' is listed twice")
            seen.add(key)
            check_value(dict(spec, type=m.group(1)), item, f"{where}[{k}]", vocab, schema, rep, path, ids)
        return
    if kind == "object":
        if not isinstance(value, dict):
            rep.err(path, f"{where}: should be a set of 'key: value' pairs")
            return
        check_fields(schema[spec["object"]], value, where + ".", vocab, schema, rep, path, ids)
        return
    if kind in ("string", "text", "id"):
        if not isinstance(value, str) or not value.strip():
            rep.err(path, f"{where}: should be text")
            return
        if spec.get("max_words") and len(value.split()) > spec["max_words"]:
            rep.err(path, f"{where}: {len(value.split())} words, the limit is {spec['max_words']}")
    elif kind == "url":
        if not isinstance(value, str) or not re.match(r"^https?://\S+$", value):
            rep.err(path, f"{where}: should be a full http(s) URL")
    elif kind == "date":
        d = as_date(value)
        if d is None:
            rep.err(path, f"{where}: should be a date written YYYY-MM-DD (got {value!r})")
        elif not spec.get("future_ok") and d > TODAY:
            rep.err(path, f"{where}: {value} is in the future")
    elif kind == "integer":
        if not isinstance(value, int) or isinstance(value, bool):
            rep.err(path, f"{where}: should be a whole number")
    elif kind == "number":
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            rep.err(path, f"{where}: should be a number")
    elif kind == "boolean":
        if not isinstance(value, bool):
            rep.err(path, f"{where}: should be true or false")
    elif kind == "enum":
        allowed = vocab.get(spec["vocab"]) or {}
        if value not in allowed:
            rep.err(path, f"{where}: '{value}' isn't in the '{spec['vocab']}' vocabulary")
    elif kind == "ref":
        if not isinstance(value, str) or value not in ids.get(spec["ref"], {}):
            rep.err(path, f"{where}: '{value}' isn't an existing {spec['ref']} ID")
    elif kind == "wikilink":
        if not isinstance(value, str) or not WIKILINK.match(value):
            rep.err(path, f"{where}: should be a quoted wikilink like \"[[file-name]]\"")
    elif kind == "field":
        if not isinstance(value, str):
            rep.err(path, f"{where}: should be a field name")
    else:
        rep.err(path, f"{where}: schema problem, unknown type '{kind}'")


def _unless(spec, data):
    cond = spec.get("required_unless")
    if not cond:
        return False
    field, _, wanted = cond.partition("=")
    return str(data.get(field.strip())) == wanted.strip()


def check_fields(fields, data, prefix, vocab, schema, rep, path, ids):
    for name in data:
        if name not in fields:
            rep.err(path, f"{prefix}{name}: not a field in the schema (typo, or add it to SCHEMA.md first)")
    for name, spec in fields.items():
        value = data.get(name)
        empty = value is None or value == "" or value == []
        if empty:
            if spec.get("required") and not _unless(spec, data):
                rep.err(path, f"{prefix}{name}: required")
            continue
        if "const" in spec and value != spec["const"]:
            rep.err(path, f"{prefix}{name}: should be '{spec['const']}'")
            continue
        check_value(spec, value, prefix + name, vocab, schema, rep, path, ids)


def privacy_scan(text, path, rep, strict, where):
    for rx, what in PRIVACY:
        hit = rx.search(text)
        if not hit:
            continue
        if strict:
            rep.err(path, f"{where}: looks like {what} ({hit.group(0)!r}). Reviews never identify people")
        else:
            rep.warn(path, f"{where}: looks like {what} ({hit.group(0)!r}). Fine if it's the organization's own, never a person's")


def validate(schema, vocab, records, rep):
    tables = schema["tables"]
    rules = schema.get("rules", {})
    ids = {t: {} for t in tables}
    for r in records:
        rid = r.meta.get("id")
        prefix = tables[r.table]["prefix"]
        if not isinstance(rid, str) or not re.fullmatch(prefix + r"-\d{4}", rid):
            rep.err(r.path, f"id: should look like {prefix}-0001 (got {rid!r})")
            continue
        if rid in ids[r.table]:
            rep.err(r.path, f"id: {rid} is already used by {ids[r.table][rid].path}")
            continue
        ids[r.table][rid] = r
        slug = r.stem[len(rid) + 1:] if r.stem.startswith(rid + "-") else None
        if not slug or not SLUG.match(slug):
            rep.err(r.path, f"file name: should be '{rid}-<kebab-case-slug>.md'")

    events_by_com = {}
    for r in records:
        if r.table == "event":
            events_by_com.setdefault(r.meta.get("community_id"), []).append(r)

    for r in records:
        fields = schema[r.table]
        check_fields(fields, r.meta, "", vocab, schema, rep, r.path, ids)
        m = r.meta

        # The Obsidian link and the database key must point at the same community.
        if "community_id" in fields and m.get("community_id") in ids["community"]:
            link = WIKILINK.match(str(m.get("community") or ""))
            target = ids["community"][m["community_id"]].stem
            if link and link.group(1).strip() != target:
                rep.err(r.path, f"community: links to [[{link.group(1)}]] but community_id {m['community_id']} is [[{target}]]")

        # Provenance: every source says which fields it backs up, and those fields exist.
        for k, s in enumerate(m.get("sources") or []):
            if isinstance(s, dict):
                for f in s.get("supports") or []:
                    if f not in fields:
                        rep.err(r.path, f"sources[{k}].supports: '{f}' isn't a {r.table} field")

        if r.table == "community":
            if m.get("parent_id") == m.get("id"):
                rep.err(r.path, "parent_id: a community can't be its own parent")
            if m.get("cost_model") in ("paid", "membership") and m.get("price") is None:
                rep.warn(r.path, "price: cost_model says it costs money, but no price is recorded")
            if m.get("price") is not None and not m.get("currency"):
                rep.err(r.path, "currency: required when there's a price")
            if "## The spill" not in r.body:
                rep.err(r.path, "body: the '## The spill' section is missing")
            else:
                spill = r.body.split("## The spill", 1)[1].split("\n## ", 1)[0]
                spill = re.sub(r"<!--.*?-->", "", spill, flags=re.S).strip()
                if not spill and m.get("status") != "unverified":
                    rep.warn(r.path, "The spill: still empty")
            lv = as_date(m.get("last_verified"))
            if lv and (TODAY - lv).days > rules.get("recheck_after_days", 180):
                rep.warn(r.path, f"freshness: last verified {(TODAY - lv).days} days ago, due for a re-check")
            added = as_date(m.get("added"))
            if m.get("status") == "unverified" and added and (TODAY - added).days > rules.get("unverified_grace_days", 30):
                rep.warn(r.path, f"freshness: still unverified {(TODAY - added).days} days after it was added")
            if m.get("status") == "active":
                recent = [e for e in events_by_com.get(m.get("id"), [])
                          if e.meta.get("status") == "happened" and as_date(e.meta.get("start"))
                          and (TODAY - as_date(e.meta["start"])).days <= rules.get("active_window_days", 183)]
                if not recent:
                    rep.warn(r.path, f"status: 'active', but no event logged in the last {rules.get('active_window_days', 183)} days. Is that right?")
            for k, o in enumerate(m.get("offers") or []):
                if isinstance(o, dict) and o.get("delivered") not in (None, "unchecked"):
                    c = as_date(o.get("checked"))
                    if c and (TODAY - c).days > rules.get("recheck_after_days", 180):
                        rep.warn(r.path, f"offers[{k}]: '{o.get('type')}' was checked {(TODAY - c).days} days ago")

        if r.table == "event":
            start, end = as_date(m.get("start")), as_date(m.get("end"))
            if start and end and end < start:
                rep.err(r.path, "end: before start")
            if start and m.get("status") == "upcoming" and start < TODAY:
                rep.warn(r.path, f"status: still 'upcoming' but it started {start}. Did it happen?")
            if start and m.get("status") == "happened" and start > TODAY:
                rep.err(r.path, "status: 'happened', but the start date is in the future")

        if r.table == "review":
            for f in ("quote", "summary"):
                if isinstance(m.get(f), str):
                    privacy_scan(m[f], r.path, rep, True, f)
            posted, captured = as_date(m.get("posted")), as_date(m.get("captured"))
            if posted and captured and captured < posted:
                rep.err(r.path, "captured: before the review was posted")
            if m.get("terms_ok") is False:
                rep.err(r.path, "terms_ok: false. A review we're not allowed to use can't stay in the registry")

        privacy_scan(r.body, r.path, rep, r.table == "review", "body")
    return ids


def load_all():
    schema = yaml_blocks("schema/SCHEMA.md")
    vocab = yaml_blocks("schema/vocabulary.md")
    for t in schema["tables"]:
        for name, spec in schema[t].items():
            if spec.get("vocab") and spec["vocab"] not in vocab:
                raise YamlError(f"SCHEMA.md: {t}.{name} uses vocabulary '{spec['vocab']}', which vocabulary.md doesn't define")
    return schema, vocab


def cmd_validate():
    schema, vocab = load_all()
    rep = Report()
    counts = {}
    for label in ("registry", "examples"):
        # Examples are validated on their own, so their IDs never collide with real ones.
        if label == "registry":
            records, problems = load(schema, registry_folders(schema))
        else:
            records, problems = load_examples(schema)
        for p, msg in problems:
            rep.err(p, msg)
        for r in records:
            folder = os.path.dirname(r.path)
            if label == "registry" and folder != schema["tables"][r.table]["folder"]:
                rep.err(r.path, "file is in the wrong folder")
            if r.meta.get("type") != r.table:
                rep.err(r.path, f"type: should be '{r.table}' for a file in {folder}/")
        validate(schema, vocab, records, rep)
        counts[label] = {t: sum(1 for r in records if r.table == t) for t in schema["tables"]}
    by_file = {}
    for kind, items in (("ERROR", rep.errors), ("warn", rep.warnings)):
        for p, msg in items:
            by_file.setdefault(p, []).append((kind, msg))
    for p in sorted(by_file):
        print(p)
        for kind, msg in by_file[p]:
            print(f"  {kind:5}  {msg}")
    reg = counts["registry"]
    print(f"\n{reg['community']} communities, {reg['event']} events, {reg['review']} reviews "
          f"(+ {sum(counts['examples'].values())} example records). "
          f"{len(rep.errors)} error(s), {len(rep.warnings)} warning(s).")
    return 1 if rep.errors else 0


def load_examples(schema):
    prefixes = {spec["prefix"]: t for t, spec in schema["tables"].items()}
    records, problems = [], []
    absdir = os.path.join(ROOT, EXAMPLES)
    for name in sorted(os.listdir(absdir)) if os.path.isdir(absdir) else []:
        if not name.endswith(".md"):
            continue
        table = prefixes.get(name.split("-", 1)[0])
        rel = os.path.join(EXAMPLES, name)
        if not table:
            problems.append((rel, "example file names start with com-, evt- or rev-"))
            continue
        try:
            meta, body = split_frontmatter(read(rel))
        except YamlError as e:
            problems.append((rel, f"frontmatter: {e}"))
            continue
        records.append(Record(rel, table, meta or {}, body))
    return records, problems


def cmd_next_id(prefix):
    schema, _ = load_all()
    tables = {spec["prefix"]: t for t, spec in schema["tables"].items()}
    if prefix not in tables:
        print(f"usage: next-id {'|'.join(tables)}")
        return 2
    records, _ = load(schema, {tables[prefix]: schema["tables"][tables[prefix]]["folder"]})
    nums = [int(r.meta["id"].split("-")[1]) for r in records
            if isinstance(r.meta.get("id"), str) and re.fullmatch(prefix + r"-\d{4}", r.meta["id"])]
    print(f"{prefix}-{max(nums + [0]) + 1:04d}")
    return 0


def cmd_export():
    schema, vocab = load_all()
    records, problems = load(schema, registry_folders(schema))
    rep = Report()
    validate(schema, vocab, records, rep)
    if problems or rep.errors:
        print("Fix the validation errors first: python3 scripts/registry.py validate")
        return 1
    out_dir = os.path.join(ROOT, "exports")
    os.makedirs(out_dir, exist_ok=True)
    rows = {}
    for r in records:
        fields = schema[r.table]
        row = {"id": r.meta["id"]}
        for name, spec in fields.items():
            value = r.meta.get(name)
            if spec["type"] == "list<object>":
                for pos, child in enumerate(value or []):
                    child_row = {f"{r.table}_id": r.meta["id"], "position": pos}
                    child_row.update({k: child.get(k) for k in schema[spec["object"]]})
                    rows.setdefault(f"{r.table}_{name}", []).append(child_row)
            elif name != "id":
                row[name] = value
        row["body_markdown"] = r.body.strip()
        rows.setdefault(r.table, []).append(row)
    for table in list(schema["tables"]) + sorted(k for k in rows if k not in schema["tables"]):
        path = os.path.join(out_dir, f"{table}.jsonl")
        with open(path, "w", encoding="utf-8") as f:
            for row in rows.get(table, []):
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"exports/{table}.jsonl  {len(rows.get(table, []))} row(s)")
    return 0


def cmd_coverage():
    schema, vocab = load_all()
    records, _ = load(schema, {"community": schema["tables"]["community"]["folder"]})
    live = [r for r in records if r.meta.get("status") in ("active", "unverified")]
    priority = schema.get("rules", {}).get("rollout", [])
    regions = priority + sorted({g for r in live for g in (r.meta.get("regions") or [])} - set(priority))
    areas = list(vocab["focus_area"])
    grid = {(g, a): 0 for g in regions for a in areas}
    for r in live:
        for g in r.meta.get("regions") or []:
            for a in r.meta.get("focus_areas") or []:
                if (g, a) in grid:
                    grid[(g, a)] += 1
    width = max(len(a) for a in areas)
    print("Active or unverified communities, by focus area (rows) and region (columns).")
    print("A 0 in a rollout region is a gap worth a look.\n")
    print(" " * width + "  " + "  ".join(f"{g:>6}" for g in regions))
    for a in areas:
        print(f"{a:<{width}}  " + "  ".join(f"{grid[(g, a)]:>6}" for g in regions))
    return 0


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "validate"
    try:
        if cmd == "validate":
            return cmd_validate()
        if cmd == "next-id":
            return cmd_next_id(argv[2] if len(argv) > 2 else "")
        if cmd == "export":
            return cmd_export()
        if cmd == "coverage":
            return cmd_coverage()
    except YamlError as e:
        print(f"schema problem: {e}")
        return 2
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
