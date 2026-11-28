# -*- coding: utf-8 -*-
"""Assemble and verify the W_22 s=4 layer correspondence.

Reads (output/): stats_dp.txt, stats_published.txt, layers_raw.json,
w10_membership.json, maxcaps.txt.
Reads (origin/main, via `git show`, read-only):
  - research/experiments/design-kyouen-witt-20261125/output/board_w22.txt
  - research/experiments/w22-s5-layer-structure-20261128/output/families_raw.json
  - research/experiments/w22-s5-layer-structure-20261128/output/max4caps.txt

Writes: output/correspondence.json (all checks), output/correspondence.txt
(human-readable summary).

Run: uv run --locked python assemble.py   (script-relative paths; run from
anywhere, e.g. the experiment dir: uv run --locked python assemble.py)
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"

checks = []


def check(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    print(("PASS " if ok else "FAIL ") + name + (" | " + str(detail) if detail else ""))
    return ok


def git_show(path):
    r = subprocess.run(["git", "show", "origin/main:" + path],
                       capture_output=True, check=True)
    return r.stdout


def parse_stats(path):
    """parse SAFE/ROOT/SIZE/GRUNDY/GSIZE rows -> dict"""
    safe = None
    root_g = None
    size = {}
    grundy = {}
    gsize = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == "SAFE":
            safe = int(t[1])
        elif t[0] == "ROOT":
            root_g = int(t[1])
        elif t[0] == "SIZE":
            size[int(t[1])] = (int(t[2]), int(t[3]), int(t[4]))  # count, maximal, g0
        elif t[0] == "GRUNDY":
            grundy[int(t[1])] = int(t[2])
        elif t[0] == "GSIZE":
            gsize[(int(t[1]), int(t[2]))] = int(t[3])
    return {"safe": safe, "root": root_g, "size": size, "grundy": grundy, "gsize": gsize}


def main():
    dp = parse_stats(OUT / "stats_dp.txt")
    pub = parse_stats(OUT / "stats_published.txt")
    layers = json.loads((OUT / "layers_raw.json").read_text(encoding="utf-8"))
    memb = json.loads((OUT / "w10_membership.json").read_text(encoding="utf-8"))

    # ---- 0. board identity with the origin/main design board ----
    # (compare newline-normalized: the Windows checkout may carry CRLF)
    norm = lambda b: bytes(x for x in b if x != 0x0D)
    local_board = norm((HERE / "board_w22.txt").read_bytes())
    ref_board = norm(git_show("research/experiments/design-kyouen-witt-20261125/output/board_w22.txt"))
    h = lambda b: hashlib.sha256(b).hexdigest()
    check("board_sha_equals_origin_main", h(local_board) == h(ref_board),
          "sha256(nl-normalized) " + h(local_board)[:16])

    # ---- 1. two independent full-Grundy implementations agree ----
    check("impl_agree_safe", dp["safe"] == pub["safe"], str(dp["safe"]))
    check("impl_agree_root", dp["root"] == pub["root"], "G(empty)=%d" % dp["root"])
    check("impl_agree_size_rows", dp["size"] == pub["size"],
          "%d size rows" % len(dp["size"]))
    check("impl_agree_grundy_rows", dp["grundy"] == pub["grundy"],
          str(dp["grundy"]))
    check("impl_agree_gsize_rows", dp["gsize"] == pub["gsize"],
          "%d GSIZE rows" % len(dp["gsize"]))

    # ---- 2. cross-check with K1376's published families_raw.json ----
    fam = json.loads(git_show(
        "research/experiments/w22-s5-layer-structure-20261128/output/families_raw.json"))
    s4 = fam["s4_game"]
    safe_by_size = {int(k): v for k, v in s4["safe_by_size"].items()}
    dp_safe_by_size = {k: v[0] for k, v in dp["size"].items()}
    check("k1376_safe_by_size_match", safe_by_size == dp_safe_by_size,
          str(dp_safe_by_size))
    max_by_size = {int(k): v for k, v in s4["maximal_by_size"].items()}
    dp_max_by_size = {k: v[1] for k, v in dp["size"].items() if v[1]}
    check("k1376_maximal_by_size_match", max_by_size == dp_max_by_size,
          str(dp_max_by_size))
    check("k1376_non_graded_confirmed", set(max_by_size) == {8, 10}
          and max_by_size[8] == 61050 and max_by_size[10] == 616,
          "maximal 8: %d, 10: %d" % (max_by_size.get(8, 0), max_by_size.get(10, 0)))

    # ---- 3. terminal cap masks equal K1376's max4caps.txt ----
    my_caps = sorted(int(line.split()[1]) for line in
                     (OUT / "maxcaps.txt").read_text(encoding="utf-8").splitlines() if line.strip())
    ref_caps = sorted(int(line.split()[1]) for line in
                      git_show("research/experiments/w22-s5-layer-structure-20261128/output/max4caps.txt")
                      .decode().splitlines() if line.strip())
    check("k1376_max4caps_masks_equal", my_caps == ref_caps,
          "%d masks" % len(my_caps))

    # ---- 4. uniform parity G = k mod 2 at every size, values {0,1} ----
    cls = {(c["k"], c["G"]): c for c in layers["classes"] if c.get("k", -1) >= 0}
    ok = True
    detail = []
    for k in range(0, 11):
        want = k % 2
        cnt = cls.get((k, want), {}).get("count", 0)
        other = cls.get((k, 1 - want), {}).get("count", 0)
        size_cnt = dp["size"][k][0]
        if not (cnt == size_cnt and other == 0):
            ok = False
            detail.append("k=%d G=%d cnt=%d size=%d other=%d" % (k, want, cnt, size_cnt, other))
    check("uniform_parity_G_equals_k_mod_2_all_sizes", ok, "; ".join(detail) or
          "G=k mod 2 for k=0..10, no exceptions")
    check("grundy_values_only_0_1", sorted(dp["grundy"]) == [0, 1],
          str(dp["grundy"]))
    total_g = sum(dp["grundy"].values())
    check("grundy_total_equals_safe", total_g == dp["safe"],
          "%d" % total_g)
    # empty position: second-player win
    check("empty_position_G0_second_player_win", dp["root"] == 0,
          "ROOT G=%d" % dp["root"])

    # ---- 5. special families: W10 words and the k=8/9/10 layers ----
    n_w10 = memb["w10_words"]
    check("w10_words_616", n_w10 == 616, str(n_w10))
    mh = memb["membership_hist"]
    hist = lambda k: {k2: v for k2, v in mh[str(k)].items() if k2 != "distinct_w10_subsets"}
    # 3-(22,10,48) design: membership uniform for k = 0..3
    check("w10_is_3design_k0", hist(0) == {"616": 1}, "")
    check("w10_is_3design_k1", hist(1) == {"280": 22}, "616*10/22=280")
    check("w10_is_3design_k2", hist(2) == {"120": 231}, "280*9/21=120")
    check("w10_is_3design_k3", hist(3) == {"48": 1540}, "120*8/20=48")

    c8 = cls[(8, 0)]
    check("layer_G0_at_8_partition", c8["count"] == 88770
          and c8["terminal"] == 61050 and c8["with_w10"] == 27720
          and c8["terminal"] + c8["with_w10"] == c8["count"],
          "61050 terminal (no W10) + 27720 W10 8-subsets = 88770")
    check("w10_8subsets_616xC10_8_distinct",
          hist(8) == {"0": 61050, "1": 27720}
          and mh["8"]["distinct_w10_subsets"] == 616 * 45,
          "616*C(10,8)=27720, multiplicity 1 each (W10 pairwise intersections <= 6)")
    c9 = cls[(9, 1)]
    check("layer_G1_at_9_equals_w10_9subsets", c9["count"] == 6160
          and c9["with_w10"] == 6160 and c9["terminal"] == 0
          and hist(9) == {"1": 6160},
          "616*C(10,9)=6160, multiplicity 1 each")
    c10 = cls[(10, 0)]
    check("layer_G0_at_10_equals_w10_words", c10["count"] == 616
          and c10["with_w10"] == 616 and c10["terminal"] == 616,
          "safe 10-sets = W10 words = terminal caps")
    # identity equations
    check("identity_w8sub_plus_t8_equals_safe8",
          616 * 45 + 61050 == dp["size"][8][0], "27720+61050=88770")
    check("identity_w9sub_equals_616xC10_9", 616 * 10 == 6160, "")
    # unsafe 5-sets are exactly the 5-subsets of hexads (77*6)
    c22_5 = 26334
    check("unsafe5_subsets_of_hexads", c22_5 - dp["size"][5][0] == 77 * 6,
          "C(22,5)-safe5 = %d = 77*6" % (c22_5 - dp["size"][5][0]))

    # ---- 6. mex mechanism: child profiles per class ----
    def prof(c):
        return {(p["G0"], p["G1"]): p["count"] for p in c["child_profiles"]}

    check("mex_k8_terminal_no_children", prof(c8) == {(0, 0): 61050, (0, 2): 27720},
          "T8: mex{} = 0; W10 8-subsets: children {G1:2} -> mex{1} = 0")
    check("mex_k9_single_child_w10", prof(c9) == {(1, 0): 6160},
          "children {G0:1} -> mex{0} = 1")
    check("mex_k10_terminal", prof(c10) == {(0, 0): 616}, "no children -> 0")
    p4 = prof(cls[(4, 0)])
    check("profile_split_k4_both_G0", p4 == {(0, 18): 6160, (0, 16): 1155},
          "6160+1155=7315, mex{1}=0 both")
    p5 = prof(cls[(5, 1)])
    check("profile_split_k5_both_G1", p5 == {(15, 0): 18480, (17, 0): 7392},
          "18480+7392=25872, mex{0}=1 both")
    p6 = prof(cls[(6, 0)])
    check("profile_split_k6_all_G0",
          p6 == {(0, 12): 55440, (0, 10): 9240, (0, 16): 2464},
          "55440+9240+2464=67144, mex{1}=0 all")
    p7 = prof(cls[(7, 1)])
    check("profile_split_k7_all_G1",
          p7 == {(6, 0): 73920, (7, 0): 36960, (1, 0): 2640, (15, 0): 352},
          "73920+36960+2640+352=113872, mex{0}=1 all; 352 = heptads (blocking 7-sets)")
    # odd positions have no G1 children, even non-terminal no G0 children
    ok = True
    for (k, v), c in cls.items():
        for (g0, g1) in prof(c):
            if v == 1 and g1 != 0: ok = False
            if v == 0 and k not in (0,) and g0 != 0 and c["terminal"] < c["count"] and g0 != 0:
                pass  # even classes: all children G1 (or none if terminal)
            if v == 0 and g0 != 0: ok = False
    check("bipartite_children_odd_see_only_G0_even_see_only_G1", ok,
          "G1 positions: children all G0; G0 positions: children all G1 or none")

    # ---- 7. extension profiles (t8, t10) ----
    check("ext_k8_mutually_exclusive",
          {(e["t8"], e["t10"]): e["count"] for e in c8["ext_profiles"]}
          == {(1, 0): 61050, (0, 1): 27720},
          "T8 contains itself; W10 8-subsets in no terminal 8-cap")
    check("ext_k9_in_single_w10",
          {(e["t8"], e["t10"]): e["count"] for e in c9["ext_profiles"]}
          == {(0, 1): 6160}, "each safe 9-set extends to exactly one W10 word")
    check("ext_k10_self", {(e["t8"], e["t10"]): e["count"] for e in c10["ext_profiles"]}
          == {(0, 1): 616}, "")
    e7 = {(e["t8"], e["t10"]): e["count"] for e in cls[(7, 1)]["ext_profiles"]}
    check("ext_k7_four_classes", e7 == {(1, 0): 2640, (3, 1): 73920, (7, 0): 36960, (15, 0): 352},
          "W10 7-subsets: 3 terminal 8-caps + 1 W10; 352 heptads: all 15 moves terminal")
    # t8 = number of terminal children, moves = total children (k=7 means)
    c7 = cls[(7, 1)]
    mean_moves = c7["child_G_totals"]["moves"] / c7["count"]
    mean_t8 = sum(k0 * v for (k0, k1), v in e7.items()) / c7["count"]
    check("ext_k7_mean_moves_vs_mean_t8",
          abs(mean_moves - (2640 * 1 + 73920 * 6 + 36960 * 7 + 352 * 15) / 113872) < 1e-9
          and abs(mean_t8 - (2640 * 1 + 73920 * 3 + 36960 * 7 + 352 * 15) / 113872) < 1e-9,
          "mean moves %.3f, mean t8 %.3f" % (mean_moves, mean_t8))

    # ---- 8. census internal checks ----
    check("census_internal_checks_fail_0", layers["checks_fail"] == 0,
          str(layers["checks_fail"]))
    check("safe_total_311543", layers["safe_total"] == 311543,
          str(layers["safe_total"]))

    # ---- summary ----
    all_pass = all(c["ok"] for c in checks)
    out = {
        "experiment": "w22-s4-game-20261128",
        "board": "research/experiments/design-kyouen-witt-20261125/output/board_w22.txt",
        "game": "W_22 s=4 kyouen game (positions = 22-point sets meeting every hexad in <= 4 points)",
        "safe_total": dp["safe"],
        "grundy_histogram": dp["grundy"],
        "root_grundy": dp["root"],
        "implementations": ["scripts/grundy_dp_s4.c (2^22 mask scan, bottom-up DP)",
                            "scripts/grundy_s_stats_published.c (published K1341-era engine, s=4)"],
        "n_checks": len(checks),
        "all_checks_pass": all_pass,
        "checks": checks,
    }
    (OUT / "correspondence.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")

    lines = []
    lines.append("W_22 s=4 game: %d checks, all pass = %s" % (len(checks), all_pass))
    lines.append("")
    lines.append("SAFE %d, G(0/1) %s, G(empty)=%d (second player win)" %
                 (dp["safe"], dp["grundy"], dp["root"]))
    lines.append("")
    lines.append("SIZE/GRUNDY (uniform parity G = k mod 2 everywhere):")
    for k in range(11):
        cnt, mx, g0 = dp["size"][k]
        lines.append("  k=%2d count=%7d maximal=%6d G=%d" %
                     (k, cnt, mx, k % 2))
    lines.append("")
    lines.append("Layer descriptions:")
    lines.append("  k=8  G0 (88,770) = terminal 8-caps 61,050 (in no W10 word)")
    lines.append("                  + W10 8-subsets 27,720 = 616*C(10,8) [children {G1:2} -> mex{1}=0]")
    lines.append("  k=9  G1 (6,160) = W10 9-subsets = 616*C(10,9) [single child = the W10 word]")
    lines.append("  k=10 G0 (616)   = W10 words = terminal caps")
    lines.append("  k=0..7 parity, no split by family membership; profile splits inside uniform G:")
    lines.append("    k=4 {G1:18}x6160 + {G1:16}x1155 (both mex{1}=0)")
    lines.append("    k=5 {G0:15}x18480 + {G0:17}x7392 (both mex{0}=1)")
    lines.append("    k=6 {G1:12}x55440 + {G1:10}x9240 + {G1:16}x2464")
    lines.append("    k=7 {G0:6}x73920 + {G0:7}x36960 + {G0:1}x2640 + {G0:15}x352 (352 = heptads)")
    lines.append("")
    lines.append("W10 family: 3-(22,10,48) design (membership 616/280/120/48 for k=0..3);")
    lines.append("k=4 membership split 18/16, k=6 split 2/0 correlated with child-count classes.")
    (OUT / "correspondence.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print()
    print("\n".join(lines))
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
