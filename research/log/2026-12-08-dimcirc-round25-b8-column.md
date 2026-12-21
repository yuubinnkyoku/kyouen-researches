# dimcirc worklist round25 (2026-12-08 11:45Z session・b=8 列 m=8..12 初期化・cross-b 単調補題・埋め込み下界・カタログ独立検証・cap セル SA 陰性)

※ 本セッション (r25) は round25 pre-registration (11:49Z・fcb95181)
の所有対象 b=8 列 m=8..12 を実施。並走 r26 (12:2xZ) は b=9 列、
r22b/T26_278 レーンは (2,7,8) T=26 decide を継続。

## 成果 0: 転置対称性 (proved・K1858 として出版)

鏡映 τ(x,y,z) = (x,z,y)（平面 y=z に関する反射・R³ の等長変換）
は B(2,b,m) を B(2,m,b) の上に全単位で写し、共線性・共円性を
保存するため **K_circ(2,b,m) = K_circ(2,m,b)**。既刊の対称性枠組み
(symmetry_orbits.js: x 反転・y 反射) は単一箱内のみで、箱をまたぐ
この対称性は repo 検索で未言及だったため明示化・適用した。

即時帰結 (τ 像 witness は全て catalog-free 検査 0 違反・
wcheck_transpose_b8.json):
- **K_circ(2,8,5) = 21** [(2,5,8)=21・K1757]
- **K_circ(2,8,6) = 23** [(2,6,8)=23・K1786]
- **K_circ(2,9,7) = 27** [(2,7,9)=27・K1852]
- K_circ(2,8,7) = K_circ(2,7,8) ∈ {24,25,26}（T26_278 で同時決定）
- K_circ(2,9,8) = K_circ(2,8,9) ∈ {27,31}（**r26 の下界 25 → 27
  に更新**・両レーン探索の共有可能）

特筆: (2,8,5) の行ベース cap は 23 だが真値 21。転置先の行条件
（= 元の箱の列条件・列 cap 3 + 列内ペア和の y 方向 Sum2 離散）が
より強く、**行ベース予算定理は m < b セルで最適でない**具体例。

## 成果 1: cross-b 単調補題 (proved)

B(2,b,m) の点は (x,y,z) ∈ {0,1}×[0,b)×[0,m)。禁止関係（4 点の
3D 共線 or 共円）は点の座標のみで決まり、箱パラメータ b,m に非依存。
よって b ≤ b' なら B(2,b,m) ⊂ B(2,b',m)（点集合として）で、
B(2,b,m) の safe 集合は B(2,b',m) でも safe:

**K_circ(2,b',m) ≥ K_circ(2,b,m)  (b ≤ b')**

同じ b での m 方向埋め込み（id 保存・既刊で常用）と異なり id は
b 依存 (id = x + 2(y + b·z)) で保存されないが、点集合としての
埋め込みは変わらない。運用上は埋め込み後に witness_check.py
（catalog-free・Fraction・box 非依存）で再検証する。

## 成果 2: 埋め込み下界 7 件 (proved・witness による厳密主張)

| セル | 下界 | 出典 witness | 検査 |
|------|------|--------------|------|
| (2,8,8) | ≥ 25 | (2,7,8) 25点 [round22b 12:28Z・B(2,7,8) 内極大] | 12,650 組 0 違反 |
| (2,8,8) | ≥ 23 | (2,6,8)=23 [K1786] (下位互換) | 8,855 組 0 違反 |
| (2,8,9) | ≥ 27 | (2,7,9)=27 [K1852] | 17,550 組 0 違反 |
| (2,8,10) | ≥ 28 | (2,7,10) 28点 [round14 補完] | 20,475 組 0 違反 |
| (2,8,11) | ≥ 29 | (2,7,11) 29点 [K1856] | 23,751 組 0 違反 |
| (2,8,12) | ≥ 30 | (2,7,12) 30点 [round24b addendum-2] | 27,405 組 0 違反 |
| (2,8,13) | ≥ 31 | (2,7,13) 31点 [K1856] | 31,465 組 0 違反 |

全て witness_check.py catalog-free Fraction 全 4-subset 検査
(wcheck_b8_bases.json・7 基底)。25点基底は並走セッション出版の
base_2_8_8_from_278_25.json を本セッションが独立再検証。

## 成果 3: cap の訂正と可能域 (computed・K1755 全分支公式の適用)

round25 pre-reg は b=8 cap を線形領域形 min(m+22, 48) で記載したが、
m < b+2 では K1755 命題2 の全分支公式
K_circ(2,b,m) ≤ max 3n3+2n2+n1 s.t. n1+n2+n3 ≤ 2b, n2+3n3 ≤ 2m−3
を使う必要がある (並走 r26 の round26 pre-reg が開示・本セッションが
scripts/sumpack_ub.js で独立確認):

| m | cap (訂正後) | 下界 | 可能域 | 最適プロファイル (n3,n2,n1) |
|---|----|------|--------|---------------------------|
| 8 | **29** (not 30) | 25 | [25,29] | (0,13,3) 一意 |
| 9 | 31 | 27 | [27,31] | (0,15,1) 一意 |
| 10 | 32 | 28 | [28,32] | (0,16,0)・(1,14,1) |
| 11 | 33 | 29 | [29,33] | (1,15,0)・(2,13,1) |
| 12 | 34 | 30 | [30,34] | (2,14,0)・(3,12,1) |
| 13 | 35 | 31 | [31,35] | (3,13,0)・(4,11,1) |

特筆: m=8 の cap 29 は Sum2 完全充填（13 ペア和が [1,13] を一重
被覆・プロファイル一意・全 16 行使用）を強制し、T=30 は必要条件
レベルで実行不可能。m=9 も同様（15 ペアで [1,15] 完全被覆）。

## 成果 4: b=8 カタログ 5 箱の生成と独立検証 (computed)

box_catalog.js (rank+minor 法) で cat_2_8_{8..12}.json 生成
(n=128..192・禁止 quad 45,792/63,484/84,680/109,268/137,544)。
独立検証 2 系統:

1. **catalog_check2.js** (新ツール・本セッション作成):
   catalog_check.py と同じ外心陽解パイプラインの整数演算 JS 移植。
   box_catalog.js の rank+minor 法とは独立。5 箱全て双方向差分 0・
   sets_equal (cat_check2_b8_all.json)。
2. **catalog_check.py** (Python/Fraction・既刊): m=8 (10,668,000
   subset)・m=9 (17,178,876)・m=10 (26,294,360)・m=11 (38,630,900)・
   m=12 (54,870,480) の全 5 箱で完全一致
   (cat_check_2_8_{8..12}.json.out・双方向差分 0・sets_equal)。
   **b=8 の 5 カタログは 3 実装完全一致で検証完了**。

m=8 は 3 実装一致 (box_catalog・catalog_check2・catalog_check.py)
で checker 較正済み。

## 成果 5: ツールバグの発見と修正

1. **anneal_2bm_any.js (未出版ドラフト) の initRandom バグ**:
   randomPattern が予算実行不可能なサイズパターンを生成し続け、
   tight budget で initRandom が 400/400 失敗 (b=7 m=12 T=30 の
   witness 既知セルでも再現)。修正版 **anneal_2bm_any2.js** は
   実行可能パターン (a,c,d)（3a+2c+d=T・a+c+d≤2b・3a+c≤U）を
   全列挙して直接サンプリング。b=7 m=12 T=30 (既知 witness 存在)
   で init 成功・best=1 で較正。
2. **空行 TypeError クラッシュ (r22b 報告の追試と修正)**:
   r22b が報告した「空行を含む state で removeRow/move F が
   rowMask null に触れる TypeError」を any2 でも再現 (m=8 T=28
   seed 12345)。原因は空行の rowMask が null のまま
   removeRow で読まれること。修正: rowMask の空行表現を null から
   共有の maskEmpty [0,0] に変更 (fill・removeRow・init 全箇所)。
   m=8 T=28 (空行を含むパターン) 3 seed で回帰確認。
3. **anneal_2bm_gen.js の {2,3} 行制限の限界の特定** (非バグ・
   開示): gen は 1-行を含む予算実行可能パターン (例: b=8 T=33 の
   (2,13,1)・ΣC(s,2)=19=U、T=32 の (1,14,1)) を探索しない。
   cap プロファイルが 1-行を含むセル (b=8 では m=8 の (0,13,3)・
   m=9 の (0,15,1)・m=12 の (3,12,1) 等) には any2 が必要。

## 成果 6: Sum2 完全充填 cap セルの warm start 手法 (新)

m=8 T=29 と m=9 T=31 は cap プロファイル一意 + Sum2 完全充填
（ペア和が [1,U] の一重被覆）のため initRandom は失敗する
（逐次 greedy 充填が 13/13・15/15 の完全被覆に届かない）。
**make_warm28.js**: 和 s に対するペア (⌊(s−1)/2⌋, s−⌊(s−1)/2⌋)
の決定論構成 + 行順 permute で Sum2-perfect warm state を生成
(warm28_m8_T29_v{1,2,3}.json・warm28_m8m9_T31_v{1,2}.json・
Python で行 cap 3・Sum2 disjoint・完全被覆を検証)。
any2 の WARM_FILE で SA 開始。

## 成果 7: SA 探索 (ヒューリスティック・非証明) と (2,8,12) ≥ 32 の発見

cap ターゲット・中間ターゲットの構造強制 SA (campaign1-3・
multi-seed・1.2M-4M iters)。

- **(2,8,12) T=32 witness 発見 2 件 (12:38Z・12:47Z)**:
  anneal_2bm_any2.js (修正版・1-行を含む 0..3 パターン空間 +
  行サイズ変更 move E/F)。
  #1: seed 777・iter 1,054,857・25.3s・32点・プロファイル
  (n3,n2,n1)=(3,10,3)（**1-行 3 本を含む**）・Sum2 19 個 disjoint
  (max 21=U)・catalog-free Fraction 35,960 組 0 違反
  (witness_2_8_12_32.json)。
  #2: anneal_2bm_gen.js seed 121212・4M iters run 中 iter
  1,821,502・46.9s・32点・プロファイル (0,16,0)（全 2-行）・
  #1 と独立な点集合・35,960 組 0 違反 (witness_2_8_12_32b.json)。
  **→ K_circ(2,8,12) ≥ 32・可能域 {30,34}→{32,34}**。
  転置で **K_circ(2,12,8) ≥ 32** も即座に従う (τ 像両方 0 違反・
  witness_2_12_8_32_transposed.json・witness_2_12_8_32b_transposed.json)。
- **対照 (tool-gap と iteration budget の分離)**: 同じ m=12 T=32 で
  anneal_2bm_gen.js は 1.2-2M iters × 4 seed で best=1 の
  プラトーだったが、4M iters (seed 121212) で (0,16,0) witness を
  発見した（#2）。つまり gen の短バジェット陰性は iteration
  budget のアーティファクトであり、4M で覆る。一方 #1 の
  (3,10,3) は 1-行を含むプロファイルで gen の {2,3} 空間に
  存在しないため、any2 が 1.05M iter で発見したこの witness は
  gen に原理的に到達不能。教訓: SA 陰性の解釈は (i) iteration
  budget と (ii) パターン空間制限の両方を考慮する必要がある
  （gen の 1.2-2M best=1 は「空間内に解がない」の証拠にならない）。
- その他のターゲットは不発 (FLUSH は全て safeFull 拒否・発見なし)。
  最接近: m=12 T=33 best=2・m=11 T=32 best=3。詳細な best 値と
  seed 数は sa_negative_b8.json と README round25 結果セクション
  に集約。

## エピステミック状態

- 成果 1 は証明付き補題。成果 2 の下界は witness による厳密主張
  (catalog-free Fraction 検査済み)。成果 3 は K1755 既刊の適用
  (有限全列挙で機械確認)。成果 4 は有限全列挙の機械検証
  (2 独立実装 + 較正交差)。
- 成果 7 の SA 陰性はヒューリスティックな非存在傍証であり非証明。
  可能域の更新は witness 発見または decide 完走によってのみ行う。
- b=8 列の判定状況 (本セッション終了時):
  m=8 {25..29}・m=9 {27..31}・m=10 {28..32}・m=11 {29..33}・
  m=12 {32..34} ((2,8,12) は本セッション witness で下界更新・他は未決着・事前予測は継続)。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- パソコン到達不可 (scheduled task 実行)。