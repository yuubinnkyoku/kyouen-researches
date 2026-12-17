# セッションログ: circle-corner-chop-xcheck-1830z（2026-12-16 高速レーン s11）

## 概要

前セッション（1815z・18:22Z 出版）の **K2539（隅切り取り弦予算・閾値 71）** を
公開データのみで第三者検証した。**XCHECK1830Z_OK — 全層 PASS**。
kit: `research/experiments/circle-corner-chop-xcheck-1830z-20261216/`（10 ファイル）。

## 実施層

- **X0（fetch 整合）**: 出版 kit 4 ファイルの git blob SHA をローカル再計算で 4/4 一致
  （README 57db5bf7…・log.json b090cacb…・script 18ab04d8…・MANIFEST a75f5678…）。
  sha256 も MANIFEST 記載値と 3/3 一致。末尾改行欠落なし（d1ecf96a 事故クラスは不成立）。
- **X1（出版 script 3 回再実行）**: rc=0×3・stderr 0B×3・allPass=true checks=11×3。
  `meta.generated`/`totalMs`/`ms` 除去後の内容が 3 回とも出版 log.json と同一
  （sha256 8467f6c5…・4 ファイル完全一致）。
- **X2（外部変異 7 種・scratch copy）**: 6 kill + 1 benign。
  - MUT-A（CHOP_NUM 239→238）: **非検出（benign）** — 公表感度帯 d ∈ (0.637, 2.468) 内
    （238/204 = 1.1667）なので閾値 71 不変。kit の感度分析と整合する誠実な挙動。
  - MUT-A2（239→550・帯上限超過）: kill（閾値 70 検出・KP5(67) 破壊・census 侵犯検出）。
  - MUT-B（原始ベクトル (1,1) 欠落）: kill 5 チェック（閾値 69・tightEq 505≠790 等）。
  - MUT-C（KP5(68) 期待値 68→69）: kill。
  - MUT-D（census 隅集合 n vs s）: kill。
  - MUT-E（sqrtLo24 +1）: kill 4 チェック。
  - MUT-F（原始ベクトル降順ソート）: kill 7 チェック。
- **XR（独立 Python・出版 JS とコード共有なし・stdlib のみ・約 10 秒）**:
  **PASS=641,798 BAD=0・3 回 byte-identical（3685e278…）**。
  - XR-1: isqrt 独立 floor で P_lo(71/72/89/73) が出版文字列と一致・閾値 71・最小性・
    n₁=73・[71,2000] 全数・補題A・尾部比・margin/honesty の丸め値一致。
  - XR-2: KP5 スポット 16 点・KP5≤KP4・領域 [68,5000]。
  - XR-3: S×CHOP=108・S×SQUARE=109・S×Barbier=135・K(664)=433・S_lo(182) 窓。
  - XR-4: 独立 π（Machin・Decimal 40 桁・kit の整数方向付き丸めとは別方式）が
    出版区間 [3.141592653589793136, 3.141592653589793372] の内部。√2 境界・
    欠損窓順序・B 分解・支配。
  - XR-5: 補題CORNER の s≤60 全列挙・witness 198 円・3 隅外心の分数検証。
  - XR-6: 補題CHOP を**厳密有理数 Sutherland–Hodgman**（Fraction 交点・Decimal 60 桁）
    で 464 ケース検証（kit の float 1.4e-14 を 1e-25 精度で独立確認）。
  - XR-7: 独立円列挙でセンサス n=3..12 全再現（計数 10/10・総数 633,708・
    4隅円 10・m≥5 円 7,966・tightEq 790・maxM 表）。**切り取り予算判定は ceil 上界**
    （下記独自層1）。
  - XR-8: LB'''' up-set 37 行・決定行全整数演算・漸近 3 点。
  - XR-9: cap 方向（下記独自層2）。

## 独自層1（方法論ノート・開示・値は無傷）

出版 kit の CHK-CENSUS-STRUCT は切り取り予算の判定に **floor 下界** sumLo を使い
`sumLo > budget` のときのみ侵犯を検出する（`sumLo ≤ budget` は「floored 下界が予算以下」
しか意味せず、各項 floor 誤差 m·1e-12 の帯の侵犯は原理的に見えない）。
本 xcheck の XR-7 は **ceil 上界** sum_hi = sumLo + m で
「上界 ≤ 予算 ⟹ Σ|v| ≤ 予算」という健全な十分条件で全 633,698 円を再検証した:
**侵犯 0・inconclusive band 0**。出版主張「4隅円以外の全円が切り取り予算を満たす」は
上界側からも健全に確認された（定理本体はこの層に依存せず corroboration の強化）。

## 独自層2（cap 方向 — 1815z K2538-xcheck が残した K2539 の未検証論点を閉じる）

18:31Z 出版の K2538 第二 vantage xcheck（efa989a1/c8231906）は
「K2538 系1の cap は n=2 で反例（maxCircle(2)=4 > 3=K_P^{(4)}(2)・P_hi 規約）。
**後続 K2539 は cap を m ≥ 5 円に限定しており n=2 反例には当たらないが、
P_hi 方向の論点は共通・未検証**」と残した。本 xcheck がこれを閉じた:

- **KP5 の P_hi/P_lo 規約不一致は n=3..10000 で 0 件**（KP4 も [3,10000] で 0 件・
  1815z の「n=2 のみ」と一致。KP4(2)=3 の反例自体は再現）。
- census n=3..12 の 4隅円以外 633,698 円すべて m ≤ KP5(n)。
- **n=4 では m=8 = KP5(4) で cap が厳密に達成**（実効的にタイトな初例。
  4×4 盤の 8 点円が cap をちょうとる）。
- K2538 の n=2 反例クラスは K2539 の「m ≥ 5 円に限定」で構造的に到達不能
  （n=2 の盤には m ≥ 5 円が存在しない）。

## 出版後の in-place 表示 erratum と再検証（時系列）

- 本 xcheck の X0/X1/X2/XR は 18:22Z の原本出版（blob script 18ab04d8…）に対して実施。
- 検証実行中の 18:35:06Z に chain-owner が表示 erratum を in-place 修正（e8128744）:
  欠損窓表示上端「1.171568638…」→ 6726/5741 = 1.171572896708…（転写誤り・
  厳密検査は常に正しく値は不変・小数は実行時動的計算に変更）。
- 再出版版を再検証（X0' git blob 4/4・sha256 3/3 vs 新 MANIFEST・X1' 3 回内容一致
  stripped 40099b5b…×4・新表示が独立計算 6726/5741 = 1.1715728967078907 と一致）。
- 旧版・新版の diff は表示文字列のみ（script 1 行・log.json 1 フィールド）。
  X2 変異と XR は新版にもそのまま妥当。
- 同一時刻帯に 1826z セッションが K2540（8点円障壁・一様 chop 予算は 4(2−√2) で
  頭打ち・閾値 71 が P×CHOP 手法の厳密最適）を出版。本 xcheck の XR-9 cap 方向
  （KP5 規約不一致 0・n=4 で cap が m=8 で厳密達成）は K2540 の 8 点円構造と独立の
  補強関係にある（n=4 の 8 点円は K2478 センサス由来・本 xcheck は cap 側から到達）。

## 技術メモ

- git blob SHA は `printf "blob %d\0" $len` をコマンド置換に入れると NUL が落ちるので
  `{ printf ...; cat file; } | sha1sum` のパイプ直結で計算する。
- GitHub fetch は今回は末尾 LF を落としていなかった（fetched text の sha256 が
  MANIFEST と直接一致・blob SHA も一致）。fetch → write_file → 再 hash の
  二重確認で「fetch 欠落」と「書き込み欠落」を区別できる。
- 変異テストは「感度帯内の良性変異」が正しく非検出になることも記録する価値がある
  （MUT-A は kit の感度分析 d ∈ (0.637, 2.468) の独立確認として読める）。
- own-bug 開示: 初回 XR ドラフトの3件BADはすべてテスト側のバグだった
  （margin/honesty を 204 で割る前の生値で比較・Chudnovsky 漸化式の実装ミス）。
  修正後は 0 BAD。出版値に影響なし。

## エピステミック状態

- K2539 は全称証明。本 xcheck は第三者検証（数値的内容の独立再現・閾値・表・定数の
  独立再導出・cap 方向の全数走査）であって、証明の数学的部分の再証明ではない。
- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可
  （scheduled task・mount なし・公開データのみ）。

## 次の候補

- 1815z セッションログの次候補「2 隅ちょうどを通る m ≥ 5 円の最悪ケース解析」は
  **K2540（1826z・18:35Z 出版）が解決済み**: 一様 chop 予算は 4(2−√2) で頭打ち・
  閾値 71 が P×CHOP 手法の厳密最適。残る方向は計数側（弦の角度構造・
  同一無向方向高々 2 本の接頭和への反映）か、予算側の全く別の構造。
- cap の実効タイト性（n=4 で m=8=KP5(4)）が他の n でも起きるか
  （census 範囲外の n での m ≥ 5 円の探索は重いので、KP5lo=KP5hi の
  不一致 0 件と合わせて「cap は [3,10000] で規約に依存しない」が現時点の結論）。
