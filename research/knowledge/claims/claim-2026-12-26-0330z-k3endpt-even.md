# claim 2026-12-26 0330z: k3endpt-even

- **status: CLOSED**
- session: 2026-12-26 0330z fastlane（K3328 の次の一手として独立セッションで開始）
- lane: 円整数論（EQ-LOW プログラム・8 端点形の全称排除）

## claim

K3328 が残した EQ-LOW オープンコア 13 形のうち、8 端点形
（D_x = 0・全偶 q0）を ME-EVEN フレームワークで全称排除する:

1. **ME-EVEN（全称）**: 端点形の必要条件群 LOW/ME-A/KEY/C1/C3/PAR/
   CONC/CEN/EQ-GAP2。ME-A は K3325 の master equation の独立再導出
   （q0 偶奇不使用）。Case B は鏡映で Case A に帰着。
2. **EQ-LOW-ENDPT（全称）**: 8 端点形 (1,0,1), (2,0,1), (2,0,2), (1,0,2),
   (3,0,1), (3,0,2), (3,0,3), (−1,0,1) を偶 q0 の k=3 type d 類は
   実現しない。手証明（S2/S5 は KEY 即死・S1 は PAR・S8 は 5 候補全滅・
   S3/S4/S6/S7 は U1/U2/U3 閉形式）+ 有界部 g ≤ 12 の決定的機械全数。
3. **系（K3328 と合わせて）**: EQ-LOW のオープンコアは 13 形 →
   **5 kernel 形**（4 形@q0=4 + 1 形@q0=6）。D=1 は完全排除。
4. **機械検証（決定的）**: candidates GMAX=10⁶ で 8 形すべて生存 0・
   ME 整数解ちょうど 17 件（全数リスト・全滅）・別 cwd 再実行で
   byte-identical。mecheck M ≤ 2×10⁷ で端点 88,086 類 meFail 0・
   condFail 0。census 141,946 類・違反 10 類・minD per q0 は
   K3326/K3328 と完全一致。

## 結果（CLOSE 時点）

- candidates: ペア 9,000,038・ME 整数解 17（S1:1・S3:3・S4:4・S6:2・
  S7:5・S8:2）・生存 0。17 件の死因: PAR 12・c=0 1・c=1/2(denom<4) 6。
  U1/U2/U3 閉形式が予言する整数 d 解（S7 の (3,3) d=2・(4,2) d=2）が
  機械表にちょうど現れ、閉形式と機械の相互検証が成立。
- mecheck M=2×10⁷: nclass 141,946・nEndpt 88,086・meFail 0・condFail 0。
- census M=2×10⁷: nclass 141,946（K3328 と厳密一致）・evenLowViol 0・
  d45 = 10（K3326/K3328 と完全一致）・minD: q0=4:4, 6:4, 8:4, 10:5,
  12:7, 14:8, 16:9。
- クロスチェックで発見・修正した実装バグ 2 件（いずれも出版前に解消・
  修正後に全モード再実行で集計不変を確認）: (1) candidates の meInt
  カウンタが LOW 段階で死ぬペア（S6 の (2,2) のみ）を数えていた
  （手解析の閉形式が予言する S6 の解数 2 との不一致で発覚・偽の 18 を
  17 に是正）、(2) mecheck の Case B 中心比較が w0x のままだった
  （q0−w0x に修正）。
- 3 モードとも別 cwd 再実行で byte-identical（決定的）。
- 鋭さ（有限観測・census 出力の per-z サマリから）: z=2 の実現最小
  端点形は D_y=3（M=425・D=4）で排除帯の直上。z=1: D_y≥10・z=3: D_y≥6・
  z=−1: D_y≥34・z=−2: D_y≥3。
- K 番号は K3329 を使用（push 直前に search_commits で K3329/K3330
  の空きを再確認）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
