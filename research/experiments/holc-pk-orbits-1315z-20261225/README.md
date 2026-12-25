# holc-pk-orbits-1315z-20261225

K3262-holc-pk-orbits の検証キット。Hol(C_{p^k})（p 奇）の R 上共役軌道の完全決定（k 個の軌道・im μ_j = 1 + p^j Z・ratio = 類数 = p^{k-1}）、Hol(C_{2^k}) の決定（k-1 軌道）、CRT による全 N への拡張、#orbits >= 3 の初例（K3260 open #3 の Hol(C_N) 族内での解決・最小例 Hol(C_27)）。

## 構成

- `scripts/holc_pk_orbits_verify.py` — 検証器（stdlib のみ・決定的・約 6.5 秒・5 checks）。
- `outputs/holc_pk_orbits_verify.json` — 機械可読結果（63 N 値の完全センサス）。
- `outputs/holc_pk_orbits_verify.log` — 人間可読ログ（末尾行 ALL PASS）。

## 内容

1. census: N = 2..60 ∪ {63, 64, 72, 81} の完全センサス（THM-COUNT 整合）。
2. cor_pk: COR-PK アンカー (p,k) = (3,2), (5,2), (7,2), (3,3), (3,4) と COR-PK2 の 2^k（k = 2..6）: #full・|R|・軌道数・サイズ・im μ 集合まで完全一致。
3. cor_crt: 63 ケース全てで素冪成分の積予言一致。
4. orbit3: N = 27（3 軌道・最小例）・N = 81（4 軌道）・センサス内 #orbits >= 3 の一覧 {16, 27, 32, 48, 54, 64, 72, 81}。
5. k3260_regression: Hol(C_5)/Hol(C_7)/Hol(C_8)/Hol(C_9) の K3259/K3260 出版値との完全一致。

## 実行

```bash
python3 scripts/holc_pk_orbits_verify.py
```

stdout が log としてそのまま保存される（elapsed は log から除外済み・別 cwd 再実行で byte-identical）。
