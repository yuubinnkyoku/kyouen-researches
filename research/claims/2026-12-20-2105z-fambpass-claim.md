# 2026-12-20 2105z claim: famB 通過型の全称決定 (fast lane s11)

## Status: CLOSED

K2746 (famdc-permanent) の引き継ぎ①「famB 通過型（ep− 寿命 k=10..13 で
消滅）の全称証明」を実施する。K2743 (FAMDRIFT) 寿命表の famB 行
（ep+ 9,10 / ep− 10..13）を全偶数 s = 2k−2 ≥ 12 に全称化する。

## 事前主張（実行前・K2743 寿命表 + K2719 member レベル観測に基づく）

- famB = {−f4+g_{2r}}（2r = 6..2k・K2743 記法）の below-cross 根は:
  - ep− 窓: (k, m) = (10, 8), (11, 6), (11, 14), (12, 6), (13, 6) のみ
    （m = 2r）。k ≥ 14（s ≥ 26）では全 member が根を持たない。
  - ep+ 窓: (k, m) = (9, 8), (10, 6) のみ。k ≥ 11（s ≥ 20）では全 member
    が根を持たない。
- 機構（予想）: 各 member の gap 関数 h_m(eps) は窓内で単調（ep− は
  m ≤ s−2 で減少・m ≥ s で増加）であり、根の存在は端点符号
  E0(m,s)（eps=0・両窓共有）と Em(m,s)（ep− 端）/ Ep(m,s)（ep+ 端）の
  積の符号に帰着する。端点符号の razor track は m=6・m=8・m=s−6 の
  3 本で、それぞれば s=20/26（m=6 の E0/Em）・s=18/20（m=8）・
  s=22（m=s−6 の Em）で反転する。
- 大 member（m ≥ s−4）は E0 < 0（m=s−4 は恒等式 2cos(2π/s)−2cos(π/s)
  < 0）で always 側、中間 member は E0 > 0 で never 側。

## 手法

1. float 実験 (famb.js): k=7..40 両窓全 member の根走査・端点符号・
   単調性確認。K2743 寿命表 (k=7..30) との完全一致を検証。
2. 手証明 (PROOF.md): 端点の閉形式 (E0/Em/Ep)・単調性補題（m-term と
   u-term の対消去機構）・Maclaurin 上下界による符号表の全称証明。
3. 独立機械認証 (fambcert.js): BigInt 区間演算 (scale 2^160・方向付き丸め・
   permd.js アーキテクチャ流用) で端点符号 s ≤ 1000・単調性・razor
   case の厳密認証・決定性 2 回 byte 一致。

## 並走関係

- 2000z s54 prescan claim OPEN (K2745 使用予定) と無関係・ファイル重複なし。
- 長期レーン n11 battery (34922/9478/22150 等) と無関係。
- 本セッションは K2747 を使用予定（main で空き確認済み・K2745 は 2000z
  予約・K2746 は 2035z 使用済み）。

11×11 空盤は本件と無関係（UNKNOWN 不変・verdicts 不消費）。

## 結果（クローズ時）

K2747 [PROVED] として完了・main に反映済み（kit research/experiments/fambpass-2105z-20261220/ + K item + セッションログ）。
事前主張どおり: ep− 窓根 ⟺ (s,m) ∈ {(18,8),(20,6),(20,14),(22,6),(24,6)}（k 表示 10:8, 11:6, 11:14, 12:6, 13:6）・ep+ 窓根 ⟺ {(16,8),(18,6)}（9:8, 10:6）・全根一意・s ≥ 26 で ep− 根なし（midband Em(m,s) > 0 の押し上げ）・s ≥ 20 で ep+ 根なし（4 分割帯正値）。
手証明（全偶数 s ≥ 12, PROOF.md）+ 機械認証 certify allOK: true（149,691 checks・0 failures・決定性 2 回 byte 一致・roots 2 分法厳包含 7 根・enum で K2743 寿命表・K2719 メンバー行と完全一致）。
razor: Em(6,24) = −3.2e-3 → Em(6,26) = +4.25e-3、E0p(6,18) = −5.9e-3 → E0p(6,20) = +1.17e-2。
2035z の ep+ handoff 3 対 {(9,6),(9,10),(10,12)} は piecewise box_q0 では存在せず（enum すべて false）。
セッション内で発見・修正した正誤 4 件: ep+ 導関数符号・mmix(18)=12（≠10）・E0m(s−4,s) の角度恒等式 ((s−4)c = π/2−4c)・(G) 根条件の通過方向。
