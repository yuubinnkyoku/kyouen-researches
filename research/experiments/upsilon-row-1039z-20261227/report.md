# UPSILON-ROW LAW (kit 1039z-20261227): 行 t-4 of ones=1 has-1 族

## 法則 (machine-verified, status: conjectured)

Z を 1 をちょうど1個含む has-1 マルチセット (ones=1)、和 t、n=|Z|>=3、
m2' = Z の 2 以上の最小トークン、z = t-4 とする。T-CSUM 完全性境界
Rm = t+z+n-2 (cf. K1312/K3513) の範囲で:

- **row_{t-4}(Z) は row_{t-4}(t-1,1) と、偶数ブロック B = {偶数R : p(t+m2') <= R <= t+z} の外側で完全一致** (p(k)=k以下最大偶数)。
- ブロック内では **Z = t%2、(t-1,1) = (t+1)%2** (背景値の反転)。奇数点は全て一致。

**唯一の例外**: Z=(2,2,2,1), t=7。ブロック {8,10} は法則通りだが、
追加でちょうど1点 R = t+z+1 = 11 で Z=2, (t-1,1)=1 が逸脱。
t=6..25 の範囲で他に例外なし。

## m=2 EDGE-BLOCK 証明ルートとの接続 (K3532 GAP-1)

K3532 の局所化補題で、m=2 の 1-free X の min-(m-1)=min-1 子は
「X の 2 をちょうど1個 1 に減らした族」= 常に ones=1 の has-1 族。
よって **本法則は GAP-1 (行t-4 = (m-1)子の行) の求める入力そのもの**:
has-1 行 t-4 が 2トークン参照族 (t-1,1) で明示できた。
残る GAP は行 z0-2 (= C子) のみ。

## 検証 (全て bad=0)

| Battery | 範囲 | 族数 | 結果 |
|---|---|---|---|
| S1 census | t=6..16 全 ones=1 has-1 (maxLen 9) | 171 | bad 0 (例外 (2,2,2,1)@t7 は whitelisted、S5で負荷確認) |
| S2 spots | t=17..25 (maxLen 11/12、子プロセス分離) | 1,397 | bad 0 |
| S3 TAMPER | t=6..14、S+2 / E+2 / 値swap / S-2 | 96×4 | flagged 87/58/87/96 (全て強検出) |
| S4 例外詳細 | (2,2,2,1)@t=7 | 1 | diffs ちょうど {8,10,11}、追加点は R=11 (2 vs 1) のみ |
| S5 whitelist 負荷 | 例外族の検出 | 1 | whitelist除去で flag=1 (load-bearing) |
| S6 js-rows | t=6..12 全族+Y1 行 dump | 58行 | Python交差 1,062点 bad 0 |

- 合計 **1,568 族、逸脱 0** (例外1族は追加1点のみで法則ブロック自体は適合)。
- 決定性: verify.js 2回実行 byte-identical、xcheck.py 2回実行 byte-identical。
- xcheck.py (独立Python実装): エンジン交差 1,062点 bad 0、census 171族 bad 0、
  spots t=17..20 314族 bad 0 (JS audit の計数 55/66/88/105 と完全一致)、tamper 4種強検出。

## 位置づけ

- K3523 (行 t-3) のさらに深い行。行 t-4 は「(t-1,1) 参照族 + 偶数遠方ブロック」で
  完全明示でき、ブロック開始 S=p(t+m2') が m2' で決まる点は K3516 START RULE
  (行 s-3、開始が最小非1トークンで決まる) と平行的構造。
- K3513/K3519 の (t-1,1) 2トークン行の既知の明示形と組み合わせると、
  ones=1 has-1 族の行 t-4 は完全に機械明示可能になる。
- 逸脱がちょうど t+z で終わることは T-CSUM 境界 t+z+n-2 の内側で検証済み
  (n>=4 の族ではブロック終点 t+z < Rm であり、境界以遠の情報は本キットの範囲外)。

## ファイル

- `verify.js` — 主検証器 (fail-closed、決定的、S2は子プロセス分離)
- `xcheck.py` — 独立Python再実装による交差検証
- `output/audit.json` — S1..S6 の全バッテリ結果
- `output/js-rows.json` — エンジン行 dump (Python交差用)
- `output/verify.stdout.txt`, `output/xcheck.txt` — 実行ログ
- `MANIFEST-sha256` — 全ファイルの sha256

engine.js は K3513 出版ピン (sha256 865b2f71..., git blob 563e361f...) と同一。
