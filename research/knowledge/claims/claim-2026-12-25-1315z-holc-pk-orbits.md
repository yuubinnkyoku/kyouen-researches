# claim 2026-12-25 1315z: holc-pk-orbits

- **status: CLOSED**
- session: 2026-12-25 1315z fastlane
- kit: research/experiments/holc-pk-orbits-1315z-20261225/
- K item: K3262-holc-pk-orbits

## claim

K3260 の open「#orbits ≥ 3 の例の探索」を Hol(C_N) 族内で完全に
解決する定理パッケージ HOLC-PK-ORBITS を出版する。

主要な結果:

1. **COR-PK（全称・p 奇素数・k ≥ 1）**: Hol(C_{p^k}) の R 上共役
   軌道は **ちょうど k 個**で、タイプ j = ord_U(a)（j = 0..k−1）で
   分類。#full = (p−1)p^{2k−2}・|R| = p^{k−1}・ratio = 類数 =
   p^{k−1}。軌道 j ≥ 1 のサイズ = (p−1)p^{j−1}・
   **im μ_j = 1 + p^j Z/p^k**（位数 p^{k−j}）・軌道 0 = {⟨t⟩}。
   部分群分類 ⟨m_{a,c}⟩ = ⟨m_{a,c'}⟩ ⟺ c'c⁻¹ ≡ 1 mod p^j。
2. **COR-PK2（全称・p = 2・k ≥ 2）**: #full = 2^{2k−3}・軌道数 =
   k−1・ratio = 2^{k−2}。タイプ j（2 ≤ j ≤ k−2）はサイズ 2^{j−1}・
   im μ_j = 1+2^jZ。タイプ 1（a = 1+2^{k−1}）はサイズ 1・
   im μ_1 = U(2^k)。a ≡ 3 mod 4 は非正則（対消去で full なし）。
3. **COR-CRT（全称）**: N = ∏ q_i^{k_i} で軌道数・#full・ratio は
   素冪成分の積。全 N で閉形式:
   #orbits = ∏_{q 奇} k_q · max(1, k_2−1)・
   ratio = ∏_{q 奇} q^{k_q−1} · 2^{max(0,k_2−2)}。
4. **K3260 open #3 の解決**: **Hol(C_27)（3 軌道・サイズ {1,2,6}・
   im μ 位数 {18,9,3}・ratio 9）が #orbits ≥ 3 の最小例**。
   Hol(C_{p^k})（k ≥ 3）は k 軌道・Hol(C_{2^k})（k ≥ 4）は k−1
   軌道・CRT で任意個（例: N = 675 = 27·25 は 6 軌道）。

検証: 単一ファイル検証器（stdlib のみ・決定的・約 6.5 秒・別 cwd
再実行で log byte-identical・JSON は meta.elapsed_sec 以外
byte-identical）が **5 checks ALL PASS**:
- census: N = 2..60 ∪ {63,64,72,81}（63 N 値）の完全センサス・
  THM-COUNT 整合（#full = (|Hol|/N)·Σ_O φ(N)/|im μ_O|・
  |O|·|im μ| = |Hol|/N・#full = |R|·φ(N)）。
- cor_pk: COR-PK アンカー (p,k) = (3,2),(5,2),(7,2),(3,3),(3,4) と
  COR-PK2 の 2^k（k = 2..6）: #full・|R|・軌道数・サイズ・im μ
  **集合として** 1+p^jZ まで完全一致。
- cor_crt: 63 ケース全てで積予言一致。
- orbit3: N = 27・81 の軌道データとセンサス内 #orbits ≥ 3 の一覧
  {16:3, 27:3, 32:4, 48:3, 54:3, 64:5, 72:4, 81:4}。
- k3260_regression: Hol(C_5) 4/1/1・Hol(C_7) 6/1/1・Hol(C_8)
  8/2/2/2（サイズ [1,1]・im μ 両方 U(8)）・Hol(C_9) 18/3/2/3・
  im μ 第 2 軌道 = {1,4,7}（K3259/K3260 出版値と完全一致）。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- K3260 open #3 のうち Hol(C_N) 族は本 claim で完全決定。
  一般推移群での軌道数の組合せ論（上界・下界）は open のまま。
- K番号 K3262 は出版時点の最新 main で空き確認
  （items/claim/experiment/log の4パスとも取得 404）。

## CLOSE

- 出版コミット: 89be357f（7ファイル・1コミット・main）。
- fetch-back 照合: 7/7 byte-exact（remote 取得内容 == local 生テキスト・
  git blob SHA-1 全一致: README 75b5a100・verify.py f9a9b405・
  verify.json 681809d7・verify.log 9f2754f1・K item c4f69c11・
  claim d875f11b・log f6e91a09）。
- 検証: ALL PASS・5 checks・決定的（別 cwd 再実行で log byte-identical・
  JSON は meta.elapsed_sec 以外 byte-identical）・stdlibのみ・約6.5秒。
- K番号 K3262 は出版時点の最新 main で空き確認
  （items/claim/experiment/log の4パスとも取得 404）・出版後の
  list_commits で K3262 の奪合なし（隣接コミットは n11 レーンと
  leak54-singleclass evidence upgrade（K3259/K3260 更新・新規K番号なし））。
- 並走 n11 長期レーンとのパス・K番号衝突なし。
