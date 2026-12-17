# 2026-12-17 0045z 高速レーン: 初出表 n=28..41 完全列挙 — first(11)=28 で盤フィット則窓形の反例・未確定窓 9 本確定・ncut* 不変量特定 (K2549)

## 発見順・主結果

1. **first(11)=28 (n=28 で 48 円・すべて M=27,625・m=5)**。予測窓
   {29,30} (nfull*(11)=30・K2547 監査値) の外・nfull*−2。
   **盤フィット則の窓形 first∈{nfull*, nfull*−1} の全称形は反例付きで
   否定**。弱形 first≤nfull* は存続 (出現 22 値で 22/22)。
2. **未確定窓 9 本を一気に確定** (対象分母 T={9,11,12,13,16,17,18,19,
   22,26,34,38,46,62} を n=28..41 で完全 3 点組列挙):
   first(16)=33 (104 円・69,745×88+99,905×16)・first(9)=34 (20 円・
   すべて M=32,045)・first(13)=34 (52 円・61,625)・first(46)=36
   (4 円・M=791,282=2·629²)・first(19)=38 (40 円)・first(17)=39
   (20 円)・first(12)=41 (24 円)・first(62)=41 (4 円・M=2,101,250)・
   first(38)=28 (52 円・K2547 構成予測の列挙実証)。
3. **ncut* 不変量の特定 (予想)**: first(q0)=ncut*(q0):=全 admissible M
   上の min ncut5 (5 点部分集合の最小スパン)。出現 22 値 (q0≥3・n=41
   まで) で 22/22。loophole メカニズム実在: q0=9 は minM=27,625 類が
   35 まで入らないが M=32,045 の 6 点類が 34、q0=46 は minM=772,850
   に対し M=791,282 の 5 点類が 36。**minM だけでは first を予測
   できない** (K2544 表の限界)。
4. **有界不在認証**: M≤10⁶・q0≤64 (30,692 個の admissible M) で
   ncut*≤41 となる q0 は 21 値で列挙出現分母と完全一致 (62 は argmin
   M>10⁶ で範囲外・類解析で 41)。
5. growth 連続データ: 14 分母の n=28..41 カウント系列 (main-n*.json)。

## 手法

- enum_target_cd.js: passA (53bit hash・ソート済みレコード) → passAsort
  (k-way merge) → passB (C(records,2) ペア結合・R²r²/q⁴ 整数キー・単一
  剰余類チェック)。全円で triple-count==C(m,3) assert。n=41 の
  triples は約 6.4 億・cgroup ~1.04GB 内で 2 パス hash。
- 3 手法独立一致: 主列挙 / 配置計数 (placement_verify.py・RC 類幾何のみ) /
  類解析 (class_analysis_all.py・ncut5 から初出盤を導出)。372 初出円の
  RC 検証 (class_verify.py) 372/372。

## 検証

- アンカー: n=4/9/12/13/15/17/19/22 出版初出カウント一致、n=23..27
  全分母ヒストグラム完全一致 (m≥5 総数 34,404/44,876/57,808/73,096/
  91,392)、n=27 陰性対照 9 分母 0、nfull* 監査 (K2547) と 22/22。
- 変異テスト A–F: A (閾値) KILL・B (gcd) KILL・C (divmask) records
  レベル KILL・D (M 計算) 恒等 BENIGN (byte-identical)・E (走査対称)
  対角対称性で m 不変・F (off-by-one) assertFails 4028/4028 完全 KILL。
- 決定性: n=28・n=34 を 3 回再実行 byte-identical
  (d135f67c…・075ec3f9…)。n=23 アンカーの再実行も byte-identical。

## 技術 lesson

- 対象分母絞り込み (対象 q0 のみ hash に載せる) で n=41 まで 1GB 内の
  完全列挙が通る。全分母センサス方式 (K2546) は n=28 で OOM だったが、
  本方式は初出問題に十分。
- 類不変量は「フル bbox」(nfull*) でなく「5 点切り取り」(ncut5)。
  6 点類の 5 点部分集合がフル bbox より小さい盤に収まる (q0=11)。
  さらに min を minM でなく全 M で取る (q0=9,46)。
- item 執筆時に類構造の数値 (bbox・スパン) は必ず class-analysis.json
  で再確認 (q0=11 の「6 点類フル bbox 30×31」は誤りで 12 類二分:
  5 点類 30×26 が nfull*、6 点類 31×23 の切り取りが ncut5=28)。

## エピステミック状態

first 値 9+1 本は有限完全列挙による厳密確定 (n≤27 は出版センサス・
28..41 は本列挙・対象メカニズム内)。ncut* 則は予想 (22/22 支持)。
有界不在は M≤10⁶ 限定。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施 (repo checkout なし・慣例開示)・PC 到達不可
(scheduled task)。

## 出版

- kit `research/experiments/first-appearance-n28-41-0045z-20261217/`
  (README・MANIFEST-sha256・scripts 6 本・output 37 ファイル)。
- item K2549 (proposition/proved・determinations は有限確定・ncut* 則は
  本文内で予想と明示) + K2547/K2543 への 0045z 追記 (窓形反例・K2549
  参照)。

## 次回レジューム

1. **ncut* 予想の理論化**: first≥ncut* は構成で自明。first≤ncut*
   (ncut* 達成類の 5 点部分集合を含む単一剰余類円 m≥5 が必ず出る) の
   証明。類の 5 点部分集合 == 円の盤内点の条件。
2. **次の予測点**: mscan (M≤10⁶) 上限は q0=15 の ncut5=88。first(15)
   の M>10⁶ loophole の可能性を類解析で判定→n=42.. の対象絞り込み
   列挙 (ncut* 昇順で next 候補を決める)。
3. nfull*−ncut* ギャップの構造 (≥2 の条件・q0=11 は 2)。ギャップ 1 は
   窓形内側 (nfull*−1) と同じなので窓形は「ギャップ ≤1」則と同値。
4. growth データの関数系フィット・11×11 長期レーンへの構造接続
   (ncut* 枝刈り: q0 の ncut*>11 なら 11×11 盤で出ない、M≤10⁶ では
   q0≤64 全部が該当)。
