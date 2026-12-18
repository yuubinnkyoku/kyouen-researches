# gap-8 予想の反例キット（族A Pell パラメータ化・1815z）

fast lane 2026-12-18 1815z セッション。gap-8 予想
（K2623: $W \equiv 2 \pmod 4 \Rightarrow D \ge W + 8$）を 3 つの決定的反例で解決（偽）。

## 主張表

| # | 主張 | 種別 | 検証 |
|---|---|---|---|
| 1 | $m = 7125677, 114432865, 14074311985$ は $W \equiv 2 \bmod 4$・$D = W+4$・gap $= 4$（gap-8 反例） | 機械・決定的・有限 | 2 実装（WDfast・枝刈り全列挙）×2 言語（Node.js・Python）+ rung 3 方法 |
| 2 | case D の w2 脅威は族A（$b \equiv H \bmod 8$）に帰着し、Pell 面 $m^2 = (4k^2+1)(w^2+4)$ 上にある（FA1–FA3） | 全称・手証明・初等 | proof.md §2 |
| 3 | w2 族A クラスが脅威 ⟺ $W = 2w$（このとき gap $\le 4$）（FA4） | 全称・手証明・初等 | proof.md §2 |
| 4 | 族A $k \le 3000$, $m \le 10^{12}$ の完全センサス: 64 クラス、反例はちょうど 3、他の w2 は gap $\ge 224$ | 機械・決定的・有限 | famAcensus.js → famA-census-wd.jsonl |
| 5 | S0 隣接シングル脅威は負 Pell $u^2 - 13n^2 = -1$ に全称帰着（S0A） | 全称・手証明・初等 | proof.md §4 |
| 6 | S0 隣接族の最初の 4 解（$m \le 1.5 \times 10^{11}$）は脅威 0（kill・$W \equiv 0 \bmod 4$） | 機械・決定的・有限 | s0scan.js → s0-channel-scan.jsonl |
| 7 | 修正予想「$W \equiv 2 \bmod 4 \Rightarrow D \ge W + 4$」 | 予想（open） | 10⁶ センサス・本キットと整合 |

## 再現

Node.js v22 と Python 3.12 が必要（外部パッケージ不要）。scripts/ から実行:

```
node explore.js            # 校正: 既知クラスの W/D と公表値照合 → validate.json
node explore2.js famA 3000 1000000000000   # 族A Pell 列挙 → famA_classes/results.json
node cand.js cands         # N_beyond=1 候補の厳密 W/D → stdout
node famAcensus.js         # 64 クラス完全 W/D センサス → famA-census-wd.jsonl
node verify.js ce 7125677 101785            # 枝刈り全列挙で反例検証
node verify.js ce 114432865 3010349
node verify.js ce 14074311985 370248451
node verify.js bigreps 7125677              # BigInt ガウス再実装との rung 照合
node verify.js scan 7125677                 # 直接 x-scan との rung 照合
node verify.js crosscheck                   # WDfast vs WDbrute（n<=60 全一致）
node s0scan.js                             # S0 負 Pell 族スキャン
python3 verify_ce.py                       # Python 独立検証（3 反例）
```

決定性: すべてのスクリプトは決定的（乱数・時刻依存なし）。
famAcensus.js は出版済み famA-census-wd.jsonl とバイト一致で再現確認済み。
scripts 内の相対パスは `__dirname`/`__file__` 基準。

## ファイル

- `proof.md` — 手証明メモ（FA1–FA4・S0A・反例の明示・検証プロトコル・open）
- `scripts/` — Node.js 7 本 + Python 1 本（探索・検証・センサス）
- `outputs/` — 16 点（列挙・センサス・検証結果の全記録）
- `MANIFEST-sha256.txt` — 各ファイルの sha256（自己エントリなし）

## エピステミック状態

- 反例は有限・決定的列挙（族A $k \le 3000$, $m \le 10^{12}$）に基づく。
  範囲外の反例の非存在は主張しない（むしろ $k = 19$ の Pell 列の構造から
  追加反例の存在が示唆される。open item (a)）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
- 実行環境は scheduled task（PC 非到達）。
