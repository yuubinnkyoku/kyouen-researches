# DEF2-D9 / DEF2-D8 法則 + DEF1-D9 縦還元完全 claim-only 化 (0415z fast lane)

## 概要

K3599 の NEXT「DEF2-D9/DEF2-D8 点の法則化」をクローズ。
- **DEF2-D9** (deficit-2 D9 点, H(s-2,X,s-11), s=sum(X)>=11, kappa=1) の完全クラス法則
  → **V4''' 電池で DEF1-D9 縦還元が完全 claim-only 化** (最後の engine 依存 C子が claim 化)。
- **DEF2-D8** (deficit-2 D8 点, H(s-2,X,s-10), s>=10, kappa=1) の完全クラス法則
  → DEF2-D10 自身の縦還元の B子が claim 化 (A子は本法則の DEF2-D9)。
- DEF2-D9/D8 も far-OOS s=31..34 を実施 (両法則ともエンベロープ s<=34)。
- DEF2-D10 (K3599) の far-OOS s=31..34 を独立実装のチャッカーで実施し bad=0。
  並走レーンの K3600 が同時に s=31..37 (92,141 族) を出版済みのため、
  本結果は K3600 の s<=37 エンベロープに対する独立クロスチェック
  (異なるチャンカー・37,644 族・bad=0、K3600 と整合) と位置づける。

engine pin: sha256 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (K3513系)。
claims_def1d7.js / claims_def1d8.js / claims_def1d9.js / claims_def2d10.js は
K3597 / K3596 / K3593系 / K3599 のキットから byte-bridge (変更なし)。

## 1. DEF2-D9 法則 (claims_def2d9.js)

値関数は parp(s)=2*(s%2) (DEF2-D10 と同じ反転)。分類は K3593..K3599 と同一。
DEF2-D10 に対する構造的な違い:
- **デフォルト値が 1** (DEF2-D10 の parp(s) と異なり、ones/m1/p2/p3/テールの
  大部分が 1)。値 2 は p2 r∈{1,3}、mu4 r∈{0,1}、mu2 r∈{2,3}、mu3n1/mu3R の
  有限例外キーにのみ出現。
- m1: m=3→0 (in-domain r>=8)、r∈{1,3}→0、他 1。
- p2: j=2→0 (in-domain r>=7)、r=2→0、r∈{1,3}→2、他 1。
- p3: r=3→0、他 1。
- **r>=5 一様テールは例外なしで全クラス 1** (DEF2-D10 の [3,2,1^r] 例外なし)。
- mu5: r∈{1,3}→0 他 1。mu4: r∈{0,1}→parp(s)、r=3→0、r∈{2,4}→1。
- mu3n1 r=0: 2 iff sum(R)偶 ∧ 4∈R ∧ R≠[4,4] (他 0)。r=3→0、他 1。
- mu3R r=0: R∈{[5],[4,4]}→parp(s)、他 1 (DEF2-D10 の {[6],[5,4],[4,4,4]} と違い
  デフォルトが 1)。r=3→0、他 1。
- mu2: r∈{2,3}→parp(s)、r=4→1、r=0 は j=1 で (mn=3→1, sig0→0, sig1 mn=4→2 他0)
  / j>=2→1、r=1 は sig1→(j=1?1:0)、sig0→(j=1→1, j>=2 は R∈{[3,3],[4]}→1 他2)。

抽出: census s=11..24 (7,199 族) のクラス×r タブレーション → drill → bad=0 一発。

## 2. V4''' 電池: DEF1-D9 縦還元の完全 claim-only 化

def1d9 = mex{ def1d8claim(s-1,A(X)) A子 (K3596),
def1d7claim(s-1,X∖1) B子 (K3597), 1^def2d9claim(s,X) C子 NEW }
が s=12..30 全 28,434 族で engine H(s-1,X,s-10) とも K3593系 def1d9claim とも
0 不一致。→ DEF1-D9 点の再構成から engine 依存が完全に消えた
(K3596+K3597+本法則の3法則が単一 mex で整合)。

## 3. DEF2-D8 法則 (claims_def2d8.js, K3601 と独立導出・同値確認)

値関数は parp(s)。DEF2-D9 (デフォルト1) と DEF2-D10 (デフォルトparp) の中間的構造:
- ones→parp(s)。m1: m=2→1 (in-domain r>=8)、r∈{1,3}→1、r∈{0,2}→0、r>=4→parp(s)。
- p2: r=3→1、他 parp(s)。p3: r=2→0、r=3→1、他 parp(s)。
- r>=5 一様テール: 例外なしで全クラス parp(s)。
- mu5: r∈{0,2}→0、r∈{1,3}→1、r=4→parp(s)。mu4: r∈{0,4}→parp(s)、r∈{1,3}→1、r=2→0。
- mu3n1: r=0→1、r=2→0、r=3→1、r∈{1,4}→parp(s)。
- mu3R: r=0 は R=[4]→1 他 parp(s)、r=2→0、r=3→1、r∈{1,4}→parp(s)。
- mu2: r=2→parp(s)、r=3→1、r=4→parp(s)、r=0 は j=1 で (mn=3: sig0→0/sig1→2,
  mn>=4→1) / j>=2 で sig0→0・sig1 は R∈{[3,3,3],[4,3],[5]}→2 他 0、
  r=1 は sig1→0・sig0 は (j=1→0, j>=2→2)。

抽出: census s=10..24 (7,241 族) → drill → bad=0 一発。

**K3601 (0330z lane, 04:22Z 出版) との関係**: 0415z lane は K3601 の出版を
知らずに独立抽出していた。表現が異なる (m1 の r∈{0,2} 扱い、p3 r=2、
mu2 r=0 j=1 mn=3 の sig 条件 vs parp 直書き、mu2 r=1 の (sig,j) 表 vs j 表) が、
s=10..34 全 66,176 族で diff=0 (xcheck_equiv_d2d8.js)。
hand-proof でも同値確認 (m偶 r∈{0,2} は s 偶より parp=0、
mu2 r=0 j=1 mn=3 は sig≡s mod 2、tight 例外 {[5],[4,3],[3,3,3]} は全て sig1)。
→ 2つの独立した抽出経路が同じ関数に収束。法則の優先権・正準表現は K3601。

## 4. far-OOS (チャンク分割、fresh memo per chunk)

3GB メモリ制約で s>=32 の単一プロセス dump は OOM (s=32 で 7,347/8,349 行で
途中死 = 部分ファイル)。1500族/chunk・chunk毎に新プロセスで解決。
- DEF2-D9 s=31..34: 37,644 bad=0 (エンベロープ s<=34、計 66,134 族)。
- DEF2-D8 s=31..34: 37,644 bad=0 (エンベロープ s<=34、計 66,176 族)。
- **K3601 法則 (byte-exact bridge claims_def2d8_k3601.js) の far-OOS s=31..34
  直接 engine 照合: 37,644 bad=0** (xcheck_k3601_faroos.js) →
  K3601 envelope s<=30 → s<=34。
- DEF2-D10 s=31..34: 37,644 bad=0 (K3600 の s<=37 エンベロープと整合する独立クロスチェック)。

## 検証 (すべて engine pin 865b2f71・fail-closed)

1. DEF2-D9 census s=11..24: 7,199 bad=0 / OOS s=25..30: 21,291 bad=0 / far-OOS s=31..34: 37,644 bad=0
2. V4''' 電池 s=12..30: 28,434 badEngine=0 badClaim=0 (チャンク 12..20/21..25/26..28/29..30)
3. DEF2-D9 TAMPER 24/24 検出
4. 独立 Python xcheck (生再帰 + 法則独立ポート) DEF2-D9 s=11..34: 66,134 bad=0
5. DEF2-D8 census s=10..24: 7,241 bad=0 / OOS s=25..34: 58,935 bad=0
6. DEF2-D8 TAMPER 24/24 検出
7. 独立 Python xcheck DEF2-D8 s=10..34: 66,176 bad=0
8. DEF2-D10 far-OOS (K3599 claims_def2d10.js に対する check): 37,644 bad=0
9. 両レーン DEF2-D8 法則の同値性 s=10..34: 66,176 diff=0
10. K3601 法則 far-OOS s=31..34 直接 engine 照合: 37,644 bad=0

## Status / NEXT

DEF2-D9 法則・V4''' 電池とも CLAIM (機械検証済み経験則), NOT a theorem。
エンベロープ: DEF2-D9 s<=34、V4''' s<=30、K3601 (DEF2-D8) s<=34。
items: K3602 (DEF2-D9 + V4'''), K3603 (DEF2-D8 far-OOS + 同値検証 + D10 クロスチェック)。
NEXT: **DEF3-D10 点 H(s-3,X,s-13) の法則化** (DEF2-D10 自身の縦還元のC子。
census s=13..24 7,066 族は dump 済み・値関数は par(s) (s偶で2) に再反転 =
deficit 偶奇で値関数が交替する観察)。それが閉じれば V5 電池
def2d10 = mex{def2d9claim A (K3602), def2d8claim B (K3601), 1^def3d10claim C}
で DEF2-D10 縦還元が完全 claim-only 化。K3601 lane は B子 DEF1-D6 の法則化を
宣言済みのため、DEF1-D6着手前に要確認。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
