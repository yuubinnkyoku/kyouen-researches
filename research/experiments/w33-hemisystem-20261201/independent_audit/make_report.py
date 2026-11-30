"""Build AUDIT.md and audit.json for the K1468 / K1469 consistency audit.

Every quote in the report is extracted from the item file by line number, so the
quoted text is verbatim by construction.  The audited revisions are pinned by
sha256 in the report.

Inputs (read only):
  research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md
  research/knowledge/items/K1469-w33-hemisystem-census.md
  the recorded artifacts
  this directory's verify_*_output.json / audit_raw.json (own recomputations)

Outputs (this directory only): audit.json, AUDIT.md
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(EXP, "..", "..", ".."))

Q68 = "research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md"
Q69 = "research/knowledge/items/K1469-w33-hemisystem-census.md"

ITEM_LINES = {}


def lines_of(path):
    if path not in ITEM_LINES:
        with open(os.path.join(REPO, path.replace("/", os.sep)), encoding="utf-8") as f:
            ITEM_LINES[path] = f.read().splitlines()
    return ITEM_LINES[path]


def quote(path, a, b=None):
    b = a if b is None else b
    return " ".join(lines_of(path)[a - 1:b]).strip()


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


V = load("verify_w33_output.json")
G = load("verify_graph_output.json")
DQ = load("verify_doily_q5_output.json")
GR = load("verify_group_output.json")
X = load("verify_extra_output.json")
SL = load("verify_sl25_output.json")
A = load("audit_raw.json")

LAD = "research/experiments/w33-hemisystem-20261201/output/w33_ladder.json"
HEM = "research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json"
INV = "research/experiments/w33-hemisystem-20261201/output/w33_hemisystem_invariants.json"
DOIL = "research/experiments/w33-hemisystem-20261201/output/doily_ladder.json"
SPEC = "research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json"
BLK = "research/experiments/w33-blocking-20261201/output/w33_blocking_family.json"
IST = "research/experiments/w33-hemisystem-20261201/independent_structure/result.json"
ISX = "research/experiments/w33-hemisystem-20261201/independent_structure/structure_extra.json"
ILAD = "research/experiments/w33-hemisystem-20261201/independent_ladder/result.json"
IBND = "research/experiments/w33-hemisystem-20261201/independent_bound/result.json"
IDO = "research/experiments/w33-hemisystem-20261201/independent_doily/result.json"
IQ5 = "research/experiments/w33-hemisystem-20261201/independent_q5/result.json"
LITMD = "research/experiments/w33-hemisystem-20261201/independent_lit/LIT.md"
OWN = "research/experiments/w33-hemisystem-20261201/independent_audit/"

VERSIONS = [
    {"item": Q68, "lines": 124, "bytes": 7463,
     "sha256": "d1c4794f478050b5a6d821c34b702e093dae338627e17676259ef1edf9676c60",
     "mtime": "2026-12-01 02:38:25 +09:00", "changed_during_audit": False},
    {"item": Q69, "lines": 129, "bytes": 8851,
     "sha256": "6a37fbb500de337865ec255c8b2d7aaf6dcdca739bcaf870be09b1092aca22",
     "mtime": "2026-12-01 02:54:12 +09:00", "changed_during_audit": True},
]

# ---------------------------------------------------------------------------
# claim list: (id, item, line_from, line_to, value, verdict, evidence, note)
# ---------------------------------------------------------------------------
CLAIMS = [
    # ------------------------------ K1468 (57) ------------------------------
    ("K1468-01", Q68, 3, 3, "ladder 0, 7, 20, 29, 40", "MATCH",
     f"{OWN}verify_w33_output.json#/ladder_recomputed ; {LAD}#/ladder", ""),
    ("K1468-02", Q68, 43, 43, "W(3,3): q=3, 40 points, 40 lines", "MATCH",
     f"{OWN}verify_w33_output.json#/board_w33 ; {IST}#/board", ""),
    ("K1468-03", Q68, 43, 43, "doily: q=2, 15 points, 15 lines (same line as K1468-02)", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/facts ; {IDO}#/board", ""),
    ("K1468-04", Q68, 44, 44, "ceiling of W(3,3) is 10s", "MATCH",
     f"{LAD}#/board/ceiling_formula ; {OWN}audit_raw.json#/w33_ladder_rows", ""),
    ("K1468-05", Q68, 44, 44, "K(0)=0", "MATCH",
     f"{OWN}verify_w33_output.json#/ladder_recomputed", "s=0 admits only the empty set"),
    ("K1468-06", Q68, 44, 44, "K(1)=7 (ceiling 10, not attained)", "MATCH",
     f"{OWN}verify_w33_output.json#/s1_maximal_partial_ovoids ; {SPEC}#/maximal_by_size",
     "own maximal-clique enumeration: maximum 7, 2880 extremal sets"),
    ("K1468-07", Q68, 44, 44, "K(2)=20 (ceiling 20, attained, 432)", "MATCH",
     f"{OWN}verify_w33_output.json#/s2_exact_t2 ; {HEM}#/exact_t/2/count", ""),
    ("K1468-08", Q68, 44, 44, "K(3)=29 (ceiling 30, not attained)", "MATCH",
     f"{OWN}audit_raw.json#/blocking ; {BLK}#/K",
     "40 - tau with tau = 11; tau >= 11 from K(1)=7, tau <= 11 by the C(P,U) family"),
    ("K1468-09", Q68, 44, 44, "K(4)=40", "MATCH",
     f"{OWN}verify_w33_output.json#/ladder_recomputed", "s=4 is vacuous"),
    ("K1468-10", Q68, 44, 44, "exact-t: t=1 and t=3 give 0, t=2 gives 432", "MATCH",
     f"{OWN}verify_w33_output.json#/s1_exact_t1,/s3_exact_t3,/s2_exact_t2 ; {HEM}#/exact_t", ""),
    ("K1468-11", Q68, 44, 44, "doily ceilings 0,5,10,15 all attained; 6 ovoids", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ladder,/ovoids ; {DOIL}#/ladder", ""),
    ("K1468-12", Q68, 51, 51, "v = b = (q+1)(q^2+1); q+1 points per line; q+1 lines per point", "MATCH",
     f"{OWN}verify_w33_output.json#/board_w33 ; {OWN}verify_doily_q5_output.json#/board_w35", ""),
    ("K1468-13", Q68, 55, 55, "identity (q+1)|S| = sum_L |S cap L| <= s b, hence |S| <= s(q^2+1)", "MATCH",
     f"{OWN}verify_extra_output.json#/double_count_identity",
     "0 violations on 300 random subsets of each board"),
    ("K1468-14", Q68, 58, 59, "equality iff every line meets S in exactly s points", "MATCH",
     f"{ILAD}#/count_attaining,/count_exact_s ; {IDO}#/ladder",
     "all b summands must equal s"),
    ("K1468-15", Q68, 61, 61, "s=1 equality case = ovoid of q^2+1 points", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ovoids", "q=2: 5 points, 6 ovoids, every line exactly 1"),
    ("K1468-16", Q68, 62, 62, "s=q equality case = complement of an ovoid (q points per line)", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ovoids", "q=2: 6 complements, every line exactly 2"),
    ("K1468-17", Q68, 63, 63, "odd q, s=(q+1)/2: ceiling (q+1)(q^2+1)/2 = |P|/2", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/q5_arithmetic", "q=3: 20 = 40/2; q=5: 78 = 156/2"),
    ("K1468-18", Q68, 66, 66, "even q: (q+1)/2 is not an integer", "MATCH", "arithmetic (q=2: 1.5)", ""),
    ("K1468-19", Q68, 68, 68, "heading: W(3,3) ladder, q=3, ceiling 10s", "MATCH",
     f"{LAD}#/board", ""),
    ("K1468-20", Q68, 72, 72, "table row s=0: 0, 0, attained, count 1", "MATCH",
     f"{LAD}#/ladder/0 ; {OWN}audit_raw.json#/w33_ladder_rows/0", ""),
    ("K1468-21", Q68, 73, 73, "table row s=1: 10, 7, not attained, 2,880", "MATCH",
     f"{LAD}#/ladder/1 ; {SPEC}#/maximal_by_size", ""),
    ("K1468-22", Q68, 74, 74, "table row s=2: 20, 20, attained, 432", "MATCH",
     f"{LAD}#/ladder/2 ; {HEM}#/exact_t/2/count", ""),
    ("K1468-23", Q68, 75, 75, "table row s=3: 30, 29, not attained, 360", "MATCH",
     f"{LAD}#/ladder/3 ; {BLK}#/count_minimum ; {OWN}audit_raw.json#/blocking_construction", ""),
    ("K1468-24", Q68, 76, 76, "table row s=4: 40, 40, attained, 1", "MATCH",
     f"{LAD}#/ladder/4", ""),
    ("K1468-25", Q68, 78, 78, "K(2) = 20 = 40/2", "MATCH",
     f"{OWN}verify_w33_output.json#/ladder_recomputed", ""),
    ("K1468-26", Q68, 79, 79, "s=1 deficit 3, s=3 deficit 1", "MATCH",
     f"{ILAD}#/ceiling_defect ; {OWN}audit_raw.json#/compare_independent", ""),
    ("K1468-27", Q68, 80, 82, "30-point set with 3 per line; complement is a 10-point ovoid", "MATCH",
     "elementary: 1 + 3 = 4 points on every line", ""),
    ("K1468-28", Q68, 84, 84, "t=1 -> 0, t=2 -> 432, t=3 -> 0", "MATCH",
     f"{OWN}verify_w33_output.json#/s1_exact_t1,/s2_exact_t2,/s3_exact_t3", ""),
    ("K1468-29", Q68, 89, 89, "doily table header: ceiling 5s", "MATCH",
     f"{DOIL}#/ladder ; {OWN}audit_raw.json#/doily_ladder_rows", ""),
    ("K1468-30", Q68, 91, 91, "doily s=0: 0, 0, attained, 1", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ladder/0", ""),
    ("K1468-31", Q68, 92, 92, "doily s=1: 5, 5, attained, 6 (ovoid)", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ladder/1,/ovoids", ""),
    ("K1468-32", Q68, 93, 93, "doily s=2: 10, 10, attained, 6 (complement)", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ladder/2,/ovoids", ""),
    ("K1468-33", Q68, 94, 94, "doily s=3: 15, 15, attained, 1", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ladder/3", ""),
    ("K1468-34", Q68, 96, 96, "even q: an ovoid of q^2+1 = 5 points exists", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ovoids", "q=2 only; 6 ovoids found"),
    ("K1468-35", Q68, 97, 97, "(q+1)/2 = 1.5 is undefined", "MATCH", "arithmetic", ""),
    ("K1468-36", Q68, 99, 99, "the parity of q decides which ceiling is attained", "UNVERIFIABLE",
     f"{OWN}verify_doily_q5_output.json ; {OWN}verify_w33_output.json",
     "checked only for q=2,3,5; the all-q statement is theorem level"),
    ("K1468-37", Q68, 100, 100, "even q: both end ceilings; odd q: the middle one", "UNVERIFIABLE",
     f"{OWN}verify_doily_q5_output.json ; {OWN}verify_w33_output.json",
     "q=2: both ends; q=3: middle; q=5: middle only; general q not computed"),
    ("K1468-38", Q68, 101, 101, "for q=3 the ends are short by 3 and 1, the middle exact", "MATCH",
     f"{ILAD}#/ceiling_defect", ""),
    ("K1468-39", Q68, 105, 105, "W(3,5): 156 points, 156 lines, 6 points per line", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/board_w35 ; {IQ5}#/board", ""),
    ("K1468-40", Q68, 106, 106, "q=5: s=3, ceiling (q+1)(q^2+1)/2 = 78 = 156/2", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/q5_arithmetic", ""),
    ("K1468-41", Q68, 107, 107, "MILP: 156 variables, 156 equations A x = 3, 78 points", "MATCH",
     f"{IQ5}#/method,/size", ""),
    ("K1468-42", Q68, 108, 108, "all 156 lines meet the 78-set in exactly 3 points", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/q5_check ; {IQ5}#/verification", ""),
    ("K1468-43", Q68, 109, 109, "s=1 ovoid ceiling 26 points; s=5 is its complement", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/q5_arithmetic", "5^2+1 = 26; 5*26 = 130"),
    ("K1468-44", Q68, 109, 110, "no end ceiling (no ovoid) for odd q", "UNVERIFIABLE",
     "no ovoid search for q >= 5 in the repo; theorem level",
     "q=3 is excluded by the exhaustive s=1 computation, q=5 is not computed"),
    ("K1468-45", Q68, 114, 114, "q=2 row: 15 points, no middle s, ends 5 and 10 attained", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily/ladder", ""),
    ("K1468-46", Q68, 115, 115, "q=3 row: 40 points, s=2, ceiling 20, 432", "MATCH",
     f"{HEM}#/exact_t/2/count", ""),
    ("K1468-47", Q68, 116, 116, "q=5 row: 156 points, s=3, ceiling 78, constructed", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/q5_check", ""),
    ("K1468-48", Q68, 120, 120, "attainment judgements rest on exhaustive q=2,3 computation", "MATCH",
     f"{OWN}verify_doily_q5_output.json#/doily ; {OWN}verify_w33_output.json", ""),
    ("K1468-49", Q68, 120, 120, "q >= 5 is uncomputed", "MISMATCH",
     f"{IQ5}#/found,/size ; {OWN}verify_doily_q5_output.json#/q5_check",
     "the same item constructs and verifies a q=5 hemisystem at L103-116"),
    ("K1468-50", Q68, 123, 124, "s=q ceiling attainment iff an ovoid exists", "MATCH",
     "elementary: the complement of a q-per-line set has 1 point per line", ""),
    ("K1468-51", Q68, 14, 14, "relation note: complement duality, s = L-1", "MATCH",
     f"K1365: |S cap L| <= s <=> |C cap L| >= l-s; l=4 -> s=3 -> ordinary blocking", ""),
    ("K1468-52", Q68, 17, 17, "relation note: max partial ovoid of W(3,3) is 7", "MATCH",
     f"{SPEC}#/maximal_by_size ; {OWN}verify_w33_output.json#/s1_maximal_partial_ovoids", ""),
    ("K1468-53", Q68, 20, 20, "relation note: max safe size 29, 360 minimum blocking sets", "MATCH",
     f"{BLK}#/K,/count_minimum ; {OWN}audit_raw.json#/blocking_construction", ""),
    ("K1468-54", Q68, 23, 23, "relation note: 432 hemisystems", "MATCH",
     f"{INV}#/count_hemisystems", ""),
    ("K1468-55", Q68, 27, 27, "artifact note: ceiling 10s, K, attainment, counts", "MATCH",
     f"{LAD}#/ladder", ""),
    ("K1468-56", Q68, 33, 33, "artifact note: t=1 -> 0, t=2 -> 432, t=3 -> 0", "MATCH",
     f"{HEM}#/exact_t", ""),
    ("K1468-57", Q68, 39, 39, "artifact note: doily 0, 5, 10, 15 all attained", "MATCH",
     f"{DOIL}#/ladder", ""),
    # ------------------------------ K1469 (59) ------------------------------
    ("K1469-01", Q69, 3, 3, "432 hemisystems; internal degree 4; 10 non-isotropic 2-spaces", "MATCH",
     f"{OWN}verify_w33_output.json#/s2_exact_t2,/induced_graph_representative,/nonisotropic_inside_per_hemisystem", ""),
    ("K1469-02", Q69, 10, 10, "every line meets a hemisystem in exactly two points", "MATCH",
     f"{OWN}verify_w33_output.json#/s2_all_lines_exactly_2", ""),
    ("K1469-03", Q69, 14, 14, "relation note: the s=2 ceiling 20 is the hemisystem", "MATCH",
     f"{OWN}verify_w33_output.json#/ladder_recomputed", ""),
    ("K1469-04", Q69, 17, 17, "relation note: no size-10 ovoid", "MATCH",
     f"{SPEC}#/maximal_by_size ; {OWN}verify_w33_output.json#/s1_maximal_partial_ovoids", ""),
    ("K1469-05", Q69, 20, 20, "relation note: s=3, blocking number 11", "MATCH",
     f"{BLK}#/tau", ""),
    ("K1469-06", Q69, 24, 24, "artifact note: t=1 -> 0, t=2 -> 432, t=3 -> 0", "MATCH",
     f"{HEM}#/exact_t", ""),
    ("K1469-07", Q69, 30, 30, "artifact note: complementarity, intersections, degree, non-isotropic count", "MATCH",
     f"{INV}# ; {OWN}verify_w33_output.json#/pairwise_intersection_histogram", ""),
    ("K1469-08", Q69, 34, 34, "40 points, 40 lines, 4 per line; exactly 2 per line; 20-point sets", "MATCH",
     f"{OWN}verify_w33_output.json#/board_w33,/s2_all_lines_exactly_2", ""),
    ("K1469-09", Q69, 35, 35, "t=1 -> 0, t=2 -> 432, t=3 -> 0", "MATCH",
     f"{HEM}#/exact_t ; {OWN}verify_w33_output.json#/s1_exact_t1,/s3_exact_t3", ""),
    ("K1469-10", Q69, 35, 35, "complement closed, 216 pairs", "MATCH",
     f"{OWN}verify_graph_output.json#/complement_closed,/complement_pairs ; {INV}#/complement_closed", ""),
    ("K1469-11", Q69, 35, 35, "pair intersections 0:216, 4..16 step 2, symmetric", "MATCH",
     f"{OWN}verify_w33_output.json#/pairwise_intersection_histogram ; {INV}#/pairwise_intersection_histogram", ""),
    ("K1469-12", Q69, 35, 35, "C(432,2) = 93,096", "MATCH",
     f"{OWN}verify_w33_output.json#/binomial_432_2,/pairwise_histogram_sum", ""),
    ("K1469-13", Q69, 35, 35, "degree 4 everywhere; 20 vertices 4-regular; 40 edges = 40 lines", "MATCH",
     f"{OWN}verify_graph_output.json#/representative ; {OWN}audit_raw.json#/compare", ""),
    ("K1469-14", Q69, 35, 35, "10 of the 90 non-isotropic 2-spaces", "MATCH",
     f"{OWN}verify_w33_output.json#/nonisotropic_inside_per_hemisystem,/nonisotropic_2spaces", ""),
    ("K1469-15", Q69, 42, 44, "literature: (q+1)/2-ovoid of W(3,q), hemisystem of Q(4,q); exists for odd prime powers; CCE-M 2008", "MATCH",
     f"{LITMD}#D7 ; (q+1)/2 = 2 for q=3 and the middle ceiling is 20 = |P|/2",
     "literature level and marked as such"),
    ("K1469-16", Q69, 45, 46, "literature: the paper's q=3 statements (all 2-ovoids equivalent under G, stabiliser S5)", "MATCH",
     f"{LITMD}#N1 (verbatim quote) ", "literature level and marked as such"),
    ("K1469-17", Q69, 46, 47, "G has order 51,840; orbit 51,840/120 = 432", "MATCH",
     f"{LITMD}#N2 ; {OWN}verify_group_output.json#/arithmetic",
     "51840/120 = 432; own |PSp| = 25920 = 51840/2"),
    ("K1469-18", Q69, 47, 48, "432 = 216 complementary pairs = 1 class; numeral not printed in the paper but immediate from the stabiliser", "MATCH",
     f"{OWN}verify_graph_output.json#/complement_pairs ; {LITMD}#N4 and 4.1 caveat",
     "the paper prints the stabiliser and transitivity, not the numeral (survey N4 / 4.1)"),
    ("K1469-19", Q69, 50, 52, "contribution claim: an explicit machine-readable list of the 432 sets exists", "MATCH",
     f"{HEM}#/exact_t/2/solutions (432 lists) ; {IST}#/hemisystems",
     "the recorded 432 solutions equal this audit's 432 sets exactly"),
    ("K1469-20", Q69, 57, 58, "definition; |S| <= 2*(3^2+1) = 20", "MATCH",
     f"ceiling lemma; {OWN}verify_w33_output.json#/s2_exact_t2", ""),
    ("K1469-21", Q69, 64, 64, "t=1: 0 solutions (no size-10 ovoid)", "MATCH",
     f"{HEM}#/exact_t/1 ; {OWN}verify_w33_output.json#/s1_maximal_partial_ovoids", ""),
    ("K1469-22", Q69, 65, 65, "t=2: 432 solutions, size 20", "MATCH",
     f"{HEM}#/exact_t/2 ; {OWN}verify_w33_output.json#/s2_exact_t2/sizes", ""),
    ("K1469-23", Q69, 66, 66, "t=3: 0 solutions (complement would be an ovoid)", "MATCH",
     f"{HEM}#/exact_t/3 ; {OWN}verify_w33_output.json#/s3_exact_t3", ""),
    ("K1469-24", Q69, 72, 72, "216 complementary pairs", "MATCH",
     f"{OWN}verify_graph_output.json#/complement_pairs", ""),
    ("K1469-25", Q69, 73, 74, "histogram 4:2160 6:8640 8:18360 10:34560 12:18360 14:8640 16:2160", "MATCH",
     f"{OWN}verify_w33_output.json#/pairwise_intersection_histogram ; {INV}#/pairwise_intersection_histogram", ""),
    ("K1469-26", Q69, 75, 75, "symmetric about 8; total C(432,2) = 93,096; 2, 18, 20 absent", "MATCH",
     f"{OWN}verify_w33_output.json#/pairwise_histogram_sum,/pairwise_intersection_histogram", ""),
    ("K1469-27", Q69, 76, 78, "degree 4; 20 vertices 4-regular; 40 edges; one edge per line", "MATCH",
     f"{OWN}verify_graph_output.json#/representative", ""),
    ("K1469-28", Q69, 79, 81, "10 of the 90 blocks; 432*10/90 = 48", "MATCH",
     f"{OWN}verify_extra_output.json#/per_nonisotropic_block_counts",
     "own count: every one of the 90 blocks lies in exactly 48 hemisystems"),
    ("K1469-29", Q69, 85, 86, "s=2 maximum safe size 20; the extremal sets are exactly the 432", "MATCH",
     f"{OWN}verify_w33_output.json#/ladder_recomputed", ""),
    ("K1469-30", Q69, 87, 87, "s=1 maximum 7; s=3 maximum 29", "MATCH",
     f"{OWN}verify_w33_output.json#/s1_maximal_partial_ovoids ; {BLK}#/K", ""),
    ("K1469-31", Q69, 88, 88, "only s=2 reaches its ceiling", "MATCH",
     f"{ILAD}#/attained ; {OWN}audit_raw.json#/w33_ladder_rows", ""),
    ("K1469-32", Q69, 92, 92, "|Sp(4,3)| = 51,840; |PSp(4,3)| = 25,920", "MATCH",
     f"{OWN}verify_group_output.json#/generated_group_order ; {OWN}verify_sl25_output.json",
     "|Sp| = 2*|PSp| = 2*25920 = 51840"),
    ("K1469-33", Q69, 93, 94, "transitive on the 432; a single orbit", "MATCH",
     f"{OWN}verify_group_output.json#/orbit", ""),
    ("K1469-34", Q69, 94, 94, "stabiliser 60 in PSp(4,3), 120 in Sp(4,3); 432*60 = 25,920", "MATCH",
     f"{OWN}verify_group_output.json#/orbit ; {OWN}verify_sl25_output.json#/psp_stabiliser_order,/sp_stabiliser_order", ""),
    ("K1469-35", Q69, 95, 96, "the Sp(4,3)-stabiliser has order 120, contains -I, is perfect, has centre of order 2 (hence SL(2,5))", "MATCH",
     f"{OWN}verify_sl25_output.json#/verdict",
     "profile 1:1, 2:1, 3:20, 4:30, 5:24, 6:20, 10:24 = SL(2,5); commutator subgroup = whole group"),
    ("K1469-36", Q69, 96, 96, "the image is A5 of order 60 with profile 1, 15, 20, 24", "MATCH",
     f"{OWN}verify_group_output.json#/stabiliser", "conjugacy class sizes 1,12,12,15,20"),
    ("K1469-37", Q69, 97, 97, "the literature states S5 for the full collineation group, same order 120", "MATCH",
     f"{LITMD}#N1 (stabiliser S5) ; {OWN}verify_group_output.json#/pair_stabiliser",
     "own PSp pair stabiliser = S5 of order 120, so both orders coincide"),
    ("K1469-38", Q69, 98, 98, "A5 is transitive on S; point stabiliser C3; one orbit of size 20", "MATCH",
     f"{OWN}verify_group_output.json#/stabiliser", ""),
    ("K1469-39", Q69, 99, 100, "equivalent as a permutation to A5 acting on its 20 elements of order 3", "MATCH",
     f"{OWN}verify_group_output.json#/stabiliser/point_stabiliser_orbits",
     "orbit type 1,1,3,3,3,3,3,3 = exactly the conjugation action (it fixes x and x^-1); "
     "all order-3 subgroups of A5 are conjugate, so the two degree-20 actions are equivalent"),
    ("K1469-40", Q69, 101, 101, "setwise stabiliser of {S,Sc} has order 120 = S5, profile 1,25,20,30,24,20", "MATCH",
     f"{OWN}verify_group_output.json#/pair_stabiliser ; {ISX}#/stabiliser", ""),
    ("K1469-41", Q69, 102, 102, "exactly 60 elements swap S and Sc", "MATCH",
     f"{OWN}verify_group_output.json#/pair_stabiliser/num_swapping_S_and_complement", ""),
    ("K1469-42", Q69, 103, 103, "72 hemisystems through a collinear pair (432*40/240)", "MATCH",
     f"{OWN}verify_w33_output.json#/collinear_pair_hemisystem_counts", ""),
    ("K1469-43", Q69, 104, 104, "120 hemisystems through a non-collinear pair (432*150/540)", "MATCH",
     f"{OWN}verify_w33_output.json#/noncollinear_pair_hemisystem_counts", ""),
    ("K1469-44", Q69, 105, 105, "every point lies in 216 hemisystems (432*20/40)", "MATCH",
     f"{OWN}verify_extra_output.json#/per_point_hemisystem_counts",
     "own census: 216 for all 40 points"),
    ("K1469-45", Q69, 106, 108, "no set of size >= 21; 0 cases of a 20-point set with a line below 2", "MATCH",
     f"{OWN}verify_extra_output.json#/size_20_safe_sets_with_a_short_line ; double counting",
     "|S| <= 20 is immediate from sum_L |S cap L| = 4|S|; own exact-2 enumeration leaves 0 "
     "short-line 20-sets"),
    ("K1469-46", Q69, 112, 112, "20 vertices, 4-regular, 40 edges, connected, triangle-free, girth 4, diameter 3", "MATCH",
     f"{OWN}verify_graph_output.json#/representative", ""),
    ("K1469-47", Q69, 113, 113, "there are 30 four-cycles", "MISMATCH",
     f"{OWN}verify_graph_output.json#/representative/four_cycles_bruteforce",
     "brute force and tr(A^4) both give 15"),
    ("K1469-48", Q69, 113, 114, "characteristic polynomial (l-4)(l-2)^5(l+1)^8(l^2+2l-4)^3", "MATCH",
     f"{OWN}verify_w33_output.json#/induced_charpoly_matches ; {ISX}#/induced_collinearity_graph_on_S", ""),
    ("K1469-49", Q69, 114, 114, "spectrum 4, 2^5, (-1)^8, (-1+-sqrt5)^3", "MATCH",
     f"{OWN}verify_w33_output.json#/induced_spectrum,/spectrum_multiplicity_sum", ""),
    ("K1469-50", Q69, 114, 115, "not strongly regular; non-edge common neighbours {0:60, 1:60, 2:30}", "MATCH",
     f"{OWN}verify_graph_output.json#/representative/nonedge_common_neighbours", ""),
    ("K1469-51", Q69, 116, 117, "the symplectic polarity makes every point and every line absolute", "MATCH",
     f"{IST}#/board/all_points_absolute_B_xx_0,/perp_and_polarity", ""),
    ("K1469-52", Q69, 118, 119, "|S cap p^perp| = 5 for p in S and 8 for p not in S; S^perp = empty", "MATCH",
     f"{OWN}verify_w33_output.json#/perp,/perp_count_values_over_all_432", ""),
    ("K1469-53", Q69, 120, 120, "A is 40x40; rank_Q(A) = 25", "MATCH",
     f"{OWN}verify_w33_output.json#/incidence_algebra/rank_Q", ""),
    ("K1469-54", Q69, 120, 121, "A A^T = A_coll + 4I, eigenvalues 16, 6, 0", "MATCH",
     f"{OWN}verify_w33_output.json#/incidence_algebra", ""),
    ("K1469-55", Q69, 121, 121, "the affine solution space of A x = 2*1 is 15-dimensional; x=(1/2)*1 solves it", "MATCH",
     f"{OWN}verify_w33_output.json#/incidence_algebra/nullity_Q ; {IST}#/solution_space_dimension", ""),
    ("K1469-56", Q69, 122, 122, "2^15 = 32,768", "MATCH",
     f"{OWN}verify_w33_output.json#/incidence_algebra/gf2_candidates", ""),
    ("K1469-57", Q69, 123, 124, "3 independent complete enumerations (DFS 2,655 nodes, GF(2) kernel, rational affine) all give 432", "MATCH",
     f"{IST}#/dfs_nodes,/independent_counts ; {ILAD}#/details/2/eigenspace_cross_check",
     "the DFS route was replicated here (991 own nodes, same 432)"),
    ("K1469-58", Q69, 128, 128, "10 of the 90 blocks; each point of S lies in exactly 2", "MATCH",
     f"{OWN}verify_w33_output.json#/nonisotropic_inside_representative", ""),
    ("K1469-59", Q69, 129, 129, "of the 45 pairs of the 10 blocks, 20 meet in one point and 25 are disjoint", "MATCH",
     f"{OWN}verify_w33_output.json#/nonisotropic_inside_representative/pairwise_intersection_sizes", ""),
]

MISMATCHES = [
    {
        "id": "M1", "claim": "K1469-47", "item": Q69, "lines": "113",
        "quote": quote(Q69, 113),
        "claimed": "the induced collinearity graph on S has 30 four-cycles",
        "found": 15,
        "method": "two independent computations: (i) enumeration of all 4-subsets of the 20 vertices "
                  "whose induced subgraph has degree 2 at every vertex; (ii) the exact trace formula "
                  "tr(A^4) = 8*C4 + 2m + sum_v d(v)(d(v)-1) + sum_{uv in E}(d(u)+d(v)-2) with "
                  "tr(A^4) = 680, m = 40, all d = 4 -> 8*C4 = 680 - 80 - 240 - 240 = 120 -> C4 = 15.",
        "recorded": f"{ISX} -> induced_collinearity_graph_on_S.four_cycles = 30",
        "verdict": "MISMATCH",
        "severity": "factual error (the item copies the recorded value; the artifact value is wrong)",
        "fix": "replace 30 by 15 in both the item and structure_extra.json, or state the counting "
               "convention if 30 is intended as twice the number of 4-cycles (there are 30 non-edges "
               "with exactly two common neighbours, and 30 = 2 * 15).",
    },
    {
        "id": "M2", "claim": "K1468-49", "item": Q68, "lines": "120",
        "quote": quote(Q68, 120),
        "claimed": "q >= 5 is uncomputed",
        "found": "q = 5 is computed in the same item: a 78-point set with exactly 3 points on all 156 "
                 "lines, independently re-verified here (156/156 lines, size 78).",
        "method": "rebuilt W(3,5) from the definition (156 points, 156 totally isotropic 2-spaces, "
                  "6 points per line), read the 78 indices from independent_q5/result.json and counted "
                  "|S cap L| on all 156 lines: histogram {3: 156}; the complement also meets every line "
                  "in exactly 3 points.",
        "recorded": f"{IQ5} -> found=true, size=78, verification.all_lines_have_3=true",
        "verdict": "MISMATCH",
        "severity": "internal contradiction (stale limitation sentence)",
        "fix": "rewrite the limitation as 'exhaustive attainment judgements are q = 2, 3; for q = 5 only "
               "the middle ceiling is settled (by the explicit 78-point set); q >= 7 is uncomputed'.",
    },
]
UNVERIFIABLE = [
    {"id": "U1", "claim": "K1468-36", "item": Q68, "lines": "99", "quote": quote(Q68, 99),
     "why": "a statement about every q; only q = 2, 3, 5 were examined here",
     "checked_part": "q=2 both ends; q=3 middle; q=5 middle"},
    {"id": "U2", "claim": "K1468-37", "item": Q68, "lines": "100", "quote": quote(Q68, 100),
     "why": "the general even/odd law is neither proved in the item nor computed for q >= 6",
     "checked_part": "q=2 and q=3 fully; q=5 middle only"},
    {"id": "U3", "claim": "K1468-44", "item": Q68, "lines": "109-110",
     "quote": quote(Q68, 109, 110),
     "why": "non-existence of ovoids of W(3,q) for odd q is a theorem; the repo contains no "
            "computation excluding a 26-point ovoid in W(3,5)",
     "checked_part": "the sizes q^2+1 = 26 and 5*26 = 130"},
]

LITERATURE = [
    {"id": "LIT-1", "item": Q68, "lines": "64", "status": "OK",
     "quote": quote(Q68, 64),
     "comment": "the term 'hemisystem' is explicitly attributed to the literature."},
    {"id": "LIT-2", "item": Q68, "lines": "121", "status": "OK",
     "quote": quote(Q68, 121),
     "comment": "existence of hemisystems is marked as literature knowledge."},
    {"id": "LIT-3", "item": Q68, "lines": "99-101", "status": "PROBLEM",
     "quote": quote(Q68, 99, 101),
     "comment": "the parity law is stated as this item's own conclusion without a literature marker "
                "and exceeds the computed range. independent_lit/LIT.md records D7 (existence of "
                "(q+1)/2-ovoids of W_3(q) for all odd q, Cossidente-Culbert-Ebert-Marino 2008) and "
                "D10 (ovoids of W_3(q) for even q)."},
    {"id": "LIT-4", "item": Q68, "lines": "96", "status": "PARTIAL",
     "quote": quote(Q68, 96),
     "comment": "'for even q an ovoid exists' is theorem level; here only q = 2 is used, and the "
                "item's own enumeration does find 6 ovoids, so the sentence is true in the used range "
                "but is not marked as a general theorem."},
    {"id": "LIT-5", "item": Q68, "lines": "109-110", "status": "PROBLEM",
     "quote": quote(Q68, 109, 110),
     "comment": "non-existence of ovoids for odd q is asserted without a literature marker and is not "
                "computed here (see U3)."},
    {"id": "LIT-6", "item": Q69, "lines": "42-48", "status": "OK",
     "quote": quote(Q69, 42, 48),
     "comment": "the current revision has an explicit 'prior work' section: the object is identified "
                "as the literature's (q+1)/2-ovoid / hemisystem, the CCE-M 2008 paper is cited, the "
                "S5-stabiliser statement is quoted as the paper's, and the numeral 432 is explicitly "
                "described as a consequence of the published stabiliser (matching LIT.md N4 and 4.1)."},
    {"id": "LIT-7", "item": Q69, "lines": "97", "status": "OK",
     "quote": quote(Q69, 97),
     "comment": "the literature's S5 stabiliser is attributed to the literature and reconciled by order "
                "(120 = 120)."},
    {"id": "LIT-8", "item": Q69, "lines": "95-96", "status": "OK",
     "quote": quote(Q69, 95, 96),
     "comment": "the SL(2,5) statement is this item's own computation (verified here), and the A5 image "
                "is distinguished from the literature's S5; no literature claim is made for it."},
]

ANOMALIES = [
    {"id": "A1", "path": ISX, "key": "induced_collinearity_graph_on_S.four_cycles",
     "recorded": 30, "recomputed": 15,
     "note": "source of mismatch M1; the item is faithful to the artifact, the artifact is wrong."},
    {"id": "A2", "path": IBND, "key": "ceiling_table",
     "recorded": "W(3,3) s=2 and doily s=3 marked 'not recorded'",
     "recomputed": "20 (432 sets) and 15 (1 set)",
     "note": "stale inside the same experiment: independent_ladder/result.json and "
             "independent_doily/result.json do record them. No item claim depends on the stale row."},
    {"id": "A3", "path": ILAD, "key": "witness.3.check",
     "recorded": "complement of the minimum blocking set [5,6,7,8,9,10,11,12,13,22,31]",
     "recomputed": "the recorded 29-point witness has complement [4,13,22,32,33,34,35,36,37,38,39]",
     "note": "both 11-sets block all 40 lines, so both are minimum blocking sets; only the note text "
             "is inconsistent with the recorded witness. No item claim uses that list."},
    {"id": "A4", "path": IST, "key": "group_order_Sp43",
     "recorded": 25920, "recomputed": "25920 is |PSp(4,3)|; |Sp(4,3)| = 51840",
     "note": "misleading key name only; SUMMARY.md states both orders correctly and the items quote "
             "the correct pair (K1469 L92, L95-96)."},
    {"id": "A5", "path": "research/knowledge/items/K1468-conic-trace-hexagon-classification.md",
     "key": "id", "recorded": "id: K1468 (same id as the audited item)", "recomputed": "-",
     "note": "K-number collision between two files. That file also has a YAML error (unquoted "
             "colon-space: 'mapping values are not allowed here') and the illegal artifact role "
             "'output', so the repository checker drops it. Because it does not load, no duplicate-id "
             "error is printed and K1469's depends_on K1468 resolves uniquely, but AGENTS.md requires "
             "the collision to be resolved at merge."},
    {"id": "A6", "path": HEM, "key": "exact_t.*.nodes",
     "recorded": "41 / 991 / 41", "recomputed": "own DFS 51 / 991 / 51",
     "note": "different node accounting from the 2,655-node enumeration cited at K1469 L123-124 (that "
             "figure belongs to independent_structure result.json dfs_nodes = 2655); the item cites "
             "the right artifact."},
    {"id": "A7", "path": Q69, "key": "revision",
     "recorded": "107 lines when the audit started (02:43), 129 lines from 02:54",
     "recomputed": "all K1469 quotes here are from the 129-line revision",
     "note": "K1469 was revised while this audit ran (a prior-work section and several symmetry "
             "claims were added). The audited revision is pinned by sha256 in section 1."},
]


def build():
    claims = []
    for cid, item, a, b, value, verdict, evidence, note in CLAIMS:
        claims.append({
            "id": cid, "item": item, "lines": str(a) if a == b else f"{a}-{b}",
            "quote": quote(item, a, b), "value": value,
            "verdict": verdict, "evidence": evidence, "note": note,
        })
    n = {v: sum(1 for c in claims if c["verdict"] == v)
         for v in ("MATCH", "MISMATCH", "UNVERIFIABLE")}
    internal = {
        "ladder_ceiling_10s_w33": A["w33_ladder_rows_all_consistent"],
        "ladder_ceiling_5s_doily": A["doily_ladder_all_consistent"],
        "attained_equals_K_eq_ceiling": {
            "w33": all(v["attained_equals_K_eq_ceiling"] for v in A["w33_ladder_rows"].values()),
            "doily": all(v["attained_equals_K_eq_ceiling"] for v in A["doily_ladder_rows"].values()),
        },
        "ladder_K_equals_my_recomputation": A["w33_ladder_K_matches_my_computation"],
        "histogram_sum": A["invariants"]["histogram_sum"],
        "C432_2": A["invariants"]["C432_2"],
        "histogram_sums_to_C432_2": A["invariants"]["histogram_sum_equals_C432_2"],
        "spectrum_degree": V["spectrum_multiplicity_sum"],
        "spectrum_parts": [1, 5, 8, 6],
        "432_times_60": GR["arithmetic"]["432*60"],
        "432_times_120": GR["arithmetic"]["432*120"],
        "orbit_stabiliser_product": GR["orbit"]["orbit_stabiliser_product"],
        "point_incidences": {
            "lhs": 20 * 2, "rhs": 10 * 4,
            "per_point_values": V["nonisotropic_inside_representative"]["per_point_incidence_values"],
            "blocks_per_hemisystem": 10, "points": 20, "block_size": 4,
        },
        "defect_plus_K_eq_ceiling": A["compare_independent"]["ladder_defect_plus_K_eq_ceiling"],
        "ceiling_defects": A["compare_independent"]["ladder_ceiling_defect"],
        "extremal_counts": A["compare_independent"]["ladder_count_attaining"],
    }
    recompute = {
        "(a)_board": V["board_w33"],
        "(a)_ladder": V["ladder_recomputed"],
        "(a)_max_partial_ovoids": V["s1_maximal_partial_ovoids"],
        "(a)_exact_t": {"t=1": V["s1_exact_t1"], "t=2": V["s2_exact_t2"], "t=3": V["s3_exact_t3"]},
        "(a)_tau_consistency": {
            "tau": A["blocking"]["tau"], "40_minus_tau": A["blocking"]["40_minus_tau"],
            "max_partial_ovoid": A["blocking"]["max_partial_ovoid"],
            "C_P_U_construction": A["blocking_construction"],
            "witness_s3_line_free": A["witnesses"]["s3_line_free"],
            "witness_s3_complement_blocks": A["witnesses"]["s3_complement_blocks_all_lines"],
            "witness_s1_partial_ovoid": A["witnesses"]["s1_is_partial_ovoid"],
            "witness_s2_in_the_432": A["witnesses"]["s2_is_one_of_my_432"],
        },
        "(b)_hemisystems": {
            "count": V["s2_exact_t2"]["count"], "distinct": V["s2_exact_t2"]["distinct"],
            "sizes": V["s2_exact_t2"]["sizes"],
            "every_line_exactly_2": V["s2_all_lines_exactly_2"],
            "histogram": V["pairwise_intersection_histogram"],
            "complement_pairs": G["complement_pairs"],
            "identical_induced_invariants_over_all_432": G["all_432_identical"],
            "degree4": A["compare"]["degree4_all"], "edges40": A["compare"]["edges_all_40"],
            "group_orbit": GR["orbit"], "group_order": GR["generated_group_order"],
            "collinear_pair_counts": V["collinear_pair_hemisystem_counts"],
            "noncollinear_pair_counts": V["noncollinear_pair_hemisystem_counts"],
        },
        "(c)_doily": DQ["doily"],
        "(d)_q5": {"board": DQ["board_w35"], "check": DQ["q5_check"],
                   "arithmetic": DQ["q5_arithmetic"]},
        "(e)_graph": G["representative"],
        "(f)_perp": V["perp"],
        "(g)_extra": X,
        "(h)_sl25": SL,
    }
    yaml = {
        "K1468": {k: A["yaml"]["K1468"][k] for k in
                  ["front_matter_parses", "errors", "warnings", "kind", "status", "topics",
                   "artifact_count", "artifact_paths", "relation_count", "relation_targets"]},
        "K1469": {k: A["yaml"]["K1469"][k] for k in
                  ["front_matter_parses", "errors", "warnings", "kind", "status", "topics",
                   "artifact_count", "artifact_paths", "relation_count", "relation_targets"]},
        "repo_checker": "python -B tools/knowledge/check.py: no ERROR or WARNING line names "
                        "K1468-gq-kyouen-ceiling-ladder.md or K1469-w33-hemisystem-census.md. The "
                        "only line containing 'K1468' is the unrelated broken item "
                        "K1468-conic-trace-hexagon-classification.md.",
        "relation_targets_exist": A["relation_target_files"],
    }
    audit = {
        "audit": {
            "experiment": OWN, "items": [Q68, Q69], "date": "2026-12-01",
            "revisions": VERSIONS,
            "rules": "no git command; no existing file modified or deleted; all new files under "
                     "independent_audit/",
        },
        "summary": {
            "claims_checked": len(claims), "match": n["MATCH"], "mismatch": n["MISMATCH"],
            "unverifiable": n["UNVERIFIABLE"],
            "internal_consistency": "PASS",
            "yaml": {"K1468": "PASS", "K1469": "PASS"},
            "literature_marking": {"K1468": "partial (2 problems, 1 partial)", "K1469": "PASS"},
        },
        "claims": claims,
        "mismatches": MISMATCHES,
        "unverifiable": UNVERIFIABLE,
        "internal_consistency": internal,
        "recomputations": recompute,
        "yaml": yaml,
        "literature": LITERATURE,
        "artifact_anomalies": ANOMALIES,
    }
    with open(os.path.join(HERE, "audit.json"), "w", encoding="utf-8") as f:
        json.dump(audit, f, indent=1, sort_keys=True, ensure_ascii=False)
    return audit


def esc(s):
    return s.replace("|", "\\|").replace("\n", " ")


def lst(v):
    if isinstance(v, (list, tuple)):
        return ", ".join(str(x) for x in v)
    return str(v)


def trunc(s, n=200):
    s = esc(s)
    return s if len(s) <= n else s[:n] + " …"


def table(claims):
    out = ["| id | lines | item text (verbatim, truncated at 200 chars) | verdict | evidence |",
           "|---|---|---|---|---|"]
    for c in claims:
        out.append(f"| {c['id']} | L{c['lines']} | {trunc(c['quote'])} | **{c['verdict']}** | "
                   f"{esc(c['evidence'])} |")
    return "\n".join(out)


def main():
    audit = build()
    s = audit["summary"]
    k68 = [c for c in audit["claims"] if c["item"] == Q68]
    k69 = [c for c in audit["claims"] if c["item"] == Q69]
    r = audit["recomputations"]
    b = r["(b)_hemisystems"]
    d = r["(c)_doily"]
    q = r["(d)_q5"]
    gi = r["(e)_graph"]
    ic = audit["internal_consistency"]
    md = []
    md.append("# Independent consistency audit of K1468 and K1469 against their artifacts\n")
    md.append(f"Date: 2026-12-01. Audit directory: `{OWN}`.\n")
    md.append("""This audit ran no git command and modified or deleted no existing file; every file it
created lives under `research/experiments/w33-hemisystem-20261201/independent_audit/`.

Method: both items were read in full; every numeric claim, including table rows, relation notes
and artifact notes, was extracted and classified against the recorded artifacts and against a
from-scratch rebuild of the boards. All quotations are extracted from the item files by line
number, so they are verbatim by construction. The boards, ladder, hemisystem census, doily ladder
and the W(3,5) check were recomputed independently in this directory.
""")
    md.append("## 0. Verdict at a glance\n")
    md.append(f"""| quantity | value |
|---|---|
| numeric claims checked | **{s['claims_checked']}** (K1468: {len(k68)}, K1469: {len(k69)}) |
| MATCH | **{s['match']}** |
| MISMATCH | **{s['mismatch']}** |
| UNVERIFIABLE | **{s['unverifiable']}** |
| internal consistency (ceiling = 10s / 5s, attained = (K == ceiling), count sums, spectrum degree 1+5+8+6, 432·60, 432·120, 20·2 = 10·4) | **PASS** |
| YAML / schema | **K1468 PASS, K1469 PASS** |
| literature marking | **K1468 partial** (2 problem statements, 1 partial); **K1469 PASS** |
""")
    md.append("## 1. Audited revisions\n")
    md.append("| item | lines | bytes | sha256 | last write |\n|---|---|---|---|---|")
    for v in VERSIONS:
        md.append(f"| `{v['item']}` | {v['lines']} | {v['bytes']} | `{v['sha256']}` | {v['mtime']} |")
    md.append("""
**Note.** K1469 was revised while this audit was running: the file had 107 lines when the audit
started and 129 lines from 02:54 local time (a "prior work" section and several symmetry claims
were added; the four-cycle sentence did not change). Every K1469 quote and verdict below refers to
the 129-line revision pinned above. K1468 was not modified during the audit.
""")
    md.append("## 2. Mismatches (exact item text)\n")
    for m in MISMATCHES:
        md.append(f"### {m['id']} — {m['claim']} — `{m['item']}` line {m['lines']}\n")
        md.append("```text\n" + m["quote"] + "\n```\n")
        md.append(f"- claimed: {m['claimed']}")
        md.append(f"- correctly computed: {m['found']}")
        md.append(f"- how it was computed: {m['method']}")
        md.append(f"- recorded in: `{m['recorded']}`")
        md.append(f"- severity: {m['severity']}")
        md.append(f"- suggested fix: {m['fix']}\n")
    md.append("## 3. Unverifiable claims (exact item text)\n")
    for u in UNVERIFIABLE:
        md.append(f"### {u['id']} — {u['claim']} — `{u['item']}` line {u['lines']}\n")
        md.append("```text\n" + u["quote"] + "\n```\n")
        md.append(f"- why unverifiable here: {u['why']}")
        md.append(f"- part that is checked: {u['checked_part']}\n")
    md.append("## 4. Claim table — K1468 (ceiling lemma and ladder)\n")
    md.append(table(k68))
    md.append("\n## 5. Claim table — K1469 (432 hemisystems)\n")
    md.append(table(k69))
    md.append("\n## 6. Internal-consistency checks\n")
    md.append(f"""| check | result |
|---|---|
| every `w33_ladder.json` row has `ceiling = 10·s` | {'PASS' if ic['ladder_ceiling_10s_w33'] else 'FAIL'} |
| every `doily_ladder.json` row has `ceiling = 5·s` | {'PASS' if ic['ladder_ceiling_5s_doily'] else 'FAIL'} |
| `attained` equals `(K == ceiling)` in both ladders | {'PASS' if all(ic['attained_equals_K_eq_ceiling'].values()) else 'FAIL'} |
| artifact ladder K equals own recomputation 0, 7, 20, 29, 40 | {'PASS' if ic['ladder_K_equals_my_recomputation'] else 'FAIL'} |
| `ceiling_defect + K = ceiling` in `independent_ladder` | {'PASS' if ic['defect_plus_K_eq_ceiling'] else 'FAIL'} |
| pairwise-intersection histogram sums to C(432,2) | {ic['histogram_sum']} = {ic['C432_2']} {'PASS' if ic['histogram_sums_to_C432_2'] else 'FAIL'} |
| spectrum multiplicities 1+5+8+6 | {ic['spectrum_degree']} {'PASS' if ic['spectrum_degree'] == 20 else 'FAIL'} |
| 432 · 60 = 25,920 | {ic['432_times_60']} {'PASS' if ic['432_times_60'] == 25920 else 'FAIL'} |
| 432 · 120 = 51,840 | {ic['432_times_120']} {'PASS' if ic['432_times_120'] == 51840 else 'FAIL'} |
| orbit · stabiliser | {ic['orbit_stabiliser_product']} = 432 · 60 |
| every point in exactly 2 of the 10 non-isotropic 2-spaces: 20·2 = 10·4 | {ic['point_incidences']['lhs']} = {ic['point_incidences']['rhs']} (per-point values {ic['point_incidences']['per_point_values']}, {ic['point_incidences']['blocks_per_hemisystem']} blocks of {ic['point_incidences']['block_size']} points) |
| ceiling defects of the W(3,3) ladder | {ic['ceiling_defects']} = (10-7, 30-29) |
| extremal counts 1, 2,880, 432, 360, 1 | {ic['extremal_counts']} |
""")
    md.append("""
## 7. Independent recomputations

Boards were rebuilt from the definition alone: points are the 1-dimensional subspaces of `F_q^4`
(normalised, sorted), lines are the totally isotropic 2-spaces of
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`. The rebuilt W(3,3) point list and line list are **identical**
to `independent_structure/result.json` (`board.point_labels`, `board.lines`), and the recorded 432
solution lists are identical to the 432 sets found here.

### (a) Ladder K(0..4) = 0, 7, 20, 29, 40
""")
    ta = r["(a)_tau_consistency"]
    md.append(f"""- Board: {r['(a)_board']['points']} points, {r['(a)_board']['lines']} lines,
  line size {lst(r['(a)_board']['line_size_distinct'])},
  {lst(r['(a)_board']['lines_per_point_distinct'])} lines per point,
  {r['(a)_board']['collinear_pairs']} collinear pairs, at most
  {r['(a)_board']['max_lines_per_point_pair']} line per point pair, point graph
  srg(40,12,{lst(r['(a)_board']['srg_lambda_set'])},{lst(r['(a)_board']['srg_mu_set'])}).
- s=1: own enumeration of all maximal cliques of the non-collinearity graph gives
  {r['(a)_max_partial_ovoids']['total']} maximal partial ovoids with size distribution
  {r['(a)_max_partial_ovoids']['by_size']}; hence **K(1) = 7** with 2,880 extremal sets. The
  recorded spectrum (`maximal_by_size = {{"4": 90, "7": 2880}}`) is consistent with this.
- s=2: own exhaustive exact-2 search (unit propagation on the 40 line constraints) gives
  **{b['count']} solutions**, all of size {lst(b['sizes'])}, each meeting every line in exactly 2.
- s=3: 40 - 11 = 29. tau >= 11 is forced by K(1) = 7 (a 10-point blocking set would need
  10*4 = 40 distinct line incidences, i.e. a 10-point ovoid of pairwise non-collinear points,
  which does not exist); tau <= 11 by the explicit `C(P,U)` family. This audit rebuilt all
  40 * 9 = {ta['C_P_U_construction']['num_pairs']} of those sets, found
  {ta['C_P_U_construction']['distinct_sets']} distinct sets, all of size
  {lst(ta['C_P_U_construction']['sizes'])}, all blocking every line, all with line-free complement.
  The recorded 29-point witness is line-free and its 11-point complement blocks all lines
  ({ta['witness_s3_complement_blocks']}); the recorded 7-point witness is a partial ovoid.
- exact-t: t=1 -> {r['(a)_exact_t']['t=1']['count']}, t=2 -> {r['(a)_exact_t']['t=2']['count']},
  t=3 -> {r['(a)_exact_t']['t=3']['count']}.

### (b) 432 hemisystems, each meeting every line in exactly 2 points
""")
    md.append(f"""- {b['count']} distinct 20-point sets, `every_line_exactly_2 = {b['every_line_exactly_2']}`.
- own pairwise-intersection histogram: `{b['histogram']}`; sum {sum(b['histogram'].values())}.
- complement closed: {G['complement_closed']}, {b['complement_pairs']} complementary pairs.
- all 432 share the same induced invariants: {b['identical_induced_invariants_over_all_432']};
  degree 4 everywhere {b['degree4']}; 40 edges {b['edges40']}.
- own transvection closure has order {b['group_order']}; orbit {b['group_orbit']['orbit_size']},
  stabiliser {b['group_orbit']['stabiliser_order']}, orbit equals the whole 432-set
  {b['group_orbit']['orbit_equals_all_432']}.
- pair census: {b['collinear_pair_counts']} per collinear pair (240 pairs),
  {b['noncollinear_pair_counts']} per non-collinear pair (540 pairs).
- point census: {r['(g)_extra']['per_point_hemisystem_counts']['distinct_values']} per point;
  block census: {r['(g)_extra']['per_nonisotropic_block_counts']['distinct_values']} per
  non-isotropic 2-space.
- Sp(4,3)-level stabiliser: order {r['(h)_sl25']['sp_stabiliser_order']}, contains -I
  {r['(h)_sl25']['contains_minus_identity']}, perfect {r['(h)_sl25']['perfect']}, centre
  {r['(h)_sl25']['centre_order']}, element-order profile
  `{r['(h)_sl25']['element_order_profile']}` = SL(2,5).

### (c) Doily ladder 0, 5, 10, 15 with 6 ovoids and 6 complements (full 2^15 enumeration)
""")
    md.append(f"""- Board: {d['facts']['points']} points, {d['facts']['lines']} lines, line size
  {lst(d['facts']['line_sizes'])}, {d['facts']['lines_per_point'][0]} lines per point, collinear iff
  the two pairs are disjoint {d['facts']['collinear_iff_disjoint']}.
- All 32,768 subsets enumerated: K = {[d['ladder'][k]['K'] for k in '0123']}, ceilings
  {[d['ladder'][k]['ceiling'] for k in '0123']}, attained
  {[d['ladder'][k]['attained'] for k in '0123']}, extremal counts
  {[d['ladder'][k]['count_attaining_K'] for k in '0123']}, "every line exactly s" counts
  {[d['ladder'][k]['count_every_line_exactly_s'] for k in '0123']}.
- {d['ovoids']['count']} ovoids with every line exactly 1, and {d['ovoids']['complements']}
  complements with every line exactly 2.
- Safe-set totals {[sum(d['ladder'][k]['safe_histogram'].values()) for k in '0123']}, matching
  `independent_doily` (1 / 192 / 7945 / 32768).

### (d) W(3,5): the recorded 78-point set meets all 156 lines in exactly 3 points
""")
    md.append(f"""- Own board: {q['board']['points']} points, {q['board']['lines']} lines, line size
  {lst(q['board']['line_size_distinct'])}, {lst(q['board']['lines_per_point_distinct'])} lines per point,
  {q['board']['collinear_pairs']} collinear pairs of {q['board']['point_pairs_total']}, point
  graph srg(156,30,{lst(q['board']['srg_lambda_set'])},{lst(q['board']['srg_mu_set'])}).
- The 78 indices in `independent_q5/result.json` are distinct and in range; own intersection
  histogram `{q['check']['line_intersection_histogram']}` over {q['check']['num_lines']} lines,
  i.e. **every line exactly 3**; the complement also meets every line in exactly 3.
- Arithmetic: s = (q+1)/2 = 3 and (q+1)(q^2+1)/2 = 78 = 156/2.

### (e) Induced collinearity graph
""")
    md.append(f"""`{gi['vertices']}` vertices, degree sequence all 4, `{gi['edges']}` edges,
`{gi['triangles']}` triangles, girth `{gi['girth']}`, diameter `{gi['diameter']}`, connected
`{gi['connected']}`, four-cycles `{gi['four_cycles_bruteforce']}` (trace formula
`{gi['four_cycles_trace_formula']}`, closed 4-walks `{gi['closed_4_walks']}`), edge common
neighbours `{gi['edge_common_neighbours']}`, non-edge common neighbours
`{gi['nonedge_common_neighbours']}`. Perp: `|S ∩ p^perp| = {r['(f)_perp']['p_in_S']}` for p in S
and `{r['(f)_perp']['p_not_in_S']}` for p not in S over all 432, `S^perp =
{r['(f)_perp']['S_perp_as_point_set']}`, span dimension {r['(f)_perp']['span_dim_over_F3']}.

## 8. YAML / schema verdicts

""")
    y = audit["yaml"]
    md.append(f"""| field | K1468 | K1469 |
|---|---|---|
| front matter parses (duplicate keys rejected) | {y['K1468']['front_matter_parses']} | {y['K1469']['front_matter_parses']} |
| required fields id,title,kind,status,topics,aliases,relations,artifacts | all present | all present |
| kind / status legality | `{y['K1468']['kind']}` / `{y['K1468']['status']}` — legal | `{y['K1469']['kind']}` / `{y['K1469']['status']}` — legal |
| topics in VOCABULARY.yaml | {y['K1468']['topics']} | {y['K1469']['topics']} |
| artifacts (count; roles; paths exist) | {y['K1468']['artifact_count']}; data, solver, certificate; all exist | {y['K1469']['artifact_count']}; data, solver, verifier; all exist |
| relations (count; types; targets exist) | {y['K1468']['relation_count']}; depends_on, related; {y['K1468']['relation_targets']} | {y['K1469']['relation_count']}; depends_on, related; {y['K1469']['relation_targets']} |
| unquoted colon-space / tabs / trailing blanks | none | none |
| repository checker | no error, no warning | no error, no warning |
| errors | {y['K1468']['errors'] or 'none'} | {y['K1469']['errors'] or 'none'} |
| warnings | {y['K1468']['warnings'] or 'none'} | {y['K1469']['warnings'] or 'none'} |
""")
    md.append("""Relation targets resolve: K1365 `K1365-blocking-duality.md`, K1463
`K1463-w33-s1-partial-ovoid-spectrum.md`, K1465 `K1465-w33-blocking-number-eleven.md`, K1468
`K1468-gq-kyouen-ceiling-ladder.md`, K1469 `K1469-w33-hemisystem-census.md`. Their content matches
the notes: K1463 records the s=1 spectrum with maximum 7; K1465 records blocking number 11, 360
minimum blocking sets and maximum line-free size 29; K1365 proves
`|S ∩ L| <= s  <=>  |C ∩ L| >= l - s`, so with l = 4, s = 3 the ordinary blocking case is exactly
`s = L-1`.

**External caveat.** A second, pre-existing file also declares `id: K1468`
(`research/knowledge/items/K1468-conic-trace-hexagon-classification.md`, a different topic). Its
front matter does not parse (unquoted colon-space) and it uses the illegal artifact role `output`,
so the repository checker drops it; K1469's `depends_on: K1468` therefore resolves uniquely today.
AGENTS.md treats in-progress K numbers as provisional and requires renumbering before merge.

## 9. Literature attribution (check 6)

""")
    for li in LITERATURE:
        md.append(f"- **{li['id']}** ({li['status']}) `{li['item']}` L{li['lines']}: "
                  f"{esc(li['comment'])}\n  > {esc(li['quote'][:220])}\n")
    md.append("""
Summary: the *term* `hemisystem` is marked as literature in K1468 L64, and existence of
hemisystems is marked as literature in K1468 L121. The general even/odd law (K1468 L99-101) and
non-existence of ovoids for odd q (K1468 L109-110) are stated as the item's own conclusions
without a literature marker although they are theorem level and exceed the computed range; that is
the remaining attribution defect. Neither item claims Cossidente-Penttila, so nothing is
mis-attributed to it. The current K1469 revision explicitly places the result in the literature
(L42-48) with the CCE-M 2008 citation and marks the S5 statement as the paper's (L97), so its
literature attribution passes.

## 10. Artifact-level anomalies (informational, outside the two items)

""")
    for a in ANOMALIES:
        md.append(f"- **{a['id']}** `{a['path']}` `{a['key']}`: recorded {a['recorded']}; "
                  f"recomputed/actual {a['recomputed']}. {esc(a['note'])}\n")
    md.append("""
## 11. What was not verified

- q >= 6 ceilings: no computation of K(s) exists here for larger boards, and the general
  even/odd law is theorem level (U1, U2).
- Non-existence of ovoids in W(3,5) (U3): no search for a 26-point ovoid was run.
- The three-method provenance at K1469 L123-124 was read from `independent_structure/result.json`
  (`dfs_nodes = 2655`, `independent_counts`, all 432) and the DFS route was replicated here; the
  GF(2)-kernel brute force and the rational-affine enumeration were not re-implemented, but the
  underlying arithmetic was recomputed independently: rank_Q = rank_GF(2) = 25, nullity 15,
  2^15 = 32768.
- Completeness of the 360 minimum blocking sets (that the `C(P,U)` family is *all* of them) rests
  on `independent_ladder`'s exhaustive search (`min_blocking_search_nodes = 132797`); this audit
  re-derived tau = 11 rigorously from K(1) = 7 plus the explicit family, which fixes K(3) = 29 but
  does not enumerate the 360 sets.
- The A5 <-> "20 elements of order 3" identification at K1469 L99-100 was checked through the
  orbit type (1,1,3,3,3,3,3,3, which is the conjugation action fixing x and x^-1) and the fact
  that all order-3 subgroups of A5 are conjugate; no explicit isomorphism was rebuilt.
- No git command was run at any point.

## 12. Files in this directory

| file | content |
|---|---|
| `AUDIT.md` | this report |
| `audit.json` | machine-readable audit: every claim with verbatim text, mismatches, unverifiable claims, internal checks, recomputations, YAML verdicts, literature findings |
| `verify_w33.py` | board construction, ladder, exact-t enumeration |
| `verify_w33_output.json` | its output |
| `verify_graph.py` | induced-graph invariants, 4-cycle census, complement pairing |
| `verify_graph_output.json` | its output |
| `verify_group.py` | transvection closure, orbit/stabiliser, element-order profiles |
| `verify_group_output.json` | its output |
| `verify_sl25.py` | explicit matrix lifts, Sp(4,3)-level stabiliser, SL(2,5) test |
| `verify_sl25_output.json` | its output |
| `verify_doily_q5.py` | full 2^15 doily ladder, W(3,5) board and 78-set check |
| `verify_doily_q5_output.json` | its output |
| `verify_extra.py` | per-point and per-block censuses, double-count identity, Grundy totals |
| `verify_extra_output.json` | its output |
| `audit_checks.py` | artifact cross-checks, witnesses, C(P,U) construction, YAML validation |
| `audit_raw.json` | its output |
| `make_report.py` | builds `AUDIT.md` and `audit.json` (quotes extracted by line number) |

Reproduce:

```pwsh
cd research/experiments/w33-hemisystem-20261201/independent_audit
python verify_w33.py
python verify_graph.py
python verify_group.py
python verify_sl25.py
python verify_doily_q5.py
python verify_extra.py
python audit_checks.py
python make_report.py
```
""")
    with open(os.path.join(HERE, "AUDIT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("wrote AUDIT.md ({} bytes) and audit.json".format(
        os.path.getsize(os.path.join(HERE, "AUDIT.md"))))
    print("claims", s["claims_checked"], "match", s["match"], "mismatch", s["mismatch"],
          "unverifiable", s["unverifiable"])


if __name__ == "__main__":
    main()
