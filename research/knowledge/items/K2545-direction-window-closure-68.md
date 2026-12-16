---
id: K2545
title: "n=68 方向窓閉包: maxCircle(68) < 68 — tサブケース全展開（94サブケース）と円循環検査で m=68 を排除（P×CHOP 閾値 69 → 68）・行転送必要域 [17,68] → [17,67]"
kind: theorem
status: proved
topics:
- curve-size-census
- counting-bound
- geometry
- universal-theorem
- circle-lattice-points
- minimum-maximal-size
aliases:
- maxCircle(68) less than 68 direction window closure
- window widths 3.787/4.372/4.958 at k=4/3/2 so t-subcases exist for all k
- t-structure multiset enumeration over the 224-element len^2<=116 domain
- forcing boundary 117 to 122 has no primitive vector so no gap check is needed
- threshold 69 to 68 by enumeration side not budget side
- K2542 direct extension with isqrt24 per-item floor t-structure cost
relations:
- type: extends
  target: K2542
  note: K2542 は n=69 で窓幅 1.956/2.542/3.127・125 ケース（方向ピン留め分割）だった。本項は同一の証明済み補題（V・P・CORNER・CHOP）と同一の円循環構造補題を n=68 に適用し、窓幅 3.787/4.372/4.958 に伴う t 構造多重集合サブケース全展開（k4:18・k3:32・k2:44 = 94・多項割当 u2+d2 等を含む）と len²≤116 の 224 要素ドメインで m=68 を閉じた。閾値 69 → 68・行転送必要域 [17,68]（52 個）→ [17,68] の前段から [17,67]（51 個）に縮小
- type: extends
  target: K2539
  note: 補題CORNER（隅 ≤ 2 → k ∈ {2,3,4}）と補題CHOP（k 別形 Σ|v| ≤ 4s − 239k/408）をそのまま使用。s=67 では BUD_k = 268 − 239k/408（k4: 265.656862745098・k3: 266.242647058823・k2: 266.828431372549）
- type: extends
  target: K2533
  note: 計数側（補題P・原始方向接頭和）を不変で使用。P_lo(68) = 261.870156704656・P_lo(69) = 267.701108599501 は公刊値と一致。m ≥ 69 排除は P(69) > BUD_2（マージン 0.872677226952）
- type: extends
  target: K2482
  note: M(n) = n（全 n ≥ 17）は不変。円側の直接被覆域が [69,∞) から [68,∞) に拡大し、行転送の必要域は [17,68] から [17,67] に縮小
artifacts:
- path: research/experiments/circle-68-direction-window-closure-2150z-20261216/scripts/n68_closure.js
  role: verifier
  note: Node 単一実装・モード LIST/N70/N69/CONTROL/RUNALL/AGGREGATE。LIST: 定数・窓幅・Lmax・flo12(116)/flo12(117)・ドメイン 224・csize 156・強制 117・(116,122) ギャップ 0・非空 t 構造 17/31/43・ケース展開 197/432/856（2000z probe 出版値一致）・有効割当 193/408/816。N70 15/15・N69 34/34（2105z xcheck 出版 22 サブケース期待値完全一致）・CONTROL 2/2（C1・C2 = s=5 8 点円が多項割当機構を通って検出）。t 構造コスト isqrt24(j²·L2)（explore68 flo12(c²·l2) と同一）。円循環検査は角度ソート累積 + 整数外接円交叉乗算（det4 不使用・2105z 第 3 方式）。checkpoint-resume（反復 DFS typed array スタック・30 秒毎原子保存・frames/counters/cycHits/elapsedMs 正確復元）で k4 t1 を 5 セグメント分割完走し出版 anchor 926,267,228/1,041,328 と完全一致
- path: research/experiments/circle-68-direction-window-closure-2150z-20261216/output/log.json
  role: data
  note: AGGREGATE 全検査結果（allPass=true・coverageOk 94/94・anchorOk・cyclicOk・constsOk・conclusion maxCircle(68) < 68・総列挙 29,690,122,434・総閉 41,604,752・円循環 0）
- path: research/experiments/circle-68-direction-window-closure-2150z-20261216/output/results.jsonl
  role: data
  note: 94 サブケース完了レコード + セグメント CKPT レコード（k4 975,192,986/1,341,896/0・k3 4,969,355,088/6,823,692/0・k2 23,745,574,360/33,439,164/0・最大 k2 t1 = 21,633,731,990/22,579,526/0）
- path: research/experiments/circle-68-direction-window-closure-2150z-20261216/README.md
  role: documentation
  note: 証明全文（m ≥ 69 排除・m = 68 の k 別場合分け・t 構造完全列挙・224 要素ドメイン強制・完全列挙と閉条件・円循環構造補題・列挙の完全性 (a)-(e)・対照 C1/C2・N70/N69 回帰・出版 anchor 一致・checkpoint-resume 設計・2150z リセット喪失と 2305z 再構築の履歴）
scope: 標準 n×n 整数格子盤。定理は初等幾何と格子点の整数性のみの全称命題で、有限実験・センサスに依存しない（対照は検査機構の健全性確認のみ）。解析的入力は √2 の有理数境界（239/408）のみで、定理本体は純整数演算（isqrt24・1e-12 床・全比較は整数）
evidence: complete_enumeration_universal_proof_with_exact_integer_machine_verification_of_the_direction_window_closure_at_n_68
---

# n=68 方向窓閉包

## 定義

K2541/K2542 と同一の設定（M(n)・maxCircle(n)・P(k)・弦多角形 Π・
弦ベクトル v_i = t_i·w_i の原始分解・有向方向・欠隅数 k）。
**方向窓** := [P(m), 4s − 239k/408]、s = 67。**t 構造** :=
多重集合 {(c_j, len²(w_j))}（c_j = t_j − 1 ≥ 1・
Σ isqrt24(c_j²·len²_j) ≤ 窓幅・項別床は explore68 の flo12(c²·l2) と同一）。
**円循環検査** := 角度ソート累積多角形（t·w をそのまま使用）の
整数外接円交叉乗算（det4 不使用・2105z 第 3 方式）。

## 主定理（全称・機械検証つき）

**maxCircle(68) < 68**（明示キャップ maxCircle(68) ≤ 67）。したがって
**maxCircle(n) < n は全 n ≥ 68 で成立**し、P×CHOP 系手法の閾値は
69 → 68 に低下する。M(n) = n（全 n ≥ 17・K2482）は不変で、円側の
直接被覆域は [69,∞) から [68,∞) に拡大、行転送の必要域は
[17,68]（52 個）から **[17,67]**（51 個）に縮小する。

### 証明

**m ≥ 69 の排除**: 補題P より Σ|v| ≥ P(69) = 267.701108599501 >
266.828431372549 = BUD_2（マージン 0.872677226952）。∎

**m = 68 の排除**: 補題CORNER より k ∈ {2,3,4}。窓幅 BUD_k − P(68) は
k=4: 3.786706040442・k=3: 4.372490354167・k=2: 4.958274667893
（1e-12 床整数で厳密）で、n = 69（1.956/2.542/3.127）からさらに拡大し
すべての k で 1 を超える。非空 t 構造 17/31/43 + all-t=1 で
**94 サブケース**（有効割当 193/408/816・多項割当 u2+d2・u2+u2+u2 等を含む）。
要素制限は Lmax = BUD_2 − P(67) = 10.789226562738 で
flo12(116) ≤ Lmax < flo12(117) より len² ≥ 117 を排除、
W は len² ≤ 116 の **224 個**の有向原始ベクトルの部分集合
（117〜122 の間に原始ベクトルなし・ギャップ検査不要・
n = 70 の {51,52} 補遺に対応する境界は清浄）。各サブケースを
DFS 全列挙（枝刈りは接尾辞最小和超過のみ・完全）し、
t 重みつき閉条件でフィルタし、円循環検査を適用した結果:

| k | subcases | 列挙 | 閉 | 円循環 |
|---|----------|------|----|--------|
| 4 | 18 | 975,192,986 | 1,341,896 | **0** |
| 3 | 32 | 4,969,355,088 | 6,823,692 | **0** |
| 2 | 44 | 23,745,574,360 | 33,439,164 | **0** |
| 計 | 94 | 29,690,122,434 | 41,604,752 | **0** |

全サブケースで円循環候補 **0**。よって m = 68 の円は 68 盤に存在しない。∎

## 対照・回帰・anchor

- CONTROL 2/2（C1: s=3 8 点円をちょうど 1 集合検出・C2: **s=5 8 点円が
  多項割当機構を通って検出**・単位弦 4 本 t=3 の extra 8.0 が窓
  8.000008495606 ちょうど）。
- N70 15/15（K2541 出版計数再現）・N69 34/34（K2542/2105z xcheck 出版
  22 サブケース期待値完全一致）。
- 出版 anchor 一致: k4 t1 = 926,267,228/1,041,328（checkpoint 5
  セグメント分割完走でも一致・resume 等価性の機械検証）・
  k3 t1 = 4,609,269,082/4,990,622。
- 最大サブケース k2 t1 = 21,633,731,990/22,579,526/0 は単一の
  セグメント分割実行（累積 1,056 秒・約 20.5M 列挙/秒）。

## 位置づけ・限界

- 本項は**方向集合の完全列挙による全称証明**。有限実験に依存する部分は
  ない（対照は検査機構の健全性確認のみ）。
- n ≤ 67 への拡張は未解決: n = 67 では窓幅はさらに広がり、t サブケースと
  要素族が増大する。長期レーン候補。
  閾値の歩み: 4913（K2529）→ 182（K2532）→ 116（K2533）→ 89（K2534）→
  72（K2538）→ 71（K2539）→ 70（K2541）→ 69（K2542）→ **68（本項）**。
- 2150z セッション（本項の前半）は旧 prefix エンジンで k4・k3 を完了し
  k2 t1 を 7.7B/510 秒まで進めた時点で sandbox リセット（22:33Z・当日
  2 回目）でローカル成果を喪失した。2305z セッションが repo 公刊材料から
  エンジンを再構築し完走した。旧エンジンの未出版 k4 全体計数
  （975,200,560）は本項の出版値（975,192,986）と 7,574 の差があったが、
  旧値は未出版・未検証で喪失しており、チャンク木分割の境界二重計上が
  疑われる（新値は k4 t1 anchor 完全一致・k3 全体完全一致・全回帰 PASS
  で裏付けられる）。旧値の k3 全体（4,969,355,088）は新値と完全一致。
- 11×11 空盤 UNKNOWN（不変）・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。
