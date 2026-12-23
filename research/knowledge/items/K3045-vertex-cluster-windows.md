---
id: K3045
title: "頂点クラスタ窓の5-coset位置格子と辞書ピン止め [PROVED]（s*∈(1/4,1)・band n∈[0,6]・クリーンドメイン）: 辞書rungの折り返し位置 p(r)=dist(r,ρℤ)=|r−mρ|（m∈{0,1,2}、m≥3は n+s*<k/10 で不可能）は全て Λ=ℤ+{0,±s*,±2s*} に乗る（バンド非依存・頂点は位置0・対角候補c_m族はΛ外）+ gap列のs*レジーム別決定（(1/4,1/3):(s*,1−3s*,4s*−1,1−3s*,s*)、(1/3,1/2):(1−2s*,3s*−1,1−2s*,3s*−1,1−2s*)、(1/2,2/3):(2s*−1,2−3s*,2s*−1,2−3s*,2s*−1)、(2/3,3/4):(1−s*,3s*−2,3−4s*,3s*−2,1−s*)、(3/4,1):(1−s*,1−s*,4s*−3,1−s*,1−s*)）+ 片側窓マスター公式 W=2N^k sin(σφ)·max(|cos 2cφ|,|sin 2cφ|)（全候補点が半径N^kの円上: xa_r=N^k|sin 2rφ|・ha_r=N^k|cos 2rφ|、和積公式のみで単調性不要、クリーンドメインでmax=cos）+ 辞書実現キャップ（coset-2s*: m∈[−1,2n]・coset-1−s*: m≤20−n・coset-s*: m≤n+20・coset-0: low rung ≤min(20,ρ/2)）が同一窓タイプの勝者を最大移動wにピン止め + 8族の厳密恒等式（F_n={half+n,k−4n−1,k,half−3n−1,2n+1}: W=2N^k sin((1−s*)φ)cos((4n+1+s*)φ)、E_n: W=minTT·cos((4n+2)φ)、G_n: W=2N^k sin((2−3s*)φ)cos((4n+2+s*)φ)、J_n: W=2N^k sin((3s*−1)φ)cos((4n+3−s*)φ)、H_n: W=minTT·cos((4n+2+2s*)φ)、H'_n: W=2N^k sin(s*φ)cos((4n+4−s*)φ)、I_n: W=minTT·cos((4n+4)φ)、Emフォールバック(n=6限定): W=minTT·cos((4n+2)φ)、存在条件 E/F/G/J/H/H'/Em:n≤6・I:n≤5）+ D_nはs*>1/4で楔状に破られる（coset-2s*点2n−1+2s*がD_n弧に侵入、rung k−1で実現）+ NOFAIL系（s*∈(1/4,1)・n∈[0,6]でE/H/H'/I/Emのいずれかが常に存在しW<minTT、verdict=NOFAIL厳密）+ 勝者写像 diag|F|E|diag|G|J|diag|H|H'|diag|I（一階、8交点定数はK3044と完全一致）+ K3044（0952z並走・fold値ベース）との族単位厳密対応（F=VFAM(4n+2)、E=D@(4n+2)、G/J=R1+(4n+2)、H/H'=VFAM(4n+4)、I=D@(4n+4)、Em(n=6)=D@(4n+2)、W公式・rung集合・交点定数すべて一致、両セッションの独立導出の相互検証）+ 465新規レイ+既刊37レコードの厳密閉形式検証（fam勝利: rung同一性+閉形式・diag勝利: tp包絡同点、勝者465/465+37レコード再構成29/29、verdict全一致、P0閉形式相互検証525チェック max rel dev 1.4e-13、交点ブラケット: c_1∈(0.29216,0.29541)・1/3∈(0.33195,0.33537)・c_2+O(φ)シフト∈(0.35360,0.35372)・c_3∈(0.42932,0.43255)）+ 0952z hi-rays 29レイの相互検証28/28 PASS（K3044の勝者写像[LEADING]不一致5件は厳密判定で0件に解消、c_1∈(0.29173,0.29434)・c_3∈(0.42889,0.43142)・1/2∈(0.49962,0.50008)・2/3∈(0.66474,0.66681)・c_7∈(0.82267,0.82453)・band 1でもc_1・c_7、c_4/c_5/c_6のブラケット端がK3044のO(φ)シフト観測（c_4+7e-5@t=27・c_5−1.8e-4@t=125・c_6+1.6e-4@t=668）と正確に一致）"
kind: proposition
status: proved
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
- vertex-cluster
aliases: []
relations:
- type: extends
  target: K3044
  note: 並走0952zセッションがfold値ベース（D@2r/VFAM/R1+族・8交点定数[LEADING]・81レコード検証）で出版した同一構造を、位置格子ベースで独立導出。族単位の厳密対応（notes §8対応表）で両導出が一致することを確認。本項目の追加: 5-coset位置格子の定式化、辞書実現キャップによるピン止め補題（K3044のfeasibilityは[1,k]はしごbound、本項目は辞書boundでper-ray勝者確定を厳密化）、勝者判定の一階漸近でなく厳密閉形式による465レイ検証（K3044はleading 76/81）、t≤2500の交点ブラケット（c_2のO(φ)シフト+5e-5を両セッションが独立に観測）。
- type: extends
  target: K3039
  note: s*∈(0,1/4)の対角窓ratio恒等式・tp包絡補題の上に、s*∈(1/4,1)の頂点クラスタ側全構造を構築。diag勝利レコードの検証はK3039定理A・tp包絡（shadow==diag同点）に依存。D_nがs*>1/4で楔状に破られる機構（K3039 P7除外の正体）を位置格子で説明。
- type: related
  target: K3042
  note: minTT（σレジーム定理）を族の閉形式の基準尺として使用。band−1ミラー8件（σ=1−s*<1/4）は本理論の範囲外で、minTTはK3042 Part F・verdictはK3044 §8/§10で被覆。
artifacts:
- path: research/experiments/ktpi-vertex-cluster-windows-0920z-20261223/notes/vertex-cluster-windows-proof.md
  role: proof
  note: 位置格子理論の証明ノート（§1-10、[PROVED]/[PROVED-1]/[COMPUTED]区分、英語）。K3044との対応表・検証要約・限界を含む。
- path: research/experiments/ktpi-vertex-cluster-windows-0920z-20261223/scripts/vertex_windows_verify.py
  role: verifier
  note: 検証ドライバP0-P5（閉形式相互検証・既刊レコード再構成・tscan A/B/C勝者判定・決定性）。
- path: research/experiments/ktpi-vertex-cluster-windows-0920z-20261223/outputs/vertex-windows-verification.txt
  role: certificate
  note: 検証出力（P0: 525チェック max rel dev 1.4e-13、P1-P4: 勝者・verdict全一致、交点ブラケット、P5: 決定性）。
- path: research/experiments/ktpi-vertex-cluster-windows-0920z-20261223/outputs/hi-rays-xcheck.txt
  role: certificate
  note: 0952z hi-rays 29レイの相互検証出力（28/28 PASS、c_1..c_7全交点ブラケット、band 1ブラケット、K3044のO(φ)シフト観測の定量確認）。
- path: research/experiments/ktpi-vertex-cluster-windows-0920z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: 収録ファイルのsha256（tscan slim 7ファイル含む）。
---

# 頂点クラスタ窓の5-coset位置格子と辞書ピン止め（0920z 2026-12-23）

## 概要

0920zセッションで s*∈(1/4,1) の頂点クラスタ窓の全構造を位置格子
ベースで独立導出した。並走0952zセッションが同一構造をfold値ベースで
K3044として出版（09:59Z）しており、両導出は族単位・交点定数単位で
厳密に一致する。本項目の独自の寄与は (a) 5-coset位置格子 Λ=ℤ+{0,±s*,±2s*}
の定式化、(b) 辞書実現キャップによるピン止め補題（同一窓タイプの
勝者=最大移動w、キャップがwを上から拘束）、(c) 勝者判定を一階漸近
ではなく厳密閉形式で465レイ+既刊37レコード検証、(d) 交点ブラケット。

## 主結果

1. **[PROVED] 5-coset位置格子**: p(r)=dist(r,ρℤ) は m∈{0,1,2} のみ
   （m≥3は n+s*<k/10 で不可能）。low/half/high族の折り返し位置は
   それぞれ coset 0/±s*/±2s* に乗り、Λ=ℤ+{0,±s*,±2s*} はバンド
   非依存。gap列はs*レジームごとに確定（title参照・notes §2）。
2. **[PROVED] 片側窓マスター公式**:
   W=2N^k sin(σφ)max(|cos 2cφ|,|sin 2cφ|)。全候補点が半径N^kの円上
   （xa_r=N^k|sin 2rφ|）による純三角法。クリーンドメインで
   2cφ<π/4 により max=cos。
3. **[PROVED] 辞書ピン止め**: 実現キャップが各cosetの実現位置の上限を
   与え、同一窓タイプ内では中心が対角に最接近する最大移動wが勝つため、
   各族は単一移動にピン止めされる。
4. **[PROVED] 8族の厳密恒等式**: F/E/G/J/H/H'/I/Em の rung集合・
   閉形式・存在条件（notes §4）。D_nはs*>1/4で楔状に破られる。
   Emフォールバック（n=6・s*∈(3/4,1)）はcoset-1−s*キャップが
   I型w=2n+1移動を禁止するためのD@(4n+2)窓。
5. **[PROVED] NOFAIL系**: s*∈(1/4,1)・n∈[0,6]・クリーンドメインで
   verdict=NOFAIL が厳密に成立（K3044 §10 と独立な証明経路）。
6. **[PROVED-1] 勝者写像**: diag|F|E|diag|G|J|diag|H|H'|diag|I。
   8交点定数はK3044 §9と完全一致（独立導出の相互検証）。
7. **[COMPUTED] 検証**: 465新規レイ+既刊37レコードで勝者判定が
   厳密閉形式により全一致。交点ブラケットは c_1・1/3・c_2(+O(φ)
   シフト、K3044の観測と整合)・c_3 を挟み込み。
8. **[COMPUTED] 0952z hi-rays相互検証（パート2）**: K3044キットの
   交点bracket設計29レイを本項目の厳密閉形式で再検証し28/28 PASS
   （1件はs*<1/4で範囲外正しく判定）。K3044の勝者写像[LEADING]
   の5件不一致（c_2,c_4,c_5,c_6近傍）は厳密判定では0件に解消。
   新規ブラケット: c_1∈(0.29173,0.29434)（tscan Bより狭い）・
   c_3∈(0.42889,0.43142)・1/2∈(0.49962,0.50008)・2/3∈(0.66474,0.66681)・
   c_7∈(0.82267,0.82453)、band 1でもc_1・c_7。c_4・c_6のブラケット端は
   K3044の観測シフト（c_4+7e-5@t=27、c_5−1.8e-4@t=125、
   c_6+1.6e-4@t=668）と正確に一致し、O(φ)シフト観測を独立に定量確認。

## 現在の根拠

- 証明: notes/vertex-cluster-windows-proof.md（§1-10）。
- 検証: outputs/vertex-windows-verification.txt。
  P0閉形式相互検証525チェック（max rel dev 1.409e-13）、
  P1既刊37レコード（29 in-range再構成・8ミラーは範囲外明示）、
  P2 tscan A 270レイ・P3 tscan B 84レイ（ブラケット）・
  P4 tscan C 111レイ（勝者・verdict全一致）、P5決定性2/2。
- tscan slim 7ファイル（467レイ）をキットに収録。依存の既刊slim
  6ファイルは再出版せず（0421z/0520zキット参照）。

## 限界

- 勝者写像は一階（有限φでO(φ)シフト）。ただし検証の勝者判定自体は
  各レコードで閉形式により厳密（leading mapの近似ではない）。
  c_1..c_3は自走tscan+hi-rays双方のブラケット、c_4..c_7はhi-rays
  ブラケット（パート2）で挟み込み済み。シフトの閉形式は K3046（1〜5次法則・1015z）と K3048（Theorem W: d1=√2μ/σ′・d2閉形式、独立導出で同一、argmin语义の明確化）で確定。
- クリーンドメイン（t≥18 かつ ρ/4−3>2n+2.5、n=0:t≥18, n=2:t≥25,
  n=6:t≥45）外の小k族は本証明の範囲外（K3042/K3044計算検証で被覆）。
- band−1ミラー（σ<1/4）は範囲外（K3044 §8/§10で被覆）。
- 「{diag,F,E,G,J,H,H',I,Em}以外の族は勝たない」の主張の
  一階部分はO(φ)注意を継承（notes §10）。
- b_n=√2/8全称は引き続き[CONJECTURE]。11×11接続は3窓予測の記録のみ
  （空盤UNKNOWN不変・verdicts不消費）。
