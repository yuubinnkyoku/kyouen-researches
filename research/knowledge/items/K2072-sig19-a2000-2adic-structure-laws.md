---
id: K2072
title: "sig19 slope 族の2進付値構造定理系（K2069 の A ≤ 1000 完全二分を A ≤ 2000 に拡張・実現計 211・全メンバー BigInt 検証・残り全適格 slope を排除して未解決 0 の完全二分）: λ は常に 2 の冪で X が奇数のクラスでは λ=1、case 3 は 18|B で M′,L とも奇数、A,B とも奇数なら A²≡B² (mod 16) により P≡16 / P≡56 (mod 64) が、case 2 で A′,B とも奇数なら A′²≢B² (mod 16) により Q≡8 / P≡56 (mod 64) が必要（違反は無条件排除・A ≤ 2000 の 8008 slope が紙証明に昇格）。実現は case 3 では 18|B クラスのみ・case 2 では A′≡3 (mod 8) ∧ B≡±1 (mod 8) のみに集中（C1/C2 予想）"
kind: proposition
status: proved
date: 2026-12-10
experiment: research/experiments/four-row-q8-sig19-a2000-structure-20261210/
topics: [geometry, rectangles, variants, number-theory, continued-fractions, p-adic]
aliases: [sig19 2-adic structure laws, A<=2000 sweep extension, 211 realizing slopes, lambda power of two, mod-64 necessary conditions, 8008 paper-excluded slopes]
relations:
- type: extends
  target: K2069
  note: "K2069 の A ≤ 1000 完全二分を A ≤ 2000 に拡張（実現 64 → 211・未解決 0 → 6）。K2069 の次の課題 1（A > 1000 の走査）と 3（実現 slope の構造的分類）を前進させ、2進付値解析により構造法則を定理化。K2069 の掃除出し・収束分数・割り切れ性の枠組みをそのまま再利用"
- type: extends
  target: K2064
  note: "K2064 双条件の Pell 帰着（case 2: Q M²−81P L′² = 8、case 3: 81Q M′²−P L² = 8）に対する 2進付値（v₂）解析。署名 (19,0,0,19) の実現 slope の族構造に mod 64 の必要条件を確定"
artifacts:
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/scripts/sig19_sweep_ext.js, role: scanner-node-ext}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/scripts/verify_members_ext.py, role: member-verifier}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/scripts/verify_1985_252.py, role: product-tree-reconstruction}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/scripts/verify_2adic_theorems.js, role: theorem-verifier}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/scripts/census2.js, role: census}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/output/sweep_ext_1801_2000.jsonl, role: primary-output}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/output/verify_ext_out.jsonl, role: verification-output}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/output/census2_output.json, role: census-output}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/output/member_1161_95.txt, role: explicit-member}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/scripts/sig19_resolve_one.js, role: high-cap-resolver}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/output/resolve_unresolved.jsonl, role: resolution-output}
- {path: research/experiments/four-row-q8-sig19-a2000-structure-20261210/output/resolve_unresolved_py.jsonl, role: resolution-crosscheck}
---

# sig19 族の2進付値構造定理系と A ≤ 2000 拡張完全分類

## 主結果

記法は K2069 に従う: 適格 slope (A,B)（gcd=1・3B < A・B < A/φ³・27|A または 9|B）に対し
P = A²−B²、case 3（9|B）では Q = A²−9B²・族方程式 81Q M′² − P L² = 8（M = 9M′）、
case 2（27|A・A = 27A′）では Q = 81A′² − B²・P = 729A′² − B²・族方程式
Q M² − 81P L′² = 8（L = 9L′）。ペル型 X² − 81PQ·Y² = −8P（case 3・X = PL・Y = M′）/
8Q（case 2・X = QM・Y = L′）の解はすべて収束分数・中間分数で X = λ·p_j と書ける（K2069）。

**定理（λ 補題）**: λ の任意の奇素因子 ℓ は存在しない。すなわち **λ は常に 2 の冪**である。
とくに X が奇数になるクラス（下の A・C）では **λ = 1** が強制される。

*証明*: case 3 で ℓ | λ とすると ℓ | X = PL かつ ℓ | Y = M′。族方程式を mod ℓ で見ると
ℓ | M′ より −P L² ≡ 8 (mod ℓ)。ℓ | PL より ℓ | P または ℓ | L であり、いずれでも
左辺 ≡ 0 なので 8 ≡ 0 (mod ℓ)、ゆえに ℓ = 2。case 2 も同様（ℓ | L′ より Q M² ≡ 8 (mod ℓ)、
ℓ | Q または ℓ | M で左辺 ≡ 0）。∎

**定理（クラス別構造法則）**: 適格 slope を (A,B) の偶奇と A² ≡ B² (mod 16)（case 2 では
A′² ≡ B² (mod 16)）で 7 クラスに分けると、各クラスの sig19 メンバー（存在するならば）は
以下の構造を持つ。**太字の mod 64 条件は必要条件であり、違反する slope はいかなるサイズでも
sig19 を生成しない（無条件排除）**:

| クラス | 条件 | メンバーの構造 | 必要条件（違反 = 無条件排除） |
|---|---|---|---|
| A | case 3・18\|B | M′, L とも奇数・λ = 1 | なし |
| B1 | case 3・A,B 奇数・A² ≡ B² (mod 16) | M′ 奇数・L 偶数 | **P ≡ 16 (mod 64)** |
| B2 | case 3・A,B 奇数・A² ≢ B² (mod 16) | M′ 偶数・L 奇数 | **P ≡ 56 (mod 64)** |
| C | case 3・B 奇数・A 偶数 | M′, L とも奇数・λ = 1 | なし |
| D1 | case 2・A′,B 奇数・A′² ≢ B² (mod 16) | M 奇数・L′ 偶数 | **Q ≡ 8 (mod 64)** |
| D2 | case 2・A′,B 奇数・A′² ≡ B² (mod 16) | M 偶数・L′ 奇数 | **P ≡ 56 (mod 64)** |
| E | case 2・A′ と B の一方が偶数 | M, L′ とも奇数 | なし |

*証明の骨子*（全クラス共通の統一原理）: 族方程式の両辺の v₂ を追うと、8 | P・8 | Q の
クラス（B1/B2/D1/D2）では v₂ が小さい方の係数の奇偶が強制され、8 で割った簡約方程式
（例: B1 では 81q M′² − p L² = 1・q = Q/8・p = P/8）に落とす。ここで **係数差
q − p = −B²（case 3）または −81A′² ≡ −A′² (mod 8)（case 2）は奇数の平方なので
≡ 7 ≢ 1 (mod 8)** であり、簡約方程式の mod 8 で「両奇数」側の分岐が常に矛盾する。
残った分岐が相手係数の mod 8 を確定し、それが mod 64 必要条件に翻訳される。
例（B1）: A,B 奇数・A² ≡ B² (mod 16) なら v₂(Q) = 3（Q = P − 8B² ≡ 8 (mod 16)）・
v₂(P) ≥ 4。81Q M′² − P L² = 8 の v₂ = 3 から M′ 奇数が強制（v₂(M′) ≥ 1 なら
v₂(左辺) ≥ 4）。8 で割ると 81q M′² − p L² = 1（q 奇・p 偶・M′² ≡ 1 (mod 8)）。
mod 8 で q − pL² ≡ 1。L 奇数なら q − p = −B² ≡ 7 ≢ 1 で矛盾、ゆえに L 偶数。
すると pL² ≡ 0 (mod 8) なので q ≡ 1 (mod 8)、q = p − B² より p ≡ 2 (mod 8)、
すなわち P = 8p ≡ 16 (mod 64)。B2/D1/D2 も同じ原理で従う（キット README に全クラスの
導出）。A・C・E は P, Q が奇数なので mod 2 で M′ ≡ L（case 2 では M ≡ L′）となり、
両偶数と仮定すると 4 で割った方程式の mod 4（Q − P = −8B² ≡ 0 または
Q − P = −648A′² ≡ 0 (mod 4)）で矛盾、ゆえに両奇数。λ = 1 は λ 補題と X 奇数から従う。∎

**定理（拡張完全分類・A ≤ 2000）**: A ∈ (1000, 2000] の適格 slope 23987 個（うち局所障害
20082・走査 3905）は、**実現 147**（case 3: 143・case 2: 4）・値不一致排除 3737・
割り切れ性排除 15・未解決（周期超過）6 に完全分類される。A ≤ 2000 合計では
適格 32012（case 3: 23934・case 2: 8078）・**実現 211**（case 3: 202・case 2: 9）。
147 新規実現はすべて独立 BigInt 再構成で族方程式・割り切れ・弦方程式・署名・
mod 81 合同・正性を全検証（**147/147 ALL_OK**・Python/Node の found 位置も完全一致）。
最大メンバーは (1985,252)（case 3・弦 1,058,017 桁・積木法で 14.3 秒再構成）。
初回走査で未解決だった 6 slope (1768,315)・(1799,180)・(1864,315)・(1910,63)・
(1925,414)・(1960,171)（すべて case 3）は、高 cap（3×10⁸ ステップ）再走査により
**全件が値不一致排除**と確定した（周期 4,294,596〜5,449,476・2周期完全走査・
Node/Python 両実装で verdict・周期・ステップ数が完全一致）。よって **A ≤ 2000 は
完全二分**: 適格 32012 = 実現 211 + 無条件排除 31801・未解決 0。

**系（紙証明排除の被覆）**: 定理の mod 64 必要条件は A ≤ 2000 で **8008 slope** を
無条件排除する（B1: 3011/4008・B2: 3008/4009・D1: 991/1335・D2: 998/1332・
census2_output.json）。これらは従来 scan（局所障害・値不一致）で排除されていた
slope も含むが、計算に依存しない紙証明に昇格した。実現 211 はすべて定理の生存側に
ある: case 3 実現 202 はすべてクラス A（M′, L 奇数・λ = 1・202/202 検証）、
case 2 実現 9 はすべてクラス D1（M 奇数・L′ 偶数・Q ≡ 8 (mod 64)・9/9 検証）。
未解決だった 6 slope はすべて排除定理のないクラス A（2件）・C（4件）に属し、
2 進付値定理では落とせないが、高 cap 再走査（上記）により全件が値不一致排除された。

## 予想（機械検証済み・未証明）

- **C1（18|B 集中）**: case 3 の実現は 18|B のクラス A でのみ起こる。B 奇数の適格
  16030 slope（クラス B1/B2/C）の実現は 0。A ≤ 2000 では per-slope には
  （局所障害・scan・紙証明のいずれかで）厳密に確定済みだが、一般の A への証明はない。
- **C2（A′ ≡ 3 集中）**: case 2 の実現はクラス D1 内でも A′ ≡ 3 (mod 8) ∧ B ≡ ±1 (mod 8)
  のサブブランチのみで起こる（314 適格 → 9 実現）。A′ ≡ 5 (mod 8) は 333 適格 → 0、
  A′² ≡ 1 (mod 16) 側（A′ ≡ ±1）は 688 適格 → 0。mod 64 条件の生存数は
  各サブブランチほぼ一様（43〜45）なので、この偏りは mod 64 では説明できず、
  ペル方程式の可解性（類群・infrastructure）側の現象とみられる。

## 手法ノート

- 積木（product tree）法: 巨大位置 j の収束分数 p_j を二分木積で O(log j) の BigInt
  ステップで直接構成。逐次再構成（O(j)）の約 20 倍高速で、(1985,252) の
  2,050,395 ステップ位置（λ=1）が 14.3 秒で再構成・検証された。
- 本項目の2進付値解析は前セッションの草稿「case 2 では v₂(Q) = 3 が必要」補題
  （81P L′² ≡ 0 (mod 64) の計算誤りで証明無効化・撤回済み）を正しく置き換える:
  v₂(Q) = 3 はクラス D1 の定義から自動（A′² ≢ B² (mod 16) ⟹ Q ≡ ±8 (mod 16)）であり、
  D1 ではさらに Q ≡ 8 (mod 64) が必要。D2/E にはこの制約はない。

## エピステミック状態

- 定理（λ 補題・7 クラス構造法則・mod 64 必要条件）: 無条件（紙証明・計算に依存しない）。
  付値の計算は簡単だが、全証明は項目本文とキット README に明示。
- 実現 211: 無条件（BigInt 直接検証・211/211 ALL_OK・構造法則の parity/λ/mod 64 主張も
  verify_2adic_theorems.js で 211/211 ALL PASS）。
- 拡張スイープの排除（局所障害 20082・値不一致 3737・割り切れ性 15）: 無条件
  （K2069 と同じ根拠。走査本体は Node 実装で Python 全数一致は A ≤ 150 のみだが、
  found 147 は Python 再走査で verdict・位置完全一致）。
- 未解決だった 6 slope（追記）: 高 cap 再走査で全件が値不一致排除（無条件・2周期
  完全走査・Node/Python の verdict・周期・ステップ数完全一致）。A ≤ 2000 の適格
  32012 は実現 211 + 排除 31801 に完全二分（未解決 0）。
- C1/C2: 予想（A ≤ 2000 では per-slope 厳密・一般証明なし）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。

## 次の課題

1. ~~未解決 6 slope の解決~~【完了（同セッション追記）: 高 cap 再走査で全件値不一致
   排除（周期 4.29M〜5.45M・Node/Python 完全一致・キット resolve_unresolved*.jsonl）。
   A ≤ 2000 は未解決 0。】A > 2000 の走査でも周期 > 10⁷ の slope が出れば同手法で解決。
2. C1 の一般証明（case 3・B 奇数クラスの実現不可能性）または反例の探索（A > 2000）。
3. C2 の説明（A′ ≡ 3 (mod 8) と A′ ≡ 5 (mod 8) の非対称性の起源。
   mod 128・mod 3^k・類群側の obstruction の吟味）。
4. A > 2000 の走査と、クラス A 内での実現 slope の分布法則（B/9 の小さい族が有利か）。
