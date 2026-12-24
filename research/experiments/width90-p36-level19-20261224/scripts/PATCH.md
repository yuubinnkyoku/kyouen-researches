# width_sweep_L.mjs bufs 確保バグの最小パッチ（差分開示）

## 現象

`node width_sweep_L.mjs 90 1000000000 240 19`（元版・sha256 88e198c7…）が
マスク 162 で次の例外で停止した:

```
TypeError: Cannot set properties of undefined (setting '0')
    at dfs (width_sweep_L.mjs:93:81)
```

## 原因

L=19 の DFS は深さ 0..18 で `bufs[depth+1]`（最大 `bufs[19]`）に intersection を
書き込むが、元版の確保は `for (let d = 0; d <= 18; d++)`（bufs[0..18]）に固定。
深さ 18 到達枝（18 行の REST6 生存候補が 19 行目を試行する状態）が現れると
`nxt[k] = v` が undefined に書き込んでクラッシュする。
L ≤ 18 では `bufs[depth+1]` の最大は bufs[18] のため問題なし。

## パッチ（1 行）

```
75c75
< for (let d = 0; d <= 18; d++) bufs.push(new Uint32Array(TOTW));
---
> for (let d = 0; d <= L_ARG; d++) bufs.push(new Uint32Array(TOTW));
```

- パッチ版 sha256: 982157bf0195aebf92675de3f78bcadf43ee2e4808f048f9dde7d1983b81a3b3

## 影響範囲

- バグは「深さ 18 到達枝があればクラッシュ」であり、見逃し（silent miss）は生まない。
- w=87/88/89 の L=19 出版結果（無クラッシュ完走・leaves=0）は、深さ 18 到達枝が
  一度も現れなかったことの機械証明としてそのまま有効（まして 19 行生残は不存在）。
- L=18 以下の全出版結果（w=69..87）は無影響（bufs[18] までしか使わない）。
- w=90 ではマスク 162 にキャンペーン初の深さ 18 到達枝が存在したが、
  パッチ版の完走で 19 行葉は不存在（leaves=0・全滅）と確定した。
