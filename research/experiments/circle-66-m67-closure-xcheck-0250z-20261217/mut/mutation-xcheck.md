# 変異テスト結果（0250z xcheck・外部追加 4 変異）

対象: K2555 kit `research/experiments/circle-66-m67-closure-0200z-20261217/scripts/n66_closure.js`
（blob e878724b6cdd941bce17d99ab408c4220a824510）のスクラッチコピー
4 種（kit 本体無接触）。kit 内蔵の mut 4 変異・mut66 3 変異と重複なし。
いずれも単行差分。

## MUT-A: boundK 分母 408 → 407

```diff
57c57
< function boundK(k, board, E) { return (BigInt(4 * (board - 1) * 408 - 239 * k) * 10n ** BigInt(E)) / 408n; }
---
> function boundK(k, board, E) { return (BigInt(4 * (board - 1) * 408 - 239 * k) * 10n ** BigInt(E)) / 407n; }
```

結果: **KILL**。run67on66 が totalCases 233（正 71）・closed 451,392
（正 49,656）・cyclic 0・closureProven true を出力。分母縮小で窓が広がり
t 構造・割当が増え、誤った閉包主張が生成される。検出感度確認。

## MUT-B: 閉包チェックから TY 除去

```diff
361c361
<       if (sx === TX && sy === TY) {
---
>       if (sx === TX) {
```

結果: **KILL**。run67on66 が異常終了:

```
Error: closed set does not close
    at dfs (engine-B.js:407:5)
```

y 成分を無視する閉包判定が、後段の多角形構築（Σv=0 厳密チェック）で
捕捉される。多段防御の確認。

## MUT-C: cyclicFast M30 符号反転

```diff
126c126
<   const M30 = y1 * q2 - q1 * y2;
---
>   const M30 = -(y1 * q2 - q1 * y2);
```

結果: **KILL**。controls モードで陽性対照が FAIL:

```
 FAIL POS-N4M8 {"closed":1,"cyclic":0}
```

（期待 cyclic=1、実際 0。その後 polygonFrom で undefined chords により
異常終了するが、FAIL 判定自体は記録済み。）円循環検査の反転を
陽性対照が即捕捉。controls 電池の有効性確認。

## MUT-D: 窓 +1（PLO12[67]−1n）

```diff
451c451
<     const w = B66[k] - PLO12[67];
---
>     const w = B66[k] - PLO12[67] - 1n;
```

結果: **BENIGN**。71 ケース・closed 49,656・cyclic 0 不変。
機序: t 構造の cost は整数 flo12 値なので、窓を +1 広げても
cost が「窓+1 ちょうど」に落ちる構造のみが追加候補になるが、
そのような構造は存在しない（次に達成可能な cost は窓+1 を超える）。
kit 内蔵 mut66 の EXTRACOST +1 BENIGN と同型機序。BENIGN は
検査系の欠陥ではなく、変異が証明面外であることを機序特定付きで
示すもの。

## まとめ

4 変異中 3 KILL / 1 BENIGN（機序特定済み）。K2555 エンジンの
閉包・円循環・対照電池は、著者の kit 内蔵変異とは独立の
外部変異に対しても感度を維持する。
