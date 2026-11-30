---
id: K1441
title: "external chart の max_u(t): 平行四辺形自由則 max_u(t)=max(0,min(q+1,q+4−2t)) [CONJECTURED B]・t=4 補題 決定方向数3⟺チャート平行四辺形 [PROVEN L1]・平行四辺形存在⟺h奇数 [PROVED D — K1442 で解決]"
kind: proposition
status: conjectured
topics: [geometry]
aliases:
- "[PROVEN・全称 L1] PG(2,q) (q 偶数) の hyperoval H と external chart (hinf=0) で |S|=4 のとき、S の決定方向数 = 3 ⟺ S はチャート平行四辺形 (dir(a,b)=dir(c,d) ∧ dir(a,c)=dir(b,d) ∧ dir(a,d)=dir(b,c))。このとき max_u(4)=q−2。証明: 同方向ペアは点を共有できないので方向分割は K₄ の辺の 1-因子分解であり、K₄ の完全マッチング {ab|cd, ac|bd, ad|bc} は 6 辺をちょうど分割する一意の分割。"
- "[CONJECTURED B] 平行四辺形を含まない regular (conic ∪ nucleus) external chart では max_u(t) = max(0, min(q+1, q+4−2t))、すなわち min 決定方向数 = 2t−3 (2 ≤ t ≤ q/2+2)。q=4・q=16 regular・q=16 monomial σ=8 の全部分集合列挙で全セル一致 [EXHAUSTIVE]。"
- "[PROVED D・K1442] 平行四辺形を含む構成は t=4 で max_u=q−2 (L1 で機械確定)。q=8 regular: 3 個、q=32 regular: 11 個、LS q=16: 8 個。予想 D「regular external の平行四辺形存在 ⟺ h=log₂q が奇数」は K1442 の分類定理で証明された (計数 (q+1)/3、型A 1 + 型B (q−2)/3)。q=32 は t=7,8 でも 2t−3 則から逸脱 (決定方向数 9, 11 < 11, 13) [EXHAUSTIVE t ≤ 8]。"
- "[EXHAUSTIVE] external max_u 表: q=4: 5,4,2,0,0,0 / q=8: 9,8,6,6,2,0… / q=16 regular・monomial8: 17,16,14,12,10,8,6,4,2,0… / LS: 17,16,14,14,10,8,6,4,2,0… / q=32 (t≤8): 33,32,30,30,26,24,24,22 / [K1442 追加] q=64 t=4: 60・q=128 t=4: 126=q−2。LS の external line は複数軌道で max_u 表が変化 (regular は不変)。"
relations:
- type: extends
  target: K1440
  note: K1440 残務「external chart (hinf=0) の一般式」への進展。K1440 の external 表 5 パートを再現・拡張 (W5 較正)。
- type: extends
  target: K1439
  note: 残務 (a) の external 側。K1439 の観測「q=16 hinf=0 で min(q+1,2(t₀+1−t)) が q=8 t=4 でずれ」を平行四辺形構造で特徴づけ (L1)。
- type: related
  target: K1437
  note: 同一の u(S) 定義と external chart 設定 (T2 の hinf=0 側)。
- type: resolved-by
  target: K1442
  note: 予想D は K1442 (型A/型B 分類定理・計数 (q+1)/3 ⟺ h 奇数) で証明・解決。残務は予想B (2t−3 則) の一般証明と LS 外部軌道分類に更新。
artifacts:
- path: research/experiments/ag2q-external-chart-maxu-conjecture-20261130/PROOF.md
  role: proof
  note: L1 証明・予想 B/B′/D・LS 軌道観察・限界・開発バグ開示
- path: research/experiments/ag2q-external-chart-maxu-conjecture-20261130/probe_k1441.js
  role: probe
  note: 決定的・乱数不使用。全列挙 (q ≤ 16) + q=32 t ≤ 8・平行四辺形 census・chartLine 出版
- path: research/experiments/ag2q-external-chart-maxu-conjecture-20261130/verify_k1441.py
  role: verifier
  note: 独立実装 (桁ごと多項式環 GF・別ジオメトリ・probe チャート固定)・16 checks ALL_OK
- path: research/experiments/ag2q-external-chart-maxu-conjecture-20261130/out/probe_k1441.json
  role: data
  note: 公式出力・2 走 byte 一致 (sha256 5d089b03…)
- path: research/experiments/ag2q-external-chart-maxu-conjecture-20261130/MANIFEST.md
  role: manifest
  note: 全 7 ファイルの sha256 表
- path: research/experiments/ag2q-external-chart-maxu-conjecture-20261130/fresh_run.sh
  role: reproduce
  note: FRESH-RUN OK・probe 約 3 秒 + verifier 約 8 秒
scope: B/B′ は未証明の予想 [CONJECTURED] (L1 と D は全称証明、D は K1442 による)。データは q=4,8,16 全数・q=32 は t ≤ 8 の全列挙 (t ≥ 9 および q ≥ 64 は未実施)。q=32 の t=7,8 全列挙は probe のみで独立検証器は t ≤ 6 全列挙 + t=7,8 witness 再検証 (開示)。LS の第 2 軌道の全表は未取得 (平行四辺形数 14 のみ記録)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
evidence: 宣言 a911d7fd (HEAD pin a7451bf3・事前登録表・事前実行の開示つき) → kit 3949602c (8 file fetch-back byte-exact) → 完了log + 本 item。probe 2 走・verifier 2 走 byte 一致・独立 verifier 16/16 ALL_OK・K1440 出版 external 表 5 パートの較正完全一致・宣言の事前登録表と実測の偏差ゼロ。予想D は K1442 (宣言 56e37a8e → kit 9fb312dd) で証明・本 item 更新。
---

# K1441: external chart の max_u(t) — 平行四辺形構造

## 主張

1. **L1 [PROVEN・全称]**: |S|=4 で決定方向数 3 ⟺ チャート平行四辺形。
   K₄ の辺の 1-因子分解の一意性による。max_u(4) = q−2 を与える。
   全 6 パートの全 4 部分集合で機械検証 (不一致 0)。
2. **予想 B [CONJECTURED]**: 平行四辺形を含まない regular external で
   max_u(t) = max(0, min(q+1, q+4−2t)) (min 決定方向数 = 2t−3)。
   q=4 (2⁶ sweep)・q=16 regular (2¹⁸)・q=16 monomial8 (2¹⁸) で全セル一致。
3. **予想 B′**: 平行四辺形を含む構成は t=4 で q−2 (q=8: 3 個・6、
   q=32: 11 個・30、LS: 8 個・14)。q=8 と LS は t ≥ 5 で 2t−3 則に復帰。
4. **予想 D [PROVED — K1442 で解決]**: regular external の平行四辺形存在
   ⟺ h 奇数。K1442 の分類定理 (型A + 型B ψ_c 軌道、計数 (q+1)/3) により
   全称証明された。計数値も決定: 型A 1 + 型B (q−2)/3。
5. **q=32 の追加逸脱 [EXHAUSTIVE t ≤ 8]**: min 決定方向数 =
   0,1,3,3,7,9,9,11 (t=1..8)。t=7 (9)・t=8 (11) は 2t−3 則 (11, 13) より
   小さい — 則は regular でも普遍でない。

## 観察 (有限・機械)

- **LS の external line は複数軌道**: 独立検証器が別 external line を選んだ
  とき平行四辺形数 8 → 14、max_u 表も変化。regular はどの external line でも
  同一表 (conic の external line 単一軌道と整合)。
- monomial σ=8 は regular と external でも全表一致。
- q=32 t=7 witness は原点・nucleus・conic 無限点を含む。
- [K1442 追加] max_u(4) の新セル: q=64 (h=6): 60、q=128 (h=7): 126=q−2。

## 残務

- 予想 B (2t−3 則) の一般証明。普遍下界 ⌈C(t,2)/⌊t/2⌋⌉ (t 偶で t−1)
  との差の理論化。K1442 により h 偶数 regular external の t=4 セルは
  平行四辺形不在が全称で確定し、則の前提が強化された。
- q=32 の t=7,8 追加詰め込みの構造 (アフィン部分空間類似構造?) と
  t ≥ 9 への延長。
- LS 第 2 軌道の全表取得と external line 軌道の一般分類
  (K1442 の型A/B 分類の LS・monomial への拡張を含む)。
