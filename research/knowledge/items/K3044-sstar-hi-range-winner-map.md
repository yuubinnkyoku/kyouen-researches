---
id: K3044
title: "s*∈[1/4,1) hiレンジ理論 [PROVED]: 6位相minTT表（band n一般化: ph0 (half−n,k−2n), ph1 (half−n,k−2n−1), ph2 (k−2n−1,half−n), ph3 (k−2n−1,half−n−1), ph4 (half−n−1,k−2n−1), ph5 (half−n−1,k−2n−2)、band −1 は (half,k)、常に minTT=2·xa(r2) 厳密、a_1..a_4 も位相別閉形式で a_2=(4s*,2−4s*,2s*,2−2s*,4s*−2,4−4s*)）+ 折り返し3族（half族 half−n+j↦|2s*+2j|、k族 k−2n−i↦|4s*−2i|、low rung r↦2r）と普遍恒等式 a_1+a_4=a_2+a_3=2（→ V+5 ≡ VFAM(2)）+ D@2r定理（窓a値 {2r−a_2,2r−a_1,2r,2r+a_1,2r+a_2}、位相別rung公式、feasibility ph0 r≤2n・ph1–4 r≤2n+1・ph5 r≤2n+2、regime 2rφ≤π/4 で W(D@2r)=minTT·cos(2rφ) 厳密、深中心 4n/4n+2/4n+4、D@2/D@4/D_n を含む一般化）+ VFAM(Θ)シフト族（{Θ−a_4,Θ−a_3,Θ−a_2,Θ−a_1,Θ}、最深Θ ph1 4n+2・ph3/ph4 4n+4）+ R1+(2r)族の発見（{2r−a_1,2r,2r+a_1,2r+a_2,2r+a_3}、r=1が旧R1+で2−a_1=a_4の退化、n≥1 ph2/ph3 で深中心2r=4n+2、(160,50)(272,85)(380,120)(646,204) で厳密確認）+ σ対称性（(n,s*)↦(n−1,1−s*) でfold値集合不変、band −1 VTX-STRADDLE {0,half,k} は band 0 ph0 の鏡像で W=minTT 厳密、band −1 FAIL ⟺ s*≥1−b_0）+ 勝者写像と8交差点定数の統一原理 [LEADING]（対角窓 leading ratio √2/(2a_2) との tie で b_0=√2/8, c_1=1−√2/2, c_2=√2/4, c_3=(2−√2/2)/3, c_4=(1+√2/2)/3, c_5=1−√2/4, c_6=√2/2, c_7=1−√2/8 が全て導出、有限φではO(φ)シフト観測: c_2+5e-5@t=1012, c_4+7e-5@t=27, c_5−1.8e-4@t=125, c_6+1.6e-4@t=668, c_6+2e-3@t=25）+ verdict定理（band 0 ph0 FAIL ⟺ s*≤b_0、ph1–5 常時NOFAIL（D@2保護）、band n≥1 常時NOFAIL、band −1 FAIL ⟺ s*≥1−b_0）+ 81レコード検証（P1 minTT表 bigint sha256 81/81、P2 窓再構成 81/81、P3 分類+閉形式 81/81、P4 verdict 81/81、勝者写像 leading order 76/81 で不一致5件は全て c_2,c_4,c_5,c_6 の2e-3近傍のO(φ)シフト）+ K3039 P7除外（s*∈[1/4,1) 29件）のクローズ"
kind: proposition
status: proved
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
aliases: []
relations:
- type: extends
  target: K3039
  note: 0652z P7 で理論範囲外とした s*∈[1/4,1) 29レコードを含む hi レンジ全体を理論化。minTT 補題（s*<1/4）を6位相表に一般化し、D_n 恒等式を D@2r 定理に、D@2/D@4 窓をその特例に格上げ。verdict 定理の FAIL 方向は K3039 の tp 包絡補題と整合（band 0 ph0 FAIL ⟺ s*≤b_0）。対角窓の hi レンジ厳密理論（定理A拡張）は K3046（定理A′・全s*・1015z）で解決済み。
- type: extends
  target: K2859
  note: 0421z kit の slim sweep 3本（16x5・38x12・710x226 計52レコード）を依存として読み込み、うち6件（38x12 j=1,20・710x226 j=9..12）は今回再計算で補完し minTT sha256 が既刊値と一致を確認。新規29 hi レイは交差点 c_1..c_7 の bracket 設計。
- type: related
  target: K3042
  note: 並走 0853z パート2のσレジーム定理（minTT の 3レジーム区分・σ=dist(s,ℤ) 記法）は本キットの 6位相 minTT 表と同一の minTT 構造を独立に理論化。σ∈(0,1/4) レジームは本表の ph0 と一致（r1=half−n*, r2=k−2n*, minTT=2N^k sin(4σφ)）。
artifacts:
- path: research/experiments/sstar-hi-range-winner-map-0952z-20261223/notes/sstar-hi-range-proof.md
  role: proof
  note: fold 3族、6位相 minTT 表、普遍恒等式、D@2r 定理、VFAM(Θ)、R1+(2r)、σ対称性、勝者写像+8定数、verdict 定理の証明ノート（§1-12、[PROVED]/[COMPUTED]/[LEADING] 区分、英語）。
- path: research/experiments/sstar-hi-range-winner-map-0952z-20261223/scripts/sstar_hi_verify.py
  role: verifier
  note: 検証ドライバ P1-P4 + 勝者写像チェック。0421z slim 3本は相対パス依存（K0421Z_OUT で上書き可）。P1/P2/P3 は bigint sha256 完全一致で検証。
- path: research/experiments/sstar-hi-range-winner-map-0952z-20261223/outputs/hi-rays-slim.jsonl
  role: data
  note: 新規29 hi レイ（0421z slim schema 準拠、band_n 付き、交差点 bracket 設計）。
- path: research/experiments/sstar-hi-range-winner-map-0952z-20261223/outputs/sstar-hi-verification.txt
  role: certificate
  note: 81 レコードの検証出力（P1-P4 全 0 失敗、勝者写像 76/81、per-record 表つき）。
- path: research/experiments/sstar-hi-range-winner-map-0952z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: 収録ファイルの sha256。
---

# s*∈[1/4,1) hiレンジ理論: 6位相minTT表・窓族一般化・勝者写像（0952z 2026-12-23）

（改番注記: 当初 K3042 として出版したが、並走 0853z パート2が 09:32:01Z に
K3042-minTT-sigma-regime.md を出版済みだったことが push 後に判明し（search_code の
インデックス遅延で空番確認が誤っていた）、K3044 へ改番した。）

## 命題

偶数kレイ (k,t)（N=t²+1、φ=atan(1/t)、s=n+s*、s*∈[0,1)、n=floor(s)）について:

1. **6位相 minTT 表 [PROVED]**: band n≥0 で s* の位相
   (0,1/4),(1/4,1/3),(1/3,1/2),(1/2,2/3),(2/3,3/4),(3/4,1) ごとに
   tt_pair が確定（ph0 (half−n,k−2n) … ph5 (half−n−1,k−2n−2)）。
   band −1 は (half,k)。常に minTT=2·xa(r2) が厳密。
2. **折り返し3族と普遍恒等式 [PROVED]**: half族・k族・low rung の fold が
   全 rung の a 値を生成し、全位相で a_1+a_4=a_2+a_3=2。
3. **D@2r 定理 [PROVED]**: W(D@2r)=minTT·cos(2rφ)（regime 2rφ≤π/4）。
   rung 公式と feasibility は位相別に確定。
4. **VFAM(Θ)・R1+(2r) [PROVED]**: シフト族の実現と閉形式。
   R1+(2r) は新ファミリー（r=1 が旧 R1+ の退化形）。
5. **σ対称性 [PROVED]**: (n,s*)↦(n−1,1−s*) で fold 値集合不変。
   band −1 は band 0 ph0 の鏡像。
6. **勝者写像 [LEADING]**: 位相×band の勝者族表と8交差点定数
   b_0,c_1..c_7 が対角窓 leading ratio √2/(2a_2) との tie から統一的に導出。
   有限 φ では O(φ) シフト。
7. **verdict 定理 [PROVED/COMPUTED]**: band 0 ph0 FAIL ⟺ s*≤b_0、
   ph1–5 常時 NOFAIL、band n≥1 常時 NOFAIL、band −1 FAIL ⟺ s*≥1−b_0。

## 対象範囲

s*∈[0,1) 全域（band −1, 0, n≥1）、偶数k。D@2r の厳密性は 2rφ≤π/4
regime（本検証では最大 2rφ=0.13）。勝者写像・8定数は φ→0 の leading
order（有限 φ で O(φ) シフト、c_1,c_3,c_7 は bracket で挟み込み、
c_2,c_4,c_5,c_6 はシフト観測）。

## 現在の根拠

- 証明: notes/sstar-hi-range-proof.md（§2 fold 3族、§3 6位相表、§4 恒等式、
  §5 D@2r、§6 VFAM、§7 R1+(2r)、§8 σ対称性、§9 勝者写像、§10 verdict、
  §11 検証要約、§12 限界）。
- 検証 [COMPUTED]: outputs/sstar-hi-verification.txt。81 レコード
  （0421z 既刊 slim 52 + 新規 hi レイ 29）。P1 minTT 表（bigint sha256）
  81/81、P2 窓再構成（bigint sha256 + fixed-point float）81/81、
  P3 分類+閉形式 81/81（片側族は bigint、両側族は trig ratio 1e-6、
  D@2r rung 恒等式は集合として厳密）、P4 verdict 81/81、勝者写像
  76/81（不一致5件は c_2,c_4,c_5,c_6 近傍の O(φ) シフトで理論的予期）。
- 環境リセットにより旧セッションの計算結果を喪失したため、全レコードを
  再計算からやり直して理論を再確立（minTT sha256 は 0421z 既刊値と
  全件一致、regtest (228,72) も一致）。

## 限界

- 勝者写像と8定数は φ→0 の [LEADING]。「他族が決して勝たない」は
  leading order + 81 レコードの有限検証のみ（k≤8520）。
- 対角窓の hi レンジ厳密理論（K3039 定理A の拡張、W_best_diag 閉形式）は
  K3046（パリティフリー定理A′・1015z）で解決済み（K3048が単一band形式との項別同値を監査、w奇数93レコード含む477/477）。本項目は leading ratio √2/(2a_2) で接続。
- 交差点の O(φ) シフトの符号・大きさは K3046 の1〜5次法則で閉形式化済み（K3048 が1次・2次法則を独立導出で同一結果、d1 0差・d2 1.16e-15、312近傍2次分類0ミス）。
- 11×11 接続は記録なし（本項目は理論完結が主目的）。11×11 空盤 UNKNOWN
  不変・verdicts 不消費・adoption-pending scratch 不変。
