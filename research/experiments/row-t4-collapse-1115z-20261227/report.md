# ROW-T4 COLLAPSE (1-free min=2) + K3538 antecedent-(i) repair

Kit: row-t4-collapse-1115z-20261227 (1115z fast lane). Engine pin: K3513 published
engine.js (sha256 865b2f71..., same blob as the diagonal-corollary kit).

## 主結果1: ROW-T4 COLLAPSE (予想・完全機械検証 t=6..20)

**法則**: 1-free で min(X)=2, |X|>=3, sum(X)=t の任意の族 X（alleq / z0 / mixed
すべて）について、行 z=t-4 は 2トークン body (t-2,2) の行と
R ∈ [0, t+(t-4)+n-2]（T-CSUM, K1312）の**全点で一致する**。例外は正確に次の2点:

| 族 | t | 行 | R | X の値 | body の値 |
|---|---|---|---|---|---|
| (2,2,2) | 6 | 2 | 8 | 1 | 0 |
| (2,2,2,2) | 8 | 4 | 13 | 2 | 0 |

検証: t=6..20 完全 census、367族（alleq 8 / z0 2 / mixed 357）、12,511点、
違反は上記2点のみ（R1）。per-t 族数は t=6..20 で
{1,1,3,3,6,7,11,13,20,23,33,40,54,65,87}（列挙完全性の表明付き）。

**例外の構造説明**: 2つの例外はいずれも alleq 族で、必要行 t-4 がその崩壊帯の
下端より**さらに下**にあるケースに正確に一致する。alleq (2^k) の zstar は
K3513 で (2^3)→4, (2^4)→5, k>=5→2k-4（dist=4、データ）。必要行は 2k-4 なので、
k=3 では 2 < 4、k=4 では 4 < 5 で帯の外、k>=5 ではちょうど帯の下端。
したがって例外は (2^3), (2^4) に限り、k=5..10（t=10..20）はすべて清潔
（R2 alleqテーブル、bad 0）。z0 (3,2,2)@t7・(3,3,2)@t8 は清潔（zstar=0 の帯内）。

## 主結果2: K3538 antecedent-(i) の修復 (B2-prime)

K3538 の条件付き定理は仮定 (i)「A子はすべて行 s-5 で共有 body (s-3,2) と一致
する [= ZSTAR-2M(s-1)]」を置いた。この仮定は**正確に2点で偽**である:
親 (3,2,2)@s7 R9（A子 (2,2,2)@rr8: 真値 1 vs body 0）と
親 (3,2,2,2)@s9 R14（A子 (2,2,2,2)@rr13: 真値 2 vs body 0）。
ROW-T4 の2例外点と正確に同じ2点である（A子は min=2 1-free なので当然）。

**B2-prime**: (i) を真のエンジン値に差し替え、(ii) は K3537 UPSILON 形式の
まま、(iii) はエンジンのまま mex を計算すると、K3532 EDGE-BLOCK 値 v(R) が
**全 R・全族で再現される**:
- s=6..16: 126族（two 11 / z0 2 / mixed 113）bad 0（R4）
- s=17,18（拡張）: 95族（two 2 / z0 0 / mixed 93）bad 0（R5）

**mex無害性 (R3)**: 2例外点では (i) の値を真値にも body 値にもした mex が
一致する（親 (3,2,2)@R9: {i:1,ii:0,iii:1} と {i:0,ii:0,iii:1} の mex は
ともに 2 = v(9)。親 (3,2,2,2)@R14: {i:2,ii:0,iii:3} と {i:0,ii:0,iii:3} は
ともに 1 = v(14)）。これが出版済み B2（body 仮定）が bad 0 で通過した理由。

**依存リストの更新**: K3538 の m=2 EDGE-BLOCK 残依存は
{ZSTAR-2M(s-1), K3537, 2 GAP-2記録点} → **{ROW-T4 (単一行法則) + 2 A子記録点,
K3537, 2 GAP-2記録点}**。ZSTAR-2M(s-1)（帯全体の予想）は依存から外れ、
必要なのは行 t-4 の1行のみ（mixed は K3513 ZSTAR-2M の帯端行と一致、
z0 は zstar=0 で帯内、alleq k>=5 は帯端行、k=3,4 のみ帯の外だが
正確に2記録点）。最終証明では body の行 s-5 の値は K3502 2トークン閉形式
（proved）で供給できる。

## 電池 (verify.js, 決定的・fail-closed)

- X0: H vs Hraw 交叉 bad 0
- R1: ROW-T4 完全 census t=6..20（367族 12,511点、例外正確に2点・値まで一致）
- R2: 例外構造（alleq (2^3)..(2^10) テーブル・z0 清潔・例外点近傍の行dump）
- R3: mex無害性（2例外親点の完全オプション集合記録）
- R4: B2-prime s=6..16（126族 bad 0・真値≠body 正確に2点）
- R5: B2-prime 拡張 s=17,18（95族 bad 0・差分0点）
- R6: TAMPER 5種すべて強検出（ii-noblk 59/69, v-E+2 58/69, v-tailflip 58/69,
  i-xor 69/69, iii-xor 69/69）

決定性: audit.json 2回実行 byte-identical（sha256 f5ba005b...）。
独立検証: xcheck.py（Python 生再帰・別コードパス）で P1 census t=6..14
（65族 1,497点・例外2点一致）、P2 B2-prime s=6..12（35族 bad 0・差分2点一致）、
P3 例外点値・(2^5)@t10 清潔・z0 清潔、すべて再現。

## 限界・次課題

- ROW-T4 は予想（t=6..20 完全）。全称証明ルート: 1108z スコーピングどおり
  低域 R<=min(z,t) は K3540 MASTER（proved）で自動一致、残義務は高域
  R ∈ [t-3, Rm] のみ。A子は子族の行 (t-1)-3（START RULE 領域）、C子は行 t-5
  （K3538 の行そのもの）を踏むため、足跡は下に成長する。位置ベースの
  MASTER型 reformulation が本命。
- 2 A子記録点・2 GAP-2記録点の法則化（4点はすべて min=2 の小族。
  (2,2,2)/(2,2,2,2) は alleq band の外の点、GAP-2 側は Z0-form 親に由来）。
- B2-prime の s>=19 拡張と、(ii) K3537 の全称証明（別レーン）。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
scheduled task 実行（PC 到達不可）。repo へは github_app connector 経由。


## 拡張アドエンダム (1115z・ext.js + xcheck-ext.py)

kit 3/3 出版後の同セッション拡張 (成果物: ext.js / xcheck-ext.py /
output/ext-audit.json / output/ext-xcheck.txt):

- E1: ROW-T4 census t=21..24 完全: 613族 (alleq 2 / z0 0 / mixed 611)、
  28,433点、違反 0。per-t 族数 {21: 104, 22: 136, 23: 164, 24: 209}。
  t=6..20 (本体) と合わせ ROW-T4 は t=6..24・980族・40,944点で機械検証済み、
  例外は正確に従来の2点のみ。alleq (2^11)@t22・(2^12)@t24 は清潔
  (k>=5 則が k=11,12 まで延長)。
- E2: B2-prime (真値A子) s=19..22: 394族 {two 4 / z0 0 / mixed 390} bad 0、
  真値≠body は 0 点 (既知の2点は s=7,9 で範囲外)。s=6..18 (本体) と合わせ
  s=6..22・615族 bad 0。
- E3: B2 (body仮定・出版済み形式) s=19..22: 394族 bad 0。
- E4: GAP-2 プロファイル s=6..22 (body (i)・K3537 (ii)・v(R) EDGE-BLOCK 形式):
  必要点 4,776 / 自由 17,161 / 矛盾 0、パターン3種 {w0v2: 4424, w1v1: 351,
  w1v2: 1}、Theorem U 供給外は正確に従来の2点
  ((3,2,2)@s7 R9 rr8 w=0・(3,3,2)@s8 R11 rr10 w=1)。
  s=6..16 部分は出版値 (653/3042・{578,74,1}・2点) を正確に再現。
  「2記録点」法則は s=6..22 で安定。

独立検証: xcheck-ext.py (Python 生再帰・別コードパス): X1 census t=21..22 完全
(240族 10,501点 例外 0)・X2 alleq (2^11)@t22・(2^12)@t24 清潔・X3 B2-prime
s=19..20 (153族 bad 0・diff 0)・X4 2記録点の必要値再現 (known/v/wok 全一致)、
すべて PASS。決定性: ext-audit.json 2回実行 byte-identical
(sha256 4cbfceb4...)。

教訓: 当初 E2-E4 は min>2 の族を含む広いドメインで走らせ bad=952 を出したが、
これは K3538 の定理ドメイン (1-free min=2) の外の族によるもの。ドメインを
出版済み verify.js (min===2 フィルタ) に揃えた後は全電池 bad 0。
