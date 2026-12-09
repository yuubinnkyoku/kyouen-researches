# E5: z類パターン決定（補題A/B）と95分岐クラス台帳（K1994/K1995）

第21セッション（高速レーン）。K1992のz類の構造を**単位ごとのパターン決定**
にまで掘り下げ、95候補分岐の**全クラス列挙**を行い、neither軌道数の上界を
大幅に更新した。

- 正本の数学的内容（補題A・補題B・軌道類不変性命題・系D/E/F、証明つき）:
  `research/knowledge/items/K1994-zclass-pattern-determination-proved.md`
- 計算結果台帳: `research/knowledge/items/K1995-e5-95-branch-class-ledger.md`

## 定式化（K1992の再掲と拡張）

分岐 (sign, p, q): C = p−q (pos) / p+q (neg)、gcd(C,pq)=1、
aL = 9pq ± 2C²、cL = ∓2C²、Δ' = aL·pq、N' = aL·cL（|N'| = 2aL·C²）。
点 (w, r): aLw² − pq·r² = cL。X := aLw とおくと X² − Δ'r² = N'。

**z類** (g, z): g = gcd(X, r)、M = |N'|/g²、
z ≡ (X/g)·(r/g)⁻¹ (mod M)。z² ≡ Δ' (mod M) が成り立つ。

**単位**（Cの素因数分解から）: 奇素数冪 ℓ^k ‖ C（ℓ ≠ 2）と
2の冪 2^t ‖ C（t ≥ 1、effUnitsではt≥2のみ、t=1は素因子2として扱う）。

**スコープ（補題A/Bが適用できる単位）**:
- 補題A: ℓ^k ‖ C、ℓ 奇素数、ℓ ≠ 3
- 補題B: 2^t ‖ C（t ≥ 1）かつ pq 奇数
- スコープ外: ℓ = 3 の単位（v₃(aL) ≥ 2 で j = min 構造が崩れる）、
  pq 偶数のときの2単位（v₂(aL) ≥ 1 で同様）
- 分岐がscooped ⟺ 全単位がスコープ内。95分岐中 **20分岐がscooped**。

## 主結果

1. **補題A/B（z類→パターン決定、K1994で証明）**: スコープ内単位 ℓ^k に対し、
   j = v_ℓ(g) ≤ k が成り立ち、j = k なら単位はneutral（両側被覆）、
   j < k なら σ ∈ {+1, −1} が z のみから一意に決まり（dichotomy）、
   σ = +1 ⟹ ℓ^{2k−j} | s⁻（flip側被覆、深さ2k−j）、
   σ = −1 ⟺ ℓ^{2k−j} | s⁺（main側被覆）。
2. **軌道類不変性命題（K1994で証明）**: ε'作用 (X,r) ↦ (uX+vΔ'r, vX+ur)
   は類 (g, z) を保存する。K1992補題4（同類→同軌道）と合わせて
   **実現類 ⟷ 軌道は全単射**。172軌道×±6ステップ（計2,236点）で機械確認。
3. **系D（neither軌道上界）**: scooped分岐では neither点の類はMIXED
   （σが両符号を含む）なので **neither軌道数 ≤ #MIXED類**。
   gap=23の4目標分岐（pos(554,109), pos(2957,10), pos(9962,6997),
   pos(121138,35369)）はすべてscoopedで **27 → 6** に上界更新。
4. **系F（hard-neither類）**: 決定単位がすべてhard
   （j ≥ 1 ∨ ℓ ≡ 3 (mod 4)、2単位はt≥3でj ≤ t−2）のMIXED類は、
   実現されれば必ずneither。pos(121138,35369)（単位199,431、両方≡3 mod 4）は
   6 MIXED類すべてがhard-neither類。pos(1465,2)（7,11,19）・
   pos(8875105,825266) も36/36すべてhard。
5. **e4 S6b known列の正誤**: e4のknownはzをmod Mで正規化していなかった
   （w < 0で負のBigInt鍵）ため、符号対で約2倍に水増しされていた。
   canonical known の総和は193（e4-style 299）。bound・PASS分類への影響なし。
   canonical gap は4目標で25（e4記録の23は過小）。

## 実験構成（scripts/e5_zclass_pattern.js）

- S0: 入力ピン（e3キット7ファイル + e4.log、sha256検証）
- S1: 分岐表110パース + 不変量（gcd(C,pq)=1、aL>0）
- S2: T4'候補95パース + 単位スコープ分類（20 scooped / 75 unscooped）
- S3: センサス412点再検証（on-branch・窓・補題R・クラス再計算・計数）
- S4: **全クラス列挙**（gは|N'|の平方因子、zは素数冪ごとの解列挙
  （Tonelli-Shanks + Hensel + 2進Henselリフト）のCRT結合）。
  素数冪ごとの解数 == countPP（e4 S6cで総当たり検証済み）を19,721件照合、
  分岐ごとの総数 == e4.log S6b bound を95/95で照合、
  **dichotomy（z ≡ ±3pq (mod ℓ^{2k−2j}) がちょうど一方）を全117,170類で0失敗**。
- S5: センサス点の類照合 + 補題A/B検証（被覆側の深さ ℓ^{2k−j} 割り切りを
  836単位検査、soft-both 160件）、neither点4/4がMIXED|OPEN（系D確認）、
  e4-style known 95/95一致（正誤の根拠を機械複製）
- S6: ε'既知35分岐の軌道歩行（±6ステップ、2,236点、3,328単位検査）。
  **172/172軌道が単一類**（不変性命題の機械確認）
- S7: 小窓全数掃引（|w| ≤ 25000、124点、全点センサス内・類表内・補題検査）
- S8: gap=23の4分岐の全クラス台帳（g, z, σ, 型, hard/soft, センサス実現）
  + OPEN gap≤80の13分岐のhard/soft分析
- S9: 95分岐サマリ（bound/MIXED/PURE/OPEN/scooped/neitherOrbitBound/canonicalKnown）

決定論的（Date・乱数不使用、BigInt全面、ソート順固定）。
2回実行byte-identical確認済み（run1 == run2、sha256同一）。

## 実行方法

```
node scripts/e5_zclass_pattern.js        # output/run1/e5.log
node scripts/e5_zclass_pattern.js run2   # output/run2/e5.log
```

依存: e3キット（../e3-neither-patterns-20261209/）とe4キット
（../e4-global-neither-threshold-20261209/）が相対位置にあること
（S0ピン検証で検出）。実行時間約3秒。

## エピステミック状態

- 11×11空盤の大域neither自由性はUNKNOWNのまま（本キットは95候補分岐の
  うち20 scooped分岐の上界更新と構造補題が成果。verdicts不消費）。
- 4目標分岐の大域判定は「6つのMIXED類（pos(121138,35369)はhard-neither）
  が実現されるか」に還元された。実現判定（ε'巨大・形式類群）は長期レーン。
