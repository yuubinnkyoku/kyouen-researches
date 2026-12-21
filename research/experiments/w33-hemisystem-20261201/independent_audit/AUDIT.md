# Independent consistency audit of K1468 and K1469 against their artifacts

Date: 2026-12-01. Audit directory: `research/experiments/w33-hemisystem-20261201/independent_audit/`.

This audit ran no git command and modified or deleted no existing file; every file it
created lives under `research/experiments/w33-hemisystem-20261201/independent_audit/`.

Method: both items were read in full; every numeric claim, including table rows, relation notes
and artifact notes, was extracted and classified against the recorded artifacts and against a
from-scratch rebuild of the boards. All quotations are extracted from the item files by line
number, so they are verbatim by construction. The boards, ladder, hemisystem census, doily ladder
and the W(3,5) check were recomputed independently in this directory.

## 0. Verdict at a glance

| quantity | value |
|---|---|
| numeric claims checked | **116** (K1468: 57, K1469: 59) |
| MATCH | **111** |
| MISMATCH | **2** |
| UNVERIFIABLE | **3** |
| internal consistency (ceiling = 10s / 5s, attained = (K == ceiling), count sums, spectrum degree 1+5+8+6, 432·60, 432·120, 20·2 = 10·4) | **PASS** |
| YAML / schema | **K1468 PASS, K1469 PASS** |
| literature marking | **K1468 partial** (2 problem statements, 1 partial); **K1469 PASS** |

## 1. Audited revisions

| item | lines | bytes | sha256 | last write |
|---|---|---|---|---|
| `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` | 124 | 7463 | `d1c4794f478050b5a6d821c34b702e093dae338627e17676259ef1edf9676c60` | 2026-12-01 02:38:25 +09:00 |
| `research/knowledge/items/K1469-w33-hemisystem-census.md` | 129 | 8851 | `6a37fbb500de337865ec255c8b2d7aaf6dcdca739bcaf870be09b1092aca22` | 2026-12-01 02:54:12 +09:00 |

**Note.** K1469 was revised while this audit was running: the file had 107 lines when the audit
started and 129 lines from 02:54 local time (a "prior work" section and several symmetry claims
were added; the four-cycle sentence did not change). Every K1469 quote and verdict below refers to
the 129-line revision pinned above. K1468 was not modified during the audit.

## 2. Mismatches (exact item text)

### M1 — K1469-47 — `research/knowledge/items/K1469-w33-hemisystem-census.md` line 113

```text
4 閉路は 30 個。固有多項式は `(λ−4)(λ−2)^5(λ+1)^8(λ²+2λ−4)^3`、
```

- claimed: the induced collinearity graph on S has 30 four-cycles
- correctly computed: 15
- how it was computed: two independent computations: (i) enumeration of all 4-subsets of the 20 vertices whose induced subgraph has degree 2 at every vertex; (ii) the exact trace formula tr(A^4) = 8*C4 + 2m + sum_v d(v)(d(v)-1) + sum_{uv in E}(d(u)+d(v)-2) with tr(A^4) = 680, m = 40, all d = 4 -> 8*C4 = 680 - 80 - 240 - 240 = 120 -> C4 = 15.
- recorded in: `research/experiments/w33-hemisystem-20261201/independent_structure/structure_extra.json -> induced_collinearity_graph_on_S.four_cycles = 30`
- severity: factual error (the item copies the recorded value; the artifact value is wrong)
- suggested fix: replace 30 by 15 in both the item and structure_extra.json, or state the counting convention if 30 is intended as twice the number of 4-cycles (there are 30 non-edges with exactly two common neighbours, and 30 = 2 * 15).

### M2 — K1468-49 — `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` line 120

```text
- 天井の達成・不達成の判定は `q = 2, 3` の全数計算に基づく。`q >= 5` は未計算
```

- claimed: q >= 5 is uncomputed
- correctly computed: q = 5 is computed in the same item: a 78-point set with exactly 3 points on all 156 lines, independently re-verified here (156/156 lines, size 78).
- how it was computed: rebuilt W(3,5) from the definition (156 points, 156 totally isotropic 2-spaces, 6 points per line), read the 78 indices from independent_q5/result.json and counted |S cap L| on all 156 lines: histogram {3: 156}; the complement also meets every line in exactly 3 points.
- recorded in: `research/experiments/w33-hemisystem-20261201/independent_q5/result.json -> found=true, size=78, verification.all_lines_have_3=true`
- severity: internal contradiction (stale limitation sentence)
- suggested fix: rewrite the limitation as 'exhaustive attainment judgements are q = 2, 3; for q = 5 only the middle ceiling is settled (by the explicit 78-point set); q >= 7 is uncomputed'.

## 3. Unverifiable claims (exact item text)

### U1 — K1468-36 — `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` line 99

```text
**まとめ**: 一般四角形上の Kyouen では、`q` の偶奇が「どの天井が達成されるか」を決める。
```

- why unverifiable here: a statement about every q; only q = 2, 3, 5 were examined here
- part that is checked: q=2 both ends; q=3 middle; q=5 middle

### U2 — K1468-37 — `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` line 100

```text
偶数 `q` は両端（ovoid とその補集合）、奇数 `q` は中間（ヘミシステム）が達成される。
```

- why unverifiable here: the general even/odd law is neither proved in the item nor computed for q >= 6
- part that is checked: q=2 and q=3 fully; q=5 middle only

### U3 — K1468-44 — `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` line 109-110

```text
よって `q=5` でも中間の天井は達成される。両端（`s=1` の ovoid 26 点、`s=5` のその補集合）は 奇数の `q` では存在しないので、やはり中間だけが達成される。
```

- why unverifiable here: non-existence of ovoids of W(3,q) for odd q is a theorem; the repo contains no computation excluding a 26-point ovoid in W(3,5)
- part that is checked: the sizes q^2+1 = 26 and 5*26 = 130

## 4. Claim table — K1468 (ceiling lemma and ladder)

| id | lines | item text (verbatim, truncated at 200 chars) | verdict | evidence |
|---|---|---|---|---|
| K1468-01 | L3 | title: "GQ 上の Kyouen 天井補題と W(3,3) の K(s) ラダー 0, 7, 20, 29, 40 — q の偶奇が達成される天井を決める" | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/ladder_recomputed ; research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/ladder |
| K1468-02 | L43 | scope: 一般四角形 GQ(q,q) 上の Kyouen ゲーム（安全条件 \|S ∩ L\| <= s）の最大安全サイズ K(s) の天井と達成条件、および W(3,3)（q=3、40 点 40 直線）と doily（q=2、15 点 15 直線）の完全なラダー。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/board_w33 ; research/experiments/w33-hemisystem-20261201/independent_structure/result.json#/board |
| K1468-03 | L43 | scope: 一般四角形 GQ(q,q) 上の Kyouen ゲーム（安全条件 \|S ∩ L\| <= s）の最大安全サイズ K(s) の天井と達成条件、および W(3,3)（q=3、40 点 40 直線）と doily（q=2、15 点 15 直線）の完全なラダー。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/facts ; research/experiments/w33-hemisystem-20261201/independent_doily/result.json#/board |
| K1468-04 | L44 | evidence: 各点は q+1 本の直線上にあり全直線数は (q+1)(q²+1) なので、incidence の二重数え上げから (q+1)\|S\| = Σ_L \|S ∩ L\| <= s(q+1)(q²+1)、すなわち \|S\| <= s(q²+1)。等号は全直線がちょうど s 点を含む場合に限る。W(3,3) では天井は 10s で、K(0)=0、K(1)=7（天井 10、不達成） … | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/board/ceiling_formula ; research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/w33_ladder_rows |
| K1468-05 | L44 | evidence: 各点は q+1 本の直線上にあり全直線数は (q+1)(q²+1) なので、incidence の二重数え上げから (q+1)\|S\| = Σ_L \|S ∩ L\| <= s(q+1)(q²+1)、すなわち \|S\| <= s(q²+1)。等号は全直線がちょうど s 点を含む場合に限る。W(3,3) では天井は 10s で、K(0)=0、K(1)=7（天井 10、不達成） … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/ladder_recomputed |
| K1468-06 | L44 | evidence: 各点は q+1 本の直線上にあり全直線数は (q+1)(q²+1) なので、incidence の二重数え上げから (q+1)\|S\| = Σ_L \|S ∩ L\| <= s(q+1)(q²+1)、すなわち \|S\| <= s(q²+1)。等号は全直線がちょうど s 点を含む場合に限る。W(3,3) では天井は 10s で、K(0)=0、K(1)=7（天井 10、不達成） … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s1_maximal_partial_ovoids ; research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json#/maximal_by_size |
| K1468-07 | L44 | evidence: 各点は q+1 本の直線上にあり全直線数は (q+1)(q²+1) なので、incidence の二重数え上げから (q+1)\|S\| = Σ_L \|S ∩ L\| <= s(q+1)(q²+1)、すなわち \|S\| <= s(q²+1)。等号は全直線がちょうど s 点を含む場合に限る。W(3,3) では天井は 10s で、K(0)=0、K(1)=7（天井 10、不達成） … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s2_exact_t2 ; research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t/2/count |
| K1468-08 | L44 | evidence: 各点は q+1 本の直線上にあり全直線数は (q+1)(q²+1) なので、incidence の二重数え上げから (q+1)\|S\| = Σ_L \|S ∩ L\| <= s(q+1)(q²+1)、すなわち \|S\| <= s(q²+1)。等号は全直線がちょうど s 点を含む場合に限る。W(3,3) では天井は 10s で、K(0)=0、K(1)=7（天井 10、不達成） … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/blocking ; research/experiments/w33-blocking-20261201/output/w33_blocking_family.json#/K |
| K1468-09 | L44 | evidence: 各点は q+1 本の直線上にあり全直線数は (q+1)(q²+1) なので、incidence の二重数え上げから (q+1)\|S\| = Σ_L \|S ∩ L\| <= s(q+1)(q²+1)、すなわち \|S\| <= s(q²+1)。等号は全直線がちょうど s 点を含む場合に限る。W(3,3) では天井は 10s で、K(0)=0、K(1)=7（天井 10、不達成） … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/ladder_recomputed |
| K1468-10 | L44 | evidence: 各点は q+1 本の直線上にあり全直線数は (q+1)(q²+1) なので、incidence の二重数え上げから (q+1)\|S\| = Σ_L \|S ∩ L\| <= s(q+1)(q²+1)、すなわち \|S\| <= s(q²+1)。等号は全直線がちょうど s 点を含む場合に限る。W(3,3) では天井は 10s で、K(0)=0、K(1)=7（天井 10、不達成） … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s1_exact_t1,/s3_exact_t3,/s2_exact_t2 ; research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t |
| K1468-11 | L44 | evidence: 各点は q+1 本の直線上にあり全直線数は (q+1)(q²+1) なので、incidence の二重数え上げから (q+1)\|S\| = Σ_L \|S ∩ L\| <= s(q+1)(q²+1)、すなわち \|S\| <= s(q²+1)。等号は全直線がちょうど s 点を含む場合に限る。W(3,3) では天井は 10s で、K(0)=0、K(1)=7（天井 10、不達成） … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ladder,/ovoids ; research/experiments/w33-hemisystem-20261201/output/doily_ladder.json#/ladder |
| K1468-12 | L51 | `GQ(q,q)`（点 `(q+1)(q²+1)` 個、直線 `(q+1)(q²+1)` 本、各直線 `q+1` 点、各点 `q+1` 直線）を | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/board_w33 ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/board_w35 |
| K1468-13 | L55 | (q+1)·\|S\| = Σ_L \|S ∩ L\| <= s · (q+1)(q²+1)   ⟹   \|S\| <= s(q²+1) | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_extra_output.json#/double_count_identity |
| K1468-14 | L58-59 | が従う。**等号は、すべての直線がちょうど `s` 点を含むときに限る**（各直線の寄与が 上限 `s` に達する必要があるため）。天井は `s(q²+1)`。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_ladder/result.json#/count_attaining,/count_exact_s ; research/experiments/w33-hemisystem-20261201/independent_doily/result.json#/ladder |
| K1468-15 | L61 | - `s = 1` の等号は ovoid（`q²+1` 点、各直線と 1 点で交わる）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ovoids |
| K1468-16 | L62 | - `s = q` の等号は ovoid の補集合（各直線と `q` 点で交わる）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ovoids |
| K1468-17 | L63 | - `q` が奇数で `s = (q+1)/2` のとき、天井は `(q+1)(q²+1)/2 = \|P\|/2`、つまり点の半数。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/q5_arithmetic |
| K1468-18 | L66 | 偶数の `q` では `(q+1)/2` が整数にならないので、中間の天井は存在しない。 | **MATCH** | arithmetic (q=2: 1.5) |
| K1468-19 | L68 | ## W(3,3) のラダー（q=3、天井 10s） | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/board |
| K1468-20 | L72 | \| 0 \| 0 \| 0 \| ✓ \| 1 \| 空集合 \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/ladder/0 ; research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/w33_ladder_rows/0 |
| K1468-21 | L73 | \| 1 \| 10 \| **7** \| ✗ \| 2,880 \| 極大 partial ovoid \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/ladder/1 ; research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json#/maximal_by_size |
| K1468-22 | L74 | \| 2 \| 20 \| **20** \| ✓ \| **432** \| ヘミシステム（各直線ちょうど 2 点） \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/ladder/2 ; research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t/2/count |
| K1468-23 | L75 | \| 3 \| 30 \| **29** \| ✗ \| 360 \| 最小ブロッキング集合（11 点）の補集合 \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/ladder/3 ; research/experiments/w33-blocking-20261201/output/w33_blocking_family.json#/count_minimum ; research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/blocking_construction |
| K1468-24 | L76 | \| 4 \| 40 \| 40 \| ✓ \| 1 \| 全点集合 \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/ladder/4 |
| K1468-25 | L78 | - `s=2` だけが非自明に天井を達成する。`K(2) = 20 = 40/2`。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/ladder_recomputed |
| K1468-26 | L79 | - `s=1` の不足 3 と `s=3` の不足 1 は**どちらも「サイズ 10 の ovoid が無い」ことに帰着**する。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_ladder/result.json#/ceiling_defect ; research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/compare_independent |
| K1468-27 | L80-82 | `s=1` の天井達成には ovoid そのものが必要で、`s=3` の天井達成には   「各直線とちょうど 3 点で交わる 30 点」が必要だが、その補集合は各直線と 1 点で交わる   10 点、すなわち ovoid になる。ovoid が存在しないため両方失敗する。 | **MATCH** | elementary: 1 + 3 = 4 points on every line |
| K1468-28 | L84 | `t=1` が **0 解**、`t=2` が **432 解**、`t=3` が **0 解**。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s1_exact_t1,/s2_exact_t2,/s3_exact_t3 |
| K1468-29 | L89 | \| s \| 天井 5s \| K(s) \| 達成 \| 極値の個数 \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/doily_ladder.json#/ladder ; research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/doily_ladder_rows |
| K1468-30 | L91 | \| 0 \| 0 \| 0 \| ✓ \| 1 \| | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ladder/0 |
| K1468-31 | L92 | \| 1 \| 5 \| 5 \| ✓ \| 6（ovoid） \| | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ladder/1,/ovoids |
| K1468-32 | L93 | \| 2 \| 10 \| 10 \| ✓ \| 6（ovoid の補集合） \| | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ladder/2,/ovoids |
| K1468-33 | L94 | \| 3 \| 15 \| 15 \| ✓ \| 1 \| | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ladder/3 |
| K1468-34 | L96 | 偶数の `q` では ovoid（`q²+1 = 5` 点）が存在するので**両端の天井が達成**される。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ovoids |
| K1468-35 | L97 | 中間の天井は `(q+1)/2 = 1.5` で定義されない。 | **MATCH** | arithmetic |
| K1468-36 | L99 | **まとめ**: 一般四角形上の Kyouen では、`q` の偶奇が「どの天井が達成されるか」を決める。 | **UNVERIFIABLE** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json |
| K1468-37 | L100 | 偶数 `q` は両端（ovoid とその補集合）、奇数 `q` は中間（ヘミシステム）が達成される。 | **UNVERIFIABLE** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json |
| K1468-38 | L101 | `q = 3` では両端が 3 と 1 だけ不足し、中間がちょうど達成される。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_ladder/result.json#/ceiling_defect |
| K1468-39 | L105 | `W(3,5)`（156 点、156 直線、各直線 6 点）では中間の天井は | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/board_w35 ; research/experiments/w33-hemisystem-20261201/independent_q5/result.json#/board |
| K1468-40 | L106 | `s = (q+1)/2 = 3`、天井は `(q+1)(q²+1)/2 = 78 = 156/2`。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/q5_arithmetic |
| K1468-41 | L107 | MILP（156 変数・156 等式 `A x = 3`）で 78 点の集合を構成し、 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_q5/result.json#/method,/size |
| K1468-42 | L108 | 全 156 直線とちょうど 3 点で交わることを直接確認した（`independent_q5/result.json`）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/q5_check ; research/experiments/w33-hemisystem-20261201/independent_q5/result.json#/verification |
| K1468-43 | L109 | よって `q=5` でも中間の天井は達成される。両端（`s=1` の ovoid 26 点、`s=5` のその補集合）は | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/q5_arithmetic |
| K1468-44 | L109-110 | よって `q=5` でも中間の天井は達成される。両端（`s=1` の ovoid 26 点、`s=5` のその補集合）は 奇数の `q` では存在しないので、やはり中間だけが達成される。 | **UNVERIFIABLE** | no ovoid search for q >= 5 in the repo; theorem level |
| K1468-45 | L114 | \| 2 \| 15 \| （1.5、定義されず） \| — \| — \| 両端 5, 10 が達成 \| | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily/ladder |
| K1468-46 | L115 | \| 3 \| 40 \| 2 \| 20 \| ✓ 432 個 \| 本項・K1469 \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t/2/count |
| K1468-47 | L116 | \| 5 \| 156 \| 3 \| 78 \| ✓ 構成 \| `independent_q5` \| | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/q5_check |
| K1468-48 | L120 | - 天井の達成・不達成の判定は `q = 2, 3` の全数計算に基づく。`q >= 5` は未計算 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/doily ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json |
| K1468-49 | L120 | - 天井の達成・不達成の判定は `q = 2, 3` の全数計算に基づく。`q >= 5` は未計算 | **MISMATCH** | research/experiments/w33-hemisystem-20261201/independent_q5/result.json#/found,/size ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_doily_q5_output.json#/q5_check |
| K1468-50 | L123-124 | - `s=1` と `s=3` の不足が「ovoid の非存在」に帰着するのは `q=3` 固有の議論ではなく、   一般の `q` でも同じ形になる（`s=q` の天井達成は ovoid の存在と同値）。 | **MATCH** | elementary: the complement of a q-per-line set has 1 point per line |
| K1468-51 | L14 | note: 補集合双対性（s = L−1 の極大安全集合と極小ブロッキング集合） | **MATCH** | K1365: \|S cap L\| <= s <=> \|C cap L\| >= l-s; l=4 -> s=3 -> ordinary blocking |
| K1468-52 | L17 | note: W(3,3) の s=1 の完全スペクトル（最大 partial ovoid は 7） | **MATCH** | research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json#/maximal_by_size ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s1_maximal_partial_ovoids |
| K1468-53 | L20 | note: W(3,3) の s=3 の最大安全サイズ 29 と最小ブロッキング集合 360 個 | **MATCH** | research/experiments/w33-blocking-20261201/output/w33_blocking_family.json#/K,/count_minimum ; research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/blocking_construction |
| K1468-54 | L23 | note: 432 個のヘミシステムの構造不変量 | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem_invariants.json#/count_hemisystems |
| K1468-55 | L27 | note: W(3,3) の K(s) ラダー（天井 10s、K、達成、個数、根拠） | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_ladder.json#/ladder |
| K1468-56 | L33 | note: exact-t ソルバの結果（t=1 が 0、t=2 が 432、t=3 が 0） | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t |
| K1468-57 | L39 | note: doily（q=2）の K(s) ラダーと天井の達成（0, 5, 10, 15 すべて達成） | **MATCH** | research/experiments/w33-hemisystem-20261201/output/doily_ladder.json#/ladder |

## 5. Claim table — K1469 (432 hemisystems)

| id | lines | item text (verbatim, truncated at 200 chars) | verdict | evidence |
|---|---|---|---|---|
| K1469-01 | L3 | title: "W(3,3) のヘミシステムは 432 個 — 各点の内部共線次数 4、非等方 2-空間を 10 個含み、補集合で閉じる" | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s2_exact_t2,/induced_graph_representative,/nonisotropic_inside_per_hemisystem |
| K1469-02 | L10 | - every line meets a hemisystem in exactly two points | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s2_all_lines_exactly_2 |
| K1469-03 | L14 | note: 天井補題とラダー。s=2 の天井 20 の達成がヘミシステム | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/ladder_recomputed |
| K1469-04 | L17 | note: s=1 の非存在側（サイズ 10 の ovoid が無い）との対比 | **MATCH** | research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json#/maximal_by_size ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s1_maximal_partial_ovoids |
| K1469-05 | L20 | note: 同じ盤の s=3（ブロッキング数 11） | **MATCH** | research/experiments/w33-blocking-20261201/output/w33_blocking_family.json#/tau |
| K1469-06 | L24 | note: exact-t ソルバの全解（t=1 が 0、t=2 が 432、t=3 が 0）と各集合の点リスト | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t |
| K1469-07 | L30 | note: 432 個の相補性・相互交差分布・内部次数・非等方 2-空間の包含数 | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem_invariants.json# ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/pairwise_intersection_histogram |
| K1469-08 | L34 | scope: W(3,3) = GQ(3,3)（40 点、40 直線、各直線 4 点）上の、全 40 直線とちょうど 2 点で交わる 20 点集合（ヘミシステム）の全数と構造不変量。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/board_w33,/s2_all_lines_exactly_2 |
| K1469-09 | L35 | evidence: 各直線とちょうど t 点で交わる集合を単位伝播つき深さ優先探索で厳密に列挙した。t=1 は 0 解（サイズ 10 の ovoid が無い）、t=2 は 432 解（すべてサイズ 20、全直線とちょうど 2 点）、t=3 は 0 解（30 点の補集合が ovoid になるため）。432 個は補集合で閉じ（216 対）、相互交差の分布は 0 が 216 対、4 から 16 まで 2 … | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s1_exact_t1,/s3_exact_t3 |
| K1469-10 | L35 | evidence: 各直線とちょうど t 点で交わる集合を単位伝播つき深さ優先探索で厳密に列挙した。t=1 は 0 解（サイズ 10 の ovoid が無い）、t=2 は 432 解（すべてサイズ 20、全直線とちょうど 2 点）、t=3 は 0 解（30 点の補集合が ovoid になるため）。432 個は補集合で閉じ（216 対）、相互交差の分布は 0 が 216 対、4 から 16 まで 2 … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_graph_output.json#/complement_closed,/complement_pairs ; research/experiments/w33-hemisystem-20261201/output/w33_hemisystem_invariants.json#/complement_closed |
| K1469-11 | L35 | evidence: 各直線とちょうど t 点で交わる集合を単位伝播つき深さ優先探索で厳密に列挙した。t=1 は 0 解（サイズ 10 の ovoid が無い）、t=2 は 432 解（すべてサイズ 20、全直線とちょうど 2 点）、t=3 は 0 解（30 点の補集合が ovoid になるため）。432 個は補集合で閉じ（216 対）、相互交差の分布は 0 が 216 対、4 から 16 まで 2 … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/pairwise_intersection_histogram ; research/experiments/w33-hemisystem-20261201/output/w33_hemisystem_invariants.json#/pairwise_intersection_histogram |
| K1469-12 | L35 | evidence: 各直線とちょうど t 点で交わる集合を単位伝播つき深さ優先探索で厳密に列挙した。t=1 は 0 解（サイズ 10 の ovoid が無い）、t=2 は 432 解（すべてサイズ 20、全直線とちょうど 2 点）、t=3 は 0 解（30 点の補集合が ovoid になるため）。432 個は補集合で閉じ（216 対）、相互交差の分布は 0 が 216 対、4 から 16 まで 2 … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/binomial_432_2,/pairwise_histogram_sum |
| K1469-13 | L35 | evidence: 各直線とちょうど t 点で交わる集合を単位伝播つき深さ優先探索で厳密に列挙した。t=1 は 0 解（サイズ 10 の ovoid が無い）、t=2 は 432 解（すべてサイズ 20、全直線とちょうど 2 点）、t=3 は 0 解（30 点の補集合が ovoid になるため）。432 個は補集合で閉じ（216 対）、相互交差の分布は 0 が 216 対、4 から 16 まで 2 … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_graph_output.json#/representative ; research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/compare |
| K1469-14 | L35 | evidence: 各直線とちょうど t 点で交わる集合を単位伝播つき深さ優先探索で厳密に列挙した。t=1 は 0 解（サイズ 10 の ovoid が無い）、t=2 は 432 解（すべてサイズ 20、全直線とちょうど 2 点）、t=3 は 0 解（30 点の補集合が ovoid になるため）。432 個は補集合で閉じ（216 対）、相互交差の分布は 0 が 216 対、4 から 16 まで 2 … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/nonisotropic_inside_per_hemisystem,/nonisotropic_2spaces |
| K1469-15 | L42-44 | この対象は新発見ではない。文献では `W(3,q)` 側で **`(q+1)/2`-ovoid**、双対の `Q(4,q)` 側で **hemisystem** と呼ばれ、`q` が奇素数べきなら存在することが知られている （Cossidente–Culbert–Ebert–Marino, "On m-ovoids of W₃(q)", Finite Fields Appl. 14 (2008)  … | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_lit/LIT.md#D7 ; (q+1)/2 = 2 for q=3 and the middle ceiling is 20 = \|P\|/2 |
| K1469-16 | L45-46 | 同論文は `q = 3` について「構成した 2-ovoid はすべて群 `G` の下で射影同値」「`G` での 固定群は 5 次対称群」と述べている。`G` は全 collineation 群（位数 51,840）なので | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_lit/LIT.md#N1 (verbatim quote)  |
| K1469-17 | L46-47 | 固定群は 5 次対称群」と述べている。`G` は全 collineation 群（位数 51,840）なので 軌道サイズは `51,840 / 120 = 432`、すなわち **432 個 = 216 相補対 = 1 類**。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_lit/LIT.md#N2 ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/arithmetic |
| K1469-18 | L47-48 | 軌道サイズは `51,840 / 120 = 432`、すなわち **432 個 = 216 相補対 = 1 類**。 「432」という数字自体は論文に印刷されていないが、公表された固定群から直ちに出る。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_graph_output.json#/complement_pairs ; research/experiments/w33-hemisystem-20261201/independent_lit/LIT.md#N4 and 4.1 caveat |
| K1469-19 | L50-52 | 本項の寄与は新しい値ではなく、(a) **明示的な機械可読の全リスト**（432 個の点インデックス）と (b) `Sp(4,3)` 作用の独立な再計算、(c) 不変量（内部次数 4・非等方 2-空間 10 個・ 相互交差分布）の確定である。数値 432 は上記の先行結果と一致する。 | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t/2/solutions (432 lists) ; research/experiments/w33-hemisystem-20261201/independent_structure/result.json#/hemisystems |
| K1469-20 | L57-58 | `W(3,3)` のヘミシステムとは、20 点からなり**全 40 直線とちょうど 2 点で交わる**集合である。 天井補題（K1468）より `\|S\| <= 2·(3²+1) = 20` で、等号は全直線がちょうど 2 点を含む場合に限る。 | **MATCH** | ceiling lemma; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s2_exact_t2 |
| K1469-21 | L64 | \| 1 \| **0** \| サイズ 10 の ovoid は存在しない \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t/1 ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s1_maximal_partial_ovoids |
| K1469-22 | L65 | \| 2 \| **432** \| ヘミシステム（サイズ 20） \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t/2 ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s2_exact_t2/sizes |
| K1469-23 | L66 | \| 3 \| **0** \| 30 点の補集合が ovoid になるため存在しない \| | **MATCH** | research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json#/exact_t/3 ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s3_exact_t3 |
| K1469-24 | L72 | - **補集合で閉じる**: `S` がヘミシステムなら補集合もヘミシステム。216 対の相補ペア。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_graph_output.json#/complement_pairs |
| K1469-25 | L73-74 | - **相互交差の分布**: `\|S ∩ S'\| = 0` が 216 対（相補ペア）、4, 6, 8, 10, 12, 14, 16 が   それぞれ 2,160 / 8,640 / 18,360 / 34,560 / 18,360 / 8,640 / 2,160 対。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/pairwise_intersection_histogram ; research/experiments/w33-hemisystem-20261201/output/w33_hemisystem_invariants.json#/pairwise_intersection_histogram |
| K1469-26 | L75 | 8 を中心に対称で、合計は `C(432,2) = 93,096`。交点 2, 18, 20 は現れない。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/pairwise_histogram_sum,/pairwise_intersection_histogram |
| K1469-27 | L76-78 | - **内部共線次数は 4**: ヘミシステムの各点は、ヘミシステム内のちょうど 4 点と共線。   誘導共線グラフは 20 頂点 4 正則（辺 40 本）。辺の本数が直線の本数 40 と一致するのは、   各直線がちょうど 1 本の辺（2 点）を与えるため。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_graph_output.json#/representative |
| K1469-28 | L79-81 | - **非等方 2-空間を 10 個含む**: 全 90 個の非等方 2-空間（= サイズ 4 の極大 partial ovoid、   K1463）のうち、各ヘミシステムはちょうど 10 個を含む。対称性から   各非等方 2-空間は `432 × 10 / 90 = 48` 個のヘミシステムに含まれる。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_extra_output.json#/per_nonisotropic_block_counts |
| K1469-29 | L85-86 | `s = 2` の Kyouen ゲーム（どの直線とも 2 点以下）の最大安全サイズは **20** で、 極値はこの 432 個のヘミシステムである（K1468 のラダー）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/ladder_recomputed |
| K1469-30 | L87 | `s = 1`（partial ovoid、最大 7）と `s = 3`（直線を含まない、最大 29）の間で、 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/s1_maximal_partial_ovoids ; research/experiments/w33-blocking-20261201/output/w33_blocking_family.json#/K |
| K1469-31 | L88 | `s = 2` だけが数え上げの天井にちょうど到達する。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_ladder/result.json#/attained ; research/experiments/w33-hemisystem-20261201/independent_audit/audit_raw.json#/w33_ladder_rows |
| K1469-32 | L92 | - `Sp(4,3)`（位数 51,840、`{±I}` が自明に作用するので実効群 `PSp(4,3)` は 25,920）は | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/generated_group_order ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_sl25_output.json |
| K1469-33 | L93-94 | 432 個のヘミシステムに**推移的に**作用する。**軌道は 1 個**で、固定群の位数は   `PSp(4,3)` で 60（`Sp(4,3)` で 120）。`432 × 60 = 25,920`。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/orbit |
| K1469-34 | L94 | `PSp(4,3)` で 60（`Sp(4,3)` で 120）。`432 × 60 = 25,920`。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/orbit ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_sl25_output.json#/psp_stabiliser_order,/sp_stabiliser_order |
| K1469-35 | L95-96 | - `Sp(4,3)` での固定群は位数 **120** で **`SL(2,5)`**（二元二十面体群、`−I` を含む、   完全群、中心の位数 2）。その射影像が **`A5`**（位数 60、分布 `1, 15, 20, 24`）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_sl25_output.json#/verdict |
| K1469-36 | L96 | 完全群、中心の位数 2）。その射影像が **`A5`**（位数 60、分布 `1, 15, 20, 24`）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/stabiliser |
| K1469-37 | L97 | 文献は全 collineation 群（位数 51,840）で固定群を `S5` と述べており、位数 120 で一致する。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_lit/LIT.md#N1 (stabiliser S5) ; research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/pair_stabiliser |
| K1469-38 | L98 | - `A5` は `S` 上に**推移的**に作用する（点安定群 `C3`、軌道は 1 個で大きさ 20）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/stabiliser |
| K1469-39 | L99-100 | これは「`A5` の位数 3 の 20 個の元への共役作用」と置換として同値である   （明示的な同型写像を構成して検査した）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/stabiliser/point_stabiliser_orbits |
| K1469-40 | L101 | - `{S, Sᶜ}` の集合的固定群は位数 120 で `S5`（分布 `1, 25, 20, 30, 24, 20`）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/pair_stabiliser ; research/experiments/w33-hemisystem-20261201/independent_structure/structure_extra.json#/stabiliser |
| K1469-41 | L102 | `S` を `Sᶜ` に写す元がちょうど 60 個ある。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_group_output.json#/pair_stabiliser/num_swapping_S_and_complement |
| K1469-42 | L103 | - 各共線対は 72 個のヘミシステムに含まれ（`432 × 40 / 240`）、 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/collinear_pair_hemisystem_counts |
| K1469-43 | L104 | 各非共線対は 120 個に含まれる（`432 × 150 / 540`）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/noncollinear_pair_hemisystem_counts |
| K1469-44 | L105 | - 各点は 216 個のヘミシステムに含まれる（`432 × 20 / 40`）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_extra_output.json#/per_point_hemisystem_counts |
| K1469-45 | L106-108 | - `\|S\| = 21` 以上の集合は存在しないことを探索で直接確認した（容量の恒等式   `Σ_L \|S ∩ L\| = 4\|S\|` から `\|S\| <= 20` は直ちだが、20 点で直線が 2 点未満になる   ケースも 0 件であることを全数で確認）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_extra_output.json#/size_20_safe_sets_with_a_short_line ; double counting |
| K1469-46 | L112 | - `S` 上の誘導共線グラフは 20 頂点 4 正則・40 辺・連結・**三角形なし**・内周 4・直径 3。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_graph_output.json#/representative |
| K1469-47 | L113 | 4 閉路は 30 個。固有多項式は `(λ−4)(λ−2)^5(λ+1)^8(λ²+2λ−4)^3`、 | **MISMATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_graph_output.json#/representative/four_cycles_bruteforce |
| K1469-48 | L113-114 | 4 閉路は 30 個。固有多項式は `(λ−4)(λ−2)^5(λ+1)^8(λ²+2λ−4)^3`、   スペクトルは `4, 2^5, (−1)^8, (−1±√5)^3`。強正則ではない | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/induced_charpoly_matches ; research/experiments/w33-hemisystem-20261201/independent_structure/structure_extra.json#/induced_collinearity_graph_on_S |
| K1469-49 | L114 | スペクトルは `4, 2^5, (−1)^8, (−1±√5)^3`。強正則ではない | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/induced_spectrum,/spectrum_multiplicity_sum |
| K1469-50 | L114-115 | スペクトルは `4, 2^5, (−1)^8, (−1±√5)^3`。強正則ではない   （非辺の共通隣接数の分布は `{0:60, 1:60, 2:30}`）。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_graph_output.json#/representative/nonedge_common_neighbours |
| K1469-51 | L116-117 | - 極性について: `W(3,3)` のシンプレクティック極性はすべての点・すべての直線を絶対点・   絶対直線にするので点集合上では恒等写像になり、「自己極」は何も区別しない。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_structure/result.json#/board/all_points_absolute_B_xx_0,/perp_and_polarity |
| K1469-52 | L118-119 | 実際に意味のある事実は `\|S ∩ p^⊥\| = 5`（`p ∈ S`、`p` とその 4 個の共線相手）と   `8`（`p ∉ S`）、そして `S^⊥ = ∅`。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/perp,/perp_count_values_over_all_432 |
| K1469-53 | L120 | - 線形代数: 接続行列 `A`（40×40）は `rank_Q(A) = 25`、`A A^T = A_coll + 4I` | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/incidence_algebra/rank_Q |
| K1469-54 | L120-121 | - 線形代数: 接続行列 `A`（40×40）は `rank_Q(A) = 25`、`A A^T = A_coll + 4I`   （固有値 16, 6, 0）。`A x = 2·1` のアフィン解空間は 15 次元で、`x = (1/2)·1` が 1 つの解。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/incidence_algebra |
| K1469-55 | L121 | （固有値 16, 6, 0）。`A x = 2·1` のアフィン解空間は 15 次元で、`x = (1/2)·1` が 1 つの解。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/incidence_algebra/nullity_Q ; research/experiments/w33-hemisystem-20261201/independent_structure/result.json#/solution_space_dimension |
| K1469-56 | L122 | 0/1 解はすべて 15 次元の二元カーネルに入るので `2^15 = 32,768` 個の候補を調べれば尽きる。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/incidence_algebra/gf2_candidates |
| K1469-57 | L123-124 | 実際 3 通りの独立な完全列挙（単位伝播 DFS 2,655 ノード / `ker_GF2(A)` の全数 /   有理アフィン空間の 15 自由座標の全数）がすべて **432** を返した。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_structure/result.json#/dfs_nodes,/independent_counts ; research/experiments/w33-hemisystem-20261201/independent_ladder/result.json#/details/2/eigenspace_cross_check |
| K1469-58 | L128 | 各ヘミシステムは 90 個の非等方 2-空間のうち 10 個を含み、`S` の各点はそのうち 2 個に属する。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/nonisotropic_inside_representative |
| K1469-59 | L129 | 10 個の間では、45 対のうち 20 対が 1 点で交わり 25 対が交わらない。 | **MATCH** | research/experiments/w33-hemisystem-20261201/independent_audit/verify_w33_output.json#/nonisotropic_inside_representative/pairwise_intersection_sizes |

## 6. Internal-consistency checks

| check | result |
|---|---|
| every `w33_ladder.json` row has `ceiling = 10·s` | PASS |
| every `doily_ladder.json` row has `ceiling = 5·s` | PASS |
| `attained` equals `(K == ceiling)` in both ladders | PASS |
| artifact ladder K equals own recomputation 0, 7, 20, 29, 40 | PASS |
| `ceiling_defect + K = ceiling` in `independent_ladder` | PASS |
| pairwise-intersection histogram sums to C(432,2) | 93096 = 93096 PASS |
| spectrum multiplicities 1+5+8+6 | 20 PASS |
| 432 · 60 = 25,920 | 25920 PASS |
| 432 · 120 = 51,840 | 51840 PASS |
| orbit · stabiliser | 25920 = 432 · 60 |
| every point in exactly 2 of the 10 non-isotropic 2-spaces: 20·2 = 10·4 | 40 = 40 (per-point values [2], 10 blocks of 4 points) |
| ceiling defects of the W(3,3) ladder | [0, 3, 0, 1, 0] = (10-7, 30-29) |
| extremal counts 1, 2,880, 432, 360, 1 | [1, 2880, 432, 360, 1] |


## 7. Independent recomputations

Boards were rebuilt from the definition alone: points are the 1-dimensional subspaces of `F_q^4`
(normalised, sorted), lines are the totally isotropic 2-spaces of
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`. The rebuilt W(3,3) point list and line list are **identical**
to `independent_structure/result.json` (`board.point_labels`, `board.lines`), and the recorded 432
solution lists are identical to the 432 sets found here.

### (a) Ladder K(0..4) = 0, 7, 20, 29, 40

- Board: 40 points, 40 lines,
  line size 4,
  4 lines per point,
  240 collinear pairs, at most
  1 line per point pair, point graph
  srg(40,12,2,4).
- s=1: own enumeration of all maximal cliques of the non-collinearity graph gives
  2970 maximal partial ovoids with size distribution
  {'4': 90, '7': 2880}; hence **K(1) = 7** with 2,880 extremal sets. The
  recorded spectrum (`maximal_by_size = {"4": 90, "7": 2880}`) is consistent with this.
- s=2: own exhaustive exact-2 search (unit propagation on the 40 line constraints) gives
  **432 solutions**, all of size 20, each meeting every line in exactly 2.
- s=3: 40 - 11 = 29. tau >= 11 is forced by K(1) = 7 (a 10-point blocking set would need
  10*4 = 40 distinct line incidences, i.e. a 10-point ovoid of pairwise non-collinear points,
  which does not exist); tau <= 11 by the explicit `C(P,U)` family. This audit rebuilt all
  40 * 9 = 360 of those sets, found
  360 distinct sets, all of size
  11, all blocking every line, all with line-free complement.
  The recorded 29-point witness is line-free and its 11-point complement blocks all lines
  (True); the recorded 7-point witness is a partial ovoid.
- exact-t: t=1 -> 0, t=2 -> 432,
  t=3 -> 0.

### (b) 432 hemisystems, each meeting every line in exactly 2 points

- 432 distinct 20-point sets, `every_line_exactly_2 = True`.
- own pairwise-intersection histogram: `{'0': 216, '10': 34560, '12': 18360, '14': 8640, '16': 2160, '4': 2160, '6': 8640, '8': 18360}`; sum 93096.
- complement closed: True, 216 complementary pairs.
- all 432 share the same induced invariants: True;
  degree 4 everywhere True; 40 edges True.
- own transvection closure has order 25920; orbit 432,
  stabiliser 60, orbit equals the whole 432-set
  True.
- pair census: [72] per collinear pair (240 pairs),
  [120] per non-collinear pair (540 pairs).
- point census: [216] per point;
  block census: [48] per
  non-isotropic 2-space.
- Sp(4,3)-level stabiliser: order 120, contains -I
  True, perfect True, centre
  2, element-order profile
  `{'1': 1, '10': 24, '2': 1, '3': 20, '4': 30, '5': 24, '6': 20}` = SL(2,5).

### (c) Doily ladder 0, 5, 10, 15 with 6 ovoids and 6 complements (full 2^15 enumeration)

- Board: 15 points, 15 lines, line size
  3, 3 lines per point, collinear iff
  the two pairs are disjoint True.
- All 32,768 subsets enumerated: K = [0, 5, 10, 15], ceilings
  [0, 5, 10, 15], attained
  [True, True, True, True], extremal counts
  [1, 6, 6, 1], "every line exactly s" counts
  [1, 6, 6, 1].
- 6 ovoids with every line exactly 1, and 6
  complements with every line exactly 2.
- Safe-set totals [1, 192, 7945, 32768], matching
  `independent_doily` (1 / 192 / 7945 / 32768).

### (d) W(3,5): the recorded 78-point set meets all 156 lines in exactly 3 points

- Own board: 156 points, 156 lines, line size
  6, 6 lines per point,
  2340 collinear pairs of 12090, point
  graph srg(156,30,4,6).
- The 78 indices in `independent_q5/result.json` are distinct and in range; own intersection
  histogram `{'3': 156}` over 156 lines,
  i.e. **every line exactly 3**; the complement also meets every line in exactly 3.
- Arithmetic: s = (q+1)/2 = 3 and (q+1)(q^2+1)/2 = 78 = 156/2.

### (e) Induced collinearity graph

`20` vertices, degree sequence all 4, `40` edges,
`0` triangles, girth `4`, diameter `3`, connected
`True`, four-cycles `15` (trace formula
`15`, closed 4-walks `680`), edge common
neighbours `{'0': 40}`, non-edge common neighbours
`{'0': 60, '1': 60, '2': 30}`. Perp: `|S ∩ p^perp| = [5]` for p in S
and `[8]` for p not in S over all 432, `S^perp =
[]`, span dimension 4.

## 8. YAML / schema verdicts


| field | K1468 | K1469 |
|---|---|---|
| front matter parses (duplicate keys rejected) | True | True |
| required fields id,title,kind,status,topics,aliases,relations,artifacts | all present | all present |
| kind / status legality | `proposition` / `computed` — legal | `computation` / `computed` — legal |
| topics in VOCABULARY.yaml | ['geometry', 'maximum-safe', 'statistics', 'certificates'] | ['geometry', 'statistics', 'certificates'] |
| artifacts (count; roles; paths exist) | 6; data, solver, certificate; all exist | 4; data, solver, verifier; all exist |
| relations (count; types; targets exist) | 4; depends_on, related; ['K1365', 'K1463', 'K1465', 'K1469'] | 3; depends_on, related; ['K1468', 'K1463', 'K1465'] |
| unquoted colon-space / tabs / trailing blanks | none | none |
| repository checker | no error, no warning | no error, no warning |
| errors | none | none |
| warnings | none | none |

Relation targets resolve: K1365 `K1365-blocking-duality.md`, K1463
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


- **LIT-1** (OK) `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` L64: the term 'hemisystem' is explicitly attributed to the literature.
  > この等号ケースは文献で**ヘミシステム**と呼ばれる。

- **LIT-2** (OK) `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` L121: existence of hemisystems is marked as literature knowledge.
  > （ヘミシステムの存在自体は文献で知られる）。

- **LIT-3** (PROBLEM) `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` L99-101: the parity law is stated as this item's own conclusion without a literature marker and exceeds the computed range. independent_lit/LIT.md records D7 (existence of (q+1)/2-ovoids of W_3(q) for all odd q, Cossidente-Culbert-Ebert-Marino 2008) and D10 (ovoids of W_3(q) for even q).
  > **まとめ**: 一般四角形上の Kyouen では、`q` の偶奇が「どの天井が達成されるか」を決める。 偶数 `q` は両端（ovoid とその補集合）、奇数 `q` は中間（ヘミシステム）が達成される。 `q = 3` では両端が 3 と 1 だけ不足し、中間がちょうど達成される。

- **LIT-4** (PARTIAL) `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` L96: 'for even q an ovoid exists' is theorem level; here only q = 2 is used, and the item's own enumeration does find 6 ovoids, so the sentence is true in the used range but is not marked as a general theorem.
  > 偶数の `q` では ovoid（`q²+1 = 5` 点）が存在するので**両端の天井が達成**される。

- **LIT-5** (PROBLEM) `research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md` L109-110: non-existence of ovoids for odd q is asserted without a literature marker and is not computed here (see U3).
  > よって `q=5` でも中間の天井は達成される。両端（`s=1` の ovoid 26 点、`s=5` のその補集合）は 奇数の `q` では存在しないので、やはり中間だけが達成される。

- **LIT-6** (OK) `research/knowledge/items/K1469-w33-hemisystem-census.md` L42-48: the current revision has an explicit 'prior work' section: the object is identified as the literature's (q+1)/2-ovoid / hemisystem, the CCE-M 2008 paper is cited, the S5-stabiliser statement is quoted as the paper's, and the numeral 432 is explicitly described as a consequence of the published stabiliser (matching LIT.md N4 and 4.1).
  > この対象は新発見ではない。文献では `W(3,q)` 側で **`(q+1)/2`-ovoid**、双対の `Q(4,q)` 側で **hemisystem** と呼ばれ、`q` が奇素数べきなら存在することが知られている （Cossidente–Culbert–Ebert–Marino, "On m-ovoids of W₃(q)", Finite Fields Appl. 14 (2008) 76–84）。 同論文は `q = 3`

- **LIT-7** (OK) `research/knowledge/items/K1469-w33-hemisystem-census.md` L97: the literature's S5 stabiliser is attributed to the literature and reconciled by order (120 = 120).
  > 文献は全 collineation 群（位数 51,840）で固定群を `S5` と述べており、位数 120 で一致する。

- **LIT-8** (OK) `research/knowledge/items/K1469-w33-hemisystem-census.md` L95-96: the SL(2,5) statement is this item's own computation (verified here), and the A5 image is distinguished from the literature's S5; no literature claim is made for it.
  > - `Sp(4,3)` での固定群は位数 **120** で **`SL(2,5)`**（二元二十面体群、`−I` を含む、   完全群、中心の位数 2）。その射影像が **`A5`**（位数 60、分布 `1, 15, 20, 24`）。


Summary: the *term* `hemisystem` is marked as literature in K1468 L64, and existence of
hemisystems is marked as literature in K1468 L121. The general even/odd law (K1468 L99-101) and
non-existence of ovoids for odd q (K1468 L109-110) are stated as the item's own conclusions
without a literature marker although they are theorem level and exceed the computed range; that is
the remaining attribution defect. Neither item claims Cossidente-Penttila, so nothing is
mis-attributed to it. The current K1469 revision explicitly places the result in the literature
(L42-48) with the CCE-M 2008 citation and marks the S5 statement as the paper's (L97), so its
literature attribution passes.

## 10. Artifact-level anomalies (informational, outside the two items)


- **A1** `research/experiments/w33-hemisystem-20261201/independent_structure/structure_extra.json` `induced_collinearity_graph_on_S.four_cycles`: recorded 30; recomputed/actual 15. source of mismatch M1; the item is faithful to the artifact, the artifact is wrong.

- **A2** `research/experiments/w33-hemisystem-20261201/independent_bound/result.json` `ceiling_table`: recorded W(3,3) s=2 and doily s=3 marked 'not recorded'; recomputed/actual 20 (432 sets) and 15 (1 set). stale inside the same experiment: independent_ladder/result.json and independent_doily/result.json do record them. No item claim depends on the stale row.

- **A3** `research/experiments/w33-hemisystem-20261201/independent_ladder/result.json` `witness.3.check`: recorded complement of the minimum blocking set [5,6,7,8,9,10,11,12,13,22,31]; recomputed/actual the recorded 29-point witness has complement [4,13,22,32,33,34,35,36,37,38,39]. both 11-sets block all 40 lines, so both are minimum blocking sets; only the note text is inconsistent with the recorded witness. No item claim uses that list.

- **A4** `research/experiments/w33-hemisystem-20261201/independent_structure/result.json` `group_order_Sp43`: recorded 25920; recomputed/actual 25920 is |PSp(4,3)|; |Sp(4,3)| = 51840. misleading key name only; SUMMARY.md states both orders correctly and the items quote the correct pair (K1469 L92, L95-96).

- **A5** `research/knowledge/items/K1468-conic-trace-hexagon-classification.md` `id`: recorded id: K1468 (same id as the audited item); recomputed/actual -. K-number collision between two files. That file also has a YAML error (unquoted colon-space: 'mapping values are not allowed here') and the illegal artifact role 'output', so the repository checker drops it. Because it does not load, no duplicate-id error is printed and K1469's depends_on K1468 resolves uniquely, but AGENTS.md requires the collision to be resolved at merge.

- **A6** `research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json` `exact_t.*.nodes`: recorded 41 / 991 / 41; recomputed/actual own DFS 51 / 991 / 51. different node accounting from the 2,655-node enumeration cited at K1469 L123-124 (that figure belongs to independent_structure result.json dfs_nodes = 2655); the item cites the right artifact.

- **A7** `research/knowledge/items/K1469-w33-hemisystem-census.md` `revision`: recorded 107 lines when the audit started (02:43), 129 lines from 02:54; recomputed/actual all K1469 quotes here are from the 129-line revision. K1469 was revised while this audit ran (a prior-work section and several symmetry claims were added). The audited revision is pinned by sha256 in section 1.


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

