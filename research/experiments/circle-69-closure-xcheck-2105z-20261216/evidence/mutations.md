# 変異検査記録（2105z kit・3/3 検出）

対象: `scripts/n69_closure.py` の scratch copy（出版 kit 無接触）。各変異で
フル実行（4 チェック）を走らせ、FAIL の出現をもって検出とする。
clean 版は 4 チェック全 PASS（allPass=True・rc=0）。

## MUT-A: 予算分母 408 → 407（CHOP 定数の緩和）

```
- def budget_num(n_board, k): return 4*(n_board-1)*408 - 239*k
+ def budget_num(n_board, k): return 4*(n_board-1)*407 - 239*k
```

結果: **FAIL N69-CONSTS**（予算 pin 不一致）→ **FAIL N69-DECOMPOSE**
（k=4 サブケース 3→2・u2 のラベル消失〔d2 が窓外へ〕）→ **FAIL N69-CONTROLS**
→ N69-CLOSURE の計数全壊（k4 t1: enumerated 1,920,600 → 131,728・
k3 t1: 19,062,520 → 1,372,248）。allPass=False。**検出**。

## MUT-B: 円循環検査の破壊（circum_int を常に True）

```
-         if (p[0]*p[0] + p[1]*p[1]) * det + Dn*p[0] + En*p[1] != 0:
-             return False
+         if (p[0]*p[0] + p[1]*p[1]) * det + Dn*p[0] + En*p[1] != 0:
+             return True
```

結果: **FAIL N69-CONTROLS** — C3 陽性対照が即座に検出（摂動八角形 (5,2) が
「円循環」として受理: "perturbed accepted"）。さらに N69-CLOSURE で
k4 t1 に 3,496 個の偽円循環候補が発生し assert 即 FAIL。allPass=False。**検出**
（円循環検査の欠陥は陽性対照と閉計数の二段で捕捉される）。

## MUT-C: 窓幅 pin の 1 文字破壊（k=4 窓 +1）

```
- assert w == {4: 1955754145597, 3: 2541538459322, 2: 3127322773048}, w
+ assert w == {4: 1955754145598, 3: 2541538459322, 2: 3127322773048}, w
```

結果: **FAIL N69-CONSTS**（実測 {2: …3048, 3: …9322, 4: …5597} に対する
pin 不一致）。以降のチェック・列挙は clean 版と同一挙動（境界値は再計算される
ため）だが、定数層の pin が先に FAIL。allPass=False。**検出**。

## まとめ

| 変異 | 対象層 | 検出箇所 |
|---|---|---|
| MUT-A | 予算定数（CHOP） | N69-CONSTS・N69-DECOMPOSE・計数全壊 |
| MUT-B | 円循環検査（構造補題の実装） | N69-CONTROLS（陽性対照）・N69-CLOSURE |
| MUT-C | 窓幅 pin | N69-CONSTS |

kill 3/3・誤検知なし（clean 版 3 回実行すべて allPass=True）。
