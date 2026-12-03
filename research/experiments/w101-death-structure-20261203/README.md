# w101: 死の構造 — 定理 A (forcing 二分法) + 命題 W (自明 witness) + 補題 T (2値標的) + 死の特徴付け — 再現手順

K1577 (w100・命題 R + 予想 L) の続き。高速レーン。
検証器は w101.js (w100.js の包含拡張・Node.js・外部依存なし・全 BigInt 厳密計算)。

## 内容

1. **定理 A (forcing 二分法・全称・証明つき)**: 実現パターン P について
   C(P) ∩ QR(M) = ∅ ⟺ P が dead-forcing 座標を持つ (命題 R 条件)。
   非 forcing なら CRT 構成 s ∈ C ∩ QR で on-coset が必ず大域平方元を含む。
   命題 R を「死の十分条件」から「on-coset 平方排除の完全判定」へ昇格。
   機械検証: 集合判定 17183/17183 (k=4..100 両側) + 構成的 s 9729/9729 (独立第2経路)。
2. **命題 W (自明 witness・7 条件・全称・証明つき)**: A_3/ε^s_3 off → witness 3、
   2-part off (A_4/A_8・ε^s_2/ε^s_4) → witness 2、A_5∧B_5 off → witness 5。
   各条件は単独で死なせる。**witness-3 ⟺ A_3/ε^s_3 off は同値まで証明**。
3. **補題 T (2値標的・証明つき)**: starvation 死 ⟺ off 円筒 {u ≡ s^{−1}σ (mod m)} が
   Q_K = QR ∩ {u ≡ 1 (mod D)} を被覆する。各素数の標的は {s^{−1}, −s^{−1}} の 2 値。
4. **経験則 (k=4..100 両側・完全列挙・out-of-sample で k ≤ 130 に拡大)**: 死 13826 (forcing 7454・
   starvation 6372) 全て witnessed・**選択衝突死 0** (予想 L を k ≤ 36 → k ≤ 130 に拡大)・
   starvation witness ⊆ {2,3,5} (予想 L″)・deep starvation 死 0・逆帰属違反 0/0/0。
   k=101..130 (両側 8658 パターン) でも全て成立 (outputs 2 ファイル参照)。
5. **死の特徴付け (予想 D)**: P 死 ⟺ forcing ∨ A_3/ε^s_3 off ∨ 2-part off ∨ (A_5∧B_5 off)。
   ⟸ は全称証明済み (命題 R + 命題 W)。⟹ は k=4..100 有限検証 (alive 側違反 0・dead 側残余 0)。

## 実行方法

```sh
node w101.js deathstruct 4 100   # 約25秒・決定性・再実行で byte-exact 一致
```

proof.md §6 参照。範囲は [kmin, kmax] に自由指定可能 (k ≤ 110 程度まで実用的)。

## 出力 (outputs/)

- w101_deathstruct_4_100.txt: per-k 死亡内訳 (patterns/dead/forcing/starvation/witnessed/conflicts/deep・
  194 k-side 行) + 定理 A 二重検証 + 死の特徴付け両側検証 + witness 分布・逆帰属。
- w101_deathstruct_101_110.txt / w101_deathstruct_111_130.txt: 追加の out-of-sample 検証
  (k=101..130 両側 8658 パターン・死 7040 (forcing 3786・starvation 3254) 全 witnessed・
  選択衝突死 0・deep 0・alive 側違反 0・witness ⊆ {2,3,5}。定理 A も 8658/8658・構成的 s 4872/4872)。

## 注意

- w100 との相互検証: k=4..36 の per-k 内訳は w100_qrfiber.txt と 66/66 行一致、
  starvation witness 集合分布は K1577 公表値と完全一致。
- 予想 L (素局所性) の全称証明は未解決。L″・予想 D の ⟹ 方向も有限検証止まり。
  証明・有限列挙・予想の区別は proof.md どおり。
- f=2 (q = p²) のパターン理論面の成果であり、11×11 盤面探索には直接効かない。
