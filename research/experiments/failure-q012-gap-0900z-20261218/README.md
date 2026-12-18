# failure-q012-gap-0900z-20261218 — q0 ∈ {1,2} の未探索領域: failure センサスと新定理

## 発見の要約

既存の failure センサス（strict_two_hunt / sqhunt、K2573/K2615、m² ≤ 4e7 ルート表）は
**q0 odd ≥ 3 のみ**を列挙しており、**q0 ∈ {1,2} は一度も探索されていなかった**
（strict_two_hunt.js の Q0S ハードコード 3..33、sqhunt 3..99。0945z README にも q0∈{1,2} の根拠記載なし）。
この領域ギャップを埋めたところ:

1. **M = 25（q0=1, w0=(0,0), m=5, サイズ12・偶数）は failure**（W = D = 8, ncut5 = 9, ndiagMin = 8）。
   witness 窓 = 弦対 (±4,3) + 鏡映対 (±3,4) + 上軸点 (0,5) のちょうど5点。
   **公表最小 failure（従来の最小は 42025）**。独立ブルートフォース C(12,5) で確認済み。
2. **偶数サイズ failure は実在する**（「偶数サイズ不在」予想の全称形は偽）。
   ただし K2615 C2 の証明ギャップそのものが原因: 「偶数サイズ ⟹ 軸点なし（ε=0）」は
   q0 ∈ {1,2} では偽（下記補題A）。q0 odd ≥ 3 の旧ドメインでは C2 の結論は不変。
3. **全センサス (0, 4×10⁷] × q0 ∈ {1,2} × 全 type**: クラス 13,948,423（q0=1: 7,586,775 /
   q0=2: 6,361,648）、**failure 1,245 件**（q0=1: 1,115 type a、q0=2: 130 type c/d 対）、
   witness-window criterion（K2615）との不一致 **0**（全クラスで判定一致）。
4. **全 1,245 failure が平方 M**（非平方 M の failure 0 件）。「failure ⟹ 平方 M」観測は
   q0∈{1,2} でも成立。真の内容は **ε=1 予想**（下記）に精密化される。
5. **サイズ12族定理（全称・手証明 + 全数機械検証）**: m = rest·p（p ≡ 1 mod 4 素数・指数1、
   rest = 2^a·(3mod4 素数)）のとき W(X_m) = min(2B, m+A)（A = rest·a, B = rest·b,
   (a,b) は p² のピタゴラス対）で、**failure ⟺ p + a ≥ 2b ⟺ 2v ≤ u ≤ 3v**
   （p = u²+v², π = u+iv, u > v > 0）。m² ≤ 4×10⁷ の全 2,896 族員で両方向 0 不一致。
6. **T-代数定理（r-交代の q0=1 での全称証明）**: 変換 T(x,y) = (x−y, x+y) について
   2m² のクラスは T(Y_m) と一致し W = D(Y_m), D = 2W(Y_m)、4m² のクラスは 2Y_m で
   W,D とも2倍。よって **m² failure ⟹ 2m² は決して failure でない ⟹ 4m² は failure**
   （q0=1・全称）。センサスでも 560/560（4M 側）・790/790（2M 側）・違反 0。
7. **サイズ20族（m = p²）の完全列挙 p ≤ 3000**: 全 211 素数を C(20,5) 総当たりで判定、
   failure 63 件（M は m² ≤ 8.8×10⁶² ≈ 7.8×10¹³ まで、センサス域を大きく超える）。
   すべて同一 witness 窓構造（下記）。**完全な failure 条件（(u,v) の不等式系）は open**。
   63 件中 4 件（M ≤ 7.4×10⁹）は Python 独立再計算で確認済み。
8. **ε=1 予想（「平方 M」予想の精密化）**: failure ⟹ witness 窓が上軸点を含む。
   これ ⟹ M = m²（軸点 (0,m) が円上 ⟹ M 平方）。根拠: センサス 1,245/1,245、
   K2615 の 948 witness レコード、サイズ20族 63/63。**予想として明記**（証明未遂）。

## 主要データ

- failure サイズ分布: q0=1 {12: 963, 20: 4, 36: 137, 60: 10, 84: 1}、
  q0=2 {10: 4, 18: 100, 30: 22, 50: 2, 54: 2}。
- 最小 failure: M=25。次いで 100（m=10）, 225（m=15）, 400（m=20）, 841（m=29）, 900（m=30）…
  （いずれもサイズ12族: 963 件全体がサイズ12族定理と完全一致）。
- q0=2 の failure は全て M ≡ 1 (mod 4)・m 奇数の半円 coset（type c: w0=(0,1) / type d: w0=(1,0)）。
  M ≡ 2 (mod 4) の全クラス（type a, w0=(1,1)）からは failure 0 件。
- q0=2 最小 failure: M = 7225（m = 85 = 5·17, サイズ18）。
- サイズ84の failure（M = 21,390,625 = 4625², m = 5³·37）: witness 窓は
  {(0,4625), (±136,4623), (±215,4620)} — 軸直近点（Gauss 積 (2−i)⁴(6+i)² などで
  引数がほぼ打ち消し合う点）が failure の機構。Diophantine 近似との関連は未開拓。

## 検証（有限機械結果であり全称定理の一部ではない）

- **Part A（全 failure 独立再検証）**: Python 独立実装（crosscheck.py: クラス点再構成は
  math.isqrt 直接探索、W/D は C(n,5) 総当たり n ≤ 40 / 候補走査 n > 40）で
  **1,245/1,245 レコードを再計算、不一致 0**（サイズ・W・D・failure 述語・witness 窓構造
  chord2+axis1+pairs2+ちょうど5点）。うち n > 40 の 15 レコード（サイズ50/54/60/84）は
  さらに完全 C(n,5) 総当たり（Python 14 件 + JS 1 件 fullbrute84.js）で一致。
- **Part B（サブレンジ全列挙照合）**: (0,10⁵]（40,834 クラス・61 failure）と
  (1.9×10⁶, 2×10⁶]（36,613 クラス・9 failure）を Python で全再列挙。
  クラス数・failure 集合とも完全一致（偽陽性・偽陰性 0）。
- **witness criterion 一致**: 全 13,948,423 クラスで criterion === (ncut5 === ndiagMin+1)、
  不一致 0（チャンク別 mismatches フィールド）。
- **決定性**: (0,10⁵] を2回実行、elapsedMs タイムスタンプ以外 byte-identical。
- **変異電池**: witness 窓の「≥5点」を「≥4点」に緩和 → critTrue 61 → 19,610
  （不一致 19,549）で即検出。
- **サイズ12族**: family12_check.js が m² ≤ 4×10⁷ の全族員 2,896 件で
  W = min(2B, m+A)・failure ⟺ p+a ≥ 2b ⟺ 2v ≤ u ≤ 3v・対角パートナー構造
  （B = t1, t2 = A, (A,B) = rest·(a,b)）を検証、不一致 0。
- **サイズ20族**: family20_check.js が p ≤ 3000 の全 211 素数（p ≡ 1 mod 4）を
  C(20,5) 総当たりで判定。fam20fit.js は 16 候補窓リストでの W/D 公式適合を試みたが
  **非 failure 側の W 最小窓を取り逃す（59/80 不一致）→ 完全条件は open と記録**
  （fam20fit.js はそのネガティブ結果の記録として同梱）。

## 実行方法

```bash
MMIN=0 MMAX=1000000 node scripts/q012_hunt.js          # センサス（1チャンク）
bash scripts/driver4e7.sh                               # (2e6,4e7] を 1e6 幅で順次
SMAX=40000000 node scripts/family12_check.js            # サイズ12族の全数検証
PMAX=3000 node scripts/family20_check.js                # サイズ20族の完全列挙
python3 scripts/crosscheck.py partA outputs/outputs-q012-0-1000000.json   # Part A
MX=21390625 node scripts/fullbrute84.js                # サイズ84の完全 C(84,5)
```

## 制限・開示

- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py / build.py は未実施
  （repo checkout を伴わない push のため、慣例により開示）。
- センサスは有限（(0,4×10⁷]）。全称主張はサイズ12族定理・T-代数定理・補題Aのみ
  （手証明あり、proof.md）。ε=1 予想・サイズ20族の完全条件は予想/open として明記。
- 実行環境: scheduled task（ユーザー PC には到達不可）。Node v22 / Python 3.12。
- M = 25 の検証: verify_m25.js（m=25/13/10 の独立ブルートフォース、全 PASS）。

## ファイル

- `proof.md` — 補題A（両軸点補題）・C2 領域境界・ε=1 機構・サイズ12族定理・
  T-代数定理・サイズ20族観測の手証明とエピステミック状態。
- `scripts/` — 上記全スクリプト。
- `outputs/` — チャンク別センサス JSON 39 件（(0,1e6] + (1e6,4e7] の 1e6 幅 38 チャンク）、
  summary-q012-0-40000000.json（全 1,245 failure の一覧と集計）、
  outputs-family12-{1e6,4e7}.json、outputs-family20-pmax3000.json。
- `MANIFEST-sha256` — outputs+scripts の SHA-256。
