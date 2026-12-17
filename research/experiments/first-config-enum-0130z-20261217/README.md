# first-config-enum — first(q0) の構成列挙による全称決定と q0≤80 完全表（高速レーン 0130z・2026-12-17）

## 概要

K2549 の次課題1（ncut* 予想の理論化）と次課題2（first(15) 等）を完了し、
その先まで進めた:

1. **同一性定理**: first(q0) = ncut*(q0)（M に上界なしの最小）を両方向から
   初等的に証明。K2549 の予想（22/22 一致）から定理へ昇格。証明は
   整数平行移動が簡約分母を保存すること（gcd(g mod q0) の不変性）と
   K2543 の RC 対応（円↔剰余類の全単射）のみを使う。有界 M スキャンの
   残る内容は「その上界内に真の最小があるか」だけになる。
2. **構成列挙 (config enumeration)**: first(q0) ≤ s+1 の万能判定法を開発。
   M の上界を一切使わず、スパン ≤ s の整数5点共円構成（外心の簡約分母
   がちょうど q0）の存在を直接決定する。コスト ~s⁴（盤内3点組の
   C(n²,3) 列挙より圧倒的安価）。
3. **完全表**: q0=1..80 の全 80 分母の first(q0) を確定（56 本が新確定:
   q0≤64 の 40 本 + q0=65..80 の 16 本）。すべて両側から全称確定。
4. **loophole 反例 2 件**: 有界 M スキャンの予測を構成列挙が覆した。
   - q0=21: mscan(M≤10⁶) 予測 89 → 実際 82（M=1,022,125 > 10⁶）。
   - q0=63: mscan(M≤5×10⁷) 予測 213 → 実際 **190**（M=51,642,565 > 5×10⁷、
     差 23）。M が大きいのに ncut が小さい例で、ncut の M 単調性の否定。
5. **1回確定補題**: CONFIG_FOUND なら first = minSpan5OverCircles + 1 が
   その1回の実行で確定する（minSpan5OverCircles は盤内に ≥5 点を持つ
   **全**円の最小スパンなので、より小さい構成は存在し得ない）。
   NO_CONFIG なら first ≥ s+2（上界は minSpan5OverCircles+1 が分かれば付随）。

## 方法

### 構成列挙の決定問題

> first(q0) ≤ s+1 ⟺ スパン ≤ s の整数5点共円構成で、外心の簡約分母が
> ちょうど q0 のものが存在する。

構成の1点を原点に平行移動（分母は保存）。残る点 u,v は 0 と非共線
（直線は円と ≤2 点で交わる）なので外心は (0,u,v) の外接円心
γ = (n_x,n_y)/(2·det) と書け、g = q0·γ ∈ Z² が必要十分:

- 2·det | q0·n_x かつ 2·det | q0·n_y（可除性フィルタ）
- g の簡約分母がちょうど q0（gcd(gcd(gx mod q0, gy mod q0), q0) = 1）

列挙: u は D4 基本領域 {1≤a≤s, 0≤b≤a}、v は [-s,s]²\{0}、survivor を
g で dedup、分母正好の g について盤 [-s,s]² を行ごとの2次方程式
（m² = |g|² − q0²y² + 2q0·g_y·y、x = (g_x ± m)/q0）で全列挙し、
5点部分集合の最小スパンを判定。D4 はスパン・分母・整数性を保存。

### メモリ有界版 (config_enum_big.js)

u セクタを --blocks 個のチャンクに分割し、チャンクごとに dedup・走査・
解放。同じ g が複数チャンクで走査されても結果は決定的なので
verdict / minSpan5 / circles5（g で全体 dedup）は厳密。q0=63 s=211
（survivors 2.05×10⁷）を 24 ブロック・62 秒で完走。原版と q0=63 s=185
で完全一致（pairs/survivors/denomExact/circles5/minSpan5/verdict）。

## 結果: first(q0) 完全表（q0=1..80）

認証経路: 既知（出版値・48 実行で再検証）/ bracket（s=first−2 で
NO_CONFIG + s=first−1 で CONFIG）/ hunt（s=100 プローブ + noConfigAt）/ 
one-run（1回確定補題・単一 CONFIG 実行で両側確定）。
witnessM は最小スパン構成の円の M（複数あれば併記）。

| q0 | first | witness M | 認証 |
|----|-------|-----------|------|
| 1 | 5 | — | 既知（出版） |
| 2 | 4 | — | 既知（出版） |
| 3 | 12 | — | 既知（出版） |
| 4 | 9 | — | 既知（出版） |
| 5 | 22 | — | 既知（出版） |
| 6 | 9 | — | 既知（出版） |
| 7 | 19 | — | 既知（出版） |
| 8 | 17 | — | 既知（出版） |
| 9 | 34 | — | 既知（出版） |
| 10 | 15 | — | 既知（出版） |
| 11 | 28 | — | 既知（出版） |
| 12 | 41 | — | 既知（出版） |
| 13 | 34 | — | 既知（出版） |
| 14 | 13 | — | 既知（出版） |
| 15 | 88 | 571909 | bracket |
| 16 | 33 | — | 既知（出版） |
| 17 | 39 | — | 既知（出版） |
| 18 | 25 | — | 既知（出版） |
| 19 | 38 | — | 既知（出版） |
| 20 | 61 | 433381 | bracket |
| 21 | 82 | 1022125 | bracket |
| 22 | 22 | — | 既知（出版） |
| 23 | 47 | 386425 | bracket |
| 24 | 54 | 416585 | bracket |
| 25 | 89 | 1769377 | hunt |
| 26 | 26 | — | 既知（出版） |
| 27 | 78 | 1147925 | hunt |
| 28 | 60 | 801125 | bracket |
| 29 | 64 | 1022125 | hunt |
| 30 | 61 | 811801 | bracket |
| 31 | 67 | 1050625 | hunt |
| 32 | 49 | 801125 | bracket |
| 33 | 85 | 2166905 | hunt |
| 34 | 25 | — | 既知（出版） |
| 35 | 109 | 5138981 | bracket |
| 36 | 73 | 2111525, 2586025 | hunt |
| 37 | 80 | 2401165 | hunt |
| 38 | 28 | — | 既知（出版） |
| 39 | 125 | 8246005 | bracket |
| 40 | 81 | 3129361 | hunt |
| 41 | 86 | 4119025 | hunt |
| 42 | 63 | 1858610 | hunt |
| 43 | 87 | 4096105 | hunt |
| 44 | 81 | 3360565 | hunt |
| 45 | 170 | 15597517 | bracket |
| 46 | 36 | — | 既知（出版） |
| 47 | 95 | 7193425 | hunt |
| 48 | 93 | 4938245 | hunt |
| 49 | 103 | 6255001 | bracket |
| 50 | 67 | 3246898 | hunt |
| 51 | 146 | 16419065 | bracket |
| 52 | 101 | 6834085, 7865645 | hunt |
| 53 | 107 | 11153545 | bracket |
| 54 | 53 | 2295850 | hunt |
| 55 | 148 | 18684889 | bracket |
| 56 | 93 | 8117245 | hunt |
| 57 | 132 | 14585405 | bracket |
| 58 | 48 | 2044250 | hunt |
| 59 | 119 | 13818025, 16835185 | bracket |
| 60 | 125 | 13926757 | bracket |
| 61 | 123 | 17732065, 17916385 | one-run |
| 62 | 41 | — | 既知（出版） |
| 63 | 190 | 51642565 | one-run |
| 64 | 72 | 5499125 | hunt |
| 65 | 160 | 38551193 | one-run |
| 66 | 60 | 4333810 | one-run |
| 67 | 129 | 21376225 | one-run |
| 68 | 88 | 10050125 | one-run |
| 69 | 156 | 30363125 | one-run |
| 70 | 90 | 10277962 | one-run |
| 71 | 143 | 28404025 | one-run |
| 72 | 117 | 21678485 | one-run |
| 73 | 147 | 29995225 | one-run |
| 74 | 59 | 4802330 | one-run |
| 75 | 226 | 82108501 | one-run |
| 76 | 114 | 20661485 | one-run |
| 77 | 155 | 51323185 | one-run |
| 78 | 94 | 18632450 | one-run |
| 79 | 126 | 28496845 | one-run |
| 80 | 147 | 37922053 | one-run |

（機械検証付きの完全データは outputs/first-table-q0-1-80.json、
build_table.js が 80/80 全チェック PASS。）

### 今回新確定のハイライト

- first(15)=88（M=571,909）: K2549 次課題2。
- first(21)=82: mscan 予測 89 の反例。
- first(63)=190（M=51,642,565）: mscan(M≤5×10⁷) 予測 213 の反例。
  証人構成: 中心 g=(−63,7186)/63、6 盤内点
  (0,0),(−2,0),(101,63),(−103,63),(85,189),(−87,189)、
  5点部分集合スパン 189。
- first(75)=226: q0≤80 で最大。s=200 NO_CONFIG（下界 202）→ s=225 で確定。
- q0=65..80 は mscan の未カバー帯で、構成列挙のみで確定した処女地。

## 検証

1. **既知値 48/48**: 出版 first 値 24 分母（q0=1,2 含む）の各々で
   s=first−2 → NO_CONFIG、s=first−1 → CONFIG_FOUND が完全一致
   （validate-known.json、allOk=true）。first−1 構成はすべて
   minSpan5 = first−1 ちょうど。
2. **分母集合全称認証**: s=40 一括実行で、出版出現集合と分母集合が
   完全一致（24 値）。n≤41 の分母集合の認証から q0>64 と M>10⁶ の
   loophole ギャップを閉鎖（denom-set-s40.json）。
3. **拡張 M スキャン交叉検証 29/29**: mscan_ext.js（M≤2.5×10⁷・バケット
   方式・篩不要）が新 first 29 値を ncut5・argminM ともに完全再現
   （mscan-ext-2p5e7.json）。q0=63 は M≤5×10⁷ で ncut5=213 のみ
   （mscan63-5e7.json）→ 構成列挙が 190 を発見（上記の反例）。
4. **独立類解析 17/17**: class_check.py（表現→剰余類→ncut5 の独立
   アルゴリズム）が拡張帯 16 分母 + q0=63 の witness M から各 first を
   完全再現（class-check-witnesses.txt、全 MATCH）。q0=11/21/29/15 は
   既に前段で照合済み（msctest.json は M≤2×10⁶ で q0=11:28, 21:82,
   29:64 を再現）。
5. **変異テスト 6/6 KILL**（mutation-test-result.txt）:
   - M1 可除性フィルタ緩和 (d2→d2+1): uvFails 2/9 で即 KILL
   - M2 denomExact 除去: 分母1の円（x²+y²=5 型・スパン4）が誤検出
   - M3 可除性フィルタ反転: uvFails 919/1083 で KILL
   - M4 外心分母半減 (2det→det): uvFails 144,222/160,778 で KILL
   - M5 denomExact 反転: 分母1円の誤検出
   - M6 スパン max→min: スパン22の誤 CONFIG
   （uvOnCircleFails 自己チェックが M1/M3/M4 を即座に捕捉。）
6. **決定性**: 代表3ケース（q0=15 s=87・q0=11 s=27・big 版 q0=63 s=185）
   を3回ずつ再実行し byte-identical（determinism-sha256.txt、
   3ケースとも同一ハッシュ3回）。
7. **表整合 80/80**: build_table.js が完全表の全エントリを認証実行
   ファイルと照合（allChecksPass=true・fails=[]）。

## エピステミック状態

- q0=1..80 の全 first 値: 有限完全列挙（構成列挙）による厳密な両側
  全称確定。M 上界・ヒューリスティック不使用。
- 同一性定理（first=ncut*）: 証明済み（上記）。ただし ncut* は M 上界
  なしの最小で、個々の値の計算には構成列挙を使う。
- q0=1,2（半整数・整数中心）は出版値をそのまま掲載（本枠組みの外側
  だが 48 実行検証には含め、CONFIG/NO_CONFIG 挙動も再現）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
- check.py/build.py は未実施（repo checkout なし環境の慣例開示）。

## ファイル

- scripts/: config_enum.js（主検証器）、config_enum_big.js（メモリ有界版）、
  config_enum_all.js（全分母一括 s≤45）、mscan_ext.js（拡張 M スキャン）、
  class_check.py（独立類解析）、validate_known.js（48 実行ドライバ）、
  build_table.js（完全表ビルド+全チェック）、build_ext_summary.js、
  mutation_test.sh（変異ハーネス）、missing_hunt.js / hunt_rest.js /
  bracket.js（ハント・括弧ドライバ）
- outputs/: first-table-q0-1-80.json（完全表・80/80 PASS）、
  ext-summary.json（65..80・全チェック PASS）、validate-known.json、
  denom-set-s40.json、missing-hunt.json、mscan-ext-2p5e7.json、
  mscan63-5e7.json、q63-s211-big.json（first(63)=190 の決定実行）、
  q63-s185-big.json（big 版交叉検証）、mutation-test-result.txt、
  determinism-sha256.txt、class-check-witnesses.txt

## 再現手順（Node 22+・要約）

```bash
node scripts/config_enum_big.js --q0 63 --s 211 --blocks 24 # → first(63)=190
node scripts/config_enum.js --q0 15 --s 86                 # NO_CONFIG (first ≥ 88)
node scripts/config_enum.js --q0 15 --s 87                 # CONFIG, minSpan5=87
node scripts/validate_known.js                             # 48/48
node scripts/build_table.js                                # 80/80 allChecksPass
python3 scripts/class_check.py 51642565 63                # min ncut5=190
bash scripts/mutation_test.sh                              # 6/6 KILL
```

（実行は /home/user/work に展開した状態で行い、outputs/ の各 JSON と
対照する。MANIFEST-sha256 が原本のハッシュを保証する。）
