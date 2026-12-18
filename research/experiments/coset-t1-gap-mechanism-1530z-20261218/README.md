# コセット T-代数・T1 定理と gap-8 予想の脅威分析（q0=2・fast lane 1530z）

*2026-12-18 fast lane セッション（1530z）。手証明は `proof.md`、機械検証は
`scripts/`（Python・依存パッケージなし）。*

## 主張と status

| 主張 | status | 依存 |
|---|---|---|
| コセット T-代数 A1–A5（$\rho(B)=A$, $T^2(B)=2A$, $W(T(B))=D(B)$, $D(T(B))=2W(B)$, $T^4(B)=4B$） | **proved**（初等） | K2623 補題 0 |
| T-側弦二分法 C1（$T(B)$ の全弦差 $\equiv 0 \bmod 8$・軸点なし・偶数サイズ） | **proved**（初等） | K2623 補題 0 |
| **定理 T1（コセット版）**: $D(B) \not\equiv 0 \pmod 8 \Rightarrow D(B) \le 2W(B) - 2$。系: $T(B)$（$2m^2$ type-a コセット）は $D \not\equiv 0 \bmod 8$ で非 failure | **proved**（全称・初等） | K2615（witness-window・全称）, A3, A4 |
| **定理 T2（no-chord）**: $T(B)$ は等 $u$ 対も等 $v$ 対も含まない（等 $v$ 対はスワップ対、等 $u$ 対はスワップ否定対の引き戻しで、type c/d はいずれも排除）。よって $T(B)$ は**全称で非 failure**、$D(B) \le 2W(B) - 2$ 無条件。**K2624 §5 のコセット open 問題を完全解決**（$D \equiv 0 \bmod 8$ の 1043 クラスも含む）。境界は tight（$m=5$ で $D = 2W-2 = 14$） | **proved**（全称・初等・2 通り） | K2615（witness-window）, A3, A4 |
| 補題 M（$B$ の点は $y \equiv \pm m \pmod 8$）と系 M1 | **proved**（初等） | K2623 補題 0 |
| 補題 P（同符号隣接 rung ⟹ $k$ 奇・$W' \equiv 2 \bmod 4$・$4m^2 = (4k^2+1)(W'^2+16)$・Pell 族） | **proved**（初等） | M1 |
| 命題 G1（W-最適トップクラスターの $\delta = 2a+b-m \equiv 0 \bmod 8$） | **proved**（初等） | M |
| gap-8 予想の脅威局在化（Type E 経由の反例は Pell 族 + rung 下存在 + $W' - W \in \{0,2\}$ に限る） | 条件付き帰着（証明済み部分と有限観測からなる） | P, M1, 有限センサス |
| **補題 E1**: 垂直対 + 隣接 rung シングル構成の span ≤ W+2 は隣接対の高さ和 ≤ W+2 を強制 | **proved**（全称・初等・場合分け） | — |
| **命題 G2**: W ≡ 2 mod 4 クラスのいかなる top-cluster も span_rot ≤ W+6 不可（Diophantine: δ ∈ {0,2,6} が円方程式と矛盾、δ=6 の唯一解 m=5 は W ≡ 0 mod 4 でスコープ外）。**top-cluster 窄間（異符号 b・span=W+2・δ=2）は構造的に不可能** | **proved**（全称・初等） | M, K2615 補題1 |
| **補題 E1′**: E1 は隣接性不要（垂直対 rung r + シングル rung s・間隔任意で range_y ≥ y(r)+y(s)）。span ≤ W+2 の全 edge 構成はペア/シングル rung 高さ和 ≤ W+2 を要求。非隣接シングルの不在は m ≤ 20000 全列挙のみ（200000 は open） | **proved**（全称・初等） | — |
| Type E（single-adjacent-to-pair）構成の完全不在（$m \le 200000$・両符号）: 必要条件を満たす隣接対は 5 対のみ（425, 1105, 19805, 19825, 25877）、5 クラス全列挙で構成 0 | 有限・決定的（E1 + センサス + 全列挙） | E1 |
| 高さ差 2 の rung 対は**存在する**（$m = 85$: 隣接 rung 36/40 に 77/75、無限族 $m = t^2+1$・$t$ 偶数）: セッション内仮説「高さ差 2 なし」は検索バグと判明し廃棄 | **proved**（無限族の初等証明） | — |
| gap-8 予想そのもの（$W \equiv 2 \pmod 4 \Rightarrow D \ge W + 8$） | **open**（K2623 から不変） | — |

## 何が新しいか

1. **コセットレベルの T-代数**。点集合レベルの T1'（K2624）は full lattice circle
   $X_M$ を扱い、§5 で「$2m^2$ の type-a coset $T(B), T(A)$ は open」と明示して
   残していた。本キットはコセット $B$（type c）から出発し、
   $T(B) = \{(x{-}y, x{+}y)\}$ が $2m^2$ 円の type-a コセットであることを使って
   この open 問題に**最初の一歩**を与える: $D(B) \not\equiv 0 \pmod 8$ なら
   $T(B)$ は絶対に failure しない（定理 T1）。残るのは $D \equiv 0 \pmod 8$ の
   部分族（W ≡ 2 mod 4 の gap クラスの 9.5%）。
2. **弦パリティの非自明な使い方**。K2623 が $B$ の弦（水平 $\equiv 0 \bmod 8$・
   垂直 $\equiv 2 \bmod 4$）から向き二分法を導いたのに対し、$T(B)$ では
   両向きの弦が $\equiv 0 \bmod 8$ に揃うため、failure 可能条件が
   「$W(T(B)) = D(B) \equiv 0 \bmod 8$」という単一の合同条件に崩れる。
3. **gap-8 予想（open）の脅威を構成タイプ別に局在化**。W ≡ 2 mod 4 クラスの
   脅威ゾーン（span ≤ W+6）を m ≤ 20000 で全列挙（1358 構成・脅威 0）し、
   top-cluster は G1 で、edge-cluster の間隔 4（Type E）は補題 P の Pell 族で
   帰着。**「最下位 rung」予想は m=20905 と m=77285 で反例が出て廃棄**されたが、
   m=77285 では D-達成構成が Type E そのもの（$D = W' + 4$）であり、予想が
   $W' - W = 2454$ の余裕で生き残る、という精密な実例が得られた。
4. **定理 T2（no-chord）によるコセット open 問題の完全解決**。K2624 は点集合
   レベルの T1'（$X_{2m^2}$ は非 failure）を証明したが、コセットレベルの類似
   （$D(B) < 2W(B)$）を open として残した（ι/σ 固有点がパリティ論法を破る）。
   T2 は弦の差のパリティではなく弦の**非存在**を示す: 等 $v$（等 $u$）対は
   $T$ の引き戻しでスワップ（スワップ否定）対になり、type c/d の座標パリティ
   がこれを排除する。witness-window（K2615）と合わせて $T(B)$・$T(A)$ は
   全称で非 failure、$D \le 2W - 2$ 無条件。点集合レベルで固有点解析が
   必要だったのと対照的に、コセットレベルでは数行で崩壊する。

## 再現

```bash
cd scripts
python3 talgebra_coset.py     # A1-A5 検証、m<=3000、~10s
python3 nochord_t2.py         # 定理T2: no-chord・非failureの全コセット検証、m<=200000、~4分
python3 t1_census.py          # m<=200000 センサスから T1・両側境界の集計、~4分
python3 adjacent_rungs.py     # 同符号隣接 rung の Pell 検証、m<=200000、~4分
python3 threatzone.py        # 脅威ゾーン全列挙、m<=20000、~2分
python3 typee_census.py      # Type E 完全不在: 必要条件センサス + 5クラス全列挙、m<=200000、~5分
python3 g2_verify.py         # 命題G2: top-cluster脅威不在、m<=200000、~4分
python3 census.py 20000       # センサス再生成（t1_census.py は census-*.json がなければ自力計算）
```

## ファイル

- `proof.md` — 手証明（A1–A5, C1, T1, M, P, G1, 脅威分析）とエピステミック状態
- `scripts/kyouen_lib.py` — 格子点列挙（Gaussian 因数分解）・コセット・W/D 計算
- `scripts/talgebra_coset.py` → `outputs/talgebra-coset.json`
- `scripts/nochord_t2.py` → `outputs/nochord-t2.json`（定理 T2: スワップ排除・u/v 全 distinct・T-恒等式・直接非 failure、142282 コセット）
- `scripts/t1_census.py` → `outputs/t1-census-200000-summary.json`, `outputs/census-w2fail-200000.json`
- `scripts/adjacent_rungs.py` → `outputs/adjacent-rungs-200000.json`
- `scripts/threatzone.py` → `outputs/threatzone-20000.json`, `outputs/threatzone-configs-20000.csv`
- `scripts/typee_census.py` → `outputs/typee-adjacent-200000.json`（補題 E1 必要条件センサス・5 対・5 クラス全列挙・高さ差 2 訂正データ）
- `scripts/g2_verify.py` → `outputs/g2-topcluster-200000.json`（命題 G2: 12952 クラス 61570 構成・脅威 0・min(span_rot−W)=32）
- `scripts/census.py` — センサス生成器（census-<LIMIT>.json）

## エピステミック状態（要約）

- 全称主張は手証明のみで成立。機械検証は有限区間での反例ハント・構造確認
  （T1: 71141 クラス 0 違反、T2: 142282 コセット 0 違反、Pell: 12/12、
  脅威ゾーン: 1358 構成 0 脅威、Type E 完全不在: 必要条件 5 対 + 5 クラス全列挙 0 構成）。
- gap-8 予想・arc/other 理論・非隣接シングル edge 構成（span ≤ W+2・
  m > 20000）は open。top-cluster 窄間は**命題 G2 で閉鎖**、
  $D \equiv 0 \bmod 8$ コセットの $T(B)$ 非 failure は**定理 T2 で解決済み**。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。実行環境は scheduled task（PC 非到達）。
