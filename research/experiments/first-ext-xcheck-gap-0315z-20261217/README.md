# first-ext-xcheck-gap — K2557/K2558 の独立交叉検証と nfull*−first ギャップ構造（高速レーン 0315z・2026-12-17）

## 概要

本 kit は K2554（0130z・q0=1..80 完全表）の次課題1に同じレジュームから
独立に着手したが、出版時に並走 0230z セッションが同範囲を K2557（first
表 q0=81..100）・K2558（11×11 盤分母集合）としてすでに出版済みである
ことを確認した。したがって本 kit の first 表・分母集合は**独立第二
vantage による交叉検証**として位置づけ、独自成果は次の 2 本に集約する。

- **XCHECK0315Z**（outputs/xcheck-record.json）: first 表 20/20・
  witnessM 全一致、q0=99 は異なる認証経路（チャンク s=313 vs 単発
  s=304）で同一 witness・witness 部分集合が点単位で一致。11×11 分母
  集合 {1,2,4,6} と s=12/13 の盤別集合も一致。使用検証器は 0130z kit
  出版版と byte-identical（MANIFEST 再検証 11/11・環境再現 2 実行
  sha256 一致）。
- **K2559: nfull*−first ギャップの完全分解**（q0=3..64・62 分母・
  0230z 次回レジューム4の未解決課題）: ギャップ分布
  {0:40, 1:7, ≥2:15}・最大 23（q0=63）。窓形
  first∈{nfull*, nfull*−1} は 15 反例で全称形が反例確定（K2549 期末
  の「q0=11 のみ・他は≤1」は出現済み分母の選択バイスだった）。
  弱形 first ≤ nfull* は 62/62 かつ初等定理（K2559 で証明）。
  機序は subset(minM) 型 10 件と loophole 型 6 件（21, 25, 41, 47,
  53, 63・発生率 6/62）に分解。
- **行範囲チャンク + 厳密マージ**（config_enum_chunk.js /
  merge_chunks.js）: 1 コマンド 300 秒上限を超える s=313 の閉鎖実行
  （q0=99）を完走。3 ケースで全実行と完全一致（計数・構成レコード
  含む）を検証し、変異 4/4 KILL。0230z K2557 が次回レジューム1の
  先決課題とした「u セクタ部分実行の分割機構」を解決済み。

## 結果: first(q0) 表 q0=81..100（K2557 の独立再現・交叉検証対象）

認証経路: one-run（s≥150 の単一 CONFIG_FOUND 実行で 1回確定補題により
両側確定）/ probe+closure（プローブ NO_CONFIG の minSpan5 で上界を得て
閉鎖実行）/ chunked closure（s=313 を 3 コマンドに分割）。

| q0 | first | witness M | witness g | nPts | 認証 |
|----|-------|-----------|-----------|------|------|
| 81 | 204 | 102,253,385 | (−1579,9988) | 5 | probe(s150,s200)+closure s=203 |
| 82 | 66 | 8,238,050 | (−1477,2461) | 6 | one-run s=150 |
| 83 | 166 | 62,538,325 | (−4306,6633) | 5 | probe s=150+closure s=166 |
| 84 | 169 | 58,003,465 | (−1008,7549) | 6 | probe s=150+closure s=168 |
| 85 | 171 | 65,269,129 | (−252,8075) | 5 | probe s=150+closure s=170 |
| 86 | 62 | 8,192,210 | (−1441,2473) | 6 | one-run s=150 |
| 87 | 212 | 86,452,805 | (−1937,9094) | 5 | probe(s150,s200)+closure s=211 |
| 88 | 127 | 32,846,125 | (−3346,4653) | 5 | one-run s=150 |
| 89 | 172 | 65,605,465 | (−1659,7928) | 5 | probe s=150+closure s=171 |
| 90 | 122 | 31,195,034 | (−3235,4553) | 5 | one-run s=150 |
| 91 | 192 | 86,567,605 | (−3417,8654) | 5 | probe(s150)+one-run s=200 |
| 92 | 110 | 25,456,925 | (−661,5002) | 5 | one-run s=150 |
| 93 | 230 | 124,532,525 | (−3646,10547) | 5 | probe(s150,s200)+closure s=229 |
| 94 | 64 | 11,568,050 | (−697,3329) | 5 | one-run s=150 |
| 95 | 191 | 99,624,529 | (−352,9975) | 5 | probe(s150)+one-run s=200 |
| 96 | 161 | 78,043,205 | (−799,8798) | 5 | probe(s150)+one-run s=200 |
| 97 | 162 | 77,068,225 | (−3300,8135) | 5 | probe s=150+closure s=161 |
| 98 | 61 | 12,510,002 | (−1321,3281) | 5 | one-run s=150 |
| 99 | 305 | 245,074,505 | (−3563,15244) | 5 | probe(s150,s200,s250)+chunked closure s=313 |
| 100 | 169 | 84,184,477 | (−4154,8181) | 5 | probe s=150+closure s=168 |

下側境界（NO_CONFIG プローブ）: q0=81,87,93 は first ≥ 202、
q0=99 は first ≥ 252、ほか ≥ 152。すべての実行で uvOnCircleFails=0。

## 方法

### プローブ→閉鎖→1回確定

各 q0 を s=150 でプローブ（big 版・blocks=24）。CONFIG_FOUND なら
1回確定補題（K2554）で first=minSpan5+1 が即確定。NO_CONFIG で
minSpan5 が非 null なら minSpan5 を閉鎖実行の s に使う（閉鎖実行は
保証付き CONFIG_FOUND）。null なら s=200→250 とエスカレート。
q0=81,87,91,93,95,96,99 の 7 分母は s=150 で盤内 ≥5 点の円が
1つも存在しない（circles5=0）。

### 行範囲チャンク + 厳密マージ（config_enum_chunk.js / merge_chunks.js）

s=313 の全実行は ~302 秒で 1 コマンド上限（300 秒）を超える。出版
config_enum_big.js の列挙ロジックをそのまま ux∈[uxlo..uxhi] に限定し、
分母正好の ≥5 点円をすべてレコード出力する。マージは g キーで全体
dedup（同一 g のレコードは決定的に同一なので衝突チェックつき）し、
[1..s] の厳密分割（coverageOK）を検査する。

検証:
- q0=93 s=229（出版閉鎖実行）を 2 チャンクで再現: pairs
  5,596,026,324 / survivors 19,463,495 / circles5 42 / configs 15 /
  minSpan5 229 / 構成レコード 15 件すべて完全一致。
- q0=99 s=250（出版プローブ）を 2 チャンクで再現: pairs
  7,937,298,070 / survivors 31,386,450 / circles5 4 / minSpan5 313 /
  NO_CONFIG 完全一致。
- q0=98 s=60（big 版全実行）を 2 チャンクで再現: 全フィールド・
  構成レコード完全一致。
- 変異 4/4 KILL（MUT-1 可除性フィルタ除去→survivors 乖離+uvFails
  14213・MUT-2 denomExact 常時真→circles5 9→50317・MUT-3
  minSpan5 min→max→q0=86 s=150 で configs 4952→4854・MUT-4 マージ
  min→max→minSpan5 229→288）。
- q0=99 s=313 本番: 3 チャンク（ux 1..181 / 182..256 / 257..313・
  各 ~100 秒）→ マージ coverageOK=true・dupConflicts=0・
  pairs 19,440,821,900・circles5 145・CONFIG_FOUND・minSpan5=304。

### 11×11 盤分母集合（config_enum_all.js・出版版 byte-identical・K2558 の独立再現）

s=10（スパン ≤10 ⟺ 11×11 盤）の全分母一括列挙: denomSet={1,2,4,6}・
configs 252（q0=1:68・2:136・4:24・6:24・原点正規化フレーム）。
s=12 は {1,2,3,4,6,14}・s=13 も同一で、first 表（first(3)=12・
first(14)=13・first(5)=22）と完全整合。s=40 は出版出力と
byte-identical（sha256 一致）。

## 検証（サマリー）

1. **出版検証器の再利用**: 0130z kit MANIFEST 再検証 11/11・
   環境再現 2 実行（q63 s185・denom-set s40）sha256 完全一致。
2. **独立類解析 20/20**: class_check.py（出版版）が全 witness M から
   first を再現（class-check-witnesses.txt）。
3. **表整合 C1..C7**: build_summary.py が first-table-q0-81-100.json
   を構築時に全チェック検査（allChecksPass=true・fails=[]）。
4. **交叉実装**: 原版 config_enum.js vs big 版が新 q0 2 ケースで
   全フィールド一致（q0=98 s=60・q0=82 s=65）。
5. **決定性**: probe q0=82 s=150 が 3 回 byte-identical・
   chunk q0=99 s=313 (1..181) が 2 回 byte-identical。
6. **変異 4/4 KILL**（チャンク/マージ新規分・出版検証器の 6/6 は
   0130z kit から不変）。
7. **ギャップ分析**: gap-analysis.json（62 分母・機序分類つき・
   弱形 62/62・負ギャップ 0）。
8. **K2557/K2558 との交叉検証**: outputs/xcheck-record.json（first 表
   20/20・witnessM 全一致・q0=99 witness 点単位一致・分母集合一致）。

## エピステミック状態

q0=1..100 の全 first 値は M 上界なしの両側全称確定（有限完全列挙）。
11×11 盤の m≥5 円分母集合 {1,2,4,6} は完全列挙による全称確定
（盤内 5 点がすべて盤に載る円のみが勝利円）。nfull*−first ギャップ
の機序分類は有限観察（62 分母）・弱形 first≤nfull* のみが定理
（K2559・初等証明）。growth フィットはヒューリスティック。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
未実施（repo checkout なし環境の慣例開示）。

## 再現手順

```sh
# 1) プローブ（全 q0=81..100）
node ../first-config-enum-0130z-20261217/scripts/config_enum_big.js \
  --q0 82 --s 150 --blocks 24 --json outputs/probe-s150-q82.json
# 2) 閉鎖（例: q0=83）
node ../first-config-enum-0130z-20261217/scripts/config_enum_big.js \
  --q0 83 --s 166 --blocks 24 --json outputs/close-q83-s166.json
# 3) チャンク閉鎖（q0=99 s=313・3 コマンド）
node scripts/config_enum_chunk.js --q0 99 --s 313 --uxlo 1   --uxhi 181 --blocks 8 --json outputs/q99-s313-chunk-a.json
node scripts/config_enum_chunk.js --q0 99 --s 313 --uxlo 182 --uxhi 256 --blocks 8 --json outputs/q99-s313-chunk-b.json
node scripts/config_enum_chunk.js --q0 99 --s 313 --uxlo 257 --uxhi 313 --blocks 8 --json outputs/q99-s313-chunk-c.json
node scripts/merge_chunks.js --q0 99 --s 313 --json outputs/q99-s313-merged.json \
  outputs/q99-s313-chunk-a.json outputs/q99-s313-chunk-b.json outputs/q99-s313-chunk-c.json
# 4) 表構築+全チェック
python3 scripts/build_summary.py
# 5) 独立類解析
python3 ../first-config-enum-0130z-20261217/scripts/class_check.py 8238050 82
# 6) 11×11 分母集合
node ../first-config-enum-0130z-20261217/scripts/config_enum_all.js --s 10 --json outputs/denom-set-s10.json
# 7) ギャップ分析（nfull-audit.json と first 表が必要）
python3 scripts/gap_analysis.py
```
