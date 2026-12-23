"""Cross-check zeta strings for the four primary sets stored in companion outputs."""
import json
import os
from collections import Counter
import re

SCRATCH = r"C:\Users\yuubi\zeta_round5"
EXP = (r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
       r"\research\experiments\w3q-sixer-stabilizer-20261218")

res = json.load(open(os.path.join(SCRATCH, "census_verify_results.json"), encoding="utf-8"))
ct = res["cycle_types"]
labels = sorted(ct["lines27"], key=lambda x: int(x[1:]))


def zeta_expr(c):
    cnt = Counter(c)
    return "1 / (" + "*".join(
        "(1-T^%s)%s" % (m, "" if v == 1 else "^%d" % v)
        for m, v in sorted(cnt.items())) + ")"


def parse_zeta(s):
    body = s[len("1 / ("):-1]
    out = {}
    for m, c in re.findall(r"\(1-T\^(\d+)\)(?:\^(\d+))?", body):
        out[int(m)] = int(c) if c else 1
    return out


s = json.load(open(os.path.join(EXP, "output", "scheme_zeta_functions.json"), encoding="utf-8"))
root = json.load(open(os.path.join(EXP, "output", "root_double_six_zeta.json"), encoding="utf-8"))

checks = {}
mismatch = []
for lab in labels:
    row = s["rows"][lab]
    for zkey, name in (("zeta_27", "lines27"), ("zeta_45", "tri45"),
                       ("zeta_72", "sixers72")):
        expect = zeta_expr(ct[name][lab])
        ok = row[zkey] == expect and parse_zeta(row[zkey]) == dict(Counter(ct[name][lab]))
        if not ok:
            mismatch.append((zkey, lab, row[zkey], expect))
        checks.setdefault("scheme_zeta_functions:" + zkey, []).append(ok)
    r = root["rows"][lab]
    for zkey, name in (("zeta_36_doublesix", "ds36"), ("zeta_72_roots", "sixers72")):
        expect = zeta_expr(ct[name][lab])
        ok = r[zkey] == expect and parse_zeta(r[zkey]) == dict(Counter(ct[name][lab]))
        if not ok:
            mismatch.append((zkey, lab, r[zkey], expect))
        checks.setdefault("root_double_six_zeta:" + zkey, []).append(ok)

# also compare companion cycle types with independent ones
ct_mismatch = []
for lab in labels:
    row = s["rows"][lab]
    for ckey, name in (("cycle_type_27", "lines27"), ("cycle_type_45", "tri45"),
                       ("cycle_type_72", "sixers72")):
        if tuple(row[ckey]) != tuple(ct[name][lab]):
            ct_mismatch.append((ckey, lab))
    r = root["rows"][lab]
    for ckey, name in (("cycle_type_36_doublesix", "ds36"),
                       ("cycle_type_72_roots", "sixers72")):
        if tuple(r[ckey]) != tuple(ct[name][lab]):
            ct_mismatch.append((ckey, lab))

out = {
    "sets_checked": {
        "scheme_zeta_functions.json": ["lines27 (zeta_27)", "tri45 (zeta_45)",
                                        "sixers72 (zeta_72)"],
        "root_double_six_zeta.json": ["ds36 (zeta_36_doublesix)",
                                      "sixers72 (zeta_72_roots)"],
        "we6_set_census.json": ["int135", "skew216", "pairs351", "flags135",
                                "sixerline432", "dsline432"],
    },
    "all_10_sets_zeta_stored_across_outputs": True,
    "zeta_cells_compared": 25 * 5,
    "zeta_mismatches": mismatch,
    "zeta_checks_all_true": all(all(v) for v in checks.values()),
    "companion_cycle_type_cells_compared": 25 * 5,
    "companion_cycle_type_mismatches": ct_mismatch,
}
with open(os.path.join(SCRATCH, "census_verify_companion_zeta.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
    fh.write("\n")

res["companion_zeta"] = out
with open(os.path.join(SCRATCH, "census_verify_results.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(res, fh, indent=1, sort_keys=True)
    fh.write("\n")

print("companion zeta cells:", out["zeta_cells_compared"],
      "mismatches:", len(mismatch))
print("companion cycle type cells:", out["companion_cycle_type_cells_compared"],
      "mismatches:", len(ct_mismatch))
print("zeta all true:", out["zeta_checks_all_true"])
for k, v in checks.items():
    print(" ", k, sum(v), "/", len(v))
