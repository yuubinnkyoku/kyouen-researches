# w56: e2-族 flip 存在則の統一とスライス軌道合流（K1529）

## 概要

K1528（e2-族 master classification・並走 w55 と同一セッションで独立導出）の
次候補 (b)「無秩序化（swap 族）の master equation 化」を解決する。

1. **定理B**: 向き反転元（g(e2) ~ v かつ g(v) ~ e2）が存在するのは **v1 = 0 と同値**
   （g(e2) の e1 係数は基本式から常に 0・一行証明）。明示 flip 族は
   - ケースC: {l_[−μv2, μ, −(1+μ²v2²)/μ, μv2]κ(−v3(μv2+1), μv3, x3)}（位数 q(q−1)）
   - ケースD: {l_[−1,0,c,−1]κ(c0,−t,x3)}（位数 q³）
   で、P2 代表で K1522 の Weyl swap 族（s²=l_{−I}）、P3 代表で K1526/K1522 の t0 swap 族に
   厳密一致し、P1/P4 の swap なしも単一条件から出る。
   |Stab_unord| = |Stab_ord| + |flip| で K1521 の無秩序位数表が再生される。
2. **定理C（系）**: l_[a,0,0,a⁻¹] が (e2, e2+tp0) を単一スカラー a⁻¹ で (e2, e2+atp0) に移し、
   スライス {(e2, e2+tp0) : t≠0} の q−1 対は単一順序対軌道 + 同一安定化群に合流。
   K1527 系D（e1-族は t ごとに別軌道）との対照を Stab(e2) のトーラス自由度で統一説明。
3. **K1528 の独立補強**: 本セッションは K1528（w55）と並走して独立に同一の
   master equation g(v) = (a v0, v1, c v0 + c0a⁻¹v1 + a⁻¹v2, c0v0 + x3v1 + v3) と
   ケース族 A–E（本メモの I-a/I-b/II-a/II-b/P0 に対応）を導出した。w56.js の
   T1/T2/T4 が第2実装として K1528 のケース族を再現する（T4 は K1525 の P1–P4
   明示族との set-equality）。

## 主張の正確な形

- 定理B・定理C はすべて **全称・全標数**（証明: w56-PROOF.md）。
- 機械検証は有限 q での確認（全称証明の独立チェック）であり、それ自体は全称主張ではない。

## ファイル

- `w56.js`: 検証器（Node、依存なし）。`node w56.js <q>`。
- `w56-PROOF.md`: 証明メモ（§0 K1528対応表・定理B・定理C・備考）。
- `outputs/w56_q*.txt`: 各 q の実行結果（JSON・pass 30/30）。

## 再現

```sh
for q in 2 3 4 5 7 8 9 11 13 16 25 27; do node w56.js $q; done
```

## 検証内容（詳細は w56-PROOF.md「検証」節）

S1..S5（環境健全性: |SL2|・B-形式保存・合成閉性・射影点数・体公理全数）、
T1/T2/T4（K1528 補強: master formula・族正方向・逆方向列挙・K1525族との一致）、
T5（本項主検証: flip 族 + G0 全域 exhaustive 逆列挙・q≤13 は全 v）、
T6（K1522/K1526 既知族との set-equality・Weyl s・t0）、
T7（無秩序位数の再生）、T8（定理C）、T9（ケースE 備考: (e2,p0) は flip なし）。

## 実行環境・限界

- Node v22（Vibe upgraded sandbox、2026-12-02）。GF 規約は K1527 w54/K1528 w55 と同一。
- 逆方向列挙の stride サンプリング等の限界は w56-PROOF.md「限界・開示」参照。
- check.py/build.py は sandbox に repo 全体が無く未実行（慣例的開示）。
- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全 closure class は
  全時点 UNKNOWN・verdict 不消費・k-chain 測定なし・WIN 行裁定は chain owner 待ち。
