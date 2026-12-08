import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import s1, s2, s3, s4, s5, s6, cmp, tl
OUT = sys.argv[1]
SL = os.path.join(OUT, "slides")
have = set(f[:-4] for f in os.listdir(SL))
ORDER = ["origins","early","tradition","martyrdom","monasticism","councils","chalcedon","arabs","schism1054","reformation","orthodox","whyorth","cults","adventist","jw","mormon","newage","evangelism"]
by = {s["id"]: s for s in s1.S}
assert set(ORDER) == set(by), set(by) ^ set(ORDER)
missing = []
def fig(m):
    n = m.group(1)
    if n not in have: missing.append(n); return ""
    return '<figure class="fig"><img loading="lazy" src="slides/%s.jpg" alt="" width="1000" height="750"></figure>' % n
secs = []
for i in ORDER:
    s = by[i]
    for k in ("ar", "en"):
        s["html"][k] = re.sub(r"\{\{F:([\w-]+)\}\}", fig, s["html"][k]).strip()
    for sl in s["slides"]:
        if sl not in have: missing.append(sl)
    s["slides"] = [x + ".jpg" for x in s["slides"] if x in have]
    secs.append(s)
if missing: print("MISSING", sorted(set(missing))); sys.exit(1)
data = dict(
    sections=secs,
    groups=[dict(id=g[0], fam=g[1], ar=g[2], en=g[3]) for g in cmp.GROUPS],
    fams={k: dict(ar=v[0], en=v[1]) for k, v in cmp.FAM.items()},
    crit=[dict(id=r[0], ar=r[1], en=r[2]) for r in cmp.R],
    critGroups=[dict(id=c[0], ar=c[1], en=c[2], ids=c[3]) for c in cmp.CRIT_GROUPS],
    cmp={g[0]: {r[0]: list(r[3][j]) for r in cmp.R} for j, g in enumerate(cmp.GROUPS)},
    sacr=[dict(id=a, ar=b, en=c) for a, b, c in cmp.SACR],
    sm=cmp.SM,
    cats={k: dict(ar=v[0], en=v[1], c=v[2]) for k, v in tl.CATS.items()},
    tl=[dict(s=e[0], ar_y=e[1], en_y=e[2], c=e[3], ar=e[4], en=e[5], l=e[6]) for e in sorted(tl.E, key=lambda e: e[0])],
)
ids = set(c for g in cmp.CRIT_GROUPS for c in g[3]); assert ids == set(r[0] for r in cmp.R), ids ^ set(r[0] for r in cmp.R)
for e in tl.E: assert e[6] in by, e
json.dump(data, open(os.path.join(OUT, "data.json"), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
used = set(x[:-4] for s in secs for x in s["slides"]) | set(re.findall(r"slides/([\w-]+)\.jpg", json.dumps(data)))
print("sections", len(secs), "slides used", len(used), "of", len(have), "size", os.path.getsize(os.path.join(OUT, "data.json")))
print("unused", sorted(have - used))
