# square-M 点集合レベル: D < 2W の全称定理 T1' と even 側の完全決着

*fast lane 2026-12-18 1506z。手証明は proof.md、検証器は scripts/、出力は outputs/。*

## 何が証明されたか（全称・初等・手証明）

**定理 T1'（点集合レベル）**. $X_M = \{(x,y)\in\mathbb{Z}^2 : x^2+y^2=M\}$、$|X_M|\ge 5$ とする。

1. **$M \ne 2a^2$ なら $D(X_M) < 2W(X_M)$**（実際は場合分けの大部分で $\le 2W-1$、難所の case B2/B3 では $\le 2W-2$）。
2. **例外族 $M = 2a^2$**: $D(X_M) = 2W(X_M) \Leftrightarrow \mathrm{failure}(X_{a^2})$。例外は実在（$M=50$: $D = 16 = 2W$, $X_{25}$ は failure）。sharp。

証明の骨子（全文は proof.md）: 補題 B（$D\le 2W$、任意の点集合）の後、$W$-achiever の bounding box で場合分け。box の main/anti 隅ペアが両方占有される難所（case B2/B3）では、隅の円方程式から box が鏡映正方形に落ち、$\iota(a,b)=(-b,-a)$（または座標交換 $\sigma$）の固定点なし対合で $|A\cap X_M|$ が偶数（$\ge 6$）、隅を 1 個除外した 5 点で $\mathrm{ndiag} \le 2W-2$。核心補題「box 内の円周点で $x+y = 1-W$ は不可能」は $v \in \{s-1, s, s+1\}$ への割り込みで全滅（2 ケースは整数性、1 ケースは $2W-1=0$）。固定点 $(a,-a)$ が $X_M$ に入るのは $2a^2 = M$ のときのみで、これが仮定 $M \ne 2a^2$ の役割。

**系 1（even 側の完全決着・点集合レベル）**. $N$ 偶数のとき
$$\mathrm{failure}(X_N) \Leftrightarrow N = 4a^2 \text{ かつ } \mathrm{failure}(X_{a^2}).$$

**系 2（$2m^2$ フル集合は全 $m$ で非 failure・無条件）**. $\mathrm{failure}(X_{2m^2}) \Leftrightarrow D(X_{m^2}) = 2W(X_{m^2})$ だが、$m^2 \ne 2a^2$（2 は平方数でない）より T1'(i) の対偶で右辺は不成立。

**ギャップ双対性（任意の点集合 $Y$, $|Y|\ge 5$・自明だが有用）**. $T'\circ T' = 2\cdot\mathrm{id}$ より
$$\mathrm{gap}(T'(Y)) := D(T'(Y)) - W(T'(Y)) = 2W(Y) - D(Y) = W(Y) - \mathrm{gap}(Y),\qquad \mathrm{failure}(T'(Y)) \Leftrightarrow D(Y) = 2W(Y).$$

## 既存成果に対する新規性（重要・正直な位置づけ）

- **K2616 の T-代数（r-交代）は条件付き**だった: 「$X_{m^2}$ が failure なら $X_{2m^2}$ は非 failure」。$X_{m^2}$ が非 failure のときの $X_{2m^2}$ は open だった（例: $X_{625}$ は非 failure、$X_{1250}$ は?）。**T1' はこれを無条件化**（系 2）し、$M = 2\cdot$(非平方) 全般も新たに決着。
- **$D(X_M) = 2W(X_M)$ となる場所の完全決定**（例外族 $2a^2$ のみ、そこでは基底 failure と同値）は新結果。K2616 の T-恒等式は $D(X_{2M}) = 2W(X_M)$ を与えるが、$D = 2W$ の成立場所は問うていなかった。
- **failure センサス（A5）は新規データではない**: K2616 の q0=1 センサス (0,4e7]（1,115 failure）の下位集合に一致（下記照合）。奇数非平方側の「failure ⟹ 平方 M」は square-M 予想として open（K2622 は平方 M 側の ε=1 のみ証明）。
- **コセット type-a の非 failure も K2616 センサス（0 件）の下位集合**。ただし gap の値分布（最小 2・mod 8 ヒストグラム）と case-3 boxCount センサス（404 構成すべて boxCount $= 5$）は新しい定量データ。

## 有限観察（有限事実として・全称ではない）

| 観察 | 範囲 | 内容 |
|---|---|---|
| case-3 達成子の所在 | $M\le 50000$, 12,262 集合 | case B2/B3 型 $W$-achiever は 73 個、**すべて例外族 $M = 2a^2$**（非例外では 0 個）。定理は非例外の case-3 も排除するが、実例は未発見 |
| コセット case-3 box | $m$ 奇 $\le 5000$, 3,228 coset | case-3 構成 404 個、**すべて boxCount $= 5$**（$\iota$/$\sigma$ の固定点 $(m,-m)$ / $(m,m)$ が box 内に入りパリティ論法が破綻）。パリティギャップはコセットレベルでは常態 |
| type-a coset の gap | 同上 | 3,228 個すべて $\mathrm{gap} = D - W > 0$（最小 2、負・ゼロなし）。mod 8: {0: 470, 2: 1246, 4: 286, 6: 1226}。双対性より元コセット $B$ で $D(B) < 2W(B)$（コセットレベルの T1' 類似）の有限支持 |
| case-3 coset の gap | 同上 | 404 構成の gap は 80〜5040 すべて正 |

## 検証

| 検査 | 内容 | 結果 |
|---|---|---|
| (A1) | $M\ne 2a^2 \Rightarrow D < 2W$、全 $M \le 50000$ | 違反 0 |
| (A2) | 例外族 $2a^2 \le 50000$ で $D = 2W \Leftrightarrow \mathrm{failure}(X_{a^2})$ + T-恒等式 | 違反 0（exception-family.csv の consistent 列すべて 1） |
| (A3) | $W(X_{2M}) = D(X_M)$, $D(X_{2M}) = 2W(X_M)$、$M \le 50000$ | 違反 0 |
| (A4) | 偶数 failure $\Rightarrow N = 4a^2 \wedge \mathrm{failure}(X_{a^2})$ | 違反 0（41 failure 中偶数はすべて $4a^2$ チェーン） |
| (A5) | failure 全記録 $M\le 50000$ | 41 件・すべて平方数・**K2616 公表センサスと完全一致**（41 レコード、W/D/size すべて等値） |
| (A6) | 全 failure が $4^k\cdot$(奇 failing 基底) の軌道構造（K2616 r-交代+系1 の帰結） | 違反 0（基底 20 個） |
| (S) | case-3 構造（derivedOk・Pythagorean・パリティ・Q-bound） | 出現 73 例すべて構造 OK（ただし全部例外族のためパリティは期待どおり奇） |
| (C) | コセット $T'(A), T'(B)$（$m$ 奇 $\le 5000$）非 failure + gap 記録 | 3,228 coset、failure 0 |
| (X1)(X2) | JS 総当たり（$n\le 30$, $M\le 2000$ 円 567 + 乱数 300）vs window アルゴリズム | 不一致 0 |
| (X3) | K2615 witness-window criterion の全 failure への照合 | 全 OK |
| (X4) | アンカー（$X_{25}, X_{50}, X_{100}, X_5, X_{10}$） | 全 OK |
| (P) | Python 独立実装（候補差列挙+スイープ、brute 第三意見 $n\le 20$）$M\le 3000$ | A1/A2/T-恒等式/A4/failure センサス完全一致、不一致 0 |
| 決定性 | JS 2 回実行で byte-identical（elapsedMs は出力ファイル外） | OK |

## own-bug 開示

1. アンカー手計算ミス 2 件（$X_5$ の $D$ を 5 と見誤り→正しく 6、$X_{10}$ の $W,D$ を誤算→正しく $W=6, D=8$）。機械検証で発見・修正。
2. `case3StructureAllOk` 集計の初期実装が例外族インスタンスをパリティ検査の対象に含めていた（例外族では boxCount 奇数は定理の主張どおり期待される）。非例外/例外で集計を分離して修正。修正後は全 OK。

## 制限・open

- **コセットレベルの T1' 類似は open**: $D(B) < 2W(B)$（$B$ = $X_{m^2}$ の parity coset）は、case B2 の box に $\iota$ の固定点 $(m,-m)$ が入り得るため点集合のパリティ論法が使えない。有限支持は上表（3,228 coset すべて strict）。K2623 の「T(B) には軸平行鏡映がなく K2615 型弦議論が直接移らない」との指摘と整合: 固定点がパリティの壁を正確に破る位置に入る構成が gapConfigs に全件記録済み。
- **square-M 予想（非平方 $M$ のクラスは failure しない）は open**（K2616/K2622/K2623 から継続）。本項の A5 はその有限支持の独立再導出（K2616 センサスの下位集合）。
- **どの奇平方 $a^2$ が failure するかの完全判定は open**（K2616 size-12 族定理は部分、size-20 は open）。本項の系により、点集合レベルの failure 全体は $\{4^k b^2 : b \text{ 奇}, \mathrm{failure}(X_{b^2})\}$ と完全に帰着（$k\ge 0$; K2616 の r-交代 + 系 1 の組み合わせ）。センサス 41 件はこの軌道構造と完全一致（基底 20 個: 25, 225, 841, 1225, 2025, 3025, 5329, 7569, 9025, 9409, 11025, 13225, 18225, 18769, 21025, 24025, 27225, 41209, 46225, 47961）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は repo checkout なしでは未実施（慣例開示）。

## ファイル

- `proof.md`: T1'・系・ギャップ双対性の手証明全文（場合分け・核心補題込み）。
- `scripts/squarem_even_fullset.js`: メイン検証器（A1-A5, S, C, X1-X4）。
- `scripts/xcheck.py`: Python 独立実装（P1-P5、別アルゴリズム）。
- `outputs/`: main-report.json（全集計）、failures-fullset.{json,csv}、odd-nonsquare-failures.json、case3-instances.json、coset-typea-report.json、coset-gaps.csv、exception-family.csv、witness-checks.json、xcheck-report.json。
- 再現: `node scripts/squarem_even_fullset.js 50000 5000`（約 15 秒）、`python3 scripts/xcheck.py 3000 1500 1000`（約 1 秒）。出力は決定的（タイムスタンプなし）。
