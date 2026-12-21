# 2026-12-20 mono-edgesign 2245z (fast lane s11)

## 引き継ぎ・開始

K2749（2145z fjladder セッション・F_j ladder ep± 生涯構造）の未解決
リストが本セッションの標的: (a) k_off < k_death 順序の全称証明、
k_ra_end の閉形式（0.68 定数の正体）、k_death の3次項。2245z claim
stake（a79765eb・競合なし・stake 時点 HEAD ec572d97）の後、モード
[0]〜[10] の検証コードを sandbox で開発し、すべての数値を確認済み。

## 発見順

1. **補題 M− の発見**: ep− 窓の導関数 h′ = −2r·f(2rθ)+fi·g(fiθ)+
   2·f(2θ)+2k·f(2kθ) が4つの初等不等式で h′ ≥ 2k−2j−4 ≥ 2 に
   bound されることに気づいた（2kθ = π/2+x′ の g(x′) ≥ 1 が鍵）。
   機械検証: min h′ = 5.5971・bound slack ≥ 3.5971・構成不等式違反 0。
   ep− 窓の θ 単調性は全称で PROVED。
2. **補題 M+ の2ケース分解**: ep+ 側は単調ではない r が存在するが、
   caseA（r ≤ k−j−3・右腕を含む）と caseB（2rθ_hi ≤ π/4）の和集合で
   h^+′ > 0 を証明（鍵: 2k(f−g) = 4k·sin x′ と Jordan 不等式
   sin x′ > 1/(k−1)）。数値 min 13.21 / 10.82。残る band
   （r = k−c・c ≤ j+2）は min h^+′ = −19.07 で単調性なし。
3. **系 E−（edge-sign 全称化）**: M− + IVT で「内部根 ⟺ h_lo < 0 <
   h_hi」が ep− 側全称で PROVED。K2749 追補⑦の 70716/70716 観測を
   昇格。census（j=0..6・k ≤ 120・全 r・両窓）の不一致 82 件を精査
   したらすべて j=0, r=1（s=1 member・共有境界値 ≡ 0 の退化境界）で、
   内部根ではなく境界接触だった。j ≥ 1 は 0 件。
4. **系 O（順序）**: M− の点別 h_lo(k) < h_hi(k) + 追補⑥の単一交叉
   （PROVED）+ 連続性で k*_off < k*_death が全称証明できた。
   中間 k での h_lo > 0 > h_hi が点別順序に矛盾する、という2行の
   議論。bisection 30/30。K2749 未解決 (a) クローズ。
5. **floor 構造の発見**: bisection の実数交叉 k* と実測整数寿命を
   比較したら floor(k*) が 12/12（k_off・k_death 両側）で完全一致。
   整数階段の正体は floor。
6. **k_ra_end の Taylor 導出**: 2k·u = π/2+3u/2 を使うと右腕の
   θ_lo 端値が 1.5u − (4j²+14j+81/8)u² − (4j²+14j+189/16)u³ + O(u⁴)
   に展開され（手計算・係数は機械確認）、k_ra_end ~ π(4j²+14j+81/8)/6
   +3/4。endpoint-sign（E− で厳密）が実測 12/12 を再現し j=13..20 を
   新規決定（455, 519, 587, 660, 736, 817, 902, 991）。
7. **0.68 定数の正体**: k_ra_end/k_death → 2/3。j=12 での漸近比
   0.6798 = 観測 0.680。0.68 は新定数ではなく 2/3 への収束の
   pre-asymptotic 値。K2749 追補⑧の未解決をクローズ。
8. **k_death 3次項の訂正的発見**: u³ 係数 D = 3j²+39j/4+175/24 を
   導出したが、k* への寄与は +πD/(4A²) ≤ 0.026 で微小。±0.5 ずれの
   正体は u⁴ 以上 + floor。前セッションの「3次項が主因」仮説を
   訂正（係数の存在は正しいが大きさが不足）。
9. **補題 MIRROR**: 共有境界で h_shared(k−c) = h_shared(c−1)
   （2(k−c)θ = π/2−(c−1)w の cos/sin 交換）。追補⑧の c=j+3 の
   一般化。機械 8.88e-16。

## 判断・失敗の記録

- 前セッション（compaction ハンドオフ）の「u³ 補正 ≤ 0.003」は
  j=12 での値だった。全 j=1..12 で取り直すと最大は j=1 の 0.0252
  （O(1/j²) で減少）。結論（微小・ずれの主因ではない）は不変だが、
  kit には全範囲の値を記載した。
- ep+ band は単調性が成り立たない（min h^+′ = −19.07）ので、
  edge-sign の全称化を ep+ 側にまで拡張する主張はしなかった。
  covered class（caseA+caseB）+ band センサス（退化1件のみ）までが
  今回の成果で、band の条件付き不在は OPEN として明示。
- 決定性確認: mono.js を 2 回実行して outputs を byte 比較
  （一致・stderr の Node PID 警告のみ差分）。sandbox run_typescript
  での分割実行結果とも全数値一致。
- **push 時の template literal エスケープ事故**: mono.js を sandbox から push した際、
  コード内の文字列リテラル 4 箇所の \n が実改行に展開され invalid JS として
  反映された（template literal 内で \n はエスケープシーケンスになる）。
  fetch-back の djb2 チェックサム照合で検出（4 文字差）し、
  String.fromCharCode(92)+'n' で再構築して再 push・byte 一致を確認。
  教訓: コード本文を push するときは fetch-back チェックサム比較を
  必須にする（今回まさにそれが効いた）。K2750 は表現の違い
  （caseB 外・caseA 外 → caseA/B の外）のみで内容に影響なし。
- check.py/build.py は repo checkout なしのため未実施（慣例開示）。
  K 番号は push 直前に search_code で空き確認（K2750/K2751 未使用
  を確認済み）。

## エピステミック状態

- PROVED（全称・初等）: M−・M+ caseA/caseB・E−・O・MIRROR。
- COMPUTED: k_ra_end 決定 j=1..20・floor 構造 12/12・band センサス。
- ASYMPTOTIC: k_ra_end・k_death の閉形式（u³ 打ち切り）。
- OPEN: ep+ band の条件付き不在・j=0 flicker パターン（K2749 から
  変更なし）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。

## 成果

- claim: 2026-12-20-2245z-mono-edgesign-claim.md (OPEN → CLOSED)
- kit: research/experiments/mono-edgesign-2245z-20261220/
  (README.md, PROOF.md, mono.js, outputs/mono-results.txt)
- K2750 (status: proved — MONO 補題・edge-sign 全称化・順序・MIRROR)
- K2751 (status: computed — k_ra_end 閉形式・0.68→2/3・3次項の正体)
- K2749 追補⑨ + 未解決リスト更新（(a)・k_ra_end・3次項をクローズ）
