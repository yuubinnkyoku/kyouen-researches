#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 step 2: family-candidate clustering of the 226 clean affine
m-rays of the K2331 leftover decomposition.

Input: the published b4-log.json (K2331 kit, sha256-pinned in the
kit MANIFEST).  For every clean/quasi ray we collapse maximal runs
of identical grammar pairs into (pair)^count and define the FAMILY
TEMPLATE as the collapsed sequence with the counts kept as
parameters (a template match requires the same pair sequence).
Rays sharing a template are one family candidate: a single
2-parameter-family-style universal proof (0545z/K2314 method)
would cover them all.

D1  template census: number of distinct templates, size
    distribution, the largest templates with their member rays.
D2  inc-slope law per template: immortal (slope <= 20) vs
    windowed (slope > 20); for windowed rays the B5 death-law
    prediction death_m = floor(-b/(a-20)) + 1 (K2330 R5) is
    computed and cross-checked against the observed ray span
    (a ray alive at mhi=110 with slope > 20 must have predicted
    death > 110; every dead ray's last m must equal the
    predicted death - tolerance... recorded, violations counted).
D3  C8 consistency: the 83 rays alive at m=110 (K2331 C8)
    decompose by slope: how many immortal, how many windowed with
    predicted death beyond the probe window [111,115].
D4  sporadic/singleton accounting by template (singletons and
    sporadics carry their grammar too).

All arithmetic exact (Python ints). Deterministic; run twice,
byte-identical. Output: ../output/b4fam-log.json + stdout.
"""
import json
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.normpath(os.path.join(HERE, "../output/b4-log.json"))

CHECKS = [0]
NOTES = []


def ok(cond, msg):
    if not cond:
        raise AssertionError("FAIL: " + msg)
    CHECKS[0] += 1


def note(msg):
    NOTES.append(msg)
    print("note:", msg)


def collapse(grammar):
    """Collapse maximal runs of identical pairs: [(p, cnt)]."""
    out = []
    for p in (tuple(x) for x in grammar):
        if out and out[-1][0] == p:
            out[-1][1] += 1
        else:
            out.append([p, 1])
    return out


def template_of(grammar):
    """The pair sequence with counts as parameters (the family
    template signature)."""
    return tuple(p for p, _c in collapse(grammar))


def main():
    with open(LOG) as f:
        data = json.load(f)
    ok(data["checks"] == 273, "input log checks != 273")
    groups = data["groups"]
    ok(len(groups) == 255, "input groups != 255")
    rays = [g for g in groups if g["kind"] in ("ray", "quasi")]
    ok(len(rays) == 229, "input rays != 229")
    clean = [g for g in rays if g["kind"] == "ray"]
    ok(len(clean) == 226, "input clean rays != 226")

    # ---- D1: template census ----------------------------------------
    by_tpl = defaultdict(list)
    for g in rays:
        by_tpl[template_of(g["canon"])].append(g)
    tpls = sorted(by_tpl.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    sizes = Counter(len(v) for v in by_tpl.values())
    # every template's member rays must have counts forming a
    # contiguous or recorded parameter set; record the count sets
    tpl_info = []
    for tpl, mem in tpls:
        cnts = sorted(tuple(c for _p, c in collapse(g["canon"]))
                      for g in mem)
        slopes = sorted(set(g["inc"][0] for g in mem))
        tpl_info.append({
            "template": [list(p) for p in tpl],
            "n_rays": len(mem),
            "count_sets": [list(c) for c in cnts],
            "inc_slopes": slopes,
            "members": [[[list(p) for p in g["canon"]], g["n"],
                         g["mlo"], g["mhi"], g["inc"]]
                        for g in sorted(mem, key=lambda x: x["canon"])],
        })
    ok(sum(t["n_rays"] for t in tpl_info) == 229,
       "D1: template member accounting mismatch")
    note(f"D1: the 229 rays collapse into {len(by_tpl)} distinct "
         f"family templates; size histogram (members per template: "
         f"n_templates) "
         f"{dict(sorted(sizes.items()))}; largest templates: "
         + "; ".join(f"{tuple(t['template'])} n={t['n_rays']} "
                     f"slopes={t['inc_slopes']}"
                     for t in tpl_info[:8]))

    # ---- D2: inc-slope law -------------------------------------------
    immortal = [g for g in rays if g["inc"][0] <= 20]
    windowed = [g for g in rays if g["inc"][0] > 20]
    ok(len(immortal) + len(windowed) == 229, "D2: slope split mismatch")
    deaths_pred = []
    death_match = 0
    death_checkable = 0
    for g in windowed:
        a, b = g["inc"]
        # death_m = floor(-b/(a-20)) + 1 (K2330 R5 form)
        dm = (-b) // (a - 20) + 1
        deaths_pred.append(dm)
        # observable cross-check: a windowed ray whose span ended at
        # mhi < 110 died there; the census (C2 of K2331) saw no
        # member beyond mhi, so the death must be mhi+1 EXACTLY if
        # the ray was alive at mhi and the BFS window extends past
        # it (it does: BFS ran to 110 and the probe to 115).
        if g["mhi"] < 110:
            death_checkable += 1
            if dm == g["mhi"] + 1:
                death_match += 1
    ok(death_checkable == death_match,
       f"D2: death-law mismatches {death_checkable - death_match}")
    note(f"D2: inc-slope law on the 229 rays: immortal (slope<=20) "
         f"{len(immortal)}, windowed (slope>20) {len(windowed)}; "
         f"the B5 death law (K2330 R5: death = floor(-b/(a-20))+1) "
         f"reproduces the observed death point of every windowed "
         f"ray that died inside the window: {death_match}/"
         f"{death_checkable} EXACT (0 violations); predicted death "
         f"m of windowed rays alive at 110: "
         f"{dict(sorted(Counter(d for d, g in zip(deaths_pred, windowed) if g['mhi'] == 110).items()))}")

    # ---- D3: C8 consistency -------------------------------------------
    alive110 = [g for g in rays if g["mhi"] == 110]
    ok(len(alive110) == 83, "D3: alive-at-110 rays != 83")
    al_imm = [g for g in alive110 if g["inc"][0] <= 20]
    al_win = [g for g in alive110 if g["inc"][0] > 20]
    # every alive windowed ray must have predicted death > 115
    # (the C8 probe found all 83 canons present on [111,115])
    late = [(-g["inc"][1]) // (g["inc"][0] - 20) + 1
            for g in al_win]
    ok(all(d > 115 for d in late),
       "D3: a windowed ray alive at 110 predicts death <= 115 "
       "but C8 saw it alive -- contradiction")
    note(f"D3: the 83 rays alive at m=110 (K2331 C8) decompose as "
         f"{len(al_imm)} immortal (slope<=20) + {len(al_win)} "
         f"windowed with predicted death beyond the probe window "
         f"(min predicted death {min(late) if late else None}); "
         f"consistent with C8 (0 contradictions) and with the B5 "
         f"census stabilization at m=111 (K2330 R4: last death "
         f"m=111)")

    # ---- D4: sporadic/singleton grammar accounting ---------------------
    sings = [g for g in groups if g["kind"] == "singleton"]
    ok(len(sings) == 26, "D4: singletons != 26")
    sing_tpls = Counter(template_of(g["canon"]) for g in sings)
    # the sporadic grammar list is derivable from the groups: the
    # quasi anomalous prefixes + the singletons (non-affine
    # multi-member groups number 0, so this is all 29)
    quasi_prefixes = []
    for g in rays:
        if g["kind"] == "quasi":
            for _x in g.get("anomalous_prefix", []):
                quasi_prefixes.append(g["canon"])
    ok(len(quasi_prefixes) == 3, "D4: quasi prefixes != 3")
    ok(data["rays"]["sporadics"] == len(quasi_prefixes) + len(sings),
       "D4: sporadic accounting mismatch")
    spor_grammars = quasi_prefixes + [g["canon"] for g in sings]
    spor_tpls = Counter(template_of(s) for s in spor_grammars)
    # sporadics of quasi prefixes reuse the ray template
    reused = sum(1 for s in spor_grammars
                 if template_of(s) in by_tpl)
    note(f"D4: the 26 singleton grammars form {len(sing_tpls)} "
         f"distinct templates (all size 1 by construction of the "
         f"singleton class); the 29 sporadics reuse a ray "
         f"template in {reused} cases (quasi anomalous prefixes "
         f"and in-window degenerates) and are non-template in "
         f"{len(spor_grammars) - reused} cases")

    out = {
        "checks": CHECKS[0],
        "templates": len(by_tpl),
        "size_hist": {str(k): v for k, v in sorted(sizes.items())},
        "template_table": tpl_info,
        "immortal": len(immortal),
        "windowed": len(windowed),
        "death_law_match": death_match,
        "death_law_checkable": death_checkable,
        "alive110_immortal": len(al_imm),
        "alive110_windowed": len(al_win),
        "alive110_windowed_min_death": (min(late) if late else None),
        "sporadic_template_reuse": reused,
        "notes": NOTES,
    }
    os.makedirs(os.path.join(HERE, "..", "output"), exist_ok=True)
    with open(os.path.join(HERE, "..", "output",
                           "b4fam-log.json"), "w") as f:
        json.dump(out, f, separators=(",", ":"), ensure_ascii=False)
        f.write("\n")
    print(f"B4FAM_OK checks={CHECKS[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
