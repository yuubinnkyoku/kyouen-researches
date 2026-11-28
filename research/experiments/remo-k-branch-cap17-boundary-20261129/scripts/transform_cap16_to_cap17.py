#!/usr/bin/env python3
"""transform_cap16_to_cap17.py - machine transform of the K1384 (cap<=16)
boundary verifier into the cap17 boundary verifier.

Input : research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/verify_remo_k_branch_cap16_REFERENCE.py
        (byte-clone of the published K1384 verifier; sha256-pinned below;
         the file itself is never modified)
Output: research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/verify_remo_k_branch_cap17_boundary.py

Method (K0883 -> K0886 -> K1384 precedent): an ordered list of replacement
groups. The input file sha256 is pinned, and every group additionally
asserts the first and last line of its line range (anchor assert), so a
wrong range or a drifted reference fails closed. Game machinery (region
game, mask twin, canonical enumeration, Burnside) stays verbatim K1384
lineage; only the cap-dependent constants, record loading, cross-artifact
checks, census checks and wording are transformed.

The measured cap17 constants embedded below (Burnside fix counts, packed
part shas, key census, cap16-subset census, residue classes, branch size
statistics, SAMPLE_STRIDE) were derived from the committed cap17 records
by research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/measure_cap17_constants.py
(output/measure_cap17_constants.json).

Pinned reads in the generated verifier are line-ending tolerant: pins are
the committed (LF) blob shas, and reads accept either raw LF bytes or
CRLF->LF normalized bytes (a Windows checkout with core.autocrlf=true
materializes *.jsonl/*.json text files as CRLF). Both modes parse to
identical content, so the audit bytes stay environment-independent.

Deterministic, stdlib only. Usage:
    python3 transform_cap16_to_cap17.py           # (re)generate verifier
    python3 transform_cap16_to_cap17.py --check   # byte-compare only
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REF_NAME = "verify_remo_k_branch_cap16_REFERENCE.py"
OUT_NAME = "verify_remo_k_branch_cap17_boundary.py"
REF_SHA256 = (
    "07a0b5a42ddcc0498d674191f8c5577fab49c26b5185a61048fc9273e9946b84")

# Each group: (start_line, end_line, first_line_prefix, last_line_prefix,
#              new_text_without_trailing_newline). Lines are 1-based and
# inclusive; the range is replaced by new_text (which may span any number
# of lines).

NEW_DOCSTRING = '''"""K1387 (provisional) audit: 3-branch REMO determinacy size boundary
cap<=17 for r=3.

Self-contained verifier. Deterministic (no randomness, no wall clock, no
network). Python 3.11+ / stdlib only.

This file is the machine transform (research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/transform_cap16_to_cap17.py,
sha-pinned input + anchor-asserted replacement groups) of the byte-cloned
published K1384 verifier (verify_remo_k_branch_cap16_boundary.py); the game
machinery, canonical enumeration, Burnside counts and Python mask twin are
verbatim K0886/K0883/K1384 lineage.

Extends Theorem H16 (K1384, cap<=16, r=3: the non-collapsing key set is
exactly the theorem-H15 110 keys) to cap<=17. The canonical cap<=17
profile enumeration (419,181 orbits, S_3-canonicalized atom vectors) is
swept with the committed JavaScript mask engine (mask_engine_fast.js, the
K0876 lineage engine) at r=3; the records are committed in the packed
publication format ([i, sv_mask, fl_mask, states] - same format as the
K0876/K0882/K0883/K0886/K1384 publications; atoms are re-derived from the
canonical enumeration inside this verifier).

Main finite claims checked here (cap<=17, r=3, complete enumeration):

  - The non-collapsing (mixed) key set is EXACTLY the theorem-H15 110
    keys: NO new non-collapsing keys appear at the size-17 boundary.
    17 == 2 (mod 3) is the same residue as the 8- and 14-branch new-key
    generations; the answer at this boundary is again absence
    (finite complete-enumeration fact; no universal claim).
  - All 969 keys containing a size-17 branch collapse (branch size
    statistics; every mixed key still contains a size-8/9/14/15 branch,
    max mixed size in {8,9,14,15}).
  - The order-preserving subsequence chain D_14 in D_15 in D_16 in D_17:
    at the mapped positions the committed cap<=17 records reproduce ALL
    285,252 published K1384 cap16 r=3 packed records (sha256-pinned
    cross-artifact), ALL 189,864 published K0886 cap15 r=3 packed
    records and ALL 123,272 published K0883 cap14 r=3 packed records
    with identical sv/fl/states and 0 mismatches; the D_14 positions
    compose exactly through D_15 and D_16 into D_17.
  - The cap<=16 key census (3,876 keys, 513 uniform-det, 3,253
    uniform-ndet, 110 mixed) is reproduced inside D_17 (keys with max
    branch size < 17).
  - The per-key det/ndet/profile partition of the 110 mixed keys equals
    the published K1384 cap16 audit mixed_partition (sha256-pinned
    cross-read; the partition is invariant through the cap17 boundary);
    the partition of the 22 theorem-H keys equals the K0876 audit
    sweeps.r3.failing_partitions and the partition of the 52 theorem-H14
    keys equals the K0883 audit mixed_partition (both sha256-pinned
    cross-reads).
  - Residue lens (K0872): the "non-collapsing => two-residue {0,2}"
    necessary-condition observation survives another out-of-sample
    boundary (3192 two-residue keys at cap<=17, 110 mixed among
    them, all {0,2}).
  - Lemma FL (possible first losers == {C_i mod 3}): 0 violations over
    ALL 419,181 cap<=17 profiles (full domain, as in the cap16 verifier).

Live engine re-checks (not part of the audit bytes): verbatim region
engine == Python mask twin == committed JS records on the full cap<=7
domain (2,048 verdicts) and on a stride-32 sample of D_17
(13100 verdicts); the 44 K0862 published witnesses re-run with the
verbatim engine and cross-checked against the committed records.
"""'''

NEW_CONSTANTS = '''CAP = 17
R = 3
RECORDS_EXPECTED = 419181

# Burnside / enumeration expectation for cap<=17 (fix counts over the
# S_3 action on the 7-atom vectors, computed with burnside_fix_counts).
BURNSIDE_17 = {"fix_id": 2399943, "fix_trans": 38031, "fix_cyc": 525,
               "orbits": 419181}

# Committed packed sweep records sha256. The joined publication blob
# (output/js_cap17_r3.packed.jsonl) exceeds the pushable single-file
# size, so it is committed as seven line-aligned parts (59,883 records
# each; repo precedent: the n11 certificate part1of2/part2of2 pattern,
# the cap15 three-part split and the cap16 six-part split; 419,181 =
# 7 x 59,883 exactly and a six-part split would need 69,863.5-record
# parts of about 1.29 MB, above the observed pushable size). The parts
# join byte-exactly: sha256(part1 || ... || part7) ==
# COMMITTED_PACKED_SHA256. Pins are the committed (LF) blob shas; reads
# are line-ending tolerant (raw sha256 first, then CRLF->LF normalized
# sha256; see read_pinned_bytes).
COMMITTED_PACKED_SHA256 = (
    "c06b70ab51c22bc14caca3d0a29fdf67a793e9636e4635c4dcc25be33b4521d9")
COMMITTED_PACKED_PART1_SHA256 = (
    "5960986fcd0204f9fdcf05e7c9b635f0c5ec7897d56047188c43bc6c2e2d426e")
COMMITTED_PACKED_PART2_SHA256 = (
    "b99a4613d32e24d3e9cfc4a21984533c3ea8124a03a4bf2b728ade0cc6c4b3c8")
COMMITTED_PACKED_PART3_SHA256 = (
    "780c320df0c30f24cd6ea28210b433052585018fe20f119c37a9dfb53779a2e3")
COMMITTED_PACKED_PART4_SHA256 = (
    "15a1a69aaca29fefcb149ffd3762037dca3d89609fa15309443bee6168225c17")
COMMITTED_PACKED_PART5_SHA256 = (
    "de93d9157770899d91797a3d466b8fff2b52a530b62a5daf2ce7595822d1591f")
COMMITTED_PACKED_PART6_SHA256 = (
    "378b5ffeca0ea51228f53628dacac5e3e41649decc1bcdb8af70bbfd8605af60")
COMMITTED_PACKED_PART7_SHA256 = (
    "ea72fc174ab2238b1764e75e28ad7a74c33c8e00cdd844a875e3db1d21382cc1")

# Cross-artifact pins (published artifacts on main).
# K1384 cap16 publication: the six packed parts whose byte-exact join is
# the cap16 packed blob (285,252 records), plus the cap16 audit JSON.
K1384_R3_PACKED_P1_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap16-boundary-20261128", "output",
    "js_cap16_r3.packed.jsonl.part1of6",
)
K1384_R3_PACKED_P2_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap16-boundary-20261128", "output",
    "js_cap16_r3.packed.jsonl.part2of6",
)
K1384_R3_PACKED_P3_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap16-boundary-20261128", "output",
    "js_cap16_r3.packed.jsonl.part3of6",
)
K1384_R3_PACKED_P4_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap16-boundary-20261128", "output",
    "js_cap16_r3.packed.jsonl.part4of6",
)
K1384_R3_PACKED_P5_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap16-boundary-20261128", "output",
    "js_cap16_r3.packed.jsonl.part5of6",
)
K1384_R3_PACKED_P6_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap16-boundary-20261128", "output",
    "js_cap16_r3.packed.jsonl.part6of6",
)
K1384_R3_PACKED_JOINED_SHA256 = (
    "7fe1ea792524edb8b91ae316b24c53a1c203e1b89d8d8fe566045cc9571dbeac")
K1384_R3_PACKED_PART1_SHA256 = (
    "2ac96f37b9c20e518b53f47ace5d40145d7b613cf3f961da5ea20a8eaac1dc83")
K1384_R3_PACKED_PART2_SHA256 = (
    "9e818a55ffc98dbebd0aa3323160c7c0e66466827d0814606c401125007b4d3e")
K1384_R3_PACKED_PART3_SHA256 = (
    "eb3cae0b07f734f5083cc331a7b196a6f342845b84bce650b2955a70596e9b5c")
K1384_R3_PACKED_PART4_SHA256 = (
    "7c90155f7bb8a4b53e7243ee03827ea0bbfd6defec2dedf21f53d09486d13680")
K1384_R3_PACKED_PART5_SHA256 = (
    "c65756b43095e85a9117a08c6b3e4375866cfc5a938cf7e21f72dcc457a03329")
K1384_R3_PACKED_PART6_SHA256 = (
    "92d75d0975e29accb52bd308e2306bfb035b564bab948021bd9362c7b15f56c1")
K1384_AUDIT_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap16-boundary-20261128", "output",
    "remo_k_branch_cap16_boundary_audit.json",
)
K1384_AUDIT_SHA256 = (
    "a6527a6cf27410bfbb995d0ffc3bf83d1f5adcb9e580532ecbcca9ca710f80da")

# K0886 cap15 publication (published K0886 artifacts on main).
K0886_R3_PACKED_P1_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap15-boundary-20261116", "output",
    "js_cap15_r3.packed.jsonl.part1of3",
)
K0886_R3_PACKED_P2_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap15-boundary-20261116", "output",
    "js_cap15_r3.packed.jsonl.part2of3",
)
K0886_R3_PACKED_P3_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap15-boundary-20261116", "output",
    "js_cap15_r3.packed.jsonl.part3of3",
)
K0886_R3_PACKED_JOINED_SHA256 = (
    "7c44da46cc65fbc9a88b93c2e26b2a18531738a7da5e5fcce084d5966c002db4")
K0886_R3_PACKED_PART1_SHA256 = (
    "ddda26c93cfc7bc6830f0f6f8a338f854e0cd7b25b6bc598489a8662381b1b34")
K0886_R3_PACKED_PART2_SHA256 = (
    "2c30fe0bcf39330b1112deea71b913c5bcf79e2eaa16c0525ca67b3bea44a2d7")
K0886_R3_PACKED_PART3_SHA256 = (
    "efa6b55d113378bf7c5ae454882612749b160565ee184a9bfe12c3cabfce1e1f")
K0886_AUDIT_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap15-boundary-20261116", "output",
    "remo_k_branch_cap15_boundary_audit.json",
)
K0886_AUDIT_SHA256 = (
    "2223bf14b06b13817674be4d7e9b2829f68efe0936fa5cdc82def56a3002dc1f")

# K0883 cap14 publication (published K0883 artifacts on main).
K0883_R3_PACKED_P1_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap14-boundary-20261116", "output",
    "js_cap14_r3.packed.jsonl.part1of2",
)
K0883_R3_PACKED_P2_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap14-boundary-20261116", "output",
    "js_cap14_r3.packed.jsonl.part2of2",
)
K0883_R3_PACKED_JOINED_SHA256 = (
    "710f328936340c2a2ab4316cde4316942a677207dd29ec1dc52af7c9cb786644")
K0883_R3_PACKED_PART1_SHA256 = (
    "f627814d1c8b484d5aab36f6054005b757e49f3e53f491c141e5d9fa5dad5d5d")
K0883_R3_PACKED_PART2_SHA256 = (
    "7848e20cfc142db1e3e8fbb754503c15405ef57af5f252f5c5fba009c833d6d0")
K0883_AUDIT_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap14-boundary-20261116", "output",
    "remo_k_branch_cap14_boundary_audit.json",
)
K0883_AUDIT_SHA256 = (
    "fae365285964deed238a4995479346cc354b316e6661ffe95e03fab08530f501")
K0876_AUDIT_PATH = os.path.join(
    "..", "..", "remo-k-branch-cap12-r456-boundary-20261116", "output",
    "remo_k_branch_cap12_r456_boundary_audit.json",
)
K0876_AUDIT_SHA256 = (
    "19b4d833dd87168b7157bf4f66f8a2704e1453c39eb1dc54c608581b2ecd7067")'''

NEW_110_PLUS_NONE = '''EXPECTED_FAILING_110_KEYS = sorted(
    EXPECTED_FAILING_52_KEYS
    + [[list(sp), g] for sp, g in zip(NEW_FAILING_58, NEW_GAMMA_58)]
)

# NEW non-collapsing keys first appearing at cap<=17: NONE. The cap17
# census observes exactly the theorem-H15 110 keys; every key containing
# a size-17 branch (17 == 2 mod 3, the same residue as the 8- and
# 14-branch new-key generations) collapses. Measured over the committed
# 419,181 records by measure_cap17_constants.py; kept as an explicit
# (empty) constant so the cap17 checks stay comparable with cap15/cap16.
NEW_FAILING_17 = []'''

NEW_CENSUS = '''# cap<=17, r=3 census totals (from the committed records; this file is
# the new published constant). fl_violations_all is counted over ALL
# 419,181 profiles (see analyze).
CENSUS_17 = {
    "keys": 4845,
    "uniform_det": 648,
    "uniform_ndet": 4087,
    "mixed": 110,
    "det_profiles": 48257,
    "ndet_profiles": 370924,
    "total_states": 6942570194,
    "max_states": 273719,
}

# The cap<=16 key census reproduced inside D_17 (keys with max branch
# size < 17) must equal the published cap<=16 census (acceptance
# condition of declaration ef9d0e57c).
CENSUS_16_SUBSET = {
    "keys": 3876,
    "uniform_det": 513,
    "uniform_ndet": 3253,
    "mixed": 110,
    "det_profiles": 34082,
    "ndet_profiles": 251170,
    "total_states": 3336543435,
    "max_states": 190106,
}'''

NEW_PARTITION_HEADER = '''# per-key det/ndet/profile partition of the 110 mixed keys (r=3; measured
# over the committed cap<=17 records and equal to the published cap<=15 /
# cap<=16 partition - invariant through the cap16 and cap17 boundaries).'''

NEW_RESIDUE = '''# first-loser residue class census over the 4,845 cap<=17 keys (r=3).
RESIDUE_CLASSES = {
    "0": 210,
    "0,1": 945,
    "0,1,2": 855,
    "0,2": 1050,
    "1": 266,
    "1,2": 1197,
    "2": 322,
}
TWO_RESIDUE_KEYS = 3192

# keys containing a branch of the given size: (count, mixed among them).
# Size 17 (17 == 2 mod 3, the same residue as the 8- and 14-branch
# new-key generations): 969 keys, 0 mixed - every key containing a size-17 branch collapses.
BRANCH_STATS = {
    "11": [913, 0],
    "12": [934, 0],
    "13": [949, 0],
    "14": [959, 66],
    "15": [965, 58],
    "16": [968, 0],
    "17": [969, 0],
    "8": [804, 58],
}

SAMPLE_STRIDE = 32'''

NEW_READ_HELPERS = '''def read_pinned_bytes(path, sha_hex):
    """Read a sha256-pinned file, tolerating checkout line-ending
    conversion. The pins are the committed (LF) blob shas. Raw bytes are
    checked first; if they do not match, the CRLF->LF normalized bytes
    are checked (a Windows checkout with core.autocrlf=true
    materializes text files as CRLF; the normalization is lossless for
    these line-oriented record/audit files and both modes parse to
    identical content, so the audit bytes stay environment-independent).
    Fails closed when neither matches. Returns (bytes, mode)."""
    with open(path, "rb") as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() == sha_hex:
        return raw, "raw"
    norm = raw.replace(b"\\r\\n", b"\\n")
    if hashlib.sha256(norm).hexdigest() == sha_hex:
        return norm, "crlf-normalized"
    raise SystemExit("pinned sha256 mismatch: %s" % path)


def load_records():
    """Committed packed sweep records for r=3, cap<=17.

    Committed as seven line-aligned parts (59,883 records each) whose
    byte-exact join is the packed publication blob; per-part sha256
    and the joined sha256 are pinned constants (read via
    read_pinned_bytes; see there for the line-ending policy).

    Packed publication format (one JSON array per line):
    [i, sv_mask, fl_mask, states]. atoms are NOT stored; they are a pure
    function of i through the canonical cap<=17 enumeration
    (direct_constrained below). determined == (popcount(sv_mask) == 1).
    """
    here = os.path.dirname(os.path.abspath(__file__))
    parts = []
    for pn, pin in enumerate(
            (COMMITTED_PACKED_PART1_SHA256, COMMITTED_PACKED_PART2_SHA256,
             COMMITTED_PACKED_PART3_SHA256, COMMITTED_PACKED_PART4_SHA256,
             COMMITTED_PACKED_PART5_SHA256, COMMITTED_PACKED_PART6_SHA256,
             COMMITTED_PACKED_PART7_SHA256),
            1):
        b, _rm = read_pinned_bytes(
            os.path.join(here, "..", "output",
                         "js_cap17_r3.packed.jsonl.part%dof7" % pn), pin)
        parts.append(b)
    blob = b"".join(parts)
    sha = hashlib.sha256(blob).hexdigest()
    out = []
    for line in blob.decode().splitlines():
        line = line.strip()
        if not line:
            continue
        i, sv, fl, states = json.loads(line)
        survivors = [p for p in range(64) if (sv >> p) & 1]
        first_losers = [p for p in range(64) if (fl >> p) & 1]
        out.append({
            "i": i,
            "sv_mask": sv,
            "fl_mask": fl,
            "determined": len(survivors) == 1,
            "survivors": survivors,
            "first_losers": first_losers,
            "states": states,
        })
    return out, sha'''

NEW_ANALYZE = '''def analyze(profiles, records):
    byk = {}
    for i, atoms in enumerate(profiles):
        rec = records[i]
        byk.setdefault(key_of(atoms), []).append((atoms, rec))
    census = {
        "uniform_det": 0,
        "uniform_ndet": 0,
        "mixed_keys": [],
        "det_profiles": 0,
        "ndet_profiles": 0,
        "total_states": 0,
        "max_states": 0,
        "fl_violations_all": 0,
    }
    sub16 = {
        "keys": 0,
        "uniform_det": 0,
        "uniform_ndet": 0,
        "mixed": 0,
        "det_profiles": 0,
        "ndet_profiles": 0,
        "total_states": 0,
        "max_states": 0,
    }
    partitions = {}
    ndet_sets = {}
    det_surv_by_key = {}
    for k, items in byk.items():
        det = sum(1 for _, rec in items if rec["determined"])
        ndet = len(items) - det
        census["det_profiles"] += det
        census["ndet_profiles"] += ndet
        for _, rec in items:
            census["total_states"] += rec["states"]
            census["max_states"] = max(census["max_states"], rec["states"])
        if max(k[0]) < 17:
            sub16["keys"] += 1
            sub16["det_profiles"] += det
            sub16["ndet_profiles"] += ndet
            if det == 0:
                sub16["uniform_ndet"] += 1
            elif ndet == 0:
                sub16["uniform_det"] += 1
            else:
                sub16["mixed"] += 1
            for _, rec in items:
                sub16["total_states"] += rec["states"]
                sub16["max_states"] = max(sub16["max_states"],
                                          rec["states"])
        if det == 0:
            census["uniform_ndet"] += 1
        elif ndet == 0:
            census["uniform_det"] += 1
        else:
            census["mixed_keys"].append(k)
            partitions[kstr(k)] = {"det": det, "ndet": ndet,
                                   "prof": len(items)}
            s = set()
            for atoms, rec in items:
                if not rec["determined"]:
                    s.add(tuple(rec["survivors"]))
                else:
                    det_surv_by_key.setdefault(kstr(k), set()).add(
                        tuple(rec["survivors"]))
            ndet_sets[kstr(k)] = sorted([list(t) for t in s])
    # FL lemma over the FULL domain (every committed record). The cap15
    # verifier accumulated this counter over mixed-key profiles only;
    # since the cap16 verifier the lemma is checked on all profiles (here
    # all 419,181 cap<=17 profiles).
    for i, atoms in enumerate(profiles):
        sizes = profile_sizes(atoms, 3)
        want = sorted(set(c % R for c in sizes))
        if sorted(set(records[i]["first_losers"])) != want:
            census["fl_violations_all"] += 1
    census["keys"] = len(byk)
    census["mixed_keys"] = sorted(census["mixed_keys"])
    census["cap16_subset"] = sub16
    residue = {}
    for k in byk:
        residue[kstr(k)] = ",".join(map(str, sorted(set(
            c % R for c in k[0]))))
    return byk, census, partitions, ndet_sets, det_surv_by_key, residue'''

NEW_BURNSIDE_CHECK = '''    # -- enumeration -------------------------------------------------------
    fix_id, fix_trans, fix_cyc, orbits = burnside_fix_counts(CAP)
    ok = ((fix_id, fix_trans, fix_cyc, orbits)
          == (BURNSIDE_17["fix_id"], BURNSIDE_17["fix_trans"],
              BURNSIDE_17["fix_cyc"], BURNSIDE_17["orbits"]))
    checks.append(check("burnside_cap17", ok,
                        "fix(id,trans,cyc)=(%d,%d,%d) orbits=%d"
                        % (fix_id, fix_trans, fix_cyc, orbits)))
    profiles = direct_constrained(CAP)
    ok = len(profiles) == RECORDS_EXPECTED
    checks.append(check("enumeration_cap17", ok,
                        "len(D_17)=%d expected=%d" % (len(profiles),
                                                     RECORDS_EXPECTED)))'''

NEW_CENSUS_CHECK = '''    byk, census, partitions, ndet_sets, det_surv, residue = analyze(
        profiles, records)
    ok = (census["keys"] == CENSUS_17["keys"]
          and census["uniform_det"] == CENSUS_17["uniform_det"]
          and census["uniform_ndet"] == CENSUS_17["uniform_ndet"]
          and census["det_profiles"] == CENSUS_17["det_profiles"]
          and census["ndet_profiles"] == CENSUS_17["ndet_profiles"]
          and census["total_states"] == CENSUS_17["total_states"]
          and census["max_states"] == CENSUS_17["max_states"])
    checks.append(check("census_totals", ok,
                        "keys=%d udet=%d undet=%d det_prof=%d "
                        "ndet_prof=%d states=%d max=%d"
                        % (census["keys"], census["uniform_det"],
                           census["uniform_ndet"], census["det_profiles"],
                           census["ndet_profiles"], census["total_states"],
                           census["max_states"])))
    sub = census["cap16_subset"]
    ok = (sub["keys"] == CENSUS_16_SUBSET["keys"]
          and sub["uniform_det"] == CENSUS_16_SUBSET["uniform_det"]
          and sub["uniform_ndet"] == CENSUS_16_SUBSET["uniform_ndet"]
          and sub["mixed"] == CENSUS_16_SUBSET["mixed"]
          and sub["det_profiles"] == CENSUS_16_SUBSET["det_profiles"]
          and sub["ndet_profiles"] == CENSUS_16_SUBSET["ndet_profiles"]
          and sub["total_states"] == CENSUS_16_SUBSET["total_states"]
          and sub["max_states"] == CENSUS_16_SUBSET["max_states"])
    checks.append(check("cap16_census_reproduced_in_d17", ok,
                        "cap<=16 key census inside D_17 (keys with max "
                        "branch size < 17): keys=%d udet=%d undet=%d "
                        "mixed=%d det_prof=%d ndet_prof=%d states=%d "
                        "max=%d - equals the published cap<=16 census "
                        "(3,876 = 513 + 3,253 + 110)"
                        % (sub["keys"], sub["uniform_det"],
                           sub["uniform_ndet"], sub["mixed"],
                           sub["det_profiles"], sub["ndet_profiles"],
                           sub["total_states"], sub["max_states"])))'''

NEW_MIXED_BLOCK = '''    mixed = census["mixed_keys"]
    mixed_list = [[list(k[0]), k[1]] for k in mixed]
    ok = (mixed_list == EXPECTED_FAILING_110_KEYS and len(mixed) == 110)
    checks.append(check("mixed_keys_are_exactly_theorem_H15_110", ok,
                        "mixed=%d; equals the theorem-H15 110 keys "
                        "exactly: %s" % (len(mixed), ok)))
    ok = all(k in mixed_list for k in EXPECTED_FAILING_22_KEYS)
    checks.append(check("theorem_H_22_still_mixed", ok,
                        "all 22 theorem H keys remain mixed at cap<=17"))
    ok = all(k in mixed_list for k in EXPECTED_FAILING_52_KEYS)
    checks.append(check("h14_52_still_mixed", ok,
                        "all 52 theorem H14 keys remain mixed at cap<=17"))
    ok = all(k in mixed_list for k in EXPECTED_FAILING_110_KEYS)
    checks.append(check("h15_110_still_mixed", ok,
                        "all 110 theorem H15 keys remain mixed at cap<=17"))
    new_keys = [k for k in mixed_list if k not in EXPECTED_FAILING_110_KEYS]
    ok = (new_keys == NEW_FAILING_17 and len(new_keys) == 0)
    checks.append(check("no_new_mixed_keys_at_17", ok,
                        "new mixed keys at the size-17 boundary "
                        "(17 == 2 mod 3, the same residue as the 8- and "
                        "14-branch new-key generations): %d - the "
                        "theorem-H15 key set is unchanged through the "
                        "size-16 and size-17 boundaries "
                        "(finite complete-enumeration fact, no universal "
                        "claim)" % len(new_keys)))'''

NEW_FL_BLOCK = '''    # -- FL lemma -----------------------------------------------------------
    ok = census["fl_violations_all"] == 0
    checks.append(check("FL_lemma_cap17", ok,
                        "possible-first-loser set == {C_i mod 3} on all %d "
                        "profiles (full domain, as in the cap16 verifier), "
                        "violations=%d"
                        % (RECORDS_EXPECTED, census["fl_violations_all"])))'''

NEW_BRANCH_STATS = '''    # -- branch size stats ---------------------------------------------------
    stats = {}
    for sz in (8, 11, 12, 13, 14, 15, 16, 17):
        ks = [k for k in byk if sz in k[0]]
        stats[str(sz)] = [len(ks), sum(1 for k in ks if k in mixed)]
    ok = stats == BRANCH_STATS
    checks.append(check("branch_size_stats", ok,
                        "size->(keys, mixed)=%s" % json.dumps(stats,
                                                              sort_keys=True)))'''

NEW_CROSS_RECORDS = '''    # -- ordered-subsequence positions and chain ------------------------------
    pos16 = subsequence_positions(profiles, direct_constrained(16))
    pos15 = subsequence_positions(profiles, direct_constrained(15))
    pos14 = subsequence_positions(profiles, direct_constrained(14))
    pos15_in_16 = subsequence_positions(direct_constrained(16),
                                        direct_constrained(15))
    pos14_in_15 = subsequence_positions(direct_constrained(15),
                                        direct_constrained(14))
    chain_bad = sum(1 for k14 in pos14
                    if pos16[pos15_in_16[pos14_in_15[k14]]] != pos14[k14])
    ok = (chain_bad == 0 and len(pos16) == 285252 and len(pos15) == 189864
          and len(pos14) == 123272 and len(pos15_in_16) == 189864
          and len(pos14_in_15) == 123272)
    checks.append(check("d14_d15_d16_d17_chain", ok,
                        "order-preserving chain D_14 in D_15 in D_16 in "
                        "D_17: %d D_14 positions compose exactly through "
                        "D_15 and D_16 into D_17, composition mismatches=%d"
                        % (len(pos14), chain_bad)))

    # -- K1384 cross-artifact: cap16 published records ------------------------
    kb1, _rm = read_pinned_bytes(
        os.path.join(here, K1384_R3_PACKED_P1_PATH),
        K1384_R3_PACKED_PART1_SHA256)
    kb2, _rm = read_pinned_bytes(
        os.path.join(here, K1384_R3_PACKED_P2_PATH),
        K1384_R3_PACKED_PART2_SHA256)
    kb3, _rm = read_pinned_bytes(
        os.path.join(here, K1384_R3_PACKED_P3_PATH),
        K1384_R3_PACKED_PART3_SHA256)
    kb4, _rm = read_pinned_bytes(
        os.path.join(here, K1384_R3_PACKED_P4_PATH),
        K1384_R3_PACKED_PART4_SHA256)
    kb5, _rm = read_pinned_bytes(
        os.path.join(here, K1384_R3_PACKED_P5_PATH),
        K1384_R3_PACKED_PART5_SHA256)
    kb6, _rm = read_pinned_bytes(
        os.path.join(here, K1384_R3_PACKED_P6_PATH),
        K1384_R3_PACKED_PART6_SHA256)
    blob16 = kb1 + kb2 + kb3 + kb4 + kb5 + kb6
    ksha16 = hashlib.sha256(blob16).hexdigest()
    pub16 = [json.loads(line) for line in blob16.decode().splitlines()
             if line.strip()]
    rec_mism16 = 0
    for k16, j17 in pos16.items():
        # the packed i field is the position in the producing enumeration:
        # j17 in D_17 (this experiment) vs k16 in D_16 (the K1384 file);
        # sv_mask / fl_mask / states must be identical for the same
        # canonical profile.
        rec = records[j17]
        if ([rec["i"], rec["sv_mask"], rec["fl_mask"], rec["states"]]
                != [j17, pub16[k16][1], pub16[k16][2], pub16[k16][3]]
                or pub16[k16][0] != k16):
            rec_mism16 += 1
    ok = (ksha16 == K1384_R3_PACKED_JOINED_SHA256 and rec_mism16 == 0
          and len(pub16) == 285252 and len(pos16) == 285252)
    checks.append(check("k1384_cross_records", ok,
                        "published K1384 cap16 r=3 packed sha256 ok=%s; "
                        "%d/%d records reproduced at the D_16 subsequence "
                        "positions, mismatches=%d"
                        % (ksha16 == K1384_R3_PACKED_JOINED_SHA256,
                           len(pub16), len(pos16), rec_mism16)))

    # -- K0886 cross-artifact: cap15 published records (deep chain) ----------
    kb1, _rm = read_pinned_bytes(
        os.path.join(here, K0886_R3_PACKED_P1_PATH),
        K0886_R3_PACKED_PART1_SHA256)
    kb2, _rm = read_pinned_bytes(
        os.path.join(here, K0886_R3_PACKED_P2_PATH),
        K0886_R3_PACKED_PART2_SHA256)
    kb3, _rm = read_pinned_bytes(
        os.path.join(here, K0886_R3_PACKED_P3_PATH),
        K0886_R3_PACKED_PART3_SHA256)
    blob15 = kb1 + kb2 + kb3
    ksha15 = hashlib.sha256(blob15).hexdigest()
    pub15 = [json.loads(line) for line in blob15.decode().splitlines()
             if line.strip()]
    rec_mism15 = 0
    for k15, j17 in pos15.items():
        # same convention: j17 in D_17 (this experiment) vs k15 in D_15
        # (the K0886 file); identical sv_mask / fl_mask / states.
        rec = records[j17]
        if ([rec["i"], rec["sv_mask"], rec["fl_mask"], rec["states"]]
                != [j17, pub15[k15][1], pub15[k15][2], pub15[k15][3]]
                or pub15[k15][0] != k15):
            rec_mism15 += 1
    ok = (ksha15 == K0886_R3_PACKED_JOINED_SHA256 and rec_mism15 == 0
          and len(pub15) == 189864 and len(pos15) == 189864)
    checks.append(check("k0886_cross_records", ok,
                        "published K0886 cap15 r=3 packed sha256 ok=%s; "
                        "%d/%d records reproduced at the D_15 subsequence "
                        "positions inside D_17, mismatches=%d"
                        % (ksha15 == K0886_R3_PACKED_JOINED_SHA256,
                           len(pub15), len(pos15), rec_mism15)))

    # -- K0883 cross-artifact: cap14 published records (deep chain) ----------
    kb1, _rm = read_pinned_bytes(
        os.path.join(here, K0883_R3_PACKED_P1_PATH),
        K0883_R3_PACKED_PART1_SHA256)
    kb2, _rm = read_pinned_bytes(
        os.path.join(here, K0883_R3_PACKED_P2_PATH),
        K0883_R3_PACKED_PART2_SHA256)
    blob14 = kb1 + kb2
    ksha14 = hashlib.sha256(blob14).hexdigest()
    pub14 = [json.loads(line) for line in blob14.decode().splitlines()
             if line.strip()]
    rec_mism14 = 0
    for k14, j17 in pos14.items():
        # same convention: j17 in D_17 (this experiment) vs k14 in D_14
        # (the K0883 file); identical sv_mask / fl_mask / states.
        rec = records[j17]
        if ([rec["i"], rec["sv_mask"], rec["fl_mask"], rec["states"]]
                != [j17, pub14[k14][1], pub14[k14][2], pub14[k14][3]]
                or pub14[k14][0] != k14):
            rec_mism14 += 1
    ok = (ksha14 == K0883_R3_PACKED_JOINED_SHA256 and rec_mism14 == 0
          and len(pub14) == 123272 and len(pos14) == 123272)
    checks.append(check("k0883_cross_records", ok,
                        "published K0883 cap14 r=3 packed sha256 ok=%s; "
                        "%d/%d records reproduced at the D_14 subsequence "
                        "positions inside D_17, mismatches=%d"
                        % (ksha14 == K0883_R3_PACKED_JOINED_SHA256,
                           len(pub14), len(pos14), rec_mism14)))'''

NEW_K1384_AUDIT_BLOCK = '''    # -- K1384 cross-artifact: cap16 audit partition --------------------------
    a84blob, _rm = read_pinned_bytes(os.path.join(here, K1384_AUDIT_PATH),
                                     K1384_AUDIT_SHA256)
    a84sha = hashlib.sha256(a84blob).hexdigest()
    a84 = json.loads(a84blob.decode())
    fp84 = a84["mixed_partition"]
    part84_mism = 0
    for kk, v in fp84.items():
        mine = partitions.get(kk)
        if (mine is None or mine["det"] != v["det"]
                or mine["ndet"] != v["ndet"]
                or mine["prof"] != v["prof"]):
            part84_mism += 1
    ok = part84_mism == 0 and len(fp84) == 110
    checks.append(check("k1384_audit_partition", ok,
                        "theorem-H15 110-key r=3 partition equals the "
                        "K1384 cap16 audit mixed_partition (partition "
                        "invariant through the cap17 boundary), "
                        "mismatches=%d/%d" % (part84_mism, len(fp84))))

    # -- assemble -------------------------------------------------------------'''

NEW_AUDIT_DICT = '''    audit = {
        "meta": {
            "date": "2026-11-29",
            "item": "K1387-provisional",
            "claim": ("cap<=17, r=3: the non-collapsing (mixed) key set "
                      "is exactly the theorem-H15 110 keys - unchanged "
                      "from cap<=15 and cap<=16. NO new non-collapsing "
                      "keys appear at the size-17 boundary (17 == 2 mod 3, "
                      "the same residue as the 8- and 14-branch new-key "
                      "generations): all 969 keys containing a "
                      "size-17 branch collapse. Finite "
                      "complete-enumeration fact only; no universal "
                      "claim; order-determinacy not treated"),
            "engine_provenance": (
                "machine transform (research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/transform_cap16_to_cap17.py, "
                "sha-pinned input + anchor-asserted replacement groups) "
                "of the published K1384 verifier byte-clone "
                "verify_remo_k_branch_cap16_boundary.py (sha256-pinned "
                "REFERENCE 07a0b5a4...); verbatim region game / "
                "enumeration / Burnside / mask twin lineage K0862 -> "
                "K0875/K0876 -> K0882 -> K0883 -> K0886 -> K1384; "
                "full-domain records produced by the committed "
                "JavaScript mask engine mask_engine_fast.js over the "
                "canonical cap<=17 enumeration; Python twin "
                "cross-validated live in every run"),
            "records_format": "packed [i, sv_mask, fl_mask, states]",
        },
        "burnside": {"fix_id": fix_id, "fix_trans": fix_trans,
                     "fix_cyc": fix_cyc, "orbits": orbits},
        "committed": {"records": len(records), "sha256_packed": sha,
                      "sha256_part1": COMMITTED_PACKED_PART1_SHA256,
                      "sha256_part2": COMMITTED_PACKED_PART2_SHA256,
                      "sha256_part3": COMMITTED_PACKED_PART3_SHA256,
                      "sha256_part4": COMMITTED_PACKED_PART4_SHA256,
                      "sha256_part5": COMMITTED_PACKED_PART5_SHA256,
                      "sha256_part6": COMMITTED_PACKED_PART6_SHA256,
                      "sha256_part7": COMMITTED_PACKED_PART7_SHA256},
        "census": census,
        "mixed_partition": partitions,
        "mixed_ndet_sets": ndet_sets,
        "residue_classes": cls,
        "mixed_residue": dict(sorted(mixed_cnt.items())),
        "branch_size_stats": stats,
        "k1384_cross": {
            "packed_part1_sha256": K1384_R3_PACKED_PART1_SHA256,
            "packed_part2_sha256": K1384_R3_PACKED_PART2_SHA256,
            "packed_part3_sha256": K1384_R3_PACKED_PART3_SHA256,
            "packed_part4_sha256": K1384_R3_PACKED_PART4_SHA256,
            "packed_part5_sha256": K1384_R3_PACKED_PART5_SHA256,
            "packed_part6_sha256": K1384_R3_PACKED_PART6_SHA256,
            "packed_sha256": ksha16,
            "records_reproduced": len(pos16),
            "record_mismatches": rec_mism16,
            "d14_d15_d16_d17_chain_mismatches": chain_bad,
        },
        "k0886_cross": {
            "packed_part1_sha256": K0886_R3_PACKED_PART1_SHA256,
            "packed_part2_sha256": K0886_R3_PACKED_PART2_SHA256,
            "packed_part3_sha256": K0886_R3_PACKED_PART3_SHA256,
            "packed_sha256": ksha15,
            "records_reproduced": len(pos15),
            "record_mismatches": rec_mism15,
        },
        "k0883_cross": {
            "packed_part1_sha256": K0883_R3_PACKED_PART1_SHA256,
            "packed_part2_sha256": K0883_R3_PACKED_PART2_SHA256,
            "packed_sha256": ksha14,
            "records_reproduced": len(pos14),
            "record_mismatches": rec_mism14,
        },
        "k1384_audit": {
            "audit_sha256": a84sha,
            "partition_keys": len(fp84),
            "partition_mismatches": part84_mism,
        },
        "k0886_audit": {
            "audit_sha256": a86sha,
            "partition_keys": len(fp86),
            "partition_mismatches": part86_mism,
        },
        "k0883_audit": {
            "audit_sha256": k83sha,
            "partition_keys": len(fp83),
            "partition_mismatches": part83_mism,
        },
        "k0876_audit": {
            "audit_sha256": asha,
            "partition_keys": len(fp),
            "partition_mismatches": part_mism,
        },
        "machine_checks": checks,
        "summary": {"all_ok": all_ok, "checks_total": len(checks)},
    }
    return audit'''

NEW_L2 = '''    # L2: stratified cap<=17 sample, mask twin == committed JS records
    mism = 0
    n = 0
    for i in range(0, len(profiles), SAMPLE_STRIDE):
        atoms = profiles[i]
        v2, s2 = mask_verdict(atoms, 3, R, budget=50_000_000)
        j = rec[i]
        n += 1
        if verdict_triple(v2) != (j["determined"], j["survivors"],
                                 j["first_losers"]):
            mism += 1
        if s2 != j["states"]:
            mism += 1
    if mism != 0 or n != 13100:
        sys.stderr.write("LIVE FAIL: stratified sample %d mismatches / %d\\n"
                         % (mism, n))
        sys.exit(1)
    print("LIVE OK: stratified cap<=17 sample (stride %d): mask twin == "
          "committed JS records on %d verdicts (verdicts and state counts)"
          % (SAMPLE_STRIDE, n))'''

NEW_AUDIT_PATH = '''    out_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "..", "output",
        "remo_k_branch_cap17_boundary_audit.json",
    )'''

# (start, end, first_prefix, last_prefix, new_text)
GROUPS = [
    (2, 62, '"""K1384 (provisional) audit:', '"""', NEW_DOCSTRING),
    (453, 541, 'CAP = 16',
     '    "19b4d833dd87168b7157bf4f66f8a2704e1453c39eb1dc54c608581b2ecd7067")',
     NEW_CONSTANTS),
    (605, 611, '# NEW non-collapsing keys first appearing at cap<=16: NONE.',
     'NEW_FAILING_16 = []', NEW_110_PLUS_NONE),
    (617, 643, '# cap<=16, r=3 census totals', '}', NEW_CENSUS),
    (645, 645,
     '# per-key det/ndet/profile partition of the 110 mixed keys',
     '# per-key det/ndet/profile partition of the 110 mixed keys',
     NEW_PARTITION_HEADER),
    (2052, 2078, '# first-loser residue class census', 'SAMPLE_STRIDE = 32',
     NEW_RESIDUE),
    (2085, 2147, 'def read_pinned_bytes(path, sha_hex):', '    return out, sha',
     NEW_READ_HELPERS),
    (2154, 2235, 'def analyze(profiles, records):',
     '    return byk, census, partitions, ndet_sets, det_surv_by_key, '
     'residue', NEW_ANALYZE),
    (2272, 2284, '    # -- enumeration',
     ' ' * 53 + 'RECORDS_EXPECTED)))', NEW_BURNSIDE_CHECK),
    (2306, 2339, '    byk, census, partitions, ndet_sets, det_surv, '
     'residue = analyze(',
     ' ' * 27 + 'sub["total_states"], sub["max_states"])))',
     NEW_CENSUS_CHECK),
    (2341, 2364, '    mixed = census["mixed_keys"]',
     ' ' * 24 + '"claim)" % len(new_keys)))', NEW_MIXED_BLOCK),
    (2389, 2396, '    # -- FL lemma',
     ' ' * 24 + '% (RECORDS_EXPECTED, census["fl_violations_all"])))',
     NEW_FL_BLOCK),
    (2422, 2430, '    # -- branch size stats',
     ' ' * 62 + 'sort_keys=True)))', NEW_BRANCH_STATS),
    (2432, 2508, '    # -- ordered-subsequence positions and chain',
     ' ' * 27 + 'len(pub14), len(pos14), rec_mism14)))',
     NEW_CROSS_RECORDS),
    (2572, 2572, '    # -- assemble', '    # -- assemble',
     NEW_K1384_AUDIT_BLOCK),
    (2574, 2649, '    audit = {', '    return audit', NEW_AUDIT_DICT),
    (2691, 2710, '    # L2: stratified',
     ' ' * 10 + '% (SAMPLE_STRIDE, n))', NEW_L2),
    (2754, 2758, '    out_path = os.path.join(', '    )',
     NEW_AUDIT_PATH),
]


def main():
    check_only = "--check" in sys.argv[1:]
    src_path = os.path.join(HERE, REF_NAME)
    with open(src_path, "rb") as f:
        raw = f.read()
    rsha = hashlib.sha256(raw).hexdigest()
    if rsha != REF_SHA256:
        nsha = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
        if nsha != REF_SHA256:
            raise SystemExit("reference sha256 mismatch: %s (raw %s norm %s)"
                             % (src_path, rsha, nsha))
        raw = raw.replace(b"\r\n", b"\n")
    lines = raw.decode().split("\n")
    for n, (start, end, first, last, new_text) in enumerate(GROUPS, 1):
        if not (1 <= start <= end <= len(lines)):
            raise SystemExit("group %d: bad range %d..%d" % (n, start, end))
        if not lines[start - 1].startswith(first):
            raise SystemExit(
                "group %d: first anchor mismatch at line %d: %r"
                % (n, start, lines[start - 1][:60]))
        if not lines[end - 1].startswith(last):
            raise SystemExit(
                "group %d: last anchor mismatch at line %d: %r"
                % (n, end, lines[end - 1][:60]))
    # Splice in REVERSE order so that the (original) line numbers of the
    # not-yet-applied earlier groups stay valid as the list length changes.
    for n, (start, end, first, last, new_text) in reversed(
            list(enumerate(GROUPS, 1))):
        lines[start - 1:end] = new_text.split("\n")
    out_text = "\n".join(lines)
    out_path = os.path.join(HERE, OUT_NAME)
    if check_only:
        with open(out_path, "rb") as f:
            cur = f.read()
        same = cur == out_text.encode()
        print("transform check: output %s (sha256 %s)"
              % ("byte-identical" if same else "DIFFERS",
                 hashlib.sha256(out_text.encode()).hexdigest()))
        sys.exit(0 if same else 1)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(out_text)
    print("wrote %s (sha256 %s)"
          % (out_path, hashlib.sha256(out_text.encode()).hexdigest()))


if __name__ == "__main__":
    main()
