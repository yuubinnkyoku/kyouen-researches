# first-appearance census extension n=23,24,25 (2305z, fast lane s11)

K2543 の初出予測の最初の検証点を完全センサスで確定し、初出表と分母センサスを
n=22 から n=25 へ拡張する。3 点組完全列挙・中心仮定なし（2010z 教訓の標準運用）。

## 結果（要約）

1. **first(18) = first(34) = 25**（n=23, 24 には新分母なし・n=25 で初出）。
   K2543 の予測 first(18), first(34) ∈ {24,25} は**的中**（n_full 側・
   n=24 での切り取りは不成立）。盤フィット則 first ∈ {n_full, n_full−1} は
   **13/13**（従来 11/11・うち切り取り側は q0∈{3,4,10} の 3 件のまま）。
2. **census_minM = minq は 13/13**（n=25 で cd=18: 55250・cd=34: 211250 が
   K2544 の大域最小と一致。M ≥ minq 側は K2544 FIRSTHIT で定理保証済み）。
3. n=25 の新分母の構造:
   - cd=18: 76 円 = M=55250 が 60 円（うち m=6 が 4 円 = minq witness
     (中心 (11/18,11/18)・クラス (11,11)) の盤内整数平行移動 4 通り）+
     M=64090 = 2·5·13·17·29 が 16 円（すべて m=5）。
   - cd=34: 4 円 = すべて M=211250 (minq)・m=5。K2544 minq 表の 4 クラス
     (15,15),(15,19),(19,15),(19,19) がそれぞれちょうど 1 回ずつ出現
     （witness クラス (19,19) を含む）。
4. n=23..25 の完全データ（m≥5・全中心・全分母）: m5 総数
   105823 / 133152 / 166041、非半整数中心 m≥5 は 34404 / 44876 / 57808、
   unique 円（≥3 点）は 17814938 / 23256396 / 29990654。
   n=22 の全数も副産物として初めて確定（m5 総数 83444・unique
   13494376・anomalous_runs=0 なので unique_k1 は真の unique 計数）。
   per-n 分母ヒストグラム・m5_by_m・census_minM/maxM は output 参照。
5. 盤内最大点数 m は n=25 で 20（4 円・すべて cd=2, M=650 族
   r₂(650)=24・半整数中心）。n=23, 24 では 16 のまま。
   m≥5 円の M の上限は 64090 (n=23) / 81770 (n=24) / 211250 (n=25)。
6. **erratum 候補（K2543・表示のみ）**: 出版時の予測リスト「予測7件」は
   n_full ≤ 41 の範囲を掲載しながら q0=46 (n_full=38 ⟹ first(46)∈{37,38})
   と q0=62 (n_full=41 ⟹ first(62)∈{40,41}) を落としている
   （first(17)∈{38,39}・first(12)∈{40,41} は掲載済み）。
   minq 表からの予測生成時の取りこぼし。数値・定理への影響なし。
   修正判断は chain-owner。

## 手法（完全列挙・2パス厳密訪問計数）

- n×n 盤の相異なる 3 点組 C(n²,3) をすべて列挙し、外接円の既約中心
  (cu/cd, cv/cd)（gcd=1）と base = cd·|p|² − 2(cu·px+cv·py)、
  M = cd·base + cu²+cv² = cd²R² を整数演算のみで計算（K2543 規約）。
  共線 3 点組（D=0）は除外。m 点円は C(m,3) 回訪問されるので
  **m≥5 ⟺ 訪問数 ≥ 10 = C(5,3)**。
- pass 1: K1 = pack(cu+2¹⁷, cv+2¹⁷, cd, base mod 2¹⁵)（62 ビット）を
  BigInt64Array に格納（n=25 で 45,559,800 三重の上限まで事前確保・
  約 365MB）→ ソート（V8 ネイティブ・45M 要素で ~2.9 秒）→ run-length。
  訪問数 ≥ 10 の K1 を候補とする。**K1 衝突は run を併合するだけで
  分割しない**ため、m≥5 円の ≥10 訪問は必ず同一 run に残り、
  候補選択に偽陰性はない（偽陽性のみ・pass 2 で厳密解消）。
- pass 2: 全 3 点組を再走査し、候補 K1 に一致した三重のみを
  完全キー (cu, cv, cd, base)（72 ビット・BigInt）で計数。
  完全キーは円と一対一なので **per-円訪問数は厳密** に C(m,3) となり、
  m は逆写像で確定。C(m,3) にない計数が現れたら即クラッシュ
  （内部整合 assert・変異テストの kill 機構）。
- すべての盤で anomalous_runs = 0（n=19, 22 では出版 unique 数と
  byte-exact 一致するため K1 衝突 0 も確認済み。n=23..25 でも 0）。

## 検証層

- **CHK-PUB-5/13/19/22**（check_anchors.py）: 出版値と完全一致。
  n=5: unique 997・m5 25・denom {1:5,2:20}。n=13: unique 487082・m5 5063・
  非半整数 756・denom14=4。n=19: unique 5369662・m5 38646・非半整数 10596・
  denom_hist・m5_by_m 全桁一致。n=22: 非半整数 26184・per-cd hist・
  unique_cd≥3 = 12321996。census_minM = minq も全分母で一致。
- **CHK-INT/MONO/MINQ/FIRST/NEW**: 訪問恒等式（Σ run 長 = 訪問数・
  訪問+共線 = 三重総数）・既知分母の単調性 (22→23→24→25)・
  census_minM = minq（23,24,25 の全出現分母）・first の不在/在席・
  新分母集合。allPass。
- **RC 独立検証**（rc_verify.py・ガウス整数側からの再導出）:
  M = a²+b² の表現を全列挙し、クラス z ≡ −w0 (mod cd) の表現から
  格子点 P = (z+w0)/cd を再構成（3 点組列挙と完全に独立な第2手法）。
  新分母 80 円（盤内点リストとの完全一致・M ≥ minq・原始性）+
  決定論的サンプル 812 円 + 各盤最大 M の 10 円 ×3 + witness 2 円。
  すべて盤内点数 = census m が一致。allPass。
- **X1**: 3 回実行 21/21 byte-identical（x1-rerun.md）。
- **X2**: 外部変異 6/6 kill（x2-mutations.md・3 件は内部 C(m,3) assert で
  クラッシュ検出・2 件は出力変化・1 件は統計感度）。

## 再現手順

```sh
scripts/runall.sh <dir>          # n=5,13,19,22,23,24,25 を一括（~65 秒）
python3 scripts/check_anchors.py <kit>   # 出版アンカー+整合 → check-anchors.json
python3 scripts/rc_verify.py <kit>       # RC 独立検証 → rc-verify.json
MUT=base1 node scripts/census.js 13 out.json  # 変異（他: swap sign cdplus thresh11 thresh4）
```

minq_table.json は K2544 の完全表（q0=1..64・全 62 値の大域最小・n_full・
witness 情報）の転写。witness 検証に使用（q0=18: (11/18,11/18)・M=55250・
m=6、q0=34: (19/34,19/34)・M=211250・m=5）。

## エピステミック状態

- n=23, 24, 25 の結果は**有限完全列挙**による確定事実（全称ではない）。
  「新分母は n=23,24 に存在しない」「first(18)=first(34)=25」は
  盤の全円の完全走査に基づく証明済みの有限命題。
- 盤フィット則 first ∈ {n_full, n_full−1} は**予想のまま**（13/13 で
  強化のみ・切り取り側の一般条件は未解決）。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費・check.py/build.py は
  repo checkout なしのため未実施（慣例開示）・PC 到達不可（scheduled task）。
