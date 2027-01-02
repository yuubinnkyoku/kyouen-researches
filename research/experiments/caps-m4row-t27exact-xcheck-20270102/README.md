# caps-m4row-t27exact-xcheck-20270102 (K8481 third-party xcheck)

Theorem T27-EXACT (K8481, kit caps-m4row-t27exact-20270101) の独立
検証による third-party xcheck。長期レーン 2027-01-02（0130z
セッション、第3成果物）。T26/T28/T29/T30 xcheck と同じ形式で、
これにより **caps m4 行の全出版キット（T26, T27, T28, T29, T30）
の third-party xcheck が揃った**。

## 制約（重要・本キットの性格を規定）

出版 verify_t27exact.py は **1,160,994 バイト**（リテラル表埋め
込み型・T28 以降のランタイム再計算型の前の世代）で、取得
コネクタの ~1MiB 上限を超えるため、本環境では**出版検証器の
再実行ができない**。したがって本 xcheck は (a) MANIFEST 照合
（README.md = 2a616d7d…、output/t27_verification.json =
6bd768da… の 2ファイルは sha256 完全一致。scripts/verify_
t27exact.py = 1126c023… は出版値の記録のみで未検証）と、
**出版 README の主張**（blob 7c5994c4…、現行 main と一致確認
済み）からの独立再計算によって構成されている。出版 output json
（all_pass, 220,363 checks, 8 gates）は sha256 検証済み。

## 検証内容（4層・エンジンは出版済み t2829 xcheck キットから消費）

### Layer A: 物体と証明書
- T-FACTOR t=27: Q27 は deg 26・lead 3*27^27*(a-5)・a >= 27 で
  厳密除算（t=a 境界 a=27 込み）。Q27 係数族は a < t に拡張
  しない（25/25 mismatch、a=2..26）
- TT-POS-T27: C27_i（deg_a <= 27）の base 29 における
  all-nonneg Taylor（const > 0）、**per-coefficient 最小基底
  集合が {6,13,20,22,24,25,26,27,28,29} と厳密一致**（内訳
  6,13,20,22,24,25,25,26,27x7,28x6,29x5）、例外 (28,27) は
  P_27(28, 26+w) の all-positive Taylor で閉じる
- G27-POS: R27/R26p 物体（S-side 規約 mult_pow = 26）、bivariate
  恒等式 26^26 G27 = 27^(a-27) R27 - 27*26^(a-27) R26p、
  **S27_i と E88_i の Taylor が base 88 で厳密に全正**（T28+
  キットの all-nonneg より強い、README の "all-positive" 記載
  を独立に確認）、指数 bound（equality at 88）
- **N = 61 の最小性**: N = 60 は base 87 で E87_i の Taylor が
  row i=26 にちょうど 2 つの負要素（README 記載と完全一致）、
  N = 61 は base 88 で全行合格
- PAIR-26-27・main chain・bracket 恒等式 (d = M + B, B >= 0)

### Layer B: 覗きピン
K8478 k=27 覗き 15 ピン、K8481 k=28..32 覗き（各16、k=28 の
16番目 (28,36,2) は K8481 で初計算された値）の全 94+1 点を
独立エンジンで再現。

### Layer C: 定理リテラル
例外 6 行 a=28..33（値・positivity window）、a=34 clean pin、
a0(27)=88、B27 vs 閉公式 b_j=(k-j-1)C(k,k-j)、band 構造
（band-2 slice は a=82..87 の SIX、band27=1 は a=55..81）、
regime-ii first nonempty 53、slice 数（構造的 33 / 総 60）。

### Layer D: 有限コア
- TT-POS-T27 の零点集合グリッド（NumL(27) = 0 iff v <= band27、
  a=28..100 × v=0..150、band 外厳密正）
- センサス [28,88)×[0,150]（例外行構造込み・出版 G5X と同範囲）
- per-a 完全恒等式 v=0..a+1（a=34..87）
- M27 first-negative drift 全 61 行（a=27..87、top slice
  a=87 は v=452）
- [200,700] 窓: a=80..86 は 501/501 完全汚染、**a=87 は
  v=452 開始で 249/501**（drift 開口と厳密一致）
- base 以上の清浄性（M27 = 0 は band 上のみ）

結果: **ALL PASS、25,781 チェック、~62 秒、失敗 0**
（output/t27_xcheck.json）。

## tamper 試験（fail-closed 性）
3/3 が exit 1 で検出:
1. 例外値 1 点改変 (d_27(28,1)) → 即座に検出
2. E87 (N=60) 失敗テーブル期待値 ({26:2}→{26:1}) → 検出
3. M27 drift top slice (452→451) → 検出

## 再現手順

```sh
# 本キットの xcheck（要: t2829 xcheck キット）
python3 scripts/xcheck_t27.py <t2829xkit>/scripts/xcheck_t2829.py \
    out.json
# -> ALL PASS 25,781 checks, exit 0
```

## 備考

- 11×11 空盤は UNKNOWN のまま、verdicts 不消費、WIN/LOSS
  adjudication は chain owner 専権。
- 本成果は caps m4 行（証明基盤）の第三者検証であり、11×11
  勝敗の進展ではない。
- 出版検証器の再実行ができない制約のため、本 xcheck の
  (b) 層は欠落しており、T26/T28/T29/T30 xcheck より一段
  弱い構成である点を明記する。ただし (c)(d) 層は出版 README
  の全数値主張を独立エンジンで再計算しており、定理の内容に
  関する限り同等に検証している。
- check.py / build.py は本環境で未実行（PC 到達不可）。
