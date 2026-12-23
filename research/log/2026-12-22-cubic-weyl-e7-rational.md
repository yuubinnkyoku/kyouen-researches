# 2026-12-22 W(E7), W(B7), W(D7) は rational (新ゴール round 63)

前ラウンド: `research/log/2026-12-22-cubic-h4-non-rational.md` (K3011)。
残っていた W(E7) の rationality を計算した。

## やったこと

- **`weyl_e7_rationality.py`** (新規, 81.6 s):
  - E7 根 126 個 (E8 根の e7+e8 直交補)。
  - 乱択 7 反射 (seed 1) で BFS。126 点置換を bytes にして `q.translate(p+tail)` 合成
    → 2,903,040 元を 14 s で全数列挙。
  - 生成元共役の union-find → 60 類, 指数 30, 位数集合。
  - 60 類代表について gcd(m,|a|)=1 の全 m で a^m の類を検査 → **W(E7) rational**。
  - W(B7) (645120, 110 類), W(D7) (322560, 55 類) も同様に rational。
  - W(E8) は None (未判定)。
  - output/weyl_e7_rationality.json (checks 9 個 all True)。
- **K3012** 追加。K3008/K3009/K3010/K3011 に追記。

## 結果

- W(E7): 2,903,040 元, 60 類, 指数 30, **rational**。
- W(B7): 645,120 元, 110 類, rational; W(D7): 322,560 元, 55 類, rational。
- 結晶的 Weyl 群で未判定は **W(E8)** のみ。非結晶的 H2,H3,H4 は非 rational。

## 検証

- ゲート E7RAT/* 2 個、テスト WeylE7RationalityTests 2 個、全ゲート再実行。
- 整合: 60 類, 指数 30 (=Coxeter 数), B7 110 類, D7 55 類。
- subagent は起動せず (直前の PI_AI_ERROR 連続のため)。

## ファイル

- 新規: `weyl_e7_rationality.py`, `output/weyl_e7_rationality.json`, `output/weyl_e7_rationality.log`
- 更新: `run.py`, `test_sixer.py`, K3008, K3009, K3010, K3011
- 知識: `K3012`
