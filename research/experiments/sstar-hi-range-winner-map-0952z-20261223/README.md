# s*∈[1/4,1) hiレンジ理論: 6位相minTT表・窓族一般化・勝者写像 (0952z, 2026-12-23)

高速レーン 0952z セッション。K3039 (0652z) が P7 で除外した s*∈[1/4,1)
29レコードを含む hi レンジ全体の理論化を完了。環境リセットによりローカル
計算結果を喪失したため、全レコード（旧 sweep 52 + 新規 hi レイ 29 = 81）を
再計算からやり直し、理論を再確立して全検証をパスした。

K item: K3044（当初 K3042 として出版後、並走 0853z パート2の K3042-minTT-sigma-regime.md（09:32:01Z 出版）との番号重複を検出し改番。search_code のインデックス遅延で空番確認が誤っていた）。

## 主結果

1. **[PROVED] 6位相 minTT 表**: band n（n≥0）で s* の位相
   (0,1/4),(1/4,1/3),(1/3,1/2),(1/2,2/3),(2/3,3/4),(3/4,1) ごとに
   tt_pair が確定: ph0 (half−n, k−2n), ph1 (half−n, k−2n−1),
   ph2 (k−2n−1, half−n), ph3 (k−2n−1, half−n−1),
   ph4 (half−n−1, k−2n−1), ph5 (half−n−1, k−2n−2)。
   band −1 は (half, k)。常に minTT = 2·xa(r2) が厳密。
   4最小 a 値 a_1..a_4 も各位相で閉形式（a_2 = 4s*, 2−4s*, 2s*, 2−2s*,
   4s*−2, 4−4s*）。
2. **[PROVED] 折り返し3族と普遍恒等式**: half族 rung half−n+j ↦ a=|2s*+2j|、
   k族 rung k−2n−i ↦ a=|4s*−2i|、low rung r ↦ 2r。全位相で
   **a_1+a_4 = a_2+a_3 = 2** が成立し、5最小 a 窓 (V+5) ≡ VFAM(2)。
3. **[PROVED] D@2r 定理**: 窓 a値 {2r−a_2, 2r−a_1, 2r, 2r+a_1, 2r+a_2} は
   位相別 rung 公式で実現され（feasibility: ph0 r≤2n, ph1–4 r≤2n+1,
   ph5 r≤2n+2）、regime 2rφ≤π/4 で **W(D@2r) = minTT·cos(2rφ) が厳密**。
   band n≥1 の深中心は 4n / 4n+2 / 4n+4。0520z・0652z の D@2/D@4/D_n を
   全て含む一般化。
4. **[PROVED] VFAM(Θ) シフト族**: a値 {Θ−a_4, Θ−a_3, Θ−a_2, Θ−a_1, Θ}、
   leading ratio cos((Θ−a_4/2)φ)sin(a_4φ/2)/sin(a_2φ)。最深 Θ は
   ph1 4n+2、ph3/ph4 4n+4。
5. **[PROVED] R1+(2r) 族（新発見）**: a値 {2r−a_1, 2r, 2r+a_1, 2r+a_2,
   2r+a_3}。r=1 が旧 R1+（2−a_1=a_4 で退化）。n≥1 の ph2/ph3 では
   深中心 2r=4n+2 まで実現可能（(160,50)(272,85)(380,120)(646,204) で
   rung 集合・bigint W とも厳密確認）。
6. **[PROVED] σ対称性**: (n,s*) ↦ (n−1,1−s*) で fold 値集合不変。
   band −1 の VTX-STRADDLE {0,half,k} は band 0 ph0 の鏡像で W=minTT
   厳密（band −1 全8レコード ratio=1.0）、**band −1 FAIL ⟺ s*≥1−b_0**。
7. **[LEADING+COMPUTED] 勝者写像と8交差点定数**: 位相×band の勝者族表
   （README 下表・ノート§9）と、交差点の統一原理: 対角窓 leading ratio
   √2/(2a_2) と局所最良軸族の tie で全定数
   b_0=√2/8, c_1=1−√2/2, c_2=√2/4, c_3=(2−√2/2)/3, c_4=(1+√2/2)/3,
   c_5=1−√2/4, c_6=√2/2, c_7=1−√2/8 が出る。有限 φ では O(φ) シフト
   （観測: c_2+5e-5@t=1012, c_4+7e-5@t=27, c_5−1.8e-4@t=125,
   c_6+1.6e-4@t=668, c_6+2e-3@t=25）。
8. **[PROVED/COMPUTED] verdict 定理**: band 0 ph0 FAIL ⟺ s*≤b_0
   （K3039 と整合）、ph1–5 常時 NOFAIL（D@2 保護）、band n≥1 常時
   NOFAIL、band −1 FAIL ⟺ s*≥1−b_0。
9. **[COMPUTED] 81 レコード検証**: 0421z 既刊 slim 3本（52レコード、
   うち6件は今回再計算で補完し minTT sha256 が既刊値と一致確認）+
   新規 hi レイ 29 本（交差点 c_1..c_7 の bracket 設計）。
   P1 minTT表（bigint sha256）81/81、P2 窓再構成（bigint sha256 +
   fixed-point float）81/81、P3 分類+閉形式 81/81、P4 verdict 81/81、
   勝者写像（leading order）76/81（不一致5件は全て c_2,c_4,c_5,c_6 の
   2e-3 近傍で O(φ) シフトとして理論的予期）。
10. **0652z P7 除外のクローズ**: 0652z が「s*∈[1/4,1) 29件は Part 1 のみ
    適用」とした除外対象は本キットで理論化・検証済み。K3039 定理A の
    hi レンジ拡張は leading ratio √2/(2a_2) のみ（厳密化は次課題）。

## ファイル

- `notes/sstar-hi-range-proof.md` — 証明ノート（§1-12: setup、fold 3族、
  6位相 minTT 表、普遍恒等式、D@2r、VFAM(Θ)、R1+(2r)、σ対称性、
  勝者写像+8定数、verdict 定理、検証要約、限界）。数学的 正確性優先で英語。
- `scripts/sstar_hi_verify.py` — 検証ドライバ P1-P4 + 勝者写像チェック。
  0421z slim 3本は依存として相対パス参照（K0421Z_OUT で上書き可）。
- `scripts/ray_sweep_gen.py` — 0421z キットの生成器のコピー
  （regtest (228,72) 一致確認済み）。
- `outputs/hi-rays-slim.jsonl` — 新規 29 hi レイ（0421z slim schema 準拠、
  band_n 付き）。
- `outputs/sstar-hi-verification.txt` — 検証出力（81 レコード）。
- `outputs/MANIFEST-sha256.txt` — 収録ファイルの sha256。

## 依存

- 0421z kit `research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/`
  （slim データ: sweep-16x5 20 + sweep-38x12 20 + sweep-710x226 12 レコード）。
  検証の再実行は `python3 scripts/sstar_hi_verify.py`（既定で上記
  outputs/ の slim 3本を読む。ローカルコピーに対しては K0421Z_OUT=DIR）。
- 0652z kit `research/experiments/ktpi-diag-ratio-identity-0652z-20261223/`
  （定理A・minTT 補題の s*<1/4 証明。本キットは hi レンジを leading
  order で接続）。

## エピステミック注記

minTT 表・fold 3族・普遍恒等式・D@2r 定理・VFAM(Θ)・R1+(2r)・σ対称性・
verdict 定理（FAIL 方向）は [PROVED]（初等三角 + rung 集合の同一性、
81 レコードで bigint 厳密検証）。勝者写像と8定数は φ→0 の [LEADING]
で、有限 φ では O(φ) シフトが観測済み（c_1,c_3,c_7 は bracket で
綺麗に挟み込み、c_2,c_4,c_5,c_6 はシフト観測）。「他族が決して勝たない」
は leading order + 81 レコードの有限検証のみ。D@2r の厳密性は
2rφ≤π/4 regime（本キット最大 2rφ=0.13）。対角窓の hi レンジ厳密理論
（K3039 定理A の拡張）は未解決で次課題。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・adoption-pending scratch 不変。
