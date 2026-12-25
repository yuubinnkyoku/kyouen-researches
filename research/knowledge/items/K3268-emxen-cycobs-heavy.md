---
id: K3268-emxen-cycobs-heavy
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, weight-enumerator, complete-sweep, coverage-check, negative-result, weight-3-words, weight-4-words, pair-sum-hash, dim-23-complete, bulk-popcount, gcd-boundary
aliases: [E_6xE_20 not cyclic 176 candidates, E_12xE_14 not cyclic 393 candidates, gcd>1 sweep complete dim<=24 51/51, A34-LEM weight-3 and weight-4 criterion via pair sums in F_2[x]/(g), A2-LEM generalization w=3 w=4, deep mimic candidates first_diff 32, low-weight invariants vanish on all 569 candidates, packed bulk-popcount enumeration, finite boundary gcd>1 dim<=24 non-cyclic]
relations:
  - type: resolves-open
    target: K3267
    note: "K3267 open_questions「残る未掃引: dim 23 の (6,20)（176 候補）・(12,14)（393 候補）の W 比較」を解決: 全 569 候補（制限なし）の重量分布（全語 2^23 語/候補）が W_C とすべて不一致 → 2 ケースとも非 cyclic。**gcd>1 掃引が dim ≤ 24 で 51/51 ケース完結**（K3265 の 36 + K3266 の 7 + K3267 の 6 + 本項目の 2）。境界の有限陈述が確定: gcd > 1 ∧ dim ≤ 24 ∧ m,n ≥ 3 ⟹ 非 cyclic。あわせて open「A2-LEM の一般化（A_w 判定の多項式割り算版）は未開拓」を w = 3, 4 について解決（A34-LEM）。"
  - type: related
    target: K3266
    note: "A2-LEM（重量 2 語 ⟺ g | x^e+1（e は N の真の約数））の一般化 A34-LEM を本項目で証明・機械検証。A34-LEM は A_2 = 0（⟺ x^i が F_2[x]/(g) で相異なる）を仮定し、ペア和ハッシュで A_3・A_4 を O(N^2) 計算する。N ∈ {10..36} の A_2 = 0 の全 578 符号で全語列挙と完全一致。"
  - type: related
    target: K3263
    note: "CYC-OBS（cyclic なら候補 g | x^N+1・deg g = N−k のどれかと重量分布が一致するはず・K3263 の全称手法）の重い 2 ケースへの完全適用。候補 hex 表（176 + 393 本・sorted）を初記録。"
  - type: related
    target: K3225
    note: "境界の有限陈述の ⟸（min(m,n) = 2 なら cyclic）は K3225 の全称定理。⟹ 側が dim ≤ 24 で 51 ケースの掃引で確定（K3265+K3266+K3267+本項目）。"
  - type: related
    target: K3269
    note: "本項目の open_questions「A34-LEM の w ≥ 5 拡張（未実施）」を K3269 の A56-LEM が解決（w = 5, 6・3-和ハッシュ O(N^3)・A_2 = 0 仮定不要で A_2 > 0 の 95 符号にも適用・全 673 符号で全語列挙と完全一致）。あわせて open「dim ≥ 25 の境界掃引（候補数調査から）」を K3269 が部分解決（dim 25 の 10 ケースを調査し軽い 7 ケースを掃引・境界 58/61）。本項目の出版 JSON の 569 候補 first_diff_w 分布は K3269 で PRUNE-YIELD 分析（A_w 比較は w ≤ min(W_C) で 172/176・390/393 を排除・19 アンカー再導出で写取を検証）。"
artifacts:
  - research/experiments/emxen-cycobs-heavy-1535z-20261225/README.md
  - research/experiments/emxen-cycobs-heavy-1535z-20261225/scripts/emxen_cycobs_heavy_verify.py
  - research/experiments/emxen-cycobs-heavy-1535z-20261225/outputs/emxen_cycobs_heavy_verify.json
  - research/experiments/emxen-cycobs-heavy-1535z-20261225/outputs/emxen_cycobs_heavy_verify.log
open_questions: "「m,n ≥ 3 ∧ gcd(m,n) > 1 ⟹ 非 cyclic」の全称証明（dim ≤ 25 で 58/61 ケースまで計算証拠に拡張・K3269・一般論なし・deep-mimic 候補（A_12 = 190 まで一致する 4 本・A_24 = 91 まで一致する 3 本）の存在が低重量側だけの判別不能性を示す）。A34-LEM の w ≥ 5 拡張は K3269 の A56-LEM が w = 5, 6 を解決（A_2 = 0 仮定不要に強化・w ≥ 7 は未開拓）。dim ≥ 25 の境界掃引は K3269 が dim 25 を 7/10 掃引（残る (6,21) 1731 候補・(10,18)/(12,15) 255 候補は次回レーン）。|Aut(E_4×E_6)| の完全同定（K3256 から継続）。"
date: 2026-12-25
session: 2026-12-25 1535z fastlane
---

# 積符号の非 cyclic 掃引の dim 23 重い 2 ケース完結: (6,20) 176 候補・(12,14) 393 候補の全 W 比較 + A34-LEM（K3267 open の解決・gcd>1 境界 51/51 完結）

（K番号について: K3268 は出版前に search_commits で空き確認。）

## 主張

1. **SWEEP-D23-HEAVY（computed・有限完全）**: dim 23 の重い 2 ケースの
   **全 569 候補（制限なし）**について候補符号の重量分布
   （全語 2^23 語/候補）を計算し、**すべて W_C と不一致
   （matches = 0）→ 2 ケースとも非 cyclic**:
   - (6,20) N=120・候補 **176**・(12,14) N=168・候補 **393**
     （候補数は指数列挙 × 母関数係数の二重一致・
     K3267 HEAVY-DEFER アンカーと一致）
   - 各ケース: W_C は閉形式 × mask 語列挙（代表 u_0 = 0）×
     packed-basis 列挙（23 本の明示基底 u_a⊗1_n・1_m⊗v_b）の
     **三重計算一致**・(6,20): min 12・A_12 = 190・
     (12,14): min 24・A_24 = 91・ともに A_2 = A_3 = A_4 = 0・
     全候補 g | x^N+1・deg g = N−23・生成多項式相異・
     **全候補 A_2 = 0 を A2-LEM 約数ルートと x^i 相異性ルートの
     両路で確認**（K3267 アンカーと一致）。
2. **A34-LEM（全称・初等・証明つき・A2-LEM の一般化）**:
   g | x^N+1 とし、A_2(⟨g⟩) = 0 とする
   （⟺ p_i := x^i mod g が R = F_2[x]/(g) の中で i = 0..N−1 の
   相異なる要素・A2-LEM により ⟺ ∄e: e | N, e < N, g | x^e+1）。
   このとき:
   - **A_3 = #{(i,j): 0 ≤ i < j < N, p_i + p_j ∈ {p_0,..,p_{N−1}}} / 3**
   - **A_4 = (Σ_s C(P(s), 2)) / 3**
     （P(s) = #{(i,j): i < j, p_i + p_j = s}・和は相異なる
     ペア和値 s 全体について）
   証明: ⟨g⟩ = {c : deg c < N, g | c}（g | x^N+1 より
   m ↦ m·g は deg m < k で全単射）なので、重量 w 語は
   相異なる i_1..i_w で x^{i_1}+..+x^{i_w} ≡ 0 (mod g) と同値。
   - **w = 3**: p_i + p_j = p_k 型。p_i + p_j = 0 は不可
     （p の相異性）・p_i + p_j = p_i（k ∈ {i,j}）は p_j = 0 を
     要求して不可（p_j = x^j mod g ≠ 0・x ∤ g）。
     よって hit ⟺ {i,j,k} 相異なる zero-sum triple で、
     各 triple は single の選び方 3 通りでちょうど 3 回数える。
   - **w = 4**: ペア和が等しい 2 ペア {i,j} ≠ {i',j'} は
     共有元を持てない（{i,j},{i,k} で和が等しければ p_j = p_k）。
     よって C(P(s),2) は非交 2 ペア組と 1:1 で、その和集合は
     zero-sum 4 点集合（char 2 で pair 和が等しい）。
     各 4 点集合の 3 つのペア分割がすべて数えられ、
     ちょうど 3 回。■
   - 計算量 O(N^2)（ペア和ハッシュ）で、全語列挙 2^k より
     桁違いに安い。A_2 > 0（x^i に衝突）のときは適用外
     （p の相異性が仮定）。
   検証: N ∈ {10,12,14,15,18,20,21,22,24,26,28,30,33,34,35,36} の
   全 673 候補（1 ≤ dim ≤ 18）のうち A_2 = 0 の **578 符号**で
   ハッシュ路 A_3/A_4 と全語列挙 A_3/A_4 が完全一致
   （mismatch 0）・A_2 > 0 の 95 符号は衝突検出で正しく除外
   （A2-LEM の再検証も同時に 673/673 一致）。
3. **二重実装一致（高速路の健全性）**: 本キットの
   **packed bulk-popcount 路**（A 部分空間 2^12 語 × B 部分空間
   2^11 語に割り、B 側を 24 バイト slot に pack した巨大整数との
   XOR を 1 回の整数演算で行い、byte translate (popcount LUT) +
   24 本の stride-slice + 桁上がりなし整数和で slot popcount を
   一括算出）と **O(1) メモリ Gray-code 参照路**（独立実装）が
   各ケース代表 2 候補（計 4 本）で全重量分布一致。
   さらに**全 569 候補**で packed 路ヒストグラムの A_3/A_4 と
   A34-LEM ハッシュ路の A_3/A_4 が一致（候補ごとの独立
   クロスチェック・2^23 語の列挙を候補ごとに二重実装で検証）。
4. **COVERAGE-COMPLETE（有限全称・機械検証）**: 3 ≤ m ≤ n・
   gcd > 1・dim ≤ 24 はちょうど **51 ケース**で、**51 全てが
   掃引済み**（K3265 の 36 + K3266 の 7 + K3267 の 5 + (13,13) +
   本項目の 2）。
   **境界の有限陈述が確定: gcd > 1 ∧ dim ≤ 24 ∧ m,n ≥ 3 ⟹ 非 cyclic**
   （cyclic ⟺ min(m,n) = 2 の ⟸ は K3225 全称定理・
   ⟹ は 51 ケース掃引）。
5. **FAC（computed・機械検証）**: x^120+1・x^168+1 の既約因子分解を
   cyclotomic 導出 + EDF で scratch から構成し、K3267 JSON の
   factors_hex 表と完全一致（120: 0x13,0x19,0x1f,0x3,0x7・
   168: 0x3,0x57,0x7,0x75,0xb,0xd）。N=120 は K3266 hex 表とも
   一致（二重アンカー）。

## 構造観察（重いケースが「重かった」理由の解明）

- **低重量不変量は 569 候補全てで消える**: 全候補
  A_2 = A_3 = A_4 = 0。A2-LEM・A34-LEM による候補削減は
  この 2 ケースでは **1 つも働かない**（prefilter_kills = 0）。
  K3267 が「重い」として繰越した実質的な理由の裏付け。
- **最小重量の分布**: (6,20) は min_w ∈ {6,8,10,12,14,16,20,24,28}
  （最小 6 < W_C の 12 が 2 本・ヒストグラム {6:2, 8:21, 10:22,
  12:38, 14:4, 16:49, 20:30, 24:8, 28:2}）・(12,14) は
  min_w ∈ {8,12,14,16,18,20,21,24,28,32,36}（最小 8 < 24 が 2 本）。
  min 比較で落ちるのは (6,20) で 45 本・(12,14) で 176 本だが、
  同じ最小重量帯の候補が (6,20) で 131 本・(12,14) で 217 本残る。
- **深い模倣候補 (deep mimics)**: (6,20) で **4 本**が
  A_12 = 190 まで W_C と一致（first_diff_w ∈ {20, 24, 32}）・
  (12,14) で **3 本**が A_24 = 91 まで一致（first_diff_w = 28）。
  重量分布の低重量側だけでは判別不能な候補が実在し、
  全語列挙が本来必要だったことの証明。
- 候補 hex 表（176 + 393 本・sorted）は JSON に初記録
  （次回以降の掃引・構造研究のアンカー）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器 scripts/emxen_cycobs_heavy_verify.py
（stdlib のみ・決定的・約 10-11 分・別 cwd 再実行で log
byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）が
**6 checks ALL PASS**:
- **fac_verify**: 2 N・derive-from-scratch・K3267/K3266 hex 照合。
- **wc_triple**: 2 ケースの W_C 三重路一致（閉形式 × mask 列挙 ×
  packed-basis）・min/A_min/A_2 = A_3 = A_4 = 0・|語| = 2^23・A_0 = 1。
- **a34lem_small**: 578 符号（A_2 = 0）でハッシュ路 == 全語列挙・
  95 符号（A_2 > 0）は仮定外として正しく分類・A2-LEM 再検証込み。
- **sweep_heavy**: 569 候補全比較（matches = 0）・全候補 A_2 = 0
  （A2-LEM 約数ルート + x^i 相異性ルートの二路）・
  A_3/A_4 の二路一致・代表 4 本の参照路全分布一致・
  候補ごとの first_diff_w/min_w/A_3/A_4 記録。
- **coverage_complete**: 境界 = 51 ケース・36+7+6+2 の分割一致。

## エピステミック状態

- 2 ケースの「非 cyclic」判定は証明済み（CYC-OBS の有限完全適用・
  全 569 候補との W 不一致）。
- A34-LEM は全称・初等（上記の証明・検証器 docstring に同一内容）。
  578 符号の一致は有限検証であって証明の代わりではない
  （証明は紙の上で完結）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明のまま**
  （dim ≤ 24 で 51/51 ケースの計算証拠に到達・一般論なし）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
