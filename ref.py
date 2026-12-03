#!/usr/bin/env python3
"""ref.py — a tool for process reference frameworks (guardrail: no framework ID or title without it).

One folder per publisher, per framework, per version — <publisher>/<framework>/v<version>/:
  apqc/pcf-cross-industry/framework.json             version in use, date of the last check
  apqc/pcf-cross-industry/GUIDE.md                    our guide to this framework (hand-written)
  apqc/pcf-cross-industry/v8.0/source/                the official file, as downloaded
  apqc/pcf-cross-industry/v8.0/elements.csv           the elements (generated; same format for every framework)
  apqc/pcf-cross-industry/v8.0/metrics.csv            the metrics with their formula (generated)
  apqc/pcf-cross-industry/v8.0/version.json           dates, counts, copyright notice (generated)
  apqc/pcf-cross-industry/v8.0/md/                    human-readable version (generated)
  FRAMEWORKS.md                                       list of the frameworks present (generated)

Every command accepts  --ref <publisher/framework>  (default: apqc/pcf-cross-industry)
and  --v <version>  (default: the version in use).

Reading (standard Python, nothing to install):
  ref.py list                         frameworks and versions present, with the check status
  ref.py search "invoice" [--def]     elements whose title (or definition, with --def) contains the text
  ref.py show 9.5 | 10732             one element, its parent, its children, its definition
  ref.py tree 9.0 [--level 3]         the subtree down to the given level (1 = category … 5 = task)
  ref.py metrics 9.2.2                the official metrics of an element, with their formula
  ref.py check mapping.csv            checks a mapping sheet (column pcf_id, and name if present)
  ref.py compare 7.4 8.0              what was added, removed, renamed or moved between two versions

Updating (needs openpyxl, through uv):
  uv run --no-project --with openpyxl python ref.py import "<APQC Excel>.xlsx"
                                      framework detected from the file (« RETAIL PROCESS CLASSIFICATION
                                      FRAMEWORK » → apqc/pcf-retail); stored in v<version>/source/
  ref.py mark-checked                 records that we checked today that no newer version exists
  ref.py md                           regenerates the Markdown from the CSV files

The hierarchy ID (9.5.2) changes between versions; the PCF ID (10732) is stable:
our files always link to a framework through the ID.
"""
import csv, json, re, shutil, sys, datetime, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE
DEFAULT = "apqc/pcf-cross-industry"
CHECK_DAYS = 90          # beyond that, check again on apqc.org that no newer version exists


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


def load(ref, version=None):
    with open(folder(ref, version) / "elements.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def metrics(ref, version=None):
    by = {}
    with open(folder(ref, version) / "metrics.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            by.setdefault(r["pcf_id"], []).append(r)
    return by


def level(h):
    return 1 if h.endswith(".0") and h.count(".") == 1 else h.count(".") + 1


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def line(r, with_def=False):
    s = f'{r["hierarchy_id"]:<12} {r["pcf_id"]:>6}  {"  " * (int(r["level"]) - 1)}{r["name"]}'
    return s + (f'\n{"":21}{r["description"][:220]}' if with_def and r["description"] else "")


def find(rows, key, ref):
    for r in rows:
        if key in (r["pcf_id"], r["hierarchy_id"]):
            return r
    sys.exit(f"Not found in {ref}: {key}")


def warn(ref):
    j = read_fw(ref)
    age = (datetime.date.today() - datetime.date.fromisoformat(j["last_checked"])).days
    if age > CHECK_DAYS:
        print(f"⚠️  {ref} {j['current_version']} last checked {age} days ago (> {CHECK_DAYS}): check on "
              f"apqc.org/pcf that no newer version exists, then `ref.py mark-checked --ref {ref}`.", file=sys.stderr)


# ---------- importing an APQC file ----------

def do_import(xlsx, ref=None):
    import openpyxl
    xlsx = Path(xlsx).expanduser().resolve()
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
    n = 0
    with open(d / "elements.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pcf_id", "hierarchy_id", "level", "name", "change_details", "description"])
        for r in rows[1:]:
            if r[ix["PCF ID"]] is None:
                continue
            h = str(r[ix["Hierarchy ID"]]).strip(); n += 1
            w.writerow([str(r[ix["PCF ID"]]).strip(), h, level(h), str(r[ix["Name"]]).strip(),
                        r[ix["Change Details"]] or "", (r[ix["Element Description"]] or "").strip()])
    m = 0
    with open(d / "metrics.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pcf_id", "hierarchy_id", "category", "metric_id", "metric", "formula", "unit"])
        if "Metrics" in wb.sheetnames:
            for r in list(wb["Metrics"].iter_rows(values_only=True))[1:]:
                if r[0] is None:
                    continue
                m += 1
                w.writerow([str(r[0]).strip(), str(r[1]).strip(), r[3] or "", str(r[4] or "").strip(),
                            (r[5] or "").strip(), (r[6] or "").strip(), (r[7] or "").strip()])
    notice = [str(c) for s in wb.sheetnames if "Copyright" in s for r in wb[s].iter_rows(values_only=True)
              for c in r if c and "©" in str(c)]
    (d / "version.json").write_text(json.dumps({
        "framework": ref, "title": title, "version": version, "generated_on": generated, "compared_to": compared,
        "source": xlsx.name, "elements": n, "metrics": m, "imported_on": datetime.date.today().isoformat(),
        "notice": notice[0] if notice else ""}, ensure_ascii=False, indent=2) + "\n")

    p = fw_json(ref)
    j = json.loads(p.read_text()) if p.exists() else {"framework": ref, "title": title}
    vs = sorted(set(j.get("versions", [])) | {version}, key=vt)
    j.update(versions=vs, current_version=vs[-1], last_checked=datetime.date.today().isoformat())
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
    print(f"{ref} {version} (generated on {generated}, compared to {compared}): {n} elements, {m} metrics → {d.relative_to(HERE)}")
    write_md(ref, version)
    write_index()


# ---------- Markdown ----------

def write_md(ref, version=None):
    """One Markdown file per category + an index, in v<version>/md/. Generated: do not edit."""
    mt = meta(ref, version); rows = load(ref, version); mets = metrics(ref, version)
    d = folder(ref, version) / "md"; d.mkdir(exist_ok=True)
    for old in d.glob("*.md"):
        old.unlink()
    cats = [r for r in rows if r["level"] == "1"]
    foot = (f"\n---\n\nSource: APQC, *{mt['title'].title()}*, version {mt['version']} (file dated "
            f"{mt['generated_on']}). Generated by `ref.py`: do not edit by hand.\n\n{mt['notice']}\n")

    def block(pid):
        l = mets.get(pid, [])
        if not l:
            return ""
        return (f"\n<details><summary>APQC metrics ({len(l)})</summary>\n\n"
                + "".join(f"- {x['metric']} — *{x['formula']}* ({x['unit']}) · {x['category']} · `{x['metric_id']}`\n" for x in l)
                + "\n</details>\n")

    index = [f"# {mt['title'].title()} {mt['version']} — index\n",
             f"{mt['elements']} elements on 5 levels: category (#), process group (##), process (###), activity "
             f"(bullet), task (sub-bullet). Each element: hierarchy ID · official title · `PCF ID` (stable across "
             f"versions) · definition · metrics ({mt['metrics']} in total).\n",
             "| # | Category | Process groups | Processes | Elements |", "|---|---|---|---|---|"]
    for c in cats:
        h = c["hierarchy_id"]; pref = h[:-2] + "."
        sub = [r for r in rows if r["hierarchy_id"].startswith(pref)]
        fn = f"{int(float(h)):02d}-{slug(c['name'])}.md"
        index.append(f"| {h} | [{c['name']}]({fn}) | {sum(r['level'] == '2' for r in sub)} | "
                     f"{sum(r['level'] == '3' for r in sub)} | {len(sub) + 1} |")
        out = [f"# {h} {c['name']} `{c['pcf_id']}`\n", c["description"] + "\n", block(c["pcf_id"])]
        for r in sub:
            n = int(r["level"]); t = f"{r['hierarchy_id']} {r['name']} `{r['pcf_id']}`"
            if n == 2:
                out.append(f"\n## {t}\n\n{r['description']}\n{block(r['pcf_id'])}")
            elif n == 3:
                out.append(f"\n### {t}\n\n{r['description']}\n{block(r['pcf_id'])}\n")
            elif n == 4:
                out.append(f"- **{t}** — {r['description']}\n")
            else:
                out.append(f"  - {t} — {r['description']}\n")
        (d / fn).write_text("\n".join(out) + foot, encoding="utf-8")
    (d / "README.md").write_text("\n".join(index) + "\n" + foot, encoding="utf-8")
    # The CSV files cannot carry the notice themselves: it sits next to them, as the licence requires.
    (folder(ref, version) / "NOTICE.md").write_text(
        f"# Notice — {mt['title'].title()} {mt['version']}\n\n"
        f"Every file in this folder (`source/`, `elements.csv`, `metrics.csv`, `version.json`, `md/`) is the "
        f"publisher's framework or a derivative of it, distributed under the publisher's licence below — not "
        f"under the licence of this repository's code. Source file: `source/{mt['source']}` "
        f"(dated {mt['generated_on']}). Generated by `ref.py`: do not edit by hand.\n\n{mt['notice']}\n",
        encoding="utf-8")
    print(f"Markdown: {len(cats)} categories + index → {d.relative_to(HERE)}/")


def write_index():
    """FRAMEWORKS.md: the frameworks present. Generated."""
    lines = ["# Frameworks in this repository\n", "Generated by `ref.py` (do not edit by hand).\n",
             "| Framework | Version in use | Versions kept | Elements | Metrics | Last checked | Read | Guide |",
             "|---|---|---|---|---|---|---|---|"]
    for p in present():
        j = json.loads(p.read_text()); ref = j["framework"]; mt = meta(ref)
        lines.append(f"| {j['title'].title()} (`{ref}`) | {j['current_version']} | {', '.join(j['versions'])} | "
                     f"{mt['elements']} | {mt['metrics']} | {j['last_checked']} | "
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
        need(args, 1, 'import "<APQC Excel>.xlsx"')
        do_import(args[0], ref if explicit else None); return
    if cmd == "list":
        for p in present():
            j = json.loads(p.read_text())
            print(f"{j['framework']:<26} in use {j['current_version']:<6} versions {', '.join(j['versions']):<14} "
                  f"last checked {j['last_checked']}")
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
        A = {r["pcf_id"]: r for r in load(ref, va)}; B = {r["pcf_id"]: r for r in load(ref, vb)}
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
    usage = {"search": 'search "<text>" [--def]', "show": "show <hierarchy ID | PCF ID>",
             "tree": "tree <hierarchy ID | PCF ID> [--level 1-5]", "metrics": "metrics <hierarchy ID | PCF ID>",
             "check": "check <mapping.csv>"}
    if cmd not in usage:
        sys.exit(f"Unknown command: {cmd} (ref.py --help)")
    need(args, 1, usage[cmd])
    rows = load(ref, ver)
    if cmd == "search":
        q = args[0].lower(); d = "--def" in args
        hits = [r for r in rows if q in r["name"].lower() or (d and q in r["description"].lower())]
        for r in hits:
            print(line(r))
        print(f"— {len(hits)} element(s)", file=sys.stderr)
    elif cmd == "show":
        r = find(rows, args[0], ref); h = r["hierarchy_id"]; n = level(h)
        par = h.rsplit(".", 1)[0] if n > 2 else (h.split(".")[0] + ".0" if n == 2 else None)
        if par:
            print("parent  ", line(find(rows, par, ref)).strip())
        print("element ", line(r, True).strip())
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
        r = find(rows, args[0], ref); l = metrics(ref, ver).get(r["pcf_id"], [])
        print(line(r).strip())
        for x in l:
            print(f"  · {x['metric']}\n      = {x['formula']} ({x['unit']}) [{x['category']}]")
        print(f"— {len(l)} metric(s)", file=sys.stderr)
    elif cmd == "check":
        check(args[0], rows, ref, meta(ref, ver)["version"])


def check(path, rows, ref, v):
    """Checks a mapping sheet. Fails closed: a file it cannot read is an error, never « all good »."""
    ids = {r["pcf_id"]: r for r in rows}; by_h = {r["hierarchy_id"]: r for r in rows}
    with open(path, newline="", encoding="utf-8-sig") as f:      # -sig: Excel's « CSV UTF-8 » starts with a BOM
        text = f.read()
    try:
        dialect = csv.Sniffer().sniff(text.split("\n", 1)[0], delimiters=",;\t")   # French Excel writes « ; »
    except csv.Error:
        dialect = csv.excel
    reader = csv.DictReader(text.splitlines(), dialect=dialect)
    cols = {(c or "").strip().lower(): c for c in reader.fieldnames or []}
    if "pcf_id" not in cols:
        sys.exit(f"✗ {path}: no « pcf_id » column (columns read: {', '.join(reader.fieldnames or []) or 'none'}). "
                 f"Expected: pcf_id, name, observed_task, automation, tools, hours_per_year, status, source")
    c_id, c_name = cols["pcf_id"], cols.get("name")
    ko = ok = out = 0
    for i, l in enumerate(reader, start=2):
        if not any((x or "").strip() for x in l.values() if isinstance(x, str)):
            continue                                              # empty row left by Excel (« ;;;; »)
        pid = (l.get(c_id) or "").strip()
        if not pid:
            ko += 1; print(f"✗ line {i}: empty pcf_id (write a PCF ID or « out of scope »)"); continue
        if pid.lower() == "out of scope":
            out += 1; continue
        if pid not in ids:
            ko += 1; hint = (f" — {pid} is a hierarchy ID: its PCF ID is {by_h[pid]['pcf_id']} "
                             f"(« {by_h[pid]['name']} »)") if pid in by_h else ""
            print(f"✗ line {i}: PCF ID {pid} not in {ref} {v}{hint}")
        elif c_name and (l.get(c_name) or "").strip() and l[c_name].strip() != ids[pid]["name"]:
            ko += 1; print(f"✗ line {i}: title differs from APQC for {pid} → « {ids[pid]['name']} »")
        else:
            ok += 1
    total = ok + ko + out
    if not total:
        sys.exit(f"✗ {path}: no line to check.")
    print(f"{total} line(s) read: {ok} correct, {out} out of scope, {ko} problem(s) — {ref} {v}")
    print("✓ all good" if not ko else "✗ to fix"); sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
