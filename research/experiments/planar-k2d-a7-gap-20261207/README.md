# planar-k2d-a7-gap-20261207 — 平面 K_2D a=7 列ギャップ: K_2D(7,9) = 16（確定）・K_2D(7,7) ≥ 14・K_2D(7,8) ≥ 14（成長則 m+a−1 の (7,7) での反証）

## 主張

平面整数格子 {0..a−1}×{0..m−1}（禁止: 4相異点が同一円周上 or 同一直線上）の
最大安全集合サイズ K_2D(a,m) について、a=7 列の未出版ギャップは m=7,8,9 のみ
（m=1..6 は転置で既出版、m=10..16 は K1798/K1796/K1803、m≥16 は K1804 の tail）。

1. **K_2D(7,9) = 16（確定値）**。
   下界: k=16 witness（SA・Fraction 検査 C(16,4)=1820 組 0違反）。
   上界: 単調性（埋め込み）より K_2D(7,9) ≤ K_2D(7,10) = 16（K1803）。
   **成長則 K_2D(a,m)=m+a−1 の予測値 15 を反証**（実際は 16）。
   (7,7) に続き2例目の奇数 a 例外で、a=7 では m=7,9 の両方で予測を上回る。
   これにより **a=7 列の未確定は (7,7)・(7,8) のみ**（ともに [14,16]）。
2. **K_2D(7,7) ≥ 14**（2つの独立 witness・いずれも Fraction 検査 C(14,4)=1001 組 0違反）。
   埋め込みによる既知の下界は 13（(6,7)=13）。**成長則 K_2D(a,m)=m+a−1 の予測値 13 を反証**。
   これは同則の例外として初めての奇数 a（既知の例外は (4,5)=9・(6,7)=13 のみで
   いずれも a 偶数・m=a+1・値 2a+1。(7,7) は a 奇数・m=a・値 ≥2a という別型）。
   上界は K1758 予算定理（正誤後）より 16。よって **K_2D(7,7) ∈ [14,16]**。
3. **K_2D(7,8) ≥ 14**（witness・Fraction 検査 1001 組 0違反）。
   既知の下界 13（埋め込み (6,8)=13）を更新。成長則の予測値 14 と一致。
   上界は単調性より K_2D(7,8) ≤ K_2D(7,9) = 16（本項目の主張1）。
   よって **K_2D(7,8) ∈ [14,16]**。

(7,7)・(7,8) の確定値は完全 B&B の完了（15点安全集合の不在証明）で決まる。
主張1は下界・上界の一致で厳密、主張2・3は下界のみを主張する。

## witness

id = x + 7y。

- **(7,9) witness**（SA・hunt20_sa.js seed 1・521,081 moves・179.9s・best_score 0）:
  `[1,3,6,11,13,14,15,22,40,47,48,49,51,56,59,61]`
- **(7,7) witness A**（SA・hunt20_sa.js seed 1・k=14 を上から降る probe の3番目で発見）:
  `[0,1,6,11,12,15,17,21,23,34,37,38,44,48]`
- **(7,7) witness B**（完全 B&B・planar_capacity_ckpt.js・in-flight bestSet・6.7M nodes 時点）:
  `[0,1,5,8,9,19,20,24,26,28,38,39,41,42]`
- **(7,8) witness**（完全 B&B・in-flight bestSet・8.0M nodes 時点）:
  `[0,1,2,7,13,16,19,20,29,39,42,46,53,54]`

検証: すべて `verify_witness.py`（Fraction・catalog-free・外心明示・JS 実装とコード非共有）
で C(k,4) 組すべて非共円・非共線・violations 0・safe true
（output/verify_*.json・(7,9) は 1820 組・(7,7)/(7,8) は 1001 組）。

## 出所と健全性

- (7,9) witness は SA probe（hunt20_sa.js・出版済み pin 7452dfa3…）による。
  seed 1 が best_score 0 に到達（output/a7gap_sa_7x9_k16_s1.json）。
  seed 2 は陰性（best_score 1・output/a7gap_sa_7x9_k16_s2.json・非証明）。
  witness の安全性は Fraction 検査で独立に確定する。
  上界の単調性は埋め込みによる初等的な補題（a×m の安全集合はそのまま
  a×(m+1) の安全集合でもあることから K_2D は m について非減少）。
- witness A は (7,7) で k=16（2 seeds）・k=15（2 seeds）が陰性
  （found:false・best_score 7,7,3,3）の後、k=14 seed 1 で best_score 0 に到達した
  （output/a7gap_sa_7x7_*.json）。陰性結果自体は証明にならない（ヒューリスティック）。
- witness B・(7,8) witness は完全 B&B（scripts/planar_capacity_ckpt.js）の
  in-flight bestSet である。bestSet の安全性は発見時点で確定し、探索の
  残り部分に依存しない。B&B は完了していないため上界は主張しない。

planar_capacity_ckpt.js は既出版の planar_capacity.js
（dimensional-circle-kyouen-20261206・sha256 pin c9f98b44…）と同じ探索意味論を
明示スタック+定期 checkpoint で再実装した新規コード。交叉検証（全8箱・既出版値と一致）:

| box | capacity | 既出版値 | nodes（ckpt 版 / pin 版） |
|---|---|---|---|
| (3,3) | 5 | 5 | 240 / 240 |
| (4,4) | 7 | 7 | 6006 / 6006 |
| (5,5) | 9 | 9 | 168033 / 168035 |
| (6,6) | 11 | 11 (K1758) | 5884605 / 5884606 |
| (4,5) | 9 | 9 (K1758) | — / 15608 |
| (4,6) | 9 | 9 (K1758) | — / 108676 |
| (5,6) | 10 | 10 (K1758) | — / 811633 |
| (6,7) | 13 | 13 (K1758) | — / 23301512 |

ノード数差（(5,5)/(6,6) で +2）はルートフレーム計上の実装詳細で capacity に影響しない。
カタログ構築（≥4点の円+直線から4点組を生成）は検証済みカタログと一致:
(7,7)=6364・(7,8)=9564・(7,9)=13410 組。kill+resume 試験（(6,6)・4秒で kill・
2秒 ckpt）は capacity 11・総ノード数一致を再現した。

## 再現

```
node hunt20_sa.js 7 9 16 1 300000                        # (7,9) witness の再現
python3 verify_witness.py wit_7x9_k16_s1.json
node planar_capacity_ckpt.js 7 7 ck_pc_7x7.json 120000   # 完走時に capacity を出力
node planar_capacity_ckpt.js 7 8 ck_pc_7x8.json 120000
node hunt20_sa.js 7 7 14 1 300000                        # witness A の再現
python3 verify_witness.py wit_7x7_k14_sa_s1.json
```

## 範囲と限界

- 主張1（K_2D(7,9)=16）は witness 下界と単調性上界の一致で厳密。
  主張2・3は下界のみ。(7,7)・(7,8) の確定値は完全 B&B の完了待ち
  （実行中・checkpoint 付き）。
- SA の陰性（(7,9) k=16 seed 2・(7,7) k=16/15・(7,8) k=16/15 など）は証明にならない。
- 標準 11×11 空盤の勝敗・closure class はすべて UNKNOWN のまま（本実験は無関係）。
- check.py/build.py は本 sandbox で実行していない（repo 全体を取得していない・慣例開示）。
