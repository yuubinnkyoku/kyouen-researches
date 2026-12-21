# planar-k2d-a7-gap-20261207 — 平面 K_2D a=7 列ギャップ完結: K_2D(7,9) = 16・K_2D(7,7) = 14・K_2D(7,8) = 14（いずれも確定・(7,7)/(7,8) は完全 B&B）・a=7 列 m=1..10 完結（成長則 m+a−1 の (7,7)・(7,9) での反証）

## 主張

平面整数格子 {0..a−1}×{0..m−1}（禁止: 4相異点が同一円周上 or 同一直線上）の
最大安全集合サイズ K_2D(a,m) について、a=7 列の未出版ギャップは m=7,8 のみ
（m=1..6 は転置で既出版、m=9 は本実験、m=10..16 は K1798/K1796/K1803、
m≥16 は K1804 の tail）。

1. **K_2D(7,9) = 16（確定値）**。
   下界: k=16 witness（SA・Fraction 検査 C(16,4)=1820 組 0違反）。
   上界: 単調性（埋め込み）より K_2D(7,9) ≤ K_2D(7,10) = 16（K1803）。
   **成長則 K_2D(a,m)=m+a−1 の予測値 15 を反証**（実際は 16）。
   (7,7) に続き2例目の奇数 a 例外で、a=7 では m=7,9 の両方で予測を上回る。
2. **K_2D(7,7) = 14（確定値・K1807）**。
   下界: k=14 witness（Fraction 検査 C(14,4)=1001 組 0違反・K1805 witness B
   と同一集合）。
   上界: **完全 B&B（planar_capacity_ckpt.js）が 15点安全集合の非存在を証明**
   （168,603,540 nodes・complete true・環境リセットをまたぐ checkpoint/resume
   で完走・pin 版 planar_capacity.js との新規フルラン交叉検験で capacity 一致）。
   **成長則 K_2D(a,m)=m+a−1 の予測値 13 を反証**（実際は 14 = 2a = a+m）。
   奇数 a 例外として最初の確定値つき反証（既知の例外 (4,5)=9・(6,7)=13 は
   a 偶数・m=a+1・値 2a+1。(7,7) は a 奇数・m=a・値 2a という別型）。
3. **K_2D(7,8) = 14（確定値・K1810）**。
   下界: k=14 witness（Fraction 検査 C(14,4)=1001 組 0違反・K1805 witness
   と同一集合）。
   上界: **完全 B&B（planar_capacity_ckpt.js）が 15点安全集合の非存在を証明**
   （1,281,956,085 nodes・complete true・環境リセットとチェックポイント破損事故を
   またぐ再実行で完走・pin 版 planar_capacity.js との新規フルラン交叉検験で capacity 一致）。
   成長則 K_2D(a,m)=m+a−1 の予測値 14 と一致（(7,7)=14・(7,9)=16 の
   例外セルに挟まれた非例外セル）。

これにより **a=7 列（m=1..10）が完結**:
K_2D(7,m) = 3,6,9,10,11,13,14,14,16,16
（m=1..6 は転置で既確定・(7,7)=14 は K1807・(7,8)=14 は本実験・
(7,9)=16 は K1806・(7,10)=16 は K1803）。

## witness

id = x + 7y。

- **(7,9) witness**（SA・hunt20_sa.js seed 1・521,081 moves・179.9s・best_score 0）:
  `[1,3,6,11,13,14,15,22,40,47,48,49,51,56,59,61]`
- **(7,7) witness A**（SA・hunt20_sa.js seed 1・k=14 を上から降る probe の3番目で発見）:
  `[0,1,6,11,12,15,17,21,23,34,37,38,44,48]`
- **(7,7) witness B = 最終 capacity witness**（完全 B&B・planar_capacity_ckpt.js・
  in-flight bestSet として 6.7M nodes 時点で発見・完走時点で最終 bestSet・
  Fraction 検査は発見時と完走後の2回）:
  `[0,1,5,8,9,19,20,24,26,28,38,39,41,42]`
- **(7,8) witness = 最終 capacity witness**（完全 B&B・in-flight bestSet として
  8.0M nodes 時点で発見・完走時点でも最終 bestSet・Fraction 検査は発見時と
  完走後の2回）:
  `[0,1,2,7,13,16,19,20,29,39,42,46,53,54]`

検証: すべて `verify_witness.py`（Fraction・catalog-free・外心明示・JS 実装とコード非共有）
で C(k,4) 組すべて非共円・非共線・violations 0・safe true
（output/verify_*.json・(7,9) は 1820 組・(7,7)/(7,8) は 1001 組）。

## (7,7) の完全 B&B（上界の証明）

- 実行: `node planar_capacity_ckpt.js 7 7 ck_pc_7x7.json 120000`
  （明示スタック DFS・120秒間隔 checkpoint・環境リセット越しに resume で完走）。
- 最終状態: capacity 14・complete true・nodes 168,603,540・bestSet は witness B。
  15点安全集合は存在しない（尽くし）。
- 交叉検証: pin 版 `planar_capacity.js`
  （dimensional-circle-kyouen-20261206・sha256 pin c9f98b44…）を (7,7) で
  新規フルランし capacity 14 が一致（output/xval_7x7_pinned.json）。
- k=15 の行プロファイル・センサス（K1808 の C4）: 予算可能なプロファイルは
  (t,u,v,R0) = (1,6,0,0), (2,4,1,0), (3,2,2,0) の3種ですべて
  2t+u > a+R0（K1808 予想違反）。B&B の尽くしはこの3種をすべて否定した。

## (7,8) の完全 B&B（上界の証明）

- 実行: `node planar_capacity_ckpt.js 7 8 ck_pc_7x8.json 60000`
  （明示スタック DFS・60秒間隔 checkpoint）。
  2度の環境リセット時に checkpoint ファイルが I/O 破損して進捗
  （112M・630M nodes）を失った後、ローカル ckpt + JSON 検証済みバックアップ
  のローテーション運用で from-scratch 再実行し完走した。
- 最終状態: capacity 14・complete true・nodes 1,281,956,085・bestSet は witness。
  15点安全集合は存在しない（尽くし）。
- 交叉検証: pin 版 planar_capacity.js（sha256 pin c9f98b44…）を (7,8) で新規フルランし capacity 14 が一致（output/xval_7x8_pinned.json・nodes 1,281,956,086）。
- k=15 の行プロファイル・センサス（C4 と同じ意味論・m=8）: 予算可能な
  プロファイルは (t,u,v,R0) = (0,7,1,0), (1,5,2,0), (1,6,0,1), (2,3,3,0),
  (2,4,1,1), (3,1,4,0), (3,2,2,1) の7種ですべて 2t+u = a+R0（K1808 の
  等号形・k=15=a+m）。B&B の尽くしはこの7種をすべて否定した
  （K_2D(7,8)=14 < a+m=15 は K1808 予想と整合・非等号セル）。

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
  残り部分に依存しない。(7,7)・(7,8) の B&B はともに完走したため上界も確定した。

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
node planar_capacity_ckpt.js 7 7 ck_pc_7x7.json 120000   # (7,7) 完走 -> capacity 14
node planar_capacity.js 7 7                              # pin 版交叉検証 -> capacity 14
python3 verify_witness.py wit_7x7_k14_final.json
node planar_capacity_ckpt.js 7 8 ck_pc_7x8.json 60000   # (7,8) 完走 -> capacity 14
python3 verify_witness.py wit_7x8_k14_final.json
node hunt20_sa.js 7 7 14 1 300000                        # witness A の再現
python3 verify_witness.py wit_7x7_k14_sa_s1.json
```

## 範囲と限界

- 主張1（K_2D(7,9)=16）・主張2（K_2D(7,7)=14）・主張3（K_2D(7,8)=14）は
  いずれも厳密（下界・上界の一致）。a=7 列 m=1..10 の確定値一覧も従う。
- SA の陰性（(7,9) k=16 seed 2・(7,7) k=16/15・(7,8) k=16 2 seeds・best_score 2 など）
  は証明にならない。
- B&B 上界の健全性はカタログ検証・8箱較正・pin 版交叉検験に依拠する
  （他の確定値と同一の信頼構造）。
- 標準 11×11 空盤の勝敗・closure class はすべて UNKNOWN のまま（本実験は無関係）。
- check.py/build.py は本 sandbox で実行していない（repo 全体を取得していない・慣例開示）。
