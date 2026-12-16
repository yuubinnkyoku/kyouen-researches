# square-mn-row-transfer-0200z-20261216

固定幅レーンの行上界 P(w) を正方盤 M(n) に転送する定理の機械交叉検証キット。
**M(n) = n（直線支配）を 17 ≤ n ≤ 83 の全 n と偶数 n ≥ 16 で全称確定**し、
n = 34..83 のセンサス不要化・s_n 全称下界の改善（s_n ≥ 9 (n ≥ 53)・s_n ≥ 10 (n ≥ 82)）を
導く。K2482（新規）として昇格し、K2478 に追記した。

## 主結果

- **転送補題（自明）**: 正方盤 n×n は幅 w=n・長さ m=n の盤なので maxCircle(n) ≤ P(n)。
  P(w) := 幅 w 固定・全 m ≥ 1 の標準整数格子盤内の単一円の格子点数の最大
  （results/fixed-width/pw_circle_point_max.csv・w=2..83 全幅 proved-exact）。
- **定理（全称）**: P(n) < n が 17 ≤ n ≤ 83 の全 n で成立（P 表の機械確認）。
  M(n) = max(n, maxCircle(n)) ≤ max(n, P(n)) = n と行 ≥ n より **M(n) = n（17 ≤ n ≤ 83）**。
  n = 34..83 はセンサス不要の新規全称確定。n = 17..33 は K2478 センサスと一致（交叉検証）。
- **定理（全称・K0776 による）**: 偶数 n ≥ 16 では P(n) ≤ 2⌈n/2⌉ = n より **M(n) = n**
  （n ≥ 84 も含む全偶数）。奇数 n ≥ 85 では **M(n) ≤ n + 1**（M(n) ∈ {n, n+1} は open）。
- **小幅全称値**: M(4)=M(5)=M(6)=8・M(8)=M(9)=M(10)=12・M(12..16)=16
  （P 上界 = witness 下界の一致）。M(15)=16=n+1 は奇数で円が行を上回る唯一の確定例。
- **系（s_n 全称下界・K2478 計数必要条件 n²−k ≤ C(k,3)(M(n)−3) への供給）**:
  - s_n ≥ 7 (n ≥ 17)・s_n ≥ 8 (n ≥ 32) は K2478 から継承（n ≥ 34 側が全称化）
  - **s_n ≥ 9 (n ≥ 53)**・**s_n ≥ 10 (n ≥ 82)** は新規（Mmax(n)=n で n=53, 82 から成立）
  - 閾値は鋭い（n=16/31/52/81 で不成立を機械確認）
  - 奇数 n ≥ 85 では M(n) ≤ n+1 より k=8 排除は n ≥ 55 から可能（M=n を仮定しない）
  - 偶数 n の全称下界: s_n ≥ min{k : n²−k ≤ C(k,3)(n−3)} ~ (6n)^{1/3}
    （K1920 crude の (3n)^{1/3} から 2^{1/3} 倍改善）

## 交叉整合（強い相互検証）

- maxCircle(26..33) = 24 = P(26..33) は行上界の**等号達成**。 witness は同一の
  650 円 (2x−25)²+(2y−25)²=650（K0784 の S*={0,1,3,4,7,10,15,18,21,22,24,25} と一致）。
  固定幅レーンと sn-square センサスが独立に同じ witness に到達したことの確認。
- 2210 円（R=2·5·13·17・r₂=32）は P(48..82) の witness。11050 円は P(83) の witness。

## 検証構成（10チェック・全PASS・3回 byte-identical）

| ID | 内容 |
|---|---|
| CHK-CSV-MATCH | ハードコード P 値・source 表が repo CSV スナップショット（82行 w=2..83・全行 proved-exact）と完全一致 |
| CHK-P-TABLE | P 表の単調性・≤ 2w・≤ 2⌈w/2⌉ (w≥15・K0776 整合) |
| CHK-P-WITNESSES | witness 円 10/50/130/650/2210 の整数方程式による点数検証 8/12/16/24/32・130円行集合 {0,1,2,4,7,9,10,11} 全部2点・窓 w=11 で 14 点 (= P(11)) |
| CHK-CENSUS-CONSISTENT | K2478 センサス（n=3..33）と整合: maxCircle(n) ≤ P(n)・M(n)=n (17..33)・maxCircle(26..33)=24=P（等号達成・同一 witness） |
| CHK-M-UNIVERSAL-17-83 | P(n) < n が 17 ≤ n ≤ 83 の全 n で成立 → M(n)=n 全称 |
| CHK-M-EVEN-GE84 | 偶数 n ≥ 84: P(n) ≤ 2⌈n/2⌉ = n（K0776）→ M(n)=n 全称 |
| CHK-M-ODD-GE85 | 奇数 n ≥ 85: M(n) ≤ n+1（n=15 の M=16=n+1 達成と n=17 の M=n を対照として記録） |
| CHK-M-SMALL | 小幅全称 M 値（P 上界 = witness 下界）・センサス一致 |
| CHK-SN-EXCL | s_n 下界閾値 7/8/9/10 の全称性・鋭さ（n=16/31/52/81 で不成立）・下行閉包 n=17..200 |
| CHK-LB-ASYM | LB_even(n)/(6(n−3))^{1/3} → 1（report only） |

## 実行方法

```sh
node scripts/pw_transfer_check.js output/census-summary.json output/csv_snapshot.txt
# census-summary.json は sn-square-curvecap-ext26-33-0100z-20261216 キットの
# output/log.json（blob SHA a8c29f921d9583301a7f2e5670ca8a0dc2def710・commit 398a5569）
# から M(n)・maxCircle(n)（n=3..33）を抽出したもの。
# csv_snapshot.txt は results/fixed-width/pw_circle_point_max.csv の同一内容スナップショット。
```

3回実行で stdout（run{1,2,3}.log）が byte-identical であることを確認済み
（決定性: 乱数・時刻出力なし。run*.err は node の EnvHttpProxyAgent 警告のみで
PID のみ相違）。

## エピステミック規約

- 転送補題・定理・系は**全称命題**。証明は既存 proved-exact 成果（P(w) 表・K0776）の
  適用のみで、新規の有限実験は含まない。
- P(w) 表自体の出典は固定幅レーンの各 K 項目（K0813/K0763-K0765/K0767/K0778/K0789/
  K0784/K0788/K0790-K0804系/K0817・CSV の source 列に機械照合済み）。
- M(n) の n ≤ 33 側の値は有限完全列挙（K2478・二重実装）だが、定理の主張は
  P(n) < n（表の値比較）のみに依存し、センサスに依存しない。センサスとの一致は
  交叉検証として別チェック（CHK-CENSUS-CONSISTENT）で確認。
- 奇数 n ≥ 85 の M(n) ∈ {n, n+1} の決定、P(w) の w ≥ 84、s_n の上界は未解決のまま。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。check.py / build.py 未実施
  （repo checkout なし・慣例開示）。
