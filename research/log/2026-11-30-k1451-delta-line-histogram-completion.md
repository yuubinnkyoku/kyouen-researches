# K1451 完了: 対角線 δ(S) の直線別ヒストグラム・補題V・par2 全単射・N3 クラス一様性

日付: 2026-11-30 / kit: research/experiments/ag2q-delta-line-histogram-20261130/
宣言行との偏差: **ゼロ**（事前登録した全主張がそのまま成立）。

## 結果

1. **par2 δ-公式・全単射 [PROVEN・全称]**:
   δ(P(s),P(t),INF,N)=(1, s+t, s²+st+t²)。h 奇数で external 全 C(q,2) 本、
   h 偶数で chords 全 C(q,2) 本への全単射（D2/D3・verify V2/V4）。
   K1442 の external N3 の実体の一つが par2（各直線 1 個）と
   par3+N（各 (q−2)/3 個）に分解された。
2. **補題V [EXHAUSTIVE q≤64・par2 は手証明]**:
   全 4-subset（q=2..64 総数 ΣC(q+2,4)）で S∩δ(S)=∅（D1・verify V1）。
   par3/par4 の全称証明は残務 (a)。
3. **カテゴリ別像と 1 直線あたり閉形式 [EXHAUSTIVE q≤64]**:
   par3+N → external [h奇] / chords∪INFlines [h偶]；
   par3+INF → tangent family∖{Z=0} 各 (q−1)(q−2)/6；
   par4 → tangent family 全体、非 Z=0 各 (q−1)(q−2)(q−4)/24・
   Z=0 は q(q−1)(q−2)/24（D4/D5・verify V4）。q≤4 の縮退
   （q=4 では par4 の δ が常に Z=0 等）を明示的に検証。
4. **クラス別総計一様性 [EXHAUSTIVE q≤64]**:
   δ-count=N3 が external 全 C(q,2) 本で (q+1)/3 [h奇]/0 [h偶]、
   tangent family 全 q+1 本（Z=0 含む）で各 q(q−1)(q−2)/24、
   その他 secant で (q−1)/3 [h偶]/0 [h奇]（D6・verify V3）。
   総和=C(q+2,4) 恒等式（D7・verify V5）。
   - **K1450 観察E を q≤16 から q≤64 に拡大**（external 側）。
   - **K1449 tangent チャート N3 が Z=0 以外の N 通過 secant にも
     一様に広がる**ことを初めて定量的に確認。
   - chords+INFlines の (q−1)/3 [h偶] は新値。

## 検証

- probe_delta.py: **66/66 PASS**・2 走 byte 同一
  （out/probe_delta.json sha256 `402d17e8…`・乱数不使用）。
- verify_delta.py（独立実装: 逆既約多項式・原始元探索 log 表）:
  **25/25 ALL_OK**・2 走 byte 同一（out/verify_delta.json
  sha256 `275b104f…`）。
- 開発バグ 4 件は PROOF.md §7 に開示（いずれも出版前に検出・修正）。

## 残務（次候補）

- (a) 補題V の par3/par4 カテゴリの全称証明
  （GF(2)[a,b,d,e] 多項式恒等式の係数比較が有望）。
- (b) par3/par4 の δ の対称関数表示（閉形式 (q−1)(q−2)/6 等の導出）。
- (c) N3 クラス一様性の軌道論的証明（Stab(H) の直線軌道構造）。
  観察E（K1450）の全称化に直結。
- (d) LS・monomial hyperoval への拡張。
- (e) ≥5 点部分集合への拡張。

## 標準 11×11 に関する規約

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費。nodes/wall は
bookkeeping。本成果は有限幾何 bookkeeping のみ。
