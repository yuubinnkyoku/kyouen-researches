# 2026-12-22 結晶的 Weyl 群の rationality 拡張: W(F4), W(B5,B6,D5,D6) (新ゴール round 61)

前ラウンド: `research/log/2026-12-22-cubic-gcd-dependence-probe.md` (K3009)。
K3009 の criterion (rationality) をより大きな Weyl 群に適用した。

## やったこと

- **`crystallographic_rationality.py`** (新規, 実行 4.2 s):
  - W(F4): 48 根 (R^4, Fraction) のルート系から BFS で 1152 元生成。
  - W(B5), W(B6), W(D5), W(D6): 符号付き置換 (3840, 46080, 1920, 23040)。
  - 共役類は生成元による共役の union-find で全数計算; 位数は power、rationality は
    gcd(m,|g|)=1 の全 m で g^m ~ g をチェック。
  - W(H3) ≅ A5×C2 (A5 非 rational → 非 rational, 計算不要); W(E6) は K3003; E7/E8/H4 は None。
  - output/crystallographic_rationality.json (checks 8 個 all True)。
- **K3010** 追加。K3009/K3008 に追記。
- 独立検証 subagent を試行 (PI_AI_ERROR が多いため任意)。

## 結果

- W(F4): 1152 元, 25 類, **rational**; W(B5): 36 類; W(B6): 65 類; W(D5): 18 類; W(D6): 37 類 — すべて rational。
- W(H3): 非 rational。W(E7), W(E8), W(H4) は未判定。
- **予想**: 結晶的 Weyl 群はすべて rational。非結晶的 H2=D5, H3 は非 rational。
- class 数整合: W(B6) 65 = Σ p(k)p(6−k) ✓。

## 検証

- ゲート GCDRAT/* 2 個、テスト CrystallographicRationalityTests 2 個、全ゲート再実行。
- 独立検証 subagent 結果はログ参照。

## ファイル

- 新規: `crystallographic_rationality.py`, `output/crystallographic_rationality.json`, `output/crystallographic_rationality.log`
- 更新: `run.py`, `test_sixer.py`, K3008, K3009
- 知識: `K3010`
