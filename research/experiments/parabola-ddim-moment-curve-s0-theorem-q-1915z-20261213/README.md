# s0 theorem-q 1915z (2026-12-13)

d=2m レジスタの到達可能状態集合の**閉形式全称特徴づけ**を確立したキット。
K2278 census・K2281 模型・K2283 μ₃₆..μ₄₈ 予想を統一し、
「cap 以下のスペクトルに他値なし」を有限標本から**全称定理**へ昇格させた。

## 何が新しいか

1. **Theorem Q（cap 14m−70・proved）**: すべての整数 m ≥ 22 に対し、
   W = candidate(2m, m) から単位交換で到達可能（inc ≤ 14m−70）な状態集合は
   41パターンの閉形式 S41(m) と一致する。帰結として cap 以下の真の値スペクトルは
   34個の値 μ₂..μ₃₅ で、その閉形式と順序は m ≥ 45 で安定・全称確定。
2. **Theorem Q′（cap 14m−14・proved）**: すべての m ≥ 50 に対し、
   到達可能状態集合は 54パターン S54(m)（= S41 + 13状態）と一致し、
   スペクトルは 47値 μ₂..μ₄₈ で閉形式確定。追加13状態は
   D(i,m−7) i=1..4（14m−14/−28/−42/−56 = pool値）と
   G(1,2,4), G2(1,2;1,3), G(1,3,3), G2(1,3;1,2), G(2,3,2), G(1,4,2),
   G(2,4,1), G(1,5,1), H(1;3) で、**K2283 §4 の μ₃₆..μ₄₈ tag と完全一致**。
   K2283 が予想した閾値 m ≥ 50 がそのまま正しい。
3. **K2281 §4 erratum**: K2281 は merged μ-index を「m ≥ 33 で安定」と
   予想したが、正しくは **m ≥ 45**（binding pair (12m+6, 14m−84)、交点 m=45。
   m ∈ [38,44] では両者の順序が逆転、m ∈ [33,37] では 12m+6 > cap 14m−70）。
   μ₁₅..μ₃₅ の閉形式テーブル自体は m ≥ 45 で全称証明される。
4. **境界の鋭敏さ（sporadic boundary・computed）**: cap 14m−14 では
   m ∈ [33,49] で S54 を超える sporadic 状態が閉形式どおり現れる:
   D(i,m−8) ⟺ m ≤ 8i−7（i=5,6,7）、G(1,2,5) ⟺ m ≤ 35。
   4個（m=33）→ 3個（34..35）→ 2個（36..41）→ 1個（42..49）→ 0個（m ≥ 50）。
   m=49 では D(7,m−8) の inc が cap とちょうど一致（16·42 = 672 = 14·49−14）。
5. **臨界値法（proof method・方式として再利用可能）**:
   (1) 状態・ブロック端点・交換結果はすべて m のアフィン形式。
   (2) 全アフィン形式ペアの交点の最大値 M_forms を超える m では
   すべての比較が定数化。
   (3) 記号ブロック代数で全エッジを invalid / stay（別パターンへ遷移）/
   exit（inc − cap が正のリード係数を持つ多項式、根の陽的上界）に分類。
   (4) BFS 親チェーンを記号検証し S ⊆ reachable を証明。
   (5) m ∈ [m_lo, M+2] + 10⁴ の具体 BFS で S ⊇ reachable を確認。
   stay + exit + chain で reachable ⊆ S が全称的に閉じる。

## 検証内容（すべて 2 回実行・byte-identical）

- `theorem_q_verify.py`（統合 verifier, output/theorem-q-verify.log）:
  - Q: V1 妥当性・同一性 / V2 アフィンスキーマ / V3 forms=39 crossings=235
    max_crossing=17 / V-membership m≥38 / V4 closure 220/189/127
    max exit root bound 21, M=38 / V5 chains 41/41 / V6 具体BFS==S
    [22,40]+10⁴ / V7 μ₂..μ₃₅ 順序安定 m≥45 → **ALL PASS**
  - Q′: V1 / V2 / V3 / V-membership m≥10 / V4 closure 330/256/176
    max exit root bound 49, M=50 / V5 chains 54/54 / V6 [50,52]+10⁴ /
    V7 μ₂..μ₄₈ 順序安定 m≥45 → **ALL PASS**
- `theorem_q.py`（Q 単体, output/theorem-q-standalone.log）: ALL CHECKS DONE
- `s41_patterns.py`（41パターン定義+sweep, output/s41-sweep.log）:
  m ∈ [22,60] 全点で BFS==S41 PASS（m ∈ [13,21] は sporadic があるため
  定理の主張外。明示引数で probe 可能）
- `sporadic_boundary.py`（output/sporadic-boundary.log）: m ∈ [33,49] 全点で
  extras == 閉形式予測 PASS

## 実行方法

```
cd scripts
python3 theorem_q_verify.py        # Q + Q' 統合検証（~2分）
python3 theorem_q.py               # Q 単体
python3 s41_patterns.py            # 41パターン sweep（m>=22 デフォルト）
python3 sporadic_boundary.py       # Q' 境界 sporadic 在庫（~1分）
```

依存: `s0_minnorm_theorem.py`, `d2m_deep_model.py`, `d2m_deep_census.py`
は 1530z/1615z キットから blob SHA-1 一致で verbatim 収録
（8ad3d30b / 2780e2e1 / 45194152）。

## エピステミック状態

- 到達可能集合の等式は全称証明（記号閉包 + 記号チェーン + 具体BFS交差検証）。
  有限実験のみの主張ではない。
- cap は定理内で陽に 14m−70 / 14m−14 と定義。K2281 census protocol cap
  （model μ₃₀）は m=40,42 等で sporadic にこれを超えるため、protocol cap
  との関係は remark とする（定理の cap とは別物）。
- 11×11 空盤は UNKNOWN のまま（check.py/build.py 未実行・fast-lane 慣例）。

## ファイル

- scripts/s41_patterns.py — 41パターン閉形式定義・sweep
- scripts/theorem_q.py — 記号閉包エンジン（apply_exchange, スキーマ代数,
  crossing 計算, chain 検証）
- scripts/theorem_q_verify.py — Q/Q′ 統合 verifier（patterns54 を含む）
- scripts/sporadic_boundary.py — Q′ 境界の sporadic 在庫検証
- scripts/{s0_minnorm_theorem,d2m_deep_model,d2m_deep_census}.py — verbatim 依存
- output/theorem-q-verify.log, theorem-q-standalone.log, s41-sweep.log,
  sporadic-boundary.log — 検証ログ（2回実行 byte-identical 済み）
