# 2026-12-18 高速レーン 0250z — Theorem H（halving fiber）で halving dictionary を類レベルに精密化、Proposition T で tight 分布を導出、winner parity を全偶数q0に拡張（q0=30 の新例外を特定）

## 着手の判断

- 前回 0240z（K2608・定理D/系D1/halving dictionary・fetch-back検証済み）の
  残課題は「tight 事例が 4|q0 にしか現れない」構造の説明と、v₂ winner
  パターンの機構。halving dictionary が「v₂=1 類の像 = 同一 q0 の奇数類」を
  与えるので、tight は奇数族の first 達成者に翻訳できるはず。
- 重複確認: K2609 は未使用（search_code で確認）。winner-parity 系の
  実験ディレクトリ・K 項目は存在せず。並走レーン（first(191)/199 系・
  長期レーン）は無関係。
- 本セッションは 0240z 出版済みキットの素材（image-lb-even.json・
  first 表）を入力として使い、新しいスキャン（scan_winner_parity.js）と
  新しい検証器（verify_tight_achiever.py）を作成した。

## 主結果

1. **Theorem H（halving fiber theorem・手証明・全称）**:
   halving dictionary を類レベルに精密化。偶数 q0 ≥ 4・M 奇の原始類
   C = (M, q0, ρ″) に対し:
   (i) 前像 S(C) = (2M, q0, (1−i)ρ″ mod q0) は空でない v₂=1 原始類
   （原始性は (1−i)ρ″ 両奇から g 奇 ⟹ g | gcd(ρ″,q0) = 1）。
   (ii) S(C₁) = S(C₂) ⟺ ρ″ が一致するか (q0/2,q0/2) 差。
   ρ ↦ (1−i)ρ (mod q0) の核はちょうど {(0,0),(q0/2,q0/2)} なので、
   類写像はファイバー {C, C′ = C+(q0/2,q0/2)}（≤2類）で分解。
   (iii) repr数同一性 |S(C)| = |C| + |C′|
   （w ↦ (1−i)w がファイバー repr とソース repr の全単射。全射の鍵:
   z = (1−i)ρ″ + q0t で (1+i)q0t の両成分は tₓ−t_y ≡ tₓ+t_y (mod 2)
   より mod 2q0 で同時に 0 か q0）。
   (iv) S(C) の像の2パートはファイバー内の repr 持有類ちょうど
   （パート 2ρ″ = C・パート 2ρ″+(q0,q0) = C′・点集合完全一致。
   C′ が repr なしならパート2は空）。
2. **Proposition T（tight-達成者対応）**: S(C) が tight（像パートが
   first(q0) を達成）⟺ ファイバー内のいずれかの類が first(q0) を達成。
   センサス M ≤ 1e6 では tight v₂=1 ソース ⟺ M′ ≤ 5e5 の odd
   first 達成者ファイバー。
3. **tight 分布の導出**: K2608 の観察「tight は q0 ∈ {4,8,12,16,20,24}
   のみ（36類）」が Proposition T + 達成者パターンから導出される。
   4|q0 では達成者は odd 族（325, 4225, 71825, 69745, 99905, 433381,
   416585 ≤ 5e5。ただし q0=28,32 は 801125 > 5e5 で tight なし）、
   q0 ≡ 2 mod 4 では odd 達成者不在（q0=30 は 811801 > 5e5）。
4. **winner parity 拡張（有限観察・M ≤ 1e6・偶数q0 4..64）**:
   両族にデータがある 12 q0 でパターン 12/12 成立
   （4|q0 → odd winner 6/6・q0 ≡ 2 mod 4 → v₂ winner 6/6）。
   達成者パターンはさらに強い: 4|q0（4..32）では達成者 odd 族のみ、
   2 mod 4（6..46）では v₂ 族のみ。
   **q0=30 が新例外**: 2 mod 4 なのに odd 達成者 M=811801 が
   first(30)=61 を達成し、v₂=1 類は M ≤ 1e6 に1つも存在しない。
   K2606 の witness parity（k=60..88）とは矛盾しないが、
   「2 mod 4 ⟹ v₂ が first を運ぶ」の全 q0 拡張が偽であることを示す
   最初の有限反例。
   q0=46 の v₂ winner M=791282 = 2·629² は K2606 の 16 ケース3反例M
   （q0 ∈ {4,6}）の1つと同一のM値（twice-square・ケース3飽和との交点）。

## 検証電池（すべて PASS・exit 0）

- **Proposition T センサス一致**（verify_tight_achiever.py・約2分）:
  tight 36 = odd 達成者類 36（M′ ≤ 5e5）・per-q0（4,4,8,8,4,8）・
  per-M′ 完全一致（tight M/2 = 達成者M）。達成者ファイバーは全て単一
  （36/36・パートナー類は repr なし or 非達成）。q0 ∈ {28,30,32} の
  達成者は M′ > 5e5 のみ（801125, 811801, 801125）。
- **Theorem H 逆方向（odd → 前像）の直接検証**: 36 達成者類 +
  決定的サンプル 25 類（各偶数q0 4..64 から3類 + パートナー repr ありの
  最初の類。うち 10 類はパートナーが実在し、パート2 = C′ を直接検証）で
  (i)–(iv) を全チェック。全 PASS。
- **winner parity スキャン**（scan_winner_parity.js・17秒）:
  outputs/winner-parity.json に全偶数q0 の族別最小 ncut5・達成者数・
  センサス類数を記録。
- Python による独立再計算（達成者側）が tightList（Node 検証器出力）と
  36=36 で完全一致 — 言語をまたいだ交叉検証。

## スコープと慣例開示

- Theorem H (i)–(iv)・Proposition T の同値: 手証明の全称定理。
- winner parity・達成者パターン・q0=30 例外: M ≤ 1e6・q0 ≤ 64 の有限観察。
  全 M 範囲での真の winner の決定ではない。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## 次課題候補

- q0=46 winner 791282 = 2·629² のケース3飽和性の確認（ndiag 計算）。
  twice-square ソースの特徴付け（K2606 の 16 反例との構造的関係）。
- ケース2反例の帯外 k 完全列挙（K2606 の open）。
- 達成者パターン（4|q0 ⟹ odd のみ・2 mod 4 ⟹ v₂ のみ・q0=30 例外）の
  機構の理論化。q0=30 の v₂ 族不在（M ≤ 1e6）が偶然か構造かの切り分け。
