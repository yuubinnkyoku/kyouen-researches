# ag2q-evenchar-conic-cap-counting-charfree-20261129

K1429: AG(2,q) 円錐pencil cap 計数の偶数q拡張・標数自由化。
宣言 (publish-then-execute): `research/log/2026-11-29-ag2q-evenchar-conic-cap-counting-charfree-K1429-declaration.md`
(commit `d967484e`, HEAD pin `e4fe0242`)。内容・証明・バグ開示は `PROOF.md`。

## 構成

- `kit/` — 再現キット (Node.js + Python、実装共有なしの二系統)
  - `gf.js`: GF(2^h) log/exp 表 (moduli 0x7/0xB/0x13/0x25/0x43/0x83)
  - `conic_enum.js`: 正規化2次形式全走査による円錐census (char 2 勾配特異判定)
  - `census.js`: AG cap census (BigInt ペア直線マスク DFS)
  - `mult_check.js`: 3/4/5-cap 多重度の全数一様性検査
  - `normal_forms.js`: N_1/N_2 正規形 (e≠0 / f≠de) の全係数機械検査
  - `classify6.js`: t=6 スロット分類 (q=4 hyperoval census、q=8 全6-cap 三分岐+完全性)
  - `sample_q8.js`: [HEURISTIC] 非conic 6-cap 標本 (seed 42, n=10000)
  - `verify_k1429.py`: Python 独立検証器 (桁ごと多項式環 GF、零点数 q+1 + 二重直線排除、
    DFS なし直接計数) V1..V5
  - `check.js`: 事前登録値との全照合 (24 checks)
  - `fresh_run.sh`: 全ステップ実行 (`./fresh_run.sh` 約90秒)
- `out/` — `fresh_run.sh` 生成物 (byte 再現性検証済み、sha256 は `MANIFEST.json`)
- `DECLARATION.md` — 宣言のコピー
- `PROOF.md`, `README.md`, `MANIFEST.json`

## 再現

```bash
cd kit && ./fresh_run.sh        # 全出力を再生成し out/summary.json で PASS 判定
```

期待値 (事前登録): q=4 census [1,16,120,480,840,288,48]、
q=8 census [1,64,2016,37632,404544,2145024,4158336,1666560,584640,125440,12544]、
N(4)=[288,240,480]、N(8)=[12544,4032,16128]、N(16)=[460800,65280,522240]、
hyperoval(4)=168、6-cap三分岐(8) = 1,279,488 / 1,919,232 / 0 / 959,616 (全AG-maximal)。

規約: 有限計算と全称定理の区別は `PROOF.md` §6。11×11 関連は全時点 UNKNOWN。
