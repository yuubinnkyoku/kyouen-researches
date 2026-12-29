# cs-proof-1030z-20261229 — CS の全称証明 (経験則から定理へ・K3769 昇格)

低 R 局所性の経験則 CS を R についての帰納法で全称証明し、証明の中核算術
(Lemma D) を機械網羅検証した。

## 定理 CS (全称・K3769 の経験則から昇格)

**H(R,X,z) は (min(cs_1,R), …, min(cs_R,R), min(z,R)) のみで決まる**・
ただし cs_i = #{パイル: min(x,R)=i} (cs_R = #{x≥R}・trunc 後の値で数える)。

## 証明 (R についての帰納法・手証明)

基底 R=0: H(0,·,·)=0。帰納段: CS(R−1) を仮定し CS(R) を示す。

1. **定理 L で WLOG 打ち切り** (K3769・証明済み): H(R,X,z) =
   H(R,trunc_R(X),z) で、cs_i は置き換えで不変。よって X のパイルは
   すべて ≤R としてよい。
2. **engine の選択肢** (pinned model 447f639d): (i) 各 distinct 値 v
   について 1 個の子: v≥2 は v→v−1 (z 不変)・v=1 は除去 (z+1・X=(1,)
   のとき空局面)、(ii) z≥1 の z 手 1⊕H(R−1,X,z−1)。
3. **Lemma D (吸収)**: trunc_R(cs) が等しい 2 組成 X, X' について
   - (a) distinct 値集合は一致 (cs_v≥1 ⟺ min(cs_v,R)≥1)。
   - (b) 各 move type の子の level-(R−1) 打ち切り計数ベクトル
     (t_u = min(cs_u(child), R−1) [u≤R−2]・
     t_{R−1} = min(cs_{R−1}(child)+cs_R(child), R−1)・値 R のパイルは
     level R−1 では bucket R−1 に入る) は親の打ち切りベクトルから
     決まる。核は吸収: 親で打ち切りが効く bucket (c_i=R ⟺ cs_i≥R) は
     子では 1 減らしても ≥R−1 なので R−1 に飽和し、区別が消える。
   - (c) min(z_child, R−1) は min(z,R) から決まる (z 不変/z+1/z−1)。
   - (d) 空子 (X=(1,)) は R≥2 では打ち切りベクトルから決まる
     (c=(1,0,…,0) ⟹ cs=(1,0,…,0))。R=1 は子がすべて H(0,·,·)=0 で
     (1,) と (1,1) の差が吸収される (c_1=1 で cs_1≥1 でも値が一致)。
4. IH (CS(R−1)) により対応する子の値が等しく、選択肢の値の集合が
   一致するので mex も等しい。∎

## 系

- **R 局所域は (R+1)^R × (R+1) の有限テーブル** (R=3 で 4³×4=256・
  D2 の網羅検証で 256 keys が全部実現する事実と一致)。
- **定理 Z は CS の特殊例** (z≥R では min(z,R)=R) として第二証明を得る。
- 各 R の H の全域が有限テーブルに圧縮され、R ごとの完全分類が
  有限計算になる (R=3,4,5 の表は probe_stab.py で構築済み)。

## 機械検証 (cs_proof_check.py・output/cs_proof_check.txt・全 PASS)

| チェック | 範囲 | 規模 | 結果 |
|---|---|---|---|
| D1 Lemma D (a)(b)(d) | R=2..6・計数 0..R+2 の全対 (打ち切り境界を含む) | R=6 で 5,961,033 pair-checks | FAIL=0 |
| D4 z 決定 (c) | R=2..6・z, z' ∈ 0..R+2 | 全対 | FAIL=0 |
| D2 CS 直接・網羅 | R=1,2,3・パイル≤R・計数≤R+1・z≤R+1 | R=3: 125 組成×z → 256 keys | FAIL=0 |
| D3 CS 直接・ランダム | R=4,5,6・打ち切り超過の計数・piles>R 混入 | 500 対×3 z ×3 R | FAIL=0 |

D2 の 256 keys = (R+1)^R×(R+1) (R=3) は系のテーブルサイズの直接確認。

## 注意

- probe v1 の教訓 (K3769): cs は trunc 後の値で数える。v2/v3 で修正済み。
- 本証明は K3757 の安定化証明と同じ形の「R に一様な帰納」で、j/R の
  有限飽和を必要としない。D1/D2 は証明の算術の独立確認であり、
  証明の基盤ではない。

## エピステミック状態

pinned engine model 447f639d セマンティクス内の全称命題。証明は
engine 再帰 (distinct 値ループ・1⊕XOR z 手・z+1 除去) の構造に立つ
R 帰納の手証明。機械検証 (D1-D4) は独立確認。定理 L は入力として使用
(K3769 で証明済み)。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
全行 adoption-pending scratch・WIN/LOSS 判定は chain-owner 専権・
check.py/build.py 未実行 (PC 到達不可・scheduled task)。
