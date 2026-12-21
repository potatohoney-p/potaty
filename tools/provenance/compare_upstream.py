"""Compare a derived tree against an upstream tree with brand normalization.

Used to measure how much of Potaty still matches MonoSketch; the results are recorded in
docs/DIFFERENCES_FROM_UPSTREAM.md.

Usage: python -I compare_upstream.py <upstream_dir> <target_dir> <label> [--json out.json]

Both directories are plain source trees, for example produced with:

    git -C <monosketch-clone> archive 5f94dad0a12ec58fc91130a60a90919dabac9f5d | tar -x -C up
    git archive <potaty-commit> | tar -x -C target

Method: lines are brand-normalized (com.potaty -> mono, Potaty* -> Mono*, and the words
MonoSketch/Potaty/MonoFlow -> BRAND); copyright header lines and blank lines are dropped.
Files are paired by normalized path (fallback: same basename with difflib ratio >= 0.5).
"Matched" lines are the matching blocks of difflib.SequenceMatcher(autojunk=False) per file.
Lockfiles and binary files are excluded from line counts; binaries are compared by SHA-256.
"""
import difflib, json, os, re, sys
from collections import defaultdict

up_dir, tgt_dir, label = sys.argv[1], sys.argv[2], sys.argv[3]
out_json = sys.argv[5] if len(sys.argv) > 5 and sys.argv[4] == "--json" else None

BIN_EXT = {".png", ".jpg", ".jpeg", ".woff2", ".woff", ".jar", ".ico", ".gif"}
GENERATED = {"package-lock.json", "kotlin-js-store/yarn.lock", "Pipfile.lock", "gradle/wrapper/gradle-wrapper.jar"}
BRAND = re.compile(r"monosketch|potaty|monoflow", re.I)
PRE = [
    (re.compile(r"\bcom\.potaty\."), "mono."),
    (re.compile(r"\bcom\.potaty\b"), "mono"),
    (re.compile(r"com/potaty/"), "mono/"),
    (re.compile(r"potaty-(bitmap|board)"), r"mono\1"),
    (re.compile(r"\bPotaty(?=(Bitmap|Board|File))"), "Mono"),
]
COPYRIGHT = re.compile(r"copyright \(c\) [0-9\-]+, ?(tuanchauict|potaty)", re.I)

def pre(s):
    for rx, rep in PRE:
        s = rx.sub(rep, s)
    return s

def norm_line(s):
    s = pre(s)
    s = COPYRIGHT.sub("COPYRIGHT_HEADER", s)
    s = BRAND.sub("BRAND", s)
    return s.rstrip()

def norm_path(p):
    return BRAND.sub("BRAND", pre(p))

def walk(root):
    files = {}
    for dp, dn, fn in os.walk(root):
        for f in fn:
            full = os.path.join(dp, f)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            files[rel] = full
    return files

def read_lines(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in BIN_EXT:
        return None
    with open(path, "rb") as fh:
        data = fh.read()
    if b"\x00" in data:
        return None
    return data.decode("utf-8", errors="replace").splitlines()

up = walk(up_dir)
tgt = walk(tgt_dir)
up_by_norm = {norm_path(p): p for p in up}
up_by_base = defaultdict(list)
for p in up:
    up_by_base[norm_path(os.path.basename(p))].append(p)

rows = []
for rel, full in sorted(tgt.items()):
    tl = read_lines(full)
    top = rel.split("/")[0] if "/" in rel else "(root)"
    if tl is None:
        import hashlib
        h=lambda f: hashlib.sha256(open(f,'rb').read()).hexdigest()
        um = up_by_norm.get(norm_path(rel))
        same = (um is not None and h(um and up[um]) == h(full))
        rows.append(dict(path=rel, top=top, kind="binary", lines=0, matched=0, ratio=None, upstream=um, binary_identical=same))
        continue
    match = up_by_norm.get(norm_path(rel))
    how = "path"
    if match is None:
        cands = [] if os.path.basename(rel) in ("build.gradle.kts",) else up_by_base.get(norm_path(os.path.basename(rel)), [])
        best, bestr = None, 0.0
        for c in cands:
            ul = read_lines(up[c])
            if ul is None:
                continue
            r = difflib.SequenceMatcher(None, [norm_line(x) for x in ul], [norm_line(x) for x in tl], autojunk=False).ratio()
            if r > bestr:
                best, bestr = c, r
        if best is not None and bestr >= 0.5:
            match, how = best, "basename"
    nonblank = [x for x in tl if x.strip() and not COPYRIGHT.search(x)]
    if match is None:
        rows.append(dict(path=rel, top=top, kind="new", lines=len(nonblank), matched=0, ratio=0.0, upstream=None))
        continue
    ul = read_lines(up[match])
    if ul is None:
        rows.append(dict(path=rel, top=top, kind="binary", lines=0, matched=0, ratio=None, upstream=match))
        continue
    a = [norm_line(x) for x in ul if x.strip() and not COPYRIGHT.search(x)]
    b = [norm_line(x) for x in tl if x.strip() and not COPYRIGHT.search(x)]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    matched = sum(bl.size for bl in sm.get_matching_blocks())
    ratio = sm.ratio()
    if a == b:
        kind = "identical"
    elif ratio >= 0.9:
        kind = "near-identical"
    else:
        kind = "modified"
    rows.append(dict(path=rel, top=top, kind=kind, lines=len(b), matched=matched, ratio=round(ratio, 4), upstream=match, how=how))

def summarize(rs):
    s = defaultdict(int)
    for r in rs:
        s["files"] += 1
        s["files_" + r["kind"]] += 1
        s["lines"] += r["lines"]
        s["matched"] += r["matched"]
    return dict(s)

text_rows = [r for r in rows if r["kind"] != "binary" and r["path"] not in GENERATED]
gen_rows = [r for r in rows if r["path"] in GENERATED]
print(f"== {label}: upstream={os.path.basename(up_dir)} target={os.path.basename(tgt_dir)}")
bins=[r for r in rows if r['kind']=='binary']
print("binary files:", len(bins), "identical to upstream:", sum(1 for r in bins if r.get('binary_identical')), [r['path'] for r in bins if not r.get('binary_identical')])
print(f"target files total={len(rows)}, binary={sum(1 for r in rows if r['kind']=='binary')}, generated/lock={len(gen_rows)}")
tot = summarize(text_rows)
print("TEXT (excl. binary & lockfiles):", tot)
if tot.get("lines"):
    print(f"  share of non-blank lines matching upstream: {tot['matched']/tot['lines']*100:.1f}% ({tot['matched']}/{tot['lines']})")
by_top = defaultdict(list)
for r in text_rows:
    by_top[r["top"]].append(r)
print("BY TOP-LEVEL DIR:")
for t in sorted(by_top, key=lambda k: -sum(r["lines"] for r in by_top[k])):
    s = summarize(by_top[t])
    pct = (s["matched"] / s["lines"] * 100) if s["lines"] else 0
    print(f"  {t:28s} files={s['files']:4d} ident={s.get('files_identical',0):4d} near={s.get('files_near-identical',0):4d} mod={s.get('files_modified',0):4d} new={s.get('files_new',0):4d} lines={s['lines']:6d} matched={s['matched']:6d} ({pct:.1f}%)")
# upstream files not present in target
used = {r["upstream"] for r in rows if r.get("upstream")}
missing = sorted(p for p in up if p not in used)
print(f"upstream files with no counterpart in target: {len(missing)}")
for p in missing[:60]:
    print("   -", p)
mods = sorted([r for r in text_rows if r["kind"] == "modified"], key=lambda r: r["ratio"])
print(f"MODIFIED files (ratio<0.9): {len(mods)}")
for r in mods[:80]:
    print(f"   {r['ratio']:.3f} {r['lines']:5d} lines  {r['path']}  <- {r['upstream']} ({r.get('how')})")
if out_json:
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, indent=1)
