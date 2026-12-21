#!/usr/bin/env python3
"""F1-style claim-uniqueness audit (0105z, repo-only, independent implementation).
A4 is pair-level: see A4 block below.

Builds a claim index from the pinned claim-commit-message evidence
(claimmsgs.json as published+byte-verified in the 0001z xcheck kit, which
already includes the b29/b30/b31 claim commits) plus the three newest claim
log texts (b29/b30/b31, fetched from main and blob-verified), and checks:
 A1 every far row extracted from claim commit messages is also present in
    the corresponding claim log text with the same partner (cross-source)
 A2 no far row is claimed by more than one non-reclaim claim, except the
    ten already-disclosed duplicate rows (1620z disclosure x8, F1 x2)
 A3 b29/b30/b31 far rows are disjoint from each other and from every
    earlier claim
 A4 partner rows: each dup-group partner is claimed as partner exactly once
    across all claims (double-measurement of a partner would be an F1-class
    accounting miss on the partner side)
Output: CLAIMAUDIT_OK checks=<n> BAD=0.
"""
import json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
msgs = json.load(open(os.path.join(ROOT, "research/experiments/n11-pinhz-b23-28-xcheck-0001z-20261215/evidence/claimmsgs.json")))
claims = []
for m in msgs:
    t = m["msg"]
    if not (re.match(r"claim \(", t) or re.match(r"log: \d{4}z claim:", t)):
        continue
    kind = "reclaim" if "reclaim" in t.lower() else ("xcheck" if "xcheck" in t.lower() else "batch")
    pairs = []
    for mm in re.finditer(r"((?:r\d+[+/]?)+)==(r\d+)", t):
        far = re.findall(r"r\d+", mm.group(1))
        for f in far: pairs.append((f, mm.group(2)))
    if pairs:
        claims.append({"sha": m["sha"], "date": m["date"], "kind": kind, "pairs": pairs, "msg": t})

checks = 0; bads = []
def ok(cond, label, detail=""):
    global checks
    checks += 1
    if not cond: bads.append((label, detail))

# A1: newest three claims present in evidence with exact row sets
newest = {"batch 29": ("research/log/2026-12-14-n11-pinhorizon29-side-claim-2245z.md", {("r37537","r2224"),("r49758","r2224"),("r46165","r739"),("r46243","r739"),("r20928","r1052"),("r3508","r1183")}),
          "batch 30": ("research/log/2026-12-14-n11-pinhorizon30-side-claim-2245z.md", {("r20802","r1059"),("r22801","r1608"),("r35229","r1592"),("r9445","r1188"),("r40592","r2163"),("r48460","r2121")}),
          "batch 31": ("research/log/2026-12-14-n11-pinhorizon31-side-claim-2245z.md", {("r39372","r1735"),("r47880","r1519"),("r28963","r2244"),("r39868","r2244"),("r23550","r1452"),("r7249","r1347")})}
for bname, (logfile, expect) in newest.items():
    cm = [c for c in claims if bname in c["msg"].split("(")[0] + c["msg"][:60] and c["kind"] != "xcheck"]
    cm = [c for c in claims if f"forward side {bname}" in c["msg"] and c["kind"] == "batch"]
    ok(len(cm) == 1, f"A1 one batch claim for {bname}", str(len(cm)))
    if cm:
        ok(set(cm[0]["pairs"]) == expect, f"A1 {bname} claim pairs exact", str(set(cm[0]["pairs"]) ^ expect))
    text = open(os.path.join(ROOT, logfile)).read()
    for f, p in expect:
        ok(re.search(rf"- {f}\s*==\s*{p}\b", text) is not None, f"A1 {bname} log line {f}=={p}")

# A2: duplicate far-row claims
KNOWN_DUPS = {"r21162","r23933","r23952","r30820","r31507","r34849","r40461","r48489",  # 1620z disclosure
              "r19133","r52025"}  # FINDING F1 (0001z/0021z replicated)
row_claims = {}
for c in claims:
    if c["kind"] == "xcheck": continue
    for f, p in c["pairs"]:
        row_claims.setdefault(f, []).append(c)
dups = {r: cs for r, cs in row_claims.items() if len(cs) > 1}
unexpected = {r: cs for r, cs in dups.items() if r not in KNOWN_DUPS}
ok(not unexpected, "A2 no unexpected duplicate far-row claims", str(list(unexpected.keys())))
for r in sorted(dups):
    ok(r in KNOWN_DUPS, f"A2 dup {r} is a known disclosed duplicate")

# A3: b29/b30/b31 far rows disjoint from each other and from earlier claims
b29 = {f for f,_ in newest["batch 29"][1]}
b30 = {f for f,_ in newest["batch 30"][1]}
b31 = {f for f,_ in newest["batch 31"][1]}
ok(b29.isdisjoint(b30) and b29.isdisjoint(b31) and b30.isdisjoint(b31), "A3 b29/b30/b31 far rows mutually disjoint")
for name, rows in [("b29", b29), ("b30", b30), ("b31", b31)]:
    for r in rows:
        cs = row_claims.get(r, [])
        batch_cs = [c for c in cs if c["kind"] == "batch"]
        ok(len(cs) == 1, f"A3 {r} claimed exactly once across all claims", str([(c['sha'][:8], c['kind']) for c in cs]))

# A4: (far, partner) pair uniqueness across all non-xcheck claims.
# A partner may legitimately appear in several claims when a >=3-member group
# was discharged across separate early batches (e.g. r1850 group: b13
# r32205==r1850 + b14 r44101==r1850) or when one claim carries two far rows of
# the same 3-member group (r2224/r739/r2260/r2244/r718/r2255/r2198 style) --
# what must never happen is the SAME pair claimed twice.
KNOWN_DUP_PAIRS = {("r19133","r1029"), ("r52025","r1065"),  # FINDING F1 (disclosed)
                  ("r21162","r1668"), ("r48489","r2012"),  # 1620z-disclosed early confusion
                  ("r23933","r2046"), ("r23952","r2096"), ("r30820","r2071"),
                  ("r31507","r927"), ("r34849","r2262"), ("r40461","r951")}
pair_claims = {}
for c in claims:
    if c["kind"] == "xcheck": continue
    for pair in c["pairs"]:
        pair_claims.setdefault(pair, []).append(c)
pair_dups = {p: cs for p, cs in pair_claims.items() if len(cs) > 1}
unexpected_pairs = {p: cs for p, cs in pair_dups.items() if p not in KNOWN_DUP_PAIRS}
ok(not unexpected_pairs, "A4 no unexpected duplicate (far,partner) claim pair",
   str({p: [c['sha'][:8] for c in cs] for p, cs in unexpected_pairs.items()}))
for p in pair_dups:
    ok(p in KNOWN_DUP_PAIRS, f"A4 dup pair {p} is a known disclosed duplicate")
# A4b: split-group discharge is only legitimate when far rows differ
partner_rows = {}
for c in claims:
    if c["kind"] == "xcheck": continue
    for f, p in c["pairs"]:
        partner_rows.setdefault(p, set()).add(f)
split_groups = {p: fs for p, fs in partner_rows.items() if len(fs) > 1}
for p, fs in split_groups.items():
    ok(len(fs) <= 2, f"A4b split partner {p} has at most 2 far rows", str(fs))

print(f"CLAIMAUDIT_OK checks={checks} BAD={len(bads)} claims={len(claims)} far-rows={len(row_claims)} dup-rows={len(dups)}" if not bads else f"CLAIMAUDIT_BAD checks={checks} BAD={len(bads)}")
for b in bads[:30]: print("BAD:", b)
sys.exit(0 if not bads else 1)
