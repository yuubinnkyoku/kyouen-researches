#!/usr/bin/env python3
"""measure_cap17_constants.py - derive the cap17 verifier constants from the
committed records (declaration ef9d0e57c execution).

Reads output/js_cap17_r3.packed.jsonl.part{1..7}of7 (per-part sha256 pinned
by MANIFEST-sha256.txt), re-derives the canonical cap<=17 enumeration with
the byte-cloned cap16 verifier machinery
(verify_remo_k_branch_cap16_boundary.py, sha-pinned 07a0b5a4...; the
cap16 experiment scripts dir is the machinery lineage declared by the
single-owner note), and measures every constant embedded by
transform_cap16_to_cap17.py into verify_remo_k_branch_cap17_boundary.py:

  - Burnside fix counts and orbit count for cap=17
  - key census (uniform det / uniform ndet / mixed / profiles / states)
  - the mixed key list, per-key det/ndet/profile partitions, ndet possible
    survivor sets, det-side survivor sets
  - new mixed keys at the size-17 boundary (not in the theorem-H15 110)
  - first-loser residue check over ALL profiles and residue class census
  - branch size statistics (now including size 17)
  - D_16 / D_15 / D_14 ordered-subsequence positions in D_17 and
    cross-reproduction of the published K1384 cap16 records (285,252),
    K0886 cap15 records (189,864) and K0883 cap14 records (123,272)
  - the D_14 in D_15 in D_16 in D_17 chain composition
  - the cap<=16 key census reproduced inside D_17 (subset by max size < 17)
  - the K1384 audit mixed_partition cross-check

Pinned reads are line-ending tolerant (raw sha256 first, then CRLF->LF
normalized sha256). Both raw and normalized shas are reported.

Deterministic, stdlib only. Usage: python3 measure_cap17_constants.py
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(
    "..", "..", "remo-k-branch-cap16-boundary-20261128", "scripts"))
import verify_remo_k_branch_cap16_boundary as V  # cap16 machinery lineage

CAP = 17
R = 3
RECORDS_EXPECTED = 419181
NPARTS = 7

OUT16 = os.path.join(HERE, "..", "..", "remo-k-branch-cap16-boundary-20261128",
                     "output")
OUT15 = os.path.join(HERE, "..", "..", "remo-k-branch-cap15-boundary-20261116",
                     "output")
OUT14 = os.path.join(HERE, "..", "..", "remo-k-branch-cap14-boundary-20261116",
                     "output")

K1384_PART_SHA = [
    "2ac96f37b9c20e518b53f47ace5d40145d7b613cf3f961da5ea20a8eaac1dc83",
    "9e818a55ffc98dbebd0aa3323160c7c0e66466827d0814606c401125007b4d3e",
    "eb3cae0b07f734f5083cc331a7b196a6f342845b84bce650b2955a70596e9b5c",
    "7c90155f7bb8a4b53e7243ee03827ea0bbfd6defec2dedf21f53d09486d13680",
    "c65756b43095e85a9117a08c6b3e4375866cfc5a938cf7e21f72dcc457a03329",
    "92d75d0975e29accb52bd308e2306bfb035b564bab948021bd9362c7b15f56c1",
]
K1384_JOINED_SHA = (
    "7fe1ea792524edb8b91ae316b24c53a1c203e1b89d8d8fe566045cc9571dbeac")
K1384_AUDIT_SHA = (
    "a6527a6cf27410bfbb995d0ffc3bf83d1f5adcb9e580532ecbcca9ca710f80da")
K0886_PART_SHA = [
    "ddda26c93cfc7bc6830f0f6f8a338f854e0cd7b25b6bc598489a8662381b1b34",
    "2c30fe0bcf39330b1112deea71b913c5bcf79e2eaa16c0525ca67b3bea44a2d7",
    "efa6b55d113378bf7c5ae454882612749b160565ee184a9bfe12c3cabfce1e1f",
]
K0886_JOINED_SHA = (
    "7c44da46cc65fbc9a88b93c2e26b2a18531738a7da5e5fcce084d5966c002db4")
K0886_AUDIT_SHA = (
    "2223bf14b06b13817674be4d7e9b2829f68efe0936fa5cdc82def56a3002dc1f")
K0883_PART_SHA = [
    "f627814d1c8b484d5aab36f6054005b757e49f3e53f491c141e5d9fa5dad5d5d",
    "7848e20cfc142db1e3e8fbb754503c15405ef57af5f252f5c5fba009c833d6d0",
]
K0883_JOINED_SHA = (
    "710f328936340c2a2ab4316cde4316942a677207dd29ec1dc52af7c9cb786644")
K0883_AUDIT_SHA = (
    "fae365285964deed238a4995479346cc354b316e6661ffe95e03fab08530f501")

# theorem-H15 110 mixed keys (embedded in the cap16 verifier machinery).
H15_110 = V.EXPECTED_FAILING_110_KEYS


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read_pinned(path, sha_hex):
    """Read a pinned file; raw sha first, then CRLF->LF normalized sha.

    Returns (bytes_used_in_normalized_form, raw_sha, normalized_sha, mode).
    Fails closed (SystemExit) when neither matches.
    """
    with open(path, "rb") as f:
        raw = f.read()
    rsha = sha(raw)
    norm = raw.replace(b"\r\n", b"\n")
    nsha = sha(norm)
    if rsha == sha_hex:
        return norm, rsha, nsha, "raw"
    if nsha == sha_hex:
        return norm, rsha, nsha, "crlf-normalized"
    raise SystemExit("pinned sha256 mismatch: %s (raw %s norm %s want %s)"
                     % (path, rsha, nsha, sha_hex))


def main():
    res = {"cap": CAP, "r": R, "records_expected": RECORDS_EXPECTED}

    # -- committed cap17 records -------------------------------------------
    blob = b""
    part_shas = []
    modes = []
    with open(os.path.join(HERE, "..", "MANIFEST-sha256.txt"),
              encoding="utf-8") as f:
        man = f.read()
    for p in range(1, NPARTS + 1):
        name = os.path.join(
            HERE, "..", "output",
            "js_cap17_r3.packed.jsonl.part%dof%d" % (p, NPARTS))
        want = re.search(
            r"^([0-9a-f]{64}) \*output/js_cap17_r3\.packed\.jsonl\.part%dof%d$"
            % (p, NPARTS), man, re.M).group(1)
        b, rsha, nsha, mode = read_pinned(name, want)
        blob += b
        part_shas.append({"part": p, "manifest_sha256": want,
                          "raw_sha256": rsha, "normalized_sha256": nsha,
                          "mode": mode})
        modes.append(mode)
    joined = sha(blob)
    res["committed"] = {"parts": part_shas, "joined_sha256": joined,
                        "bytes": len(blob)}
    print("joined sha256", joined, "bytes", len(blob), "modes", modes,
          flush=True)
    records = []
    for line in blob.decode().splitlines():
        line = line.strip()
        if not line:
            continue
        i, sv, fl, states = json.loads(line)
        survivors = [p for p in range(64) if (sv >> p) & 1]
        first_losers = [p for p in range(64) if (fl >> p) & 1]
        records.append({"i": i, "sv_mask": sv, "fl_mask": fl,
                        "determined": len(survivors) == 1,
                        "survivors": survivors,
                        "first_losers": first_losers, "states": states})
    assert len(records) == RECORDS_EXPECTED
    bad = sum(1 for n, rec in enumerate(records)
              if rec["i"] != n or rec["sv_mask"] >> R or rec["fl_mask"] >> R
              or rec["determined"] != (len(rec["survivors"]) == 1)
              or rec["states"] < 1)
    assert bad == 0, bad
    print("records ok", len(records), flush=True)

    # -- enumeration --------------------------------------------------------
    fix_id, fix_trans, fix_cyc, orbits = V.burnside_fix_counts(CAP)
    res["burnside_17"] = {"fix_id": fix_id, "fix_trans": fix_trans,
                          "fix_cyc": fix_cyc, "orbits": orbits}
    print("burnside", res["burnside_17"], flush=True)
    profiles = V.direct_constrained(CAP)
    assert len(profiles) == RECORDS_EXPECTED
    d16 = V.direct_constrained(16)
    d15 = V.direct_constrained(15)
    d14 = V.direct_constrained(14)
    print("D17=%d D16=%d D15=%d D14=%d"
          % (len(profiles), len(d16), len(d15), len(d14)), flush=True)

    # -- ordered-subsequence positions and the 4-level chain -----------------
    def subsequence_positions(big, small):
        pos = {}
        j = 0
        for prof in small:
            while big[j] != prof:
                j += 1
            pos[len(pos)] = j
            j += 1
        return pos

    pos16 = subsequence_positions(profiles, d16)   # k16 -> j17
    pos15 = subsequence_positions(profiles, d15)   # k15 -> j17
    pos14 = subsequence_positions(profiles, d14)   # k14 -> j17
    pos15_in_16 = subsequence_positions(d16, d15)  # k15 -> j16
    pos14_in_15 = subsequence_positions(d15, d14)  # k14 -> j15
    chain_ok = all(
        pos16[pos15_in_16[pos14_in_15[k]]] == pos14[k] for k in pos14)
    res["subsequence"] = {
        "d16_positions_in_d17": len(pos16),
        "d15_positions_in_d17": len(pos15),
        "d14_positions_in_d17": len(pos14),
        "d15_positions_in_d16": len(pos15_in_16),
        "d14_positions_in_d15": len(pos14_in_15),
        "d14_in_d15_in_d16_in_d17_chain_ok": chain_ok,
    }
    print("subsequence", res["subsequence"], flush=True)

    # -- K1384 cap16 records reproduction at D_16 positions ------------------
    b16 = b""
    for p in range(6):
        b, _r, _n, m = read_pinned(
            os.path.join(OUT16, "js_cap16_r3.packed.jsonl.part%dof6"
                         % (p + 1)), K1384_PART_SHA[p])
        b16 += b
    assert sha(b16) == K1384_JOINED_SHA
    pub16 = [json.loads(l) for l in b16.decode().splitlines() if l.strip()]
    assert len(pub16) == 285252
    mism16 = 0
    for k16, j17 in pos16.items():
        rec = records[j17]
        if ([rec["i"], rec["sv_mask"], rec["fl_mask"], rec["states"]]
                != [j17, pub16[k16][1], pub16[k16][2], pub16[k16][3]]
                or pub16[k16][0] != k16):
            mism16 += 1
    res["k1384_cross_records"] = {
        "records": len(pub16), "mismatches": mism16,
        "joined_sha256": sha(b16)}
    print("k1384 cross mismatches", mism16, flush=True)

    # -- K0886 cap15 records reproduction at D_15 positions ------------------
    b15 = b""
    for p in range(3):
        b, _r, _n, m = read_pinned(
            os.path.join(OUT15, "js_cap15_r3.packed.jsonl.part%dof3"
                         % (p + 1)), K0886_PART_SHA[p])
        b15 += b
    assert sha(b15) == K0886_JOINED_SHA
    pub15 = [json.loads(l) for l in b15.decode().splitlines() if l.strip()]
    assert len(pub15) == 189864
    mism15 = 0
    for k15, j17 in pos15.items():
        rec = records[j17]
        if ([rec["i"], rec["sv_mask"], rec["fl_mask"], rec["states"]]
                != [j17, pub15[k15][1], pub15[k15][2], pub15[k15][3]]
                or pub15[k15][0] != k15):
            mism15 += 1
    res["k0886_cross_records"] = {
        "records": len(pub15), "mismatches": mism15,
        "joined_sha256": sha(b15)}
    print("k0886 cross mismatches", mism15, flush=True)

    # -- K0883 cap14 records reproduction at D_14 positions ------------------
    b14 = b""
    for p in range(2):
        b, _r, _n, m = read_pinned(
            os.path.join(OUT14, "js_cap14_r3.packed.jsonl.part%dof2"
                         % (p + 1)), K0883_PART_SHA[p])
        b14 += b
    assert sha(b14) == K0883_JOINED_SHA
    pub14 = [json.loads(l) for l in b14.decode().splitlines() if l.strip()]
    assert len(pub14) == 123272
    mism14 = 0
    for k14, j17 in pos14.items():
        rec = records[j17]
        if ([rec["i"], rec["sv_mask"], rec["fl_mask"], rec["states"]]
                != [j17, pub14[k14][1], pub14[k14][2], pub14[k14][3]]
                or pub14[k14][0] != k14):
            mism14 += 1
    res["k0883_cross_records"] = {
        "records": len(pub14), "mismatches": mism14,
        "joined_sha256": sha(b14)}
    print("k0883 cross mismatches", mism14, flush=True)

    # -- key census over all cap17 records -----------------------------------
    byk = {}
    for i, atoms in enumerate(profiles):
        byk.setdefault(V.key_of(atoms), []).append((atoms, records[i]))
    census = {"uniform_det": 0, "uniform_ndet": 0, "det_profiles": 0,
              "ndet_profiles": 0, "total_states": 0, "max_states": 0,
              "fl_violations_all": 0}
    partitions = {}
    ndet_sets = {}
    det_surv = {}
    mixed = []
    residue = {}
    for k, items in byk.items():
        det = sum(1 for _, rec in items if rec["determined"])
        ndet = len(items) - det
        census["det_profiles"] += det
        census["ndet_profiles"] += ndet
        for _, rec in items:
            census["total_states"] += rec["states"]
            census["max_states"] = max(census["max_states"], rec["states"])
        residue[V.kstr(k)] = ",".join(map(str, sorted(set(
            c % R for c in k[0]))))
        if det == 0:
            census["uniform_ndet"] += 1
        elif ndet == 0:
            census["uniform_det"] += 1
        else:
            mixed.append(k)
            partitions[V.kstr(k)] = {"det": det, "ndet": ndet,
                                     "prof": len(items)}
            s = set()
            for atoms, rec in items:
                if not rec["determined"]:
                    s.add(tuple(rec["survivors"]))
                else:
                    det_surv.setdefault(V.kstr(k), set()).add(
                        tuple(rec["survivors"]))
            ndet_sets[V.kstr(k)] = sorted([list(t) for t in s])
    # FL lemma over ALL profiles
    for i, atoms in enumerate(profiles):
        sizes = V.profile_sizes(atoms, 3)
        want = sorted(set(c % R for c in sizes))
        if sorted(set(records[i]["first_losers"])) != want:
            census["fl_violations_all"] += 1
    census["keys"] = len(byk)
    mixed_sorted = [[list(k[0]), k[1]] for k in sorted(mixed)]
    census["mixed"] = len(mixed)
    res["census_17"] = census
    res["mixed_keys"] = mixed_sorted
    res["mixed_partition"] = partitions
    res["mixed_ndet_sets"] = ndet_sets
    res["mixed_det_survivors"] = {kk: sorted([list(t) for t in s])
                                  for kk, s in det_surv.items()}
    print("census", census, flush=True)
    print("mixed", len(mixed), flush=True)
    det_uniform = all(s == {(1,)} for s in det_surv.values())
    print("det survivors uniform P1:", det_uniform, flush=True)

    # -- new keys at the size-17 boundary ------------------------------------
    h15 = set((tuple(k[0]), k[1]) for k in H15_110)
    new_keys = [k for k in mixed_sorted
                if (tuple(k[0]), k[1]) not in h15]
    res["new_mixed_keys"] = new_keys
    res["new_mixed_count"] = len(new_keys)
    res["new_all_contain_size17"] = all(17 in k[0] for k in new_keys)
    res["new_multisets"] = {}
    for k in new_keys:
        res["new_multisets"].setdefault(
            "%s" % ",".join(map(str, k[0])), []).append(k[1])
    res["new_residues"] = {}
    for k in new_keys:
        res["new_residues"][V.kstr((tuple(k[0]), k[1]))] = \
            residue[V.kstr((tuple(k[0]), k[1]))]
    print("new mixed keys:", len(new_keys), flush=True)
    print("  all contain size17:", res["new_all_contain_size17"], flush=True)
    print("  multisets:", json.dumps(res["new_multisets"], sort_keys=True),
          flush=True)
    print("  residues:", json.dumps(res["new_residues"], sort_keys=True),
          flush=True)

    # -- residue lens over all keys ------------------------------------------
    from collections import Counter
    cnt = Counter(residue.values())
    res["residue_classes"] = {k: v for k, v in sorted(cnt.items())}
    two = sum(v for k, v in cnt.items() if len(k.split(",")) == 2)
    res["two_residue_keys"] = two
    mixed_cnt = Counter(residue[V.kstr((tuple(k[0]), k[1]))]
                        for k in mixed_sorted)
    res["mixed_residue"] = dict(sorted(mixed_cnt.items()))
    non_two = [k for k in mixed_sorted
               if len(residue[V.kstr((tuple(k[0]), k[1]))].split(",")) != 2]
    res["mixed_outside_two_residue"] = non_two
    print("residue classes", res["residue_classes"], flush=True)
    print("mixed residue", res["mixed_residue"], flush=True)

    # -- branch size stats ----------------------------------------------------
    stats = {}
    mixed_set = set((tuple(k[0]), k[1]) for k in mixed_sorted)
    for sz in (8, 11, 12, 13, 14, 15, 16, 17):
        ks = [k for k in byk if sz in k[0]]
        stats[str(sz)] = [len(ks),
                          sum(1 for k in ks if k in mixed_set)]
    res["branch_size_stats"] = stats
    print("branch stats", json.dumps(stats, sort_keys=True), flush=True)

    # -- cap<=16 census reproduced inside D_17 --------------------------------
    sub = {}
    for k, items in byk.items():
        if max(k[0]) < 17:
            det = sum(1 for _, rec in items if rec["determined"])
            sub.setdefault("keys", 0)
            sub["keys"] = sub.get("keys", 0) + 1
            sub["det_profiles"] = sub.get("det_profiles", 0) + det
            sub["ndet_profiles"] = sub.get("ndet_profiles", 0) + len(items) - det
            sub["uniform_det"] = sub.get("uniform_det", 0) + (1 if det == len(items) else 0)
            sub["uniform_ndet"] = sub.get("uniform_ndet", 0) + (1 if det == 0 else 0)
            sub["mixed"] = sub.get("mixed", 0) + (1 if 0 < det < len(items) else 0)
            for _, rec in items:
                sub["total_states"] = sub.get("total_states", 0) + rec["states"]
                sub["max_states"] = max(sub.get("max_states", 0), rec["states"])
    res["cap16_subset_census"] = sub
    print("cap16 subset census", sub, flush=True)

    # -- K1384 audit cross-check feasibility ----------------------------------
    apath = os.path.join(OUT16, "remo_k_branch_cap16_boundary_audit.json")
    with open(apath, "rb") as f:
        a16 = json.loads(f.read().decode())
    fp84 = a16["mixed_partition"]
    m = 0
    for kk, v in fp84.items():
        mine = partitions.get(kk)
        if mine is None or mine["det"] != v["det"] or \
                mine["ndet"] != v["ndet"] or mine["prof"] != v["prof"]:
            m += 1
    res["k1384_audit_partition_mismatches"] = m
    res["k1384_audit_partition_keys"] = len(fp84)
    print("k1384 audit partition mismatches", m, "/", len(fp84), flush=True)

    # -- top-states profiles (for live-check stride calibration) --------------
    top = sorted(range(RECORDS_EXPECTED), key=lambda i: -records[i]["states"])[:8]
    res["top_states"] = [{"i": i, "states": records[i]["states"],
                          "key": V.kstr(V.key_of(profiles[i]))} for i in top]
    print("top states", json.dumps(res["top_states"], indent=1), flush=True)

    out_path = os.path.join(HERE, "..", "output",
                            "measure_cap17_constants.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    print("wrote", out_path, flush=True)


if __name__ == "__main__":
    main()
