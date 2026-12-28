"""Rebuild exact idx3 fixed CNF (round40 residual + 12 pair units) from tracked inputs.

Independent audit script for round51; reads tracked inputs read-only, writes only here.
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
R40 = os.path.join(ROOT, "research", "experiments", "w37-c4-sat-enum-round40-20261227")
R41 = os.path.join(ROOT, "research", "experiments", "w37-known-anchor-census-round41-20261227")
R44 = os.path.join(ROOT, "research", "experiments", "w37-pair-hard-round44-20261227")
EXPECTED = "2c7520de1b860f4d7c3b9131b5a6716f49f32f3bc7ab2628725ca8ce569d699f"


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def read_tsv(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            rows.append(dict(idx=int(p[0]), k=int(p[1]), mask=int(p[2]), pairs=p[3],
                             orbit_size=int(p[4]), known=int(p[5]), count=int(p[6])))
    return rows


def main():
    meta = json.load(open(os.path.join(R40, "cnf_meta.json"), encoding="utf-8"))
    residual_raw = open(os.path.join(R40, "residual.cnf"), "rb").read()
    orbits = read_tsv(os.path.join(R41, "pairline_orbit_census_round42.tsv"))
    rootorb = read_tsv(os.path.join(R44, "root_pair_orbits.tsv"))
    assert len(orbits) == 112 and [r["idx"] for r in orbits] == list(range(112))
    r = orbits[3]
    assert rootorb[3] == r
    assert (r["idx"], r["k"], r["mask"], r["pairs"], r["orbit_size"], r["known"], r["count"]) == (3, 2, 5, "0,2", 12, 0, 0)
    lines = [list(map(int, l)) for l in meta["lines"]]
    cand = list(map(int, meta["cand"]))
    dem = list(map(int, meta["dem"]))
    pv = [j for j in range(372) if sum(1 for p in lines[cand[j]] if dem[p] == 1) == 2]
    assert pv == [3, 7, 19, 22, 34, 40, 48, 110, 171, 233, 247, 364]
    units = [((str(j + 1)) if (r["mask"] >> i) & 1 else ("-" + str(j + 1))) + " 0"
             for i, j in enumerate(pv)]
    text = residual_raw.decode("ascii")
    assert "\r\n" in text and "\n" not in text.replace("\r\n", "")
    raw_lines = text.split("\r\n")
    assert raw_lines[0] == "p cnf 372 20712"
    clauses = [ln for ln in raw_lines[1:] if ln.strip()]
    assert len(clauses) == 20712
    assert all(ln.endswith(" 0") for ln in clauses)
    out = "p cnf 372 20724\n" + "".join(u + "\n" for u in units) + "".join(c + "\n" for c in clauses)
    out_b = out.encode("ascii")
    sha = sha256_bytes(out_b)
    path = os.path.join(HERE, "fixed", "idx003", "fixed.cnf")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(out_b)
    # independent reparse
    back = open(path, "rb").read()
    assert back == out_b and b"\r" not in back and sha == EXPECTED and len(back) == 361266
    blines = back.decode("ascii").split("\n")
    assert blines[0] == "p cnf 372 20724"
    body = [ln for ln in blines[1:] if ln]
    assert len(body) == 20724
    assert body[:12] == units and body[12:] == clauses
    assert all(len(u.split()) == 2 and u.split()[1] == "0" for u in units)
    # signs encode mask 5 exactly over pv
    pat = 0
    for i, u in enumerate(units):
        lit = int(u.split()[0])
        assert abs(lit) == pv[i] + 1
        if lit > 0:
            pat |= 1 << i
    assert pat == 5
    manifest = {
        "idx": 3, "k": 2, "mask": 5, "pairs": "0,2", "orbit_size": 12, "known": 0,
        "selected_lines": [cand[pv[i]] for i in range(12) if (r["mask"] >> i) & 1],
        "pair_vars_1based": [x + 1 for x in pv],
        "units": [int(u.split()[0]) for u in units],
        "path": path, "sha256": sha, "expected": EXPECTED, "match": sha == EXPECTED,
        "bytes": len(back), "nvars": 372, "nclauses": 20724, "units_count": 12,
        "nonunit_count": len(clauses), "newline": "LF",
        "inputs": {
            "residual_cnf": {"path": os.path.join(R40, "residual.cnf"), "bytes": len(residual_raw),
                             "sha256": sha256_bytes(residual_raw),
                             "expected_sha256": "cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd"},
            "cnf_meta": {"sha256": hashlib.sha256(open(os.path.join(R40, "cnf_meta.json"), "rb").read()).hexdigest()},
            "census_round42": {"sha256": hashlib.sha256(open(os.path.join(R41, "pairline_orbit_census_round42.tsv"), "rb").read()).hexdigest()},
            "root_pair_orbits": {"sha256": hashlib.sha256(open(os.path.join(R44, "root_pair_orbits.tsv"), "rb").read()).hexdigest()},
        },
        "audit": {"rebuilt_byte_identical": True, "residual_nonunit_equal_in_order": True,
                  "units_prepended_after_header": True, "LF_only": True,
                  "mask_from_units": pat, "orbit_row_matches_root_table": True},
    }
    with open(os.path.join(HERE, "formula_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    print(json.dumps({k: manifest[k] for k in ("idx", "k", "mask", "pairs", "selected_lines", "units", "sha256", "match", "bytes", "nvars", "nclauses")}, indent=1))


if __name__ == "__main__":
    main()
