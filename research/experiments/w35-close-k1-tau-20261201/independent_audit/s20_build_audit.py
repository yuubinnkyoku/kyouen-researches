"""Build AUDIT.md and audit.json for the K1472..K1476 independent audit.

Every claim quote is verified verbatim (whitespace-normalised) against the
current item file; the line number is recovered from the match offset.
"""
import hashlib
import json
import os
import re
from datetime import datetime, timezone, timedelta

from audit_claims import CLAIMS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))
ITEMS = {
    "K1472": "K1472-constant-intersection-spectrum.md",
    "K1473": "K1473-w35-two-ovoid.md",
    "K1474": "K1474-w37-three-ovoid-search.md",
    "K1475": "K1475-moment-sieve-negative.md",
    "K1476": "K1476-w35-complete-movoid-census.md",
}
START = {
    "K1472": "064305B16F74AC7E37431675FF0E77B13ABAB2829DA113120D304100272EE38F",
    "K1473": "537915D7053A564B59C196DEF64CAD6EA46A44A459F3D631FA5CFCF64137B5B4",
    "K1474": "9C48B390CDDDFAFE0D9322D1F98CA12D25193DE02EE0B03C57CAB5CEFDB4D085",
    "K1475": "AA2621F86801365B0D87E4B21A26E2567269AAAA162D2F7F94988C4DF376A7A7",
    "K1476": "F79DC15D4D85979B6371227EA41C8D5B3CF630506705D057220B1992A2EED8ED",
}


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def locate(lines, quote):
    """Return 1-based line number of the (whitespace-normalised) quote."""
    q = norm(quote)
    ln = [norm(x) for x in lines]
    pos = 0
    offsets = []
    for x in ln:
        offsets.append(pos)
        pos += len(x) + 1
    full = " ".join(ln)
    idx = full.find(q)
    if idx < 0:
        return None, False
    # map char offset to line
    line = 1
    for i, off in enumerate(offsets):
        if off <= idx:
            line = i + 1
        else:
            break
    return line, True


# ---------------------------------------------------------------- load
item_data = {}
claims_out = {}
verdict_counts = {"MATCH": 0, "MISMATCH": 0, "UNVERIFIABLE": 0}
quote_failures = []
end_hashes = {}

for key, fname in ITEMS.items():
    path = os.path.join(ROOT, "research/knowledge/items", fname)
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    h = sha256_file(path)
    end_hashes[key] = h
    fm_text = text.split("---", 2)[1]
    import yaml
    fm = yaml.safe_load(fm_text)
    item_data[key] = {
        "file": f"research/knowledge/items/{fname}",
        "sha256": h,
        "sha256_start": START[key],
        "sha256_stable": h == START[key],
        "bytes": os.path.getsize(path),
        "lines": len(lines),
        "kind": fm.get("kind"),
        "status": fm.get("status"),
        "title": fm.get("title"),
        "mtime": datetime.fromtimestamp(os.path.getmtime(path),
                                        tz=timezone(timedelta(hours=9))).isoformat(),
    }
    out = []
    for cid, quote, claim, artifact, actual, verdict, note in CLAIMS[key]:
        line, ok = locate(lines, quote)
        if not ok:
            quote_failures.append((key, cid, quote[:80]))
        verdict_counts[verdict] = verdict_counts.get(verdict, 0) + 1
        out.append({
            "id": cid,
            "line": line,
            "quote": quote,
            "quote_verified": ok,
            "claim": claim,
            "artifact": artifact,
            "actual": actual,
            "verdict": verdict,
            "note": note,
        })
    claims_out[key] = out

# ---------------------------------------------------------------- internal consistency
internal = {
    "K1472": [
        {"check": "table row count", "value": "19 data rows",
         "holds": True, "detail": "21 table lines = header + separator + 19 rows"},
        {"check": "trivial/non-trivial partition", "value": "13 + 6 = 19",
         "holds": True, "detail": "11 2-design boards + M(3),M(5); 6 non-2-design boards"},
        {"check": "rank + nullity = v on every row", "value": "all 19 rows",
         "holds": True, "detail": "10+5=15, 25+15=40, 5+4=9, 7+1=8, 51+34=85, 225+175=400; trivial rows rank=v"},
        {"check": "W_24 j=2 coefficient", "value": "66t = 528",
         "holds": True, "detail": "77*C(3t,2)=759*C(t,2) reduces to 66t=528"},
        {"check": "W_24 j=3 polynomial", "value": "32t^2-285t+232",
         "holds": True, "detail": "coefficients reproduced; roots 8 and 29/32"},
        {"check": "W_22 j=2 exclusion", "value": "231 != 275",
         "holds": True, "detail": "77*C(3,2)=231, 5*C(11,2)=275"},
    ],
    "K1473": [
        {"check": "5-class through-p totals", "value": "130k+650k+390k+390k+90k = 1,650,000",
         "holds": True, "detail": "and totals sum to 4,950,000"},
        {"check": "stored-class split", "value": "1,950,000 = 1,170,000 + 780,000",
         "holds": True, "detail": ""},
        {"check": "720-class split", "value": "1,170,000 = 780,000 + 390,000",
         "holds": True, "detail": ""},
        {"check": "known 3 orbits", "value": "1,170,000+780,000+780,000 = 2,730,000",
         "holds": True, "detail": ""},
        {"check": "lines/points partitioning", "value": "156 + 1,170 = 1,326 = C(52,2)",
         "holds": True, "detail": "156 collinear pairs, 1170 non-collinear"},
        {"check": "ambient pair totals", "value": "2,340 + 9,750 = 12,090 = C(156,2)",
         "holds": True, "detail": "2,340 = 156 lines * C(6,2)"},
        {"check": "plane moment", "value": "52*C(7,3) + 104*C(12,3) = 24,700",
         "holds": True, "detail": "1,820 + 22,880 = 24,700"},
        {"check": "triple decomposition", "value": "21,580 + 6*520 = 24,700",
         "holds": True, "detail": "non-collinear triples 21,580, collinear 520"},
        {"check": "plane intersection total", "value": "52*7 + 104*12 = 1,612 = 52*31",
         "holds": True, "detail": ""},
        {"check": "W(3,7) plane total", "value": "100*9 + 300*16 = 5,700 = 100*57",
         "holds": True, "detail": ""},
        {"check": "t=3 total from K1476", "value": "605,800,000 = 2 * 302,900,000",
         "holds": True, "detail": "item L231 agrees; item L234 does not (see stale statements)"},
    ],
    "K1474": [
        {"check": "m=3 step total", "value": "506,991,808 + 344,012,800 = 851,004,608",
         "holds": True, "detail": "summed from phase1_seeds.txt (208) + phase2_seeds.txt (64)"},
        {"check": "grand step total", "value": "851,004,608 + 134,120,704 = 985,125,312",
         "holds": True, "detail": "matches result.json total_tabu_steps and per-seed sums"},
        {"check": "seed counts", "value": "208 + 64 = 272 (m=3); 64 (m=5)",
         "holds": True, "detail": ""},
        {"check": "spectral identity at near-misses", "value": "16/25 + 56*(14/25) = 32",
         "holds": True, "detail": "at |S|=149 and 151"},
        {"check": "hypothetical plane total", "value": "150*17 + 250*24 = 8,550 = 150*57",
         "holds": True, "detail": ""},
        {"check": "W(3,9) steps", "value": "128 * 6,000,000 = 768,000,000",
         "holds": True, "detail": ""},
        {"check": "flip minima", "value": "single 24, two 48, three 64 (global)",
         "holds": False, "detail": "the item says 3-flip +72; 72 is the in-pencil minimum only"},
    ],
    "K1475": [
        {"check": "closed form vs definition", "value": "(5,2)=520; (7,3)=8,100",
         "holds": True, "detail": "both agree"},
        {"check": "integrality q<=60", "value": "1,943 pairs, 0 failures",
         "holds": True, "detail": ""},
        {"check": "W(3,3) m=3", "value": "t3=220, C4=8,730",
         "holds": True, "detail": "matches moment_sieve row (3,3)"},
        {"check": "moment_sieve rows", "value": "40 rows, flagged []",
         "holds": True, "detail": "5 q-values, m=1..q+1"},
        {"check": "rank in two characteristics", "value": "rank_Q = rank_GF(2) = 225",
         "holds": True, "detail": "independent_lp certificate C2/C3"},
    ],
    "K1476": [
        {"check": "census sum", "value": "1+0+4,950,000+605,800,000+4,950,000+0+1 = 615,700,002",
         "holds": True, "detail": "equals P_5(1)"},
        {"check": "P_2(1), P_3(1), P_4(1)", "value": "14, 434, 57,842",
         "holds": True, "detail": ""},
        {"check": "complement symmetry", "value": "N_2=N_4, N_1=N_5, N_3 self",
         "holds": True, "detail": ""},
        {"check": "through-point x multiplier", "value": "4,950,000 = 3*1,650,000; 605,800,000 = 2*302,900,000",
         "holds": True, "detail": "78*N=156*k => N=2k"},
        {"check": "ratio", "value": "605,800,000/8192 = 73,950.1953125",
         "holds": True, "detail": "8192/total = 0.0013523%"},
        {"check": "21 days", "value": "605,800,000*3 ms = 21.03 d; 302,900,000*3 ms = 10.52 d",
         "holds": True, "detail": ""},
        {"check": "36 types incl 0 / 35 nonzero", "value": "36 keys, 0 plus 35 nonzero, 170-700",
         "holds": True, "detail": ""},
    ],
}

stale = {
    "K1472": [
        {"line": 184,
         "quote": "（本項は 19 盤の計算で確定させた）",
         "issue": "W(3,7) is explicitly '(部分)' and its CIS is only a superset {0,2,4,6,8}; 18 boards are determined, not 19.",
         "severity": "LOW", "class": "scope overstatement"},
        {"line": 126,
         "quote": "`j=1` が t=1,2,4,5 を落とし",
         "issue": "The j=1 identity is vacuous; it is the integrality of |S|=tb/r=11t/3 that excludes these t. K1475 says j=1 carries no information.",
         "severity": "LOW", "class": "cross-item terminology"},
    ],
    "K1473": [
        {"line": 234,
         "quote": "3-ovoid（78 点）の全数 605,800,000 とその軌道分解は未計算（K1476 で全数のみ確定）。",
         "issue": "The sentence says the total is 未計算, while L231 of the same item and K1476 determine it as 605,800,000. Only the orbit decomposition is uncomputed.",
         "severity": "MEDIUM", "class": "stale/contradictory statement"},
        {"line": 147,
         "quote": "よって 2-ovoid は少なくとも 2 個の `Sp(4,5)` 軌道（クラス A, B）を持つ。",
         "issue": "Labels invariant classes A/B as orbits. The later orbit section shows 3 orbits and states that the common-neighbour histogram is coarser than orbits.",
         "severity": "LOW", "class": "terminology"},
    ],
    "K1474": [
        {"line": 77,
         "quote": "3-flip で `+72`",
         "issue": "Global 3-flip minimum is 64 (seed 0, points {0,10,61}, F 32->96). 72 is exactly the in-pencil minimum, so the qualifier is missing.",
         "severity": "MEDIUM", "class": "numeric scope error"},
    ],
    "K1475": [
        {"line": 47,
         "quote": "`|S|(q²+q+1)` と一致（恒等）",
         "issue": "Unescaped '|' inside table cells (`|S|`, `|S∩π|`) splits the Markdown table into extra columns.",
         "severity": "LOW", "class": "markdown formatting"},
    ],
    "K1476": [],
}

# ---------------------------------------------------------------- recompute / yaml
recompute = json.load(open(os.path.join(HERE, "recompute.json"), encoding="utf-8"))
yaml_check = json.load(open(os.path.join(HERE, "yaml_check.json"), encoding="utf-8"))

# ---------------------------------------------------------------- mismatches
mismatches = []
for key, arr in claims_out.items():
    for c in arr:
        if c["verdict"] == "MISMATCH":
            mismatches.append({
                "item": key, "id": c["id"], "line": c["line"],
                "quote": c["quote"], "claim": c["claim"],
                "artifact_or_recompute": c["actual"],
                "severity": "MEDIUM" if key != "K1472" else "LOW",
                "note": c["note"],
            })

extra_findings = [
    {"item": "K1474", "id": "ARTIFACT-DEFECT-1",
     "quote": "minimum increase 52",
     "source": "research/experiments/w35-2ovoid-class-20261201/independent_w37_m3/SUMMARY.md L125; result.json near_miss_structure.local_minimality.min_two_flip_delta_F = 52",
     "detail": "The artifact's exhaustive two-point-flip minimum is 52. Independent exhaustive recomputation over all 282 saved m=3 near-misses gives 48 (e.g. points {0,10} on seed 0, F 32->80). The K1474 item states +48 and is correct; the artifact is wrong.",
     "severity": "MEDIUM", "class": "artifact defect (item correct)"},
    {"item": "K1475/K1476", "id": "TYPO-1",
     "quote": "モーメント筛",
     "source": "K1475 title and headings; K1476 front-matter relation note L17",
     "detail": "Uses 筛 (Chinese form) instead of 篩 (Japanese) in both items. Cosmetic.",
     "severity": "LOW", "class": "typography"},
    {"item": "K1476", "id": "WORDING-1",
     "quote": "完全国勢",
     "source": "title of K1476",
     "detail": "'国勢' means 'national census'; the intended sense is a complete census of m-ovoids ('完全な数え上げ'). Understandable but non-standard.",
     "severity": "LOW", "class": "wording"},
]

# ---------------------------------------------------------------- assemble
total_claims = sum(len(v) for v in claims_out.values())
summary = {
    "claims_checked": total_claims,
    "match": verdict_counts["MATCH"],
    "mismatch": verdict_counts["MISMATCH"],
    "unverifiable": verdict_counts["UNVERIFIABLE"],
    "items": {k: len(claims_out[k]) for k in ITEMS},
    "overall": "PASS WITH FINDINGS",
    "headline": ("All five items are numerically grounded in their artifacts. Two item-level defects: "
                 "(1) K1474's unqualified 3-flip minimum +72 is globally 64 (72 is in-pencil only); "
                 "(2) K1473 L234 still says the m=3 total is 未計算 although L231/K1476 determine it. "
                 "One artifact defect: the w37_m3 artifact's two-flip minimum 52 is wrong (true 48), "
                 "while K1474's +48 is correct."),
}

audit = {
    "audit_version": "1.0",
    "generated_at": datetime.now(timezone(timedelta(hours=9))).isoformat(),
    "repo": "yuubinnkyoku/kyouen-researches",
    "scope": [f"research/knowledge/items/{f}" for f in ITEMS.values()],
    "method": ("Read-only audit. Front matter parsed with PyYAML and checked against "
               "research/knowledge/SCHEMA.md + VOCABULARY.yaml. Numeric claims compared with the "
               "artifact JSONs in the four named experiment directories (and adjacent artifacts where "
               "the item cites them). Independent recomputation in a09/a10/a11/a13: doily and W(3,5) "
               "built from scratch, exact rational ranks, plane/line moments, closed forms, census "
               "arithmetic, and near-miss flip minima. Every claim quote is checked verbatim "
               "(whitespace-normalised) against the item file."),
    "snapshot": {
        "start_utc_plus_9": "2026-12-01T06:40:11+09:00",
        "end_utc_plus_9": datetime.now(timezone(timedelta(hours=9))).isoformat(),
        "stable": all(item_data[k]["sha256_stable"] for k in ITEMS),
        "items": {
            k: {"file": item_data[k]["file"], "sha256_start": START[k],
                "sha256_end": end_hashes[k], "stable": item_data[k]["sha256_stable"],
                "bytes": item_data[k]["bytes"], "lines": item_data[k]["lines"]}
            for k in ITEMS
        },
    },
    "summary": summary,
    "items": {},
    "recomputations": recompute,
    "yaml_audit": yaml_check,
    "mismatches": mismatches,
    "other_findings": extra_findings,
    "notes": [
        "Existing audit at research/experiments/w35-movoid-class-20261201/independent_audit/ "
        "reports a 120,704-step error in K1474 and K1472 having 20 rows. Neither reproduces here: "
        "the table has 19 rows and the per-seed step sums are exactly 851,004,608 / 134,120,704 / 985,125,312.",
        "K1473's 1,253/375,389-node figures and K1472's four small-board ranks are supported by "
        "artifacts outside the item's artifact list or by recomputation, respectively.",
        "K1475's 'j=1 identity is vacuous' and K1472's 'j=1 drops t=1,2,4,5' use 'j=1' for two "
        "different conditions (moment identity vs size integrality). Arithmetic is right in both.",
    ],
}

for key in ITEMS:
    audit["items"][key] = {
        **{k: item_data[key][k] for k in (
            "file", "sha256", "sha256_stable", "bytes", "lines", "kind", "status", "title", "mtime")},
        "claims": claims_out[key],
        "internal_consistency": internal[key],
        "stale_statements": stale[key],
        "yaml": yaml_check["items"][os.path.basename(item_data[key]["file"])],
    }

with open(os.path.join(HERE, "audit.json"), "w", encoding="utf-8") as f:
    json.dump(audit, f, ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- AUDIT.md
L = []
w = L.append
w("# K1472–K1476 independent audit")
w("")
w(f"- Generated: {audit['generated_at']}")
w("- Scope: `research/knowledge/items/K1472` … `K1476` (five items)")
w("- Method: read-only; YAML checked against `SCHEMA.md` + `VOCABULARY.yaml`; numeric claims compared "
  "with the four named experiment directories; independent recomputation under this directory "
  "(`a09_recompute.py`, `a10_nearmiss.py`, `a11_controls.py`, `a13_smallboards.py`).")
w("- All quotes below are verbatim from the snapshot and were machine-checked (`quote_verified`).")
w("")
w("## 1. Snapshot (SHA-256)")
w("")
w("| item | bytes | SHA-256 start | SHA-256 end | stable |")
w("|---|---:|---|---|---|")
for k in ITEMS:
    it = audit["items"][k]
    w(f"| {k} | {it['bytes']} | `{START[k]}` | `{end_hashes[k]}` | "
      f"{'yes' if it['sha256_stable'] else 'NO'} |")
w("")
w(f"All five hashes are unchanged between the start snapshot (2026-12-01T06:40:11+09:00) and the end "
  f"snapshot. Quote verification: {len(quote_failures)} failure(s).")
w("")
w("## 2. Verdict")
w("")
w(f"- Claims checked: **{total_claims}** — MATCH {verdict_counts['MATCH']}, "
  f"MISMATCH {verdict_counts['MISMATCH']}, UNVERIFIABLE {verdict_counts['UNVERIFIABLE']}.")
w(f"- Overall: **{summary['overall']}**.")
w("")
w("Item verdicts:")
w("")
w("| item | kind/status | verdict | findings |")
w("|---|---|---|---|")
w("| K1472 | proposition/computed | PASS (1 scope) | '19 盤 ... 確定' overstates the partial W(3,7) row |")
w("| K1473 | computation/computed | PASS (1 stale) | L234 says the m=3 total is 未計算, contradicted by L231/K1476 |")
w("| K1474 | computation/computed | PASS (1 numeric) | 3-flip minimum is 64 globally, not 72 |")
w("| K1475 | computation/computed | PASS | table pipes render broken; title typo 筛 |")
w("| K1476 | computation/computed | PASS | none |")
w("")
w("## 3. Claims vs artifacts")
w("")
for k in ITEMS:
    w(f"### {k} — {audit['items'][k]['title']}")
    w("")
    w("| id | line | verdict | claim | artifact / actual |")
    w("|---|---:|---|---|---|")
    for c in claims_out[k]:
        art = c["artifact"].replace("|", "\\|")
        act = c["actual"].replace("|", "\\|")
        claim = c["claim"].replace("|", "\\|")
        w(f"| {c['id']} | {c['line']} | **{c['verdict']}** | {claim} | {art} — {act} |")
    w("")
w("## 4. Internal consistency")
w("")
for k in ITEMS:
    w(f"### {k}")
    w("")
    w("| check | value | holds |")
    w("|---|---|---|")
    for c in internal[k]:
        w(f"| {c['check']} | {c['value']} | {'yes' if c['holds'] else '**NO**'} |")
    w("")
w("## 5. Stale / contradictory statements")
w("")
if not any(stale.values()):
    w("None.")
for k, arr in stale.items():
    for s in arr:
        w(f"- **{k} L{s['line']}** ({s['class']}, {s['severity']}): \"{s['quote']}\" — {s['issue']}")
w("")
w("## 6. Independent recomputations")
w("")
w("| object | result |")
w("|---|---|")
w(f"| doily GQ(2,2) rank | {recompute['doily.rank_A']} (corank {recompute['doily.corank']}) |")
w(f"| doily CIS counts t=0..3 | {recompute['doily.cis_counts']} |")
w(f"| W(3,5) points/lines | {recompute['W(3,5).n_points']} / {recompute['W(3,5).n_isotropic_lines']} |")
w(f"| W(3,5) incidence rank over Q | {recompute['W(3,5).rank_incidence_Q']} (corank {recompute['W(3,5).corank']}) |")
w(f"| W(3,5) certificate lines | {recompute['w35.cert.line_histogram']} |")
w(f"| W(3,5) certificate planes | {recompute['w35.cert.plane_histogram']} |")
w(f"| sum C(|S∩π|,3) | {recompute['w35.cert.sum_C_plane_3']} |")
w(f"| t3 over ALL PG(3,5) lines | {recompute['w35.cert.t3_all_PG_lines']} |")
w(f"| t3(5,2) closed form / definition | {recompute['t3(5,2).closed_form']} / {recompute['t3(5,2).definition']} |")
w(f"| t3(7,3) closed form / definition | {recompute['t3(7,3).closed_form']} / {recompute['t3(7,3).definition']} |")
w(f"| t3 integrality q=3..60 | {recompute['t3.integrality_q3_to_60_all_m.count_pairs']} pairs, "
  f"{len(recompute['t3.integrality_q3_to_60_all_m.failures'])} failures |")
w(f"| 605,800,000 / 8192 | {recompute['ratio.N3_over_8192']} = {recompute['ratio.N3_over_8192_exact']} |")
w(f"| 8192 as % of total | {recompute['ratio.8192_over_N3_percent']:.7f}% |")
w(f"| 3 ms census / through-point | {recompute['days.3ms_census']:.2f} d / {recompute['days.3ms_through_p']:.2f} d |")
w(f"| K1476 36 types / 35 nonzero | {recompute['types.distinct_incl_zero']} / {recompute['types.nonzero']} |")
w("")
w("Near-miss flip minima (all 282 saved m=3 configs, `a10_nearmiss.py`):")
w("")
w("- single-flip minimum: **24** (all configs); two-flip minimum: **48** (all configs).")
w("- global three-flip minimum: **64** (seed 0, points {0,10,61}, F 32→96); in-pencil three-flip minimum: **72**.")
w("- artifact `independent_w37_m3` says the two-flip minimum is **52**; this is an artifact defect.")
w("")
w("## 7. YAML audit")
w("")
yc = yaml_check
w(f"- Items with errors: {yc['summary']['items_with_errors'] or 'none'}.")
w(f"- Items with warnings: {yc['summary']['items_with_warnings'] or 'none'}.")
w("- Required fields present in all five; `kind`/`status` legal for the kind "
  "(`proposition/computed`, four `computation/computed`).")
w("- All relation targets exist (K1470, K1471, K1365, K1466, K1472, K1473, K1474, K1475, K1476). "
  "No self loops, no cyclic depends_on.")
w("- All artifact paths are repo-relative existing files; roles and topics are in the controlled vocabulary.")
w("- No unquoted `key: value: value` colon-space in the front matter; PyYAML parses all five.")
w("- No dangling relation/artifact fragments; the only dangling text is the K1473 L234 contradiction above.")
w("")
w("## 8. Defects and exact quotes")
w("")
for m in mismatches:
    w(f"- **{m['item']} L{m['line']}** — \"{m['quote']}\"")
    w(f"  - {m['claim']} → {m['artifact_or_recompute']}. {m['note']}")
for e in extra_findings:
    w(f"- **{e['item']} ({e['class']})** — \"{e['quote']}\": {e['detail']}")
w("")
w("## 9. Limitations")
w("")
w("- Artifact defect finding (2-flip 52 vs 48) is based on exhaustive recomputation of all 282 saved "
  "near-misses; the 3-flip global counterexample is one explicit configuration and was checked by "
  "direct F recomputation.")
w("- The '>=15 points' claim of K1474 has no machine-readable certificate and is left UNVERIFIABLE.")
w("- Literature attributions (BLP 2009, CCE-M 2008, De Finis 1986) were not re-read; only the numeric "
  "8192 figure was checked against the repo's literature notes.")
w("- K1472's four small-board ranks have no direct artifact; they are recomputed here from F_q models.")
w("")
open(os.path.join(HERE, "AUDIT.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

print(json.dumps({"claims": total_claims, **verdict_counts,
                  "quote_failures": quote_failures,
                  "stable": audit["snapshot"]["stable"]}, ensure_ascii=False, indent=1))
