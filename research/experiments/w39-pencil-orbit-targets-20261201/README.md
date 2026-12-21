# W(3,q) pencil族の軌道別目標 n_i と空軌道の全称証明（高速レーン w39）

K1490 pencil族（root r、平面 Π_r、k≤q−1 本の除去直線 T_i、B=(Π_r\\∪T_i\\{r})∪∪T_i^⊥）に対し、
点0固定生成群 G0=⟨τ_u⟩ のペア軌道ごとの**軌道別目標 n_i**（族の0含有distinct集合のうち
代表三重組 {0,a,b} を含むものの個数）を q=2,3,4,5,7,8 で完全計算し、
空軌道2類型 {e2,e1}・{e2,e0} の**全称不可能性定理**（PROOF.md）を確定した。

## 結果サマリ

| q | 体 | 族distinct | 0含有 X | 軌道数 | 空軌道 | 恒等式 EXACT |
|---|---|---|---|---|---|---|
| 2 | F2 | 6 | 2 | 7 | 6 (小q現象) | 12=2·C(4,2) |
| 3 | F3 | 360 | 99 | 7 | (1,2),(1,4),(1,13) + α | 4455=99·C(10,2) |
| 4 | GF(4) | 6,460 | 1,444 | 11 | (1,5),(1,21) のみ | 220932=1444·153 |
| 5 | F5 | 50,700 | 9,425 | 9 | (1,6),(1,31) のみ | 3562650=9425·378 |
| 7 | F7 | 1,274,000 | 175,175 | 11 | (1,8),(1,57) のみ | 250675425=175175·1431 |
| 8 | GF(8) | — (R0/R1分割) | 612,872 | 19 | (1,9),(1,73) のみ | 1480085880=612872·2415 |

- q=5 の n_i 表（165/0/0/150/615/615/150/454/454）は K1490 出版値と完全一致。
- q=3 の n_i（0,0,0,3,9,3,15）は出版 family_q3.json からの独立再計算と完全一致。
- 空軌道の代表はすべての q でちょうどペア {e2,e1}, {e2,e0}（点0=e3, 点1=e2 は
  いずれの q でも正規化ラベリングでこれらの添字）。
- 恒等式 Σ|O_i|·n_i = X·C(K−1,2) が全 q で EXACT。
- q=8 の X は R0/R1 分割実行（r0=0 / r0≠0）の和で、全2,822,400+10,694,080
  インスタンスは blocking 検証 bad=0（q=7 も族全件 blocking 検証 bad=0）。

## 再現手順（Node.js ≥ 18、依存なし）

```sh
# 素体 q=2,3,5,7
node w39.js 3          # 盤・軌道・族列挙・blocking検証（stdout要約）
node targets.js 5      # 0含有distinct集合の n_i 表・恒等式
node constcheck.js 7   # 軌道内 n 恒常性スポット検査

# GF(4)/GF(8)/GF(9)
node w39gf.js 4
node targets.js 8      # R0/R1 分割は R0=1 node targets.js 8 / R1=1 node targets.js 8
node constcheck.js 8   # GF版（w39gf.js を require する版を使用）
```

詳細なusageは各スクリプト冒頭のコメント参照。出力の原本は `outputs/`。

## ファイル

- `w39.js` — 素体版: 盤構成（K1489正規化ラベリング）、G0（p0^⊥全点のtransvection）
  ペア軌道BFS、pencil族全列挙（blocking全件検証つき）、FNV/board dump
- `w39gf.js` — GF(2^s) 版（GF(4)・GF(8)・GF(9)、多項式基底）
- `targets.js` — 軌道別 n_i 計算（0含有distinct集合、R0/R1分割対応）
- `constcheck.js` — 軌道内 n 恒常性スポット検査
- `PROOF.md` — 空軌道定理の証明（場合分け完全）
- `outputs/orbits_w39_q{2,3,4,5,7,8}.txt` — 軌道 reps/sizes
- `outputs/targets_w39_q{2,3,4,5,7,8}.txt` — n_i 表・恒等式
- `outputs/constcheck_w39_q{2,3,4,5,7,8}.txt` — 恒常性検査結果

## sha256

```
f3d8f9f765c0e2710bfaec4e76710ad805b3147b57c9490179b908758d96216f  w39.js
fb87a24e74da9644c0e063023babcda0f6f1c2fb6e8bf50e85539fb16db4b345  w39gf.js
8eea6375a596f237f9eeaf18c40ba9e83b4cf321f9e679449c422f62978359e2  targets.js
30cd6d3649847fcd5be64d106dee4df22fede0e90355fea7ff34e083a96b0b69  constcheck.js
c93bf954e8e3fc7d75be720cb3c1ed2d6db3da001c9612431db39b43f08d2dad  PROOF.md
```

## 既知の限界・注意

- 本kitの主張は**族（pencil構成の全インスタンス）**に関するもの。
  「W(3,q) の全最小 blocking set = 族」という分類予想は前提としない
  （q=2,3,5 は K1490/K1498 で分類確定済み、q=4,7,8 は族レベル）。
- check.py / build.py は sandbox に repo 全体が無いため未実行
  （K1474/K1492 と同じ開示。frontmatter は SCHEMA.md に照合済み）。
- 素体用 constcheck.js を GF に流用すると mod-4 演算で偽NOT_CONSTが出る
  （GF版 constcheck は ALL_CONST）。
- JS の `1<<p` は p≥32 で折り返すため bitset は語分割（q=3 盤で実証済み）。
