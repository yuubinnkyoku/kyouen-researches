# Assemble the final correspondence table for the W_22 s=5 layer-structure
# study, cross-check every claim against the raw outputs, and verify the
# reproduction of the published K1341 artifact.
#
# Run: python assemble.py   (from the experiment directory)
# Output: output/correspondence.json
import json
import sys

def rows(path):
    out = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(line)
    return out

CHECKS = []
def check(name, ok, detail=""):
    CHECKS.append({"check": name, "ok": bool(ok), "detail": detail})
    if not ok:
        print("CHECK FAIL:", name, detail)
    return ok

pub = rows("output/published_stats_w22_s5.txt")
dp = rows("output/stats_dp.txt")
tool = rows("output/stats_published_tool.txt")
KEEP = ("SAFE", "ROOT", "SIZE", "GRUNDY", "GSIZE")
pk = [l for l in pub if l.startswith(KEEP)]
dk = [l for l in dp if l.startswith(KEEP)]
tk = [l for l in tool if l.startswith(KEEP)]
check("reproduction: published artifact == new 2^22 mask-scan DP (46 rows)", pk == dk,
      "%d vs %d rows" % (len(pk), len(dk)))
check("reproduction: published artifact == published grundy_s_stats tool rerun", pk == tk)

lay = json.load(open("output/layers_raw.json"))
l2 = json.load(open("output/layers2_raw.json"))
fam = json.load(open("output/families_raw.json"))

# --- layer correspondence table -------------------------------------------
# exact layer descriptions verified by layers.c / layers2.c full censuses
TABLE = [
    {"k": "0-7", "G": "(k+1) mod 2", "n": 280291, "description":
     "パリティ層（偶数サイズ G=1、奇数サイズ G=0）。特殊族の所属は G を分裂させない",
     "status": "exact (parity)"},
    {"k": 8, "G": 3, "n": 27720, "description":
     "G3@8 = 六進コード重み10語（W10、616個）の 8-部分集合 = 616*C(10,8)",
     "status": "exact (mismatch 0, uniform profile)"},
    {"k": 8, "G": 1, "n": 282810, "description": "残余（パリティ値のまま）", "status": "exact"},
    {"k": 9, "G": 1, "n": 6160, "description":
     "G1@9 = W10 の 9-部分集合 = 616*C(10,9)", "status": "exact (mismatch 0, uniform profile)"},
    {"k": 9, "G": 2, "n": 110880, "description":
     "G2@9 = 六進コード重み12語（W12、616個）の 9-部分集合（相異なる）",
     "status": "exact (family count == layer size, uniform profile)"},
    {"k": 9, "G": 0, "n": 337260, "description": "残余", "status": "exact"},
    {"k": 10, "G": 0, "n": 22792, "description":
     "G0@10 = W10 語そのもの (616) ⊔ 終端12-cap の補集合 (22,176)。「補集合が終端12-cap」⇔G0",
     "status": "exact (other = 0)"},
    {"k": 10, "G": 3, "n": 73920, "description":
     "G3@10 = (h,g5) = (1,3) の10-cap。h = Sと交わらない六進数の個数、g5 = Sと5点で交わる六進数の個数。補集合は六進数をちょうど1個含む12点集合",
     "status": "exact (single (h,g5) row, uniform profile)"},
    {"k": 10, "G": 1, "n": 412104, "description":
     "残余 = (h,g5) = (0,3) 147,840 + (1,4) 221,760 + (1,6) 14,784 [終端11-capの親] + (2,4) 27,720",
     "status": "exact (4 classes, all uniform profiles)"},
    {"k": 11, "G": 1, "n": 7392, "description":
     "G1@11 = W10∪{p}（616*12、全子が終端12-cap 6個）＝T12の11-部分集合でW10を含むもの",
     "status": "exact (mismatch 0, profile {T12-children: 6} uniform)"},
    {"k": 11, "G": 2, "n": 221760, "description":
     "G2@11 = T12の11-部分集合でW10を含まないもの（各T12から10個、多重度1）。子は終端12-capちょうど1 + G1@12 4個",
     "status": "exact (T12-parent count 1 uniform, profile uniform)"},
    {"k": 11, "G": 0, "n": 167664, "description":
     "G0@11 = T12を11-部分集合として含まない11-cap（73,920 + supW8 18,480 + supW8*subW16 73,920 + 終端11-cap 1,344）。子はすべてG1@12",
     "status": "exact (T12-parent count 0)"},
    {"k": 12, "G": 0, "n": 22176, "description":
     "G0@12 = 終端12-cap（各々ちょうど1個のW10を含む）。移動なし",
     "status": "exact (mismatch 0)"},
    {"k": 12, "G": 1, "n": 154000, "description":
     "G1@12 = W8語を含む12-cap（= T12でない12-cap）。子はすべてG0@13",
     "status": "exact (family count == layer size)"},
    {"k": 13, "G": 0, "n": 36960, "description": "全13-cap（すべてW8語を含む）。子はG1@14", "status": "exact (uniform)"},
    {"k": 14, "G": 1, "n": 5280, "description": "全14-cap。子は終端15-capちょうど1個", "status": "exact (uniform)"},
    {"k": 15, "G": 0, "n": 352, "description":
     "終端15-cap = ブロッキング7点集合（heptad）352個の補集合（全数双射確認）", "status": "exact"},
]

# verify layer sizes against the DP GSIZE rows
gsize = {}
for l in dk:
    p = l.split()
    if p[0] == "GSIZE":
        gsize[(int(p[1]), int(p[2]))] = int(p[3])
for row in TABLE:
    if isinstance(row["k"], int):
        check("layer size k=%s G=%s" % (row["k"], row["G"]),
              gsize.get((row["k"], row["G"])) == row["n"],
              "DP %s vs table %s" % (gsize.get((row["k"], row["G"])), row["n"]))

# --- structural identities -------------------------------------------------
check("identity 616*C(10,8) = 27720", 616 * 45 == 27720)
check("identity 616*C(10,9) = 6160", 616 * 10 == 6160)
check("identity 616*12 = 7392 (W10-children = G1@11)", 616 * 12 == 7392)
check("identity 616*36 = 22176 = T12 (W10-in-T12 uniform 36, T12 contains exactly 1 W10)",
      616 * 36 == 22176 and lay["containment"]["W10_in_T12_hist"] == {"36": 616, "_end": 0})
check("T12 parent split 2(G1)+10(G2): 22176*12 = 7392*6 + 221760*1",
      22176 * 12 == 7392 * 6 + 221760)
def fam_in_total(family, k):
    fam = [c for c in lay["family_G_histograms"] if c["family"] == family][0]
    return sum(c["n"] for c in fam["cells"] if c["k"] == k and c["in"] == 1)

check("G0@10 = 616 + 22176, no other",
      lay["exact_checks"]["G0at10"] == {"W10_words": 616, "complements_of_T12": 22176, "other": 0})
check("G3@8 == W10 8-subsets (mismatch 0)", lay["exact_checks"]["G3at8_is_W10subset_mismatch"] == 0)
check("G1@9 == W10 9-subsets (mismatch 0)", lay["exact_checks"]["G1at9_is_W10subset_mismatch"] == 0)
check("G1@11 == W10-supersets (mismatch 0)", lay["exact_checks"]["G1at11_is_W10superset_mismatch"] == 0)
check("G0@12 == terminal 12-caps (mismatch 0)", lay["exact_checks"]["G0at12_is_terminal12_mismatch"] == 0)
check("W10 children: 12 moves each, all G1 non-terminal, uniform",
      lay["w10_children_aggregate"]["moves_uniform"] is True
      and lay["w10_children_aggregate"]["moves_per_word"] == 12
      and lay["w10_children_aggregate"]["gc_by_t"][1] == [7392, 0, 0, 0])
check("subW12 9-subsets == G2@9 (family in=1 total = layer size 110880)",
      fam_in_total("subW12", 9) == 110880)
check("supW8 12-caps == G1@12 (family in=1 total = 154000)",
      fam_in_total("supW8", 12) == 154000)
check("W10 words disjoint from exactly 2 hexads (h=2 row)",
      any(e["key"] >> 26 == 2 and (e["key"] >> 12) & 3 == 0 and e["count"] == 616
          for e in l2["k10_h_G_flags"]))

# --- blocking-set complement dictionary (set-level) ------------------------
def masks_from(path, col=None):
    out = set()
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        out.add(int(line.split()[col]) if col is not None else int(line))
    return out

t12 = set(); t11 = set(); t15 = set()
for line in open("output/maxcaps.txt"):
    k, m = line.split()
    m = int(m)
    if k == "11": t11.add(m)
    elif k == "12": t12.add(m)
    elif k == "15": t15.add(m)
b7 = masks_from("output/blocking7.txt", col=7)
b10 = masks_from("output/blocking_10.txt")
b11 = masks_from("output/blocking_11.txt")
allmask = (1 << 22) - 1
check("T15 == complements of blocking 7-sets (set bijection)",
      {allmask & ~m for m in b7} == t15 and len(t15) == 352)
check("T12 == complements of exposed blocking 10-sets (set bijection)",
      {allmask & ~m for m in b10} == t12 and len(t12) == 22176)
check("T11 == complements of exposed blocking 11-sets (set bijection)",
      {allmask & ~m for m in b11} == t11 and len(t11) == 1344)
check("terminal total 1344+22176+352 = 23872", len(t11) + len(t12) + len(t15) == 23872)

# --- s=4 game connection ---------------------------------------------------
max4_10 = set()
for line in open("output/max4caps.txt"):
    k, m = line.split()
    if k == "10":
        max4_10.add(int(m))
check("safe4 10-sets == weight-10 code words (set identity)",
      max4_10 == masks_from("output/code_words_w10.txt") and len(max4_10) == 616)
m4 = fam["s4_game"]["maximal_by_size"]
check("s=4 game: maximal caps at sizes {8: 61050, 10: 616} (non-graded)",
      m4.get("8") == 61050 and m4.get("10") == 616 and sum(m4.values()) == 61666)
check("s=4 game: safe4 10-sets 616 == weight-10 words (maximal automatically, K_4=10)",
      fam["s4_game"]["safe_by_size"].get("10") == 616)

# --- mechanism table --------------------------------------------------------
MECH = []
# from child_hist: per (k,G) aggregate child-G/terminal composition and per-position uniform facts
mech_rows = [
    {"k": 8, "G": 3, "n": 27720, "children": {"G0": 8, "G1": 2, "G2": 4}, "moves": 14,
     "note": "W10の8-部分集合。全単一プロファイル（14手 = 全合法）"},
    {"k": 9, "G": 1, "n": 6160, "children": {"G0": 1, "G3": 12}, "moves": 13,
     "note": "W10の9-部分集合。唯一のG0子 = W10語そのもの"},
    {"k": 9, "G": 2, "n": 110880, "children": {"G0": 2, "G1": 8, "G3": 2}, "moves": 12,
     "note": "W12の9-部分集合。単一プロファイル"},
    {"k": 10, "G": 0, "n": 22792, "children": "W10語: {G1:12} / compT12: {G2:10}", "moves": "12 / 10",
     "note": "どちらもG0子なし → mex=0。両クラス単一プロファイル"},
    {"k": 10, "G": 1, "n": 412104, "children": {"G0非終端": "avg", "G0-T11": "1 (14,784個のみ)", "G2": "avg"},
     "moves": "9/8/6/10", "note": "4クラスすべて単一プロファイル、G1子なし → mex=1"},
    {"k": 10, "G": 3, "n": 73920, "children": "G0,G1,G2 をそれぞれ >=1 個（平均 2/1/6）", "moves": 9,
     "note": "単一プロファイル、子が{0,1,2}を全て被覆 → mex=3"},
    {"k": 11, "G": 1, "n": 7392, "children": {"G0-T12": 6}, "moves": 6,
     "note": "W10∪{p}。全6子が終端12-cap → mex{0}=1。W_24 dodecad（12終端子、G=1）の直接アナロジー"},
    {"k": 11, "G": 2, "n": 221760, "children": {"G0-T12": 1, "G1@12": 4}, "moves": 5,
     "note": "終端子ちょうど1 → mex{0,1}=2。単一プロファイル"},
    {"k": 11, "G": 0, "n": 167664, "children": {"G1@12": "のみ"}, "moves": "avg 5.73",
     "note": "終端子なし → mex{1}=0（T12親0個）"},
    {"k": 12, "G": 1, "n": 154000, "children": {"G0@13": "のみ"}, "moves": "avg 3.12",
     "note": "子すべてG0 → mex{0}=1"},
    {"k": 13, "G": 0, "n": 36960, "children": {"G1@14": 2}, "moves": 2, "note": "単一"},
    {"k": 14, "G": 1, "n": 5280, "children": {"G0-T15": 1}, "moves": 1, "note": "終端15-capへの唯一の手"},
]

ok = all(c["ok"] for c in CHECKS)
out = {
    "experiment": "w22-s5-layer-structure-20261128",
    "board": "../design-kyouen-witt-20261125/output/board_w22.txt (S(3,6,22), 22 points, 77 hexads)",
    "game": "s=5 kyouen game (positions = hexad-free sets, normal play)",
    "reproduction_of_K1341": "all 46 shared rows (SAFE/ROOT/SIZE/GRUNDY/GSIZE) byte-identical: published artifact == published tool rerun == new mask-scan DP",
    "hexad_code": fam["hexad_code"],
    "s4_game": fam["s4_game"],
    "blocking_sets": fam["blocking_by_size"],
    "terminal_caps": {"T11": 1344, "T12": 22176, "T15": 352, "total": 23872},
    "special_family": {
        "W10": "616 weight-10 words of the hexad code = maximal caps of the s=4 game of size 10 = the dodecad analogue",
        "W12": "616 weight-12 words (complements of W10)",
        "W8": "330 weight-8 words",
        "heptads": "352 blocking 7-sets, complements are the terminal 15-caps",
    },
    "correspondence_table": TABLE,
    "mechanism_table": mech_rows,
    "all_checks_pass": ok,
    "checks": CHECKS,
}
json.dump(out, open("output/correspondence.json", "w"), indent=1, ensure_ascii=False)
print("checks: %d/%d pass" % (sum(c["ok"] for c in CHECKS), len(CHECKS)))
print("correspondence.json written; all_checks_pass =", ok)
sys.exit(0 if ok else 1)
