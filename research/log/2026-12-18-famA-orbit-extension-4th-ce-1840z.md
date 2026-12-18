# 2026-12-18 fast lane s11（1840z）: 族A 軌道完全延伸・第4反例・gap-0 クラス

## 経路

前半（1530z セッション続き）: Lemma XR の機械検証（xr_census・20k 以下
w2 in-zone 2832/2832・違反 0）、Family V / 族A margin-0 スキャン
（famv_scan_1m・m ≤ 10⁶・348665 gap クラス・w2 候補 0・w0 対照 m=5,1325）、
族A/V 形状センサス（family_av_census）まで完了済み。

後半（本セッション）: 1815z キット（K2631・addendum-7 K2632・HEAD a1e950d）
を確認し、open item (a)「k=19 列の構造から追加反例の存在が示唆される」を
Pell 軌道延伸で直接攻撃。

1. famA_extend.py 作成（決定的 Miller-Rabin/Pollard rho・Cornacchia による
   大素数ガウス分解・Pell 軌道ステップ・決定チェック: W ≥ 2w ⟺ ¬feasible(2w−2)、
   W ≤ 2w ⟺ box 非空、D ≤ 2w+4 / ≤ 2w+2 ⟺ rotated feasibility）。
   calibrate: 出版 64 クラス再決定 → side・CE とも 0 mismatch。
2. extend: 12 カラムを m ≤ 10²¹ まで完全決定 → **第4反例発見**
   m = 26185229299460965 = 85·F(71)（k=19・w=L(71)・W=2w・D=W+4・gap=4）。
   反例は k=19 列の Fibonacci 指数 n=31,41,71 に集中。
3. カラム追加: s=5/s=13 負 Pell 鎖の次の解として k=6119 (a=5473)・
   k=11691 (a=6485)・k=109801 (a=98209) を追加（1815z の k ≤ 11180 を超える
   新カラムを含む）。15 カラム合計 180 クラス、W=2w はちょうど4。
   ※ k=109801 の a は 97557 でなく 98209（負 Pell チェーンの再検算で修正）。
4. exact/exactall: 147 クラスの厳密 W/D → w2 はすべて gap ≥ 4（修正予想と
   整合）・**w0 で初の gap-0 クラス** m = 72361670123381105 = 5·F(79)
   （W = D = 10324212807412336）を発見。
5. verify_ce.py: 反例4 + gap-0 の独立総当たり検証（witness 列挙・
   min_span 非依存）→ すべて VERIFIED。gap-0 の構造は y 対称下弧 5 点
   （span = range_x = 2a・span_rot = 2a・δ=0）で、Lemma S として一般化。
   W2y との対比で w2 では in-zone に現れない（系 S'）。
6. 1815z addendum-7（famAext/famAkext・Node.js）との交差検証:
   重複 29 クラスの W/D が 29/29 完全一致。

## 手証明（kit proof.md に全文）

R0（span_rot ≥ span の点ごと単調性）・XR（全チャネル版・E2 の一般化）・
H-band/H（半平面バンド・Theorem Q の半平面一般化）・M0/M1（rung 高さの
mod 8 パリティ）・三分割定理（w2 in-zone 脅威は Family V / 族A の2形状に
限る・全チャネル）・A1（族A パラメータ化のチャネル非依存化:
x± = σ(k·span±2)、4m² = (4k²+1)(span²+16)、k 奇）・(f') 帰着
（修正予想 ⟺ Family V 2h=W 実現の不在、第二枝はセンサス内で空・全称は open）・
Lemma S / 系 S'（対称弧 gap-0 機構は w0 限定）。

## open items（次回候補）

- (a') 第5反例: k=19 列の n > 91（m > 10²¹・CAP 緩和か効率化）、
  s=5 鎖の次カラム k=686105 (a=254813)、s=13 鎖の次 (k=11691 の次)。
  Fibonacci 指数 {31,41,71,...} のパターン（次は 101? 111?）は未予測。
- (f'') 第二枝の全称空虚性: W = 2w ⟹ D ≥ 2w+4（族A で gap ちょうど4）の
  証明。FA4 の強化として攻められるか。
- 族B（w < 4k）の軌道延伸への同様の枠組みの適用（1815z open (g)(h)）。
- gap-0 w0 クラスの一般条件（Lemma S の逆: どのクラスが対称弧最適を
  持つか）と、w0 での gap の下限（0, 12, 16, ... の分布）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。実行環境は scheduled task（PC 非到達）。
