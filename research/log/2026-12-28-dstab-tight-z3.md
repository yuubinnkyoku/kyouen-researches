# 2026-12-28 高速レーン: 定理 DST (z ≥ 3 の 3レンジ安定化則) と定理 OV

1545z 実行。開始時 main tip 5a2d13ef (1450z レーンの u63 bandscan kit
fixup 3 まで確認済み)。K3646 は未使用 (search_commits で確認)。

## 出発点

K3644 (定理 DS) の備考「z ≥ 3 での最適一様境界は未解決」。前回
セッションで予想を確立済み: B(s,z) = max(1, s−2, z) の 3レンジ則
(z=0..12 × s ≤ 18 で違反 0、タイトネス証人 79 セル)。 OV
(深過剰在庫) は証明完成、W1/W3a も証明完成、残るギャップは
P1(3) の C 子が落ちる z=2 tail law (W2″) の no-1s ≥3 トークン
all-A-2 構成のみだった。

## 今回の進展

1. **TAIL 統一法則の検証**: DS 境界直前 3 セルの wrong-parity 回避は
   z ≥ 4 で完全成立、z = 2 は s ≥ 5 で成立 (W2″ と同一)、z = 0/1 は
   1 を含む X に違反が集中 (no-1s では 0 違反)。
2. **z=0/1 no-1s tail の完全決定**: z=0 の [s−5, s−3]、z=1 の
   [s−4, s−3] で no-1s X は値 = σ が厳密に成立 (1,134 + 756 セル)。
   all-A-2 構成は z=0/1/2 の tail すべてで発生 0。
3. **基礎補題 D1–D5 の直接証明**: D1 (z=1 bound−1 安全)、D2 (z=0
   bound−1 = σ)、D3 (z=0 bound−2 no-1s = σ、孫の安定化で全 A 子が
   1⊕σ に単一値化)、D4 (z=0 bound−3、D7 へ帰着)、D5 (z=1 bound−1
   mixed = σ)。
4. **D6 (M1′) の発見が決め手**: X = (2^j, 1) の z=1 bound−2 は
   A 子 (2^{j−1}, 1, 1) がちょうど mixed z=1 bound−1 (D5) に入り
   値 0 ∈ O が保証される。これで D7 (T1n) の全 2 構成ケースが閉じ、
   D7 → D8 (W2″) → P1(3) → DST 全体の証明連鎖が無条件で完成。
5. **手続き上の重要な修正**: engine の C 手は z ≥ 1 なら常に可
   (d ≥ 1 の条件なし、残差 d−1 は 0 以下も可)。これにより手計算の
   誤りを発見・修正 (例: (1)@z=2,d=0 の値は 2 で 1 ではない)。
   また AO の z=2 スパイクの値は 2 (wrong-parity は z ≤ 1 のみ)。
   P0 は s ≤ z−1 に拡張し、C 子の d = 0 エッジを OV で処理。
   P2z (s = z, d ≥ z) を独立補題として追加。
6. **ST の P(z) パターン確認** (z ≤ 14): P(z) = {d ≤ z−1: d+z 奇}、
   z−1 ∈ P(z)。中間レンジのタイトネス証人 (単一トークン m ∈ [z,z+2]
   は d = z−1 で不安定) の一般 z 側の裏付け。

## 出版物

- kit: `research/experiments/dstab-tight-z3-1545z-20261228/`
  (PROOF-DST.md・verify_final.py・engine.py pin 447f639d・
  output・MANIFEST-sha256)。verify_final.py は 14 チェック
  (D1–D8・P2z・OV・DST 安定域・タイトネス証人・P(z)) で
  TOTAL BAD = 0。
- K3646 (新規): 定理 DST + 定理 OV (status: proved)。
- K3644 (更新): DS-TIGHT の z ≥ 3 部分を解決済みに (K3646 への
  extended-by relation を追加)。

## 引き継ぎ・開放項目

- (2^z, 1^k) 族の一般 (z, k) 不安定性は有限検証のみ (z ≤ 12・
  s ≤ 18 で 22 証人)。全称証明が次の自然な課題。B 子
  (2^z, 1^{k−1}, 3) の安定性は P1/P2(3) で出るので、A 子側の
  構成解析で閉じる見込み。
- 一般 X の有限スパイク窓 1 ≤ d < B(s,z) の内部構造は未記述
  (z ≥ 3 では窓が広い。z=2 tail law (D8) が最後の 3 セルを支配)。
- z = 1/z = 0 の mixed 近傍の完全記述 (D1–D5 はその断片)。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。
