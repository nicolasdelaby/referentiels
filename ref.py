#!/usr/bin/env python3
"""ref.py — a tool for process reference frameworks (guardrail: no framework ID or title without it).

One folder per publisher, per framework, per version — <publisher>/<framework>/v<version>/:
  apqc/pcf-cross-industry/framework.json             version in use, date of the last check
  apqc/pcf-cross-industry/GUIDE.md                    our guide to this framework (hand-written)
  apqc/pcf-cross-industry/v8.0/source/                the original: the publisher's file, or our own source
  apqc/pcf-cross-industry/v8.0/elements.csv           the elements (generated; same format for every framework)
  apqc/pcf-cross-industry/v8.0/metrics.csv            the metrics with their formula (generated)
  apqc/pcf-cross-industry/v8.0/details.csv            extra fields per element, when the source has some (generated)
  apqc/pcf-cross-industry/v8.0/version.json           dates, counts, copyright notice (generated)
  apqc/pcf-cross-industry/v8.0/md/                    human-readable version (generated)
  FRAMEWORKS.md                                       list of the frameworks present (generated)

Every command accepts  --ref <publisher/framework>  (default: apqc/pcf-cross-industry)
and  --v <version>  (default: the version in use).

Reading (standard Python, nothing to install):
  ref.py list                         frameworks and versions present, with the check status
  ref.py search "invoice" [--def]     elements whose title (or definition and details, with --def) contains the text
  ref.py show 9.5 | 10732             one element, its parent, its children, its definition, its details
  ref.py tree 9.0 [--level 3]         the subtree down to the given level (1 = category … 5 = task)
  ref.py metrics 9.2.2                the metrics of an element, with their formula
  ref.py check mapping.csv            checks a mapping sheet (column id, and name if present)
  ref.py compare 7.4 8.0              what was added, removed, renamed or moved between two versions
  ref.py overlap <folder> [--n 6]     word sequences our own descriptions share with the texts in <folder>

Updating:
  uv run --no-project --with openpyxl python ref.py import "<APQC Excel>.xlsx"
                                      framework detected from the file (« RETAIL PROCESS CLASSIFICATION
                                      FRAMEWORK » → apqc/pcf-retail); stored in v<version>/source/
  ref.py import <publisher>/<framework>/v<version>/source/source.json
                                      a framework written by this repository's contributors (no publisher
                                      file): source.json names its CSV files (standard Python)
  ref.py mark-checked                 records that we checked today that no newer version exists
  ref.py md                           regenerates the Markdown from the CSV files

The hierarchy ID (9.5.2) can change between versions; the ID (10732, ITIL2011-SO-INC) is stable:
our files always link to a framework through the ID.
"""
import csv, json, re, shutil, sys, datetime, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE
DEFAULT = "apqc/pcf-cross-industry"
CHECK_DAYS = 90          # beyond that, check again with the publisher that no newer version exists
ELEMENT_COLS = ["id", "hierarchy_id", "level", "name", "change_details", "description"]
METRIC_COLS = ["id", "hierarchy_id", "category", "metric_id", "metric", "formula", "unit"]


# ---------- options and locations ----------

def option(args, name, default=None):
    if name in args:
        i = args.index(name)
        if i + 1 >= len(args):
            sys.exit(f"Option {name} needs a value (ref.py --help).")
        v = args[i + 1]; del args[i:i + 2]; return v
    return default


def need(args, n, usage):
    if len(args) < n:
        sys.exit(f"Usage: ref.py {usage}")


def vt(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


def fw_json(ref):
    return BASE / ref / "framework.json"


def present():
    return sorted(BASE.glob("*/*/framework.json"))


def read_fw(ref):
    p = fw_json(ref)
    if not p.exists():
        avail = ", ".join(str(x.parent.relative_to(BASE)) for x in present()) or "none"
        sys.exit(f"Framework « {ref} » not found (present: {avail}).")
    return json.loads(p.read_text())


def folder(ref, version=None):
    j = read_fw(ref); v = version or j["current_version"]
    if not (BASE / ref / f"v{v}").is_dir():
        sys.exit(f"Version {v} of {ref} not in the repository (present: {', '.join(j['versions'])}).")
    return BASE / ref / f"v{v}"


def meta(ref, version=None):
    return json.loads((folder(ref, version) / "version.json").read_text())


def read_csv(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load(ref, version=None):
    return read_csv(folder(ref, version) / "elements.csv")


def metrics(ref, version=None):
    by = {}
    for r in read_csv(folder(ref, version) / "metrics.csv"):
        by.setdefault(r["id"], []).append(r)
    return by


def details(ref, version=None):
    p = folder(ref, version) / "details.csv"
    return {r["id"]: r for r in read_csv(p)} if p.exists() else {}


def is_apqc(ref):
    return ref.startswith("apqc/")


def nice(title, ref):
    """APQC writes its titles in capitals; other titles are kept as written (ITIL stays ITIL)."""
    return title.title() if is_apqc(ref) and title.isupper() else title


def label(col):
    return col.replace("_", " ").capitalize()


def level(h):
    return 1 if h.endswith(".0") and h.count(".") == 1 else h.count(".") + 1


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def line(r, with_def=False):
    i = r["id"]; w = 6 if i.isdigit() else 18          # APQC IDs are numbers (right-aligned), others are codes
    s = f'{r["hierarchy_id"]:<12} {i:>{w}}  ' if w == 6 else f'{r["hierarchy_id"]:<12} {i:<{w}}  '
    s += f'{"  " * (int(r["level"]) - 1)}{r["name"]}'
    return s + (f'\n{"":{15 + w}}{r["description"][:220]}' if with_def and r["description"] else "")


def find(rows, key, ref):
    for r in rows:
        if key in (r["id"], r["hierarchy_id"]):
            return r
    sys.exit(f"Not found in {ref}: {key}")


def warn(ref):
    j = read_fw(ref)
    if j.get("frozen"):
        return                      # the publisher no longer revises this version: nothing to check
    age = (datetime.date.today() - datetime.date.fromisoformat(j["last_checked"])).days
    if age > CHECK_DAYS:
        where = "on apqc.org/pcf" if is_apqc(ref) else "with the publisher"
        print(f"⚠️  {ref} {j['current_version']} last checked {age} days ago (> {CHECK_DAYS}): check {where} "
              f"that no newer version exists, then `ref.py mark-checked --ref {ref}`.", file=sys.stderr)


def register(ref, title, version, frozen=False):
    """framework.json: versions kept, version in use, date of the last check."""
    p = fw_json(ref)
    j = json.loads(p.read_text()) if p.exists() else {"framework": ref, "title": title}
    vs = sorted(set(j.get("versions", [])) | {version}, key=vt)
    j.update(versions=vs, current_version=vs[-1], last_checked=datetime.date.today().isoformat())
    if frozen:
        j["frozen"] = True
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")


def write_rows(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(cols); w.writerows(rows)


# ---------- importing ----------

def do_import(path, ref=None):
    p = Path(path).expanduser().resolve()
    if p.is_dir():
        p = p / "source.json"
    if p.suffix == ".xlsx":
        return import_apqc(p, ref)
    if p.name == "source.json" and p.exists():
        return import_own(p)
    sys.exit(f"Cannot import {path}: ref.py reads an APQC Excel file (.xlsx) or a source.json "
             f"(a framework written by this repository's contributors — see CLAUDE.md).")


def import_apqc(xlsx, ref=None):
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    title = version = generated = compared = None
    for r in wb["Introduction"].iter_rows(values_only=True):
        for c in r:
            c = str(c or "").strip()
            if c.endswith("PROCESS CLASSIFICATION FRAMEWORK"): title = c
            if c.startswith("VERSION NUMBER"): version = c.split()[-1]
            if c.startswith("GENERATED ON"): generated = datetime.datetime.strptime(c.split()[-1], "%m/%d/%Y").date().isoformat()
            if c.startswith("COMPARED TO"): compared = c.split()[-1]
    if not version:
        sys.exit("Unrecognised file: no « VERSION NUMBER » in the Introduction sheet.")
    ref = ref or "apqc/pcf-" + slug(title.replace("PROCESS CLASSIFICATION FRAMEWORK", ""))
    d = BASE / ref / f"v{version}"
    (d / "source").mkdir(parents=True, exist_ok=True)
    if xlsx.parent != (d / "source").resolve():
        shutil.copy2(xlsx, d / "source" / xlsx.name)

    rows = list(wb["Combined"].iter_rows(values_only=True))
    hdr = [str(h).strip() for h in rows[0]]
    ix = {k: hdr.index(k) for k in ("PCF ID", "Hierarchy ID", "Name", "Change Details", "Element Description")}
    el = []
    for r in rows[1:]:
        if r[ix["PCF ID"]] is None:
            continue
        h = str(r[ix["Hierarchy ID"]]).strip()
        el.append([str(r[ix["PCF ID"]]).strip(), h, level(h), str(r[ix["Name"]]).strip(),
                   r[ix["Change Details"]] or "", (r[ix["Element Description"]] or "").strip()])
    write_rows(d / "elements.csv", ELEMENT_COLS, el)
    me = []
    if "Metrics" in wb.sheetnames:
        for r in list(wb["Metrics"].iter_rows(values_only=True))[1:]:
            if r[0] is None:
                continue
            me.append([str(r[0]).strip(), str(r[1]).strip(), r[3] or "", str(r[4] or "").strip(),
                       (r[5] or "").strip(), (r[6] or "").strip(), (r[7] or "").strip()])
    write_rows(d / "metrics.csv", METRIC_COLS, me)
    notice = [str(c) for s in wb.sheetnames if "Copyright" in s for r in wb[s].iter_rows(values_only=True)
              for c in r if c and "©" in str(c)]
    (d / "version.json").write_text(json.dumps({
        "framework": ref, "title": title, "version": version, "generated_on": generated, "compared_to": compared,
        "source": xlsx.name, "elements": len(el), "metrics": len(me), "imported_on": datetime.date.today().isoformat(),
        "notice": notice[0] if notice else ""}, ensure_ascii=False, indent=2) + "\n")
    register(ref, title, version)
    print(f"{ref} {version} (generated on {generated}, compared to {compared}): {len(el)} elements, "
          f"{len(me)} metrics → {d.relative_to(HERE)}")
    write_md(ref, version)
    write_index()


def import_own(sj):
    """A framework whose source is written by this repository's contributors (no publisher file to read).

    source.json names the framework, its version, its notice and two CSV files:
      elements: id, hierarchy_id, name, description [, any other column → details.csv]
      metrics:  id, category, metric_id, metric, formula, unit            (optional)
    Everything is checked before anything is written: a faulty source writes nothing.
    """
    try:
        src = json.loads(sj.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"✗ {sj}: not valid JSON ({e}).")
    missing = [k for k in ("framework", "title", "version", "elements", "notice") if not src.get(k)]
    if missing:
        sys.exit(f"✗ {sj}: missing {', '.join(missing)}.")
    ref, version = src["framework"], str(src["version"])
    errs = []

    def need_cols(rows, path, cols):
        have = set(rows[0]) if rows else set()
        if not rows:
            errs.append(f"{path.name}: no line")
        elif not set(cols) <= have:
            errs.append(f"{path.name}: missing column(s) {', '.join(c for c in cols if c not in have)}")
        return bool(rows) and set(cols) <= have

    hier = r"\d+(\.\d+)+"
    ep = sj.parent / src["elements"]
    if not ep.exists():
        sys.exit(f"✗ {ep} not found.")
    el = read_csv(ep)
    ok = need_cols(el, ep, ["id", "hierarchy_id", "name", "description"])
    by_h, seen = {}, set()
    for i, r in enumerate(el if ok else [], start=2):
        r = {k: (v or "").strip() for k, v in r.items()}
        for k in ("id", "hierarchy_id", "name", "description"):
            if not r[k]:
                errs.append(f"{ep.name} line {i}: empty {k}")
        if r["id"] in seen:
            errs.append(f"{ep.name} line {i}: id {r['id']} used twice")
        if r["hierarchy_id"] in by_h:
            errs.append(f"{ep.name} line {i}: hierarchy_id {r['hierarchy_id']} used twice")
        if r["hierarchy_id"] and not re.fullmatch(hier, r["hierarchy_id"]):
            errs.append(f"{ep.name} line {i}: hierarchy_id « {r['hierarchy_id']} » is not like 1.0, 1.1, 1.1.1")
        seen.add(r["id"]); by_h[r["hierarchy_id"]] = r
    for h, r in by_h.items():
        if not re.fullmatch(hier, h):
            continue
        n = level(h)
        par = h.rsplit(".", 1)[0] if n > 2 else (h.split(".")[0] + ".0" if n == 2 else None)
        if par and par not in by_h:
            errs.append(f"{ep.name}: {h} ({r['id']}) has no parent {par}")

    me = []
    if src.get("metrics"):
        mp = sj.parent / src["metrics"]
        if not mp.exists():
            sys.exit(f"✗ {mp} not found.")
        me = read_csv(mp)
        mids = set()
        if need_cols(me, mp, ["id", "category", "metric_id", "metric", "formula", "unit"]):
            for i, m in enumerate(me, start=2):
                if m["id"] not in seen:
                    errs.append(f"{mp.name} line {i}: id {m['id']} is not an element")
                if not m["metric_id"] or m["metric_id"] in mids:
                    errs.append(f"{mp.name} line {i}: metric_id « {m['metric_id']} » empty or used twice")
                if not m["metric"]:
                    errs.append(f"{mp.name} line {i}: empty metric")
                mids.add(m["metric_id"])
    if errs:
        for e in errs:
            print(f"✗ {e}")
        sys.exit(f"✗ {len(errs)} problem(s) in the source: nothing written.")

    d = BASE / ref / f"v{version}"
    if sj.parent.resolve() != (d / "source").resolve():
        sys.exit(f"✗ {sj} must sit in {ref}/v{version}/source/: the source stays next to what it generates.")
    ids_h = {r["id"]: r["hierarchy_id"] for r in el}
    write_rows(d / "elements.csv", ELEMENT_COLS,
               [[r["id"], r["hierarchy_id"], level(r["hierarchy_id"]), r["name"], r.get("change_details", ""),
                 r["description"]] for r in el])
    extra = [c for c in el[0] if c not in ELEMENT_COLS]
    if extra:
        write_rows(d / "details.csv", ["id"] + extra, [[r["id"]] + [r[c] for c in extra] for r in el])
    elif (d / "details.csv").exists():
        (d / "details.csv").unlink()
    write_rows(d / "metrics.csv", METRIC_COLS,
               [[m["id"], ids_h[m["id"]], m["category"], m["metric_id"], m["metric"], m["formula"], m["unit"]]
                for m in me])
    (d / "version.json").write_text(json.dumps({
        "framework": ref, "title": src["title"], "version": version, "generated_on": src.get("dated"),
        "compared_to": src.get("compared_to"), "source": sj.name, "elements": len(el), "metrics": len(me),
        "imported_on": datetime.date.today().isoformat(), "provenance": src.get("provenance", ""),
        "notice": src["notice"]}, ensure_ascii=False, indent=2) + "\n")
    register(ref, src["title"], version, frozen=bool(src.get("frozen")))
    print(f"{ref} {version}: {len(el)} elements, {len(me)} metrics" + (f", details ({', '.join(extra)})" if extra else "")
          + f" → {d.relative_to(HERE)}")
    write_md(ref, version)
    write_index()


# ---------- Markdown ----------

def write_md(ref, version=None):
    """One Markdown file per category + an index, in v<version>/md/. Generated: do not edit."""
    mt = meta(ref, version); rows = load(ref, version); mets = metrics(ref, version); dets = details(ref, version)
    d = folder(ref, version) / "md"; d.mkdir(exist_ok=True)
    for old in d.glob("*.md"):
        old.unlink()
    cats = [r for r in rows if r["level"] == "1"]
    apqc = is_apqc(ref); title = nice(mt["title"], ref)
    if apqc:
        cite = f"APQC, *{title}*, version {mt['version']} (file dated {mt['generated_on']})."
    else:
        cite = f"*{title}*. {mt.get('provenance', '')}".strip()
    foot = f"\n---\n\nSource: {cite} Generated by `ref.py`: do not edit by hand.\n\n{mt['notice']}\n"

    def block(pid):
        l = mets.get(pid, [])
        if not l:
            return ""
        return (f"\n<details><summary>{'APQC metrics' if apqc else 'Metrics'} ({len(l)})</summary>\n\n"
                + "".join(f"- {x['metric']} — *{x['formula']}* ({x['unit']}) · {x['category']} · `{x['metric_id']}`\n" for x in l)
                + "\n</details>\n")

    def more(pid):
        x = dets.get(pid)
        if not x:
            return ""
        return "\n" + "".join(f"- **{label(k)}**: {v}\n" for k, v in x.items() if k != "id" and v)

    if apqc:
        index = [f"# {title} {mt['version']} — index\n",
                 f"{mt['elements']} elements on 5 levels: category (#), process group (##), process (###), activity "
                 f"(bullet), task (sub-bullet). Each element: hierarchy ID · official title · `PCF ID` (stable across "
                 f"versions) · definition · metrics ({mt['metrics']} in total).\n",
                 "| # | Category | Process groups | Processes | Elements |", "|---|---|---|---|---|"]
    else:
        depth = max(int(r["level"]) for r in rows)
        index = [f"# {title} — index\n",
                 f"{mt['elements']} elements on {depth} levels. Each element: hierarchy ID · title · `ID` (stable "
                 f"across versions) · description" + (" · details" if dets else "")
                 + f" · metrics ({mt['metrics']} in total).\n",
                 "| # | Category | Elements |", "|---|---|---|"]
    for c in cats:
        h = c["hierarchy_id"]; pref = h[:-2] + "."
        sub = [r for r in rows if r is not c and r["hierarchy_id"].startswith(pref)]   # « 1.0 » starts with « 1. » too
        fn = f"{int(float(h)):02d}-{slug(c['name'])}.md"
        if apqc:
            index.append(f"| {h} | [{c['name']}]({fn}) | {sum(r['level'] == '2' for r in sub)} | "
                         f"{sum(r['level'] == '3' for r in sub)} | {len(sub) + 1} |")
        else:
            index.append(f"| {h} | [{c['name']}]({fn}) | {len(sub) + 1} |")
        out = [f"# {h} {c['name']} `{c['id']}`\n", c["description"] + "\n", block(c["id"])]
        for r in sub:
            n = int(r["level"]); t = f"{r['hierarchy_id']} {r['name']} `{r['id']}`"
            if n == 2:
                out.append(f"\n## {t}\n\n{r['description']}\n{more(r['id'])}{block(r['id'])}")
            elif n == 3:
                out.append(f"\n### {t}\n\n{r['description']}\n{more(r['id'])}{block(r['id'])}\n")
            elif n == 4:
                out.append(f"- **{t}** — {r['description']}\n")
            else:
                out.append(f"  - {t} — {r['description']}\n")
        (d / fn).write_text("\n".join(out) + foot, encoding="utf-8")
    (d / "README.md").write_text("\n".join(index) + "\n" + foot, encoding="utf-8")
    # The CSV files cannot carry the notice themselves: it sits next to them, as the licence requires.
    if apqc:
        body = (f"Every file in this folder (`source/`, `elements.csv`, `metrics.csv`, `version.json`, `md/`) is the "
                f"publisher's framework or a derivative of it, distributed under the publisher's licence below — not "
                f"under the licence of this repository's code. Source file: `source/{mt['source']}` "
                f"(dated {mt['generated_on']}). Generated by `ref.py`: do not edit by hand.")
    else:
        body = (f"{mt.get('provenance', '')} Source: `source/{mt['source']}` and the CSV files it names, written by "
                f"hand; everything else in this folder is generated from them by `ref.py`: do not edit by hand.").strip()
    head = title if mt["version"] in title else f"{title} {mt['version']}"
    (folder(ref, version) / "NOTICE.md").write_text(f"# Notice — {head}\n\n{body}\n\n{mt['notice']}\n", encoding="utf-8")
    print(f"Markdown: {len(cats)} categories + index → {d.relative_to(HERE)}/")


def write_index():
    """FRAMEWORKS.md: the frameworks present. Generated."""
    lines = ["# Frameworks in this repository\n", "Generated by `ref.py` (do not edit by hand).\n",
             "| Framework | Version in use | Versions kept | Elements | Metrics | Last checked | Read | Guide |",
             "|---|---|---|---|---|---|---|---|"]
    for p in present():
        j = json.loads(p.read_text()); ref = j["framework"]; mt = meta(ref)
        checked = "frozen (no newer version)" if j.get("frozen") else j["last_checked"]
        lines.append(f"| {nice(j['title'], ref)} (`{ref}`) | {j['current_version']} | {', '.join(j['versions'])} | "
                     f"{mt['elements']} | {mt['metrics']} | {checked} | "
                     f"[index]({ref}/v{j['current_version']}/md/README.md) | "
                     + (f"[GUIDE]({ref}/GUIDE.md) |" if (BASE / ref / "GUIDE.md").exists() else "— |"))
    (BASE / "FRAMEWORKS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------- commands ----------

def main(a):
    a = list(a)
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return
    explicit = "--ref" in a
    ref = option(a, "--ref", DEFAULT); ver = option(a, "--v")
    cmd, args = a[0], a[1:]
    if cmd == "import":
        need(args, 1, 'import "<APQC Excel>.xlsx" | <publisher>/<framework>/v<version>/source/source.json')
        do_import(args[0], ref if explicit else None); return
    if cmd == "list":
        for p in present():
            j = json.loads(p.read_text())
            checked = "frozen" if j.get("frozen") else f"last checked {j['last_checked']}"
            print(f"{j['framework']:<26} in use {j['current_version']:<6} versions {', '.join(j['versions']):<14} "
                  f"{checked}")
            warn(j["framework"])
        return
    if cmd == "mark-checked":
        j = read_fw(ref); j["last_checked"] = datetime.date.today().isoformat()
        fw_json(ref).write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); write_index()
        print(f"{ref}: check recorded."); return
    if cmd == "md":
        write_md(ref, ver); write_index(); return
    warn(ref)
    if cmd == "compare":
        need(args, 2, "compare <old version> <new version>   e.g. compare 7.4 8.0")
        va, vb = args[0], args[1]
        A = {r["id"]: r for r in load(ref, va)}; B = {r["id"]: r for r in load(ref, vb)}
        for pid in sorted(B.keys() - A.keys(), key=lambda k: vt(B[k]["hierarchy_id"])):
            print("+ added    ", line(B[pid]).strip())
        for pid in sorted(A.keys() - B.keys(), key=lambda k: vt(A[k]["hierarchy_id"])):
            print("- removed  ", line(A[pid]).strip())
        for pid in sorted(A.keys() & B.keys(), key=lambda k: vt(B[k]["hierarchy_id"])):
            if A[pid]["name"] != B[pid]["name"]:
                print("~ renamed  ", line(B[pid]).strip(), f"  (was: {A[pid]['name']})")
            elif A[pid]["hierarchy_id"] != B[pid]["hierarchy_id"]:
                print("→ moved    ", line(B[pid]).strip(), f"  (was: {A[pid]['hierarchy_id']})")
        return
    usage = {"search": 'search "<text>" [--def]', "show": "show <hierarchy ID | ID>",
             "tree": "tree <hierarchy ID | ID> [--level 1-5]", "metrics": "metrics <hierarchy ID | ID>",
             "check": "check <mapping.csv>", "overlap": "overlap <folder of texts> [--n 6]"}
    if cmd not in usage:
        sys.exit(f"Unknown command: {cmd} (ref.py --help)")
    n_words = option(args, "--n", "6")
    need(args, 1, usage[cmd])
    rows = load(ref, ver)
    if cmd == "search":
        q = args[0].lower(); d = "--def" in args; dets = details(ref, ver) if d else {}
        hits = [r for r in rows if q in r["name"].lower() or (d and q in r["description"].lower())
                or any(q in v.lower() for k, v in dets.get(r["id"], {}).items() if k != "id")]
        for r in hits:
            print(line(r))
        print(f"— {len(hits)} element(s)", file=sys.stderr)
    elif cmd == "show":
        r = find(rows, args[0], ref); h = r["hierarchy_id"]; n = level(h)
        par = h.rsplit(".", 1)[0] if n > 2 else (h.split(".")[0] + ".0" if n == 2 else None)
        if par:
            print("parent  ", line(find(rows, par, ref)).strip())
        print("element ", line(r, True).strip())
        for k, v in details(ref, ver).get(r["id"], {}).items():
            if k != "id" and v:
                print(f"         {label(k) + ':':<16}{v}")
        pref = h[:-2] if n == 1 else h
        for c in rows:
            if int(c["level"]) == n + 1 and c["hierarchy_id"].startswith(pref + "."):
                print("  child ", line(c).strip())
    elif cmd == "tree":
        r = find(rows, args[0], ref); n = int(option(args, "--level", "3"))
        h = r["hierarchy_id"]; pref = h[:-2] if level(h) == 1 else h
        for c in rows:
            if (c is r or c["hierarchy_id"].startswith(pref + ".")) and int(c["level"]) <= n:
                print(line(c))
    elif cmd == "metrics":
        r = find(rows, args[0], ref); l = metrics(ref, ver).get(r["id"], [])
        print(line(r).strip())
        for x in l:
            print(f"  · {x['metric']}\n      = {x['formula']} ({x['unit']}) [{x['category']}]")
        print(f"— {len(l)} metric(s)", file=sys.stderr)
    elif cmd == "check":
        check(args[0], rows, ref, meta(ref, ver)["version"])
    elif cmd == "overlap":
        if not n_words.isdigit() or int(n_words) < 3:
            sys.exit("Option --n takes a number of words, 3 or more.")
        overlap(args[0], rows, ref, ver, int(n_words))


def check(path, rows, ref, v):
    """Checks a mapping sheet. Fails closed: a file it cannot read is an error, never « all good »."""
    ids = {r["id"]: r for r in rows}; by_h = {r["hierarchy_id"]: r for r in rows}
    with open(path, newline="", encoding="utf-8-sig") as f:      # -sig: Excel's « CSV UTF-8 » starts with a BOM
        text = f.read()
    try:
        dialect = csv.Sniffer().sniff(text.split("\n", 1)[0], delimiters=",;\t")   # French Excel writes « ; »
    except csv.Error:
        dialect = csv.excel
    reader = csv.DictReader(text.splitlines(), dialect=dialect)
    cols = {(c or "").strip().lower(): c for c in reader.fieldnames or []}
    key = "id" if "id" in cols else "pcf_id" if "pcf_id" in cols else None    # pcf_id: sheets made before v2.0
    if not key:
        sys.exit(f"✗ {path}: no « id » column (columns read: {', '.join(reader.fieldnames or []) or 'none'}). "
                 f"Expected: id, name, observed_task, automation, tools, hours_per_year, status, source")
    c_id, c_name = cols[key], cols.get("name")
    ko = ok = out = 0
    for i, l in enumerate(reader, start=2):
        if not any((x or "").strip() for x in l.values() if isinstance(x, str)):
            continue                                              # empty row left by Excel (« ;;;; »)
        pid = (l.get(c_id) or "").strip()
        if not pid:
            ko += 1; print(f"✗ line {i}: empty {key} (write an ID or « out of scope »)"); continue
        if pid.lower() == "out of scope":
            out += 1; continue
        if pid not in ids:
            ko += 1; hint = (f" — {pid} is a hierarchy ID: its ID is {by_h[pid]['id']} "
                             f"(« {by_h[pid]['name']} »)") if pid in by_h else ""
            print(f"✗ line {i}: ID {pid} not in {ref} {v}{hint}")
        elif c_name and (l.get(c_name) or "").strip() and l[c_name].strip() != ids[pid]["name"]:
            ko += 1; print(f"✗ line {i}: title differs from the framework for {pid} → « {ids[pid]['name']} »")
        else:
            ok += 1
    total = ok + ko + out
    if not total:
        sys.exit(f"✗ {path}: no line to check.")
    print(f"{total} line(s) read: {ok} correct, {out} out of scope, {ko} problem(s) — {ref} {v}")
    print("✓ all good" if not ko else "✗ to fix"); sys.exit(1 if ko else 0)


def overlap(path, rows, ref, ver, n):
    """Word sequences that our own texts share with third-party texts kept locally (never in the repository).

    For frameworks written by contributors: what we wrote must not copy anyone. Compared: descriptions,
    details (except lists of names: type, interfaces, owner role) and metrics. Fails closed on an empty folder.
    """
    words = lambda s: re.findall(r"[a-z0-9]+", s.lower())
    grams = lambda t: {" ".join(t[i:i + n]) for i in range(len(t) - n + 1)}
    files = [p for p in Path(path).expanduser().rglob("*")
             if p.is_file() and p.suffix in (".txt", ".md", ".html", ".htm")]
    theirs = set()
    for p in files:
        theirs |= grams(words(p.read_text(encoding="utf-8", errors="ignore")))
    if not theirs:
        sys.exit(f"✗ {path}: no text to compare with (.txt, .md, .html files).")
    skip = {"id", "type", "interfaces", "owner_role"}
    ours = [(r["id"], "description", r["description"]) for r in rows]
    ours += [(i, k, v) for i, x in details(ref, ver).items() for k, v in x.items() if k not in skip]
    ours += [(m["id"], f"metric {m['metric_id']}", f"{m['metric']} {m['formula']}")
             for l in metrics(ref, ver).values() for m in l]
    hits = 0
    for i, k, v in ours:
        g = sorted(grams(words(v)) & theirs)
        if g:
            hits += 1; print(f"✗ {i} {k}: « {g[0]} »" + (f" (+{len(g) - 1})" if len(g) > 1 else ""))
    print(f"{len(ours)} field(s) compared with {len(files)} file(s): {hits} sharing a {n}-word sequence — {ref}")
    print("✓ no shared sequence" if not hits else "✗ to rewrite in our own words"); sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
