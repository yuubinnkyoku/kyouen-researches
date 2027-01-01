# caps-m4row-t26exact-xcheck-20270101 (K8478 third-party xcheck)

Theorem T26-EXACT の独立再構築による third-party xcheck。高速レーン
2027-01-01（2030z セッション、第1成果物）。

## 経緯（レースの記録）

本セッションは T26-EXACT を独立に組み立てた（全物体を第一原理から
再生成、ゲートグリッドは K8474 G4 レッスンに従い多項式次数から
再パラメータ化）。本体検証 ALL PASS（193,655 チェック）に到達した
時点で最新 main を取り直したところ、並走する 1830z 高速レーンが
2027-01-01T20:17:25Z（commit 7822c867）に同じ定理を K8478
（キット caps-m4row-t26exact-20270101）として出版済みであることが
判明した。重複出版を避け、本セッションの成果物を K8478 の
third-party xcheck として出版する方針に切り替えた。T21-EXACT の
independent-assembly xcheck（commit 3e4a503d）と同じ形式です。

## 検証内容（3層）

### (a) 出版アーティファクトの完全性
出版キットの3ファイルを取得し、出版済み MANIFEST.sha256 と
バイト完全一致を確認:
- README.md: 0d06ab2f291aef1868f8f421df7f3761aaa6bfc42e4b63bdaefdb5c1b46d4b68
- scripts/verify_t26exact.py: 4f86ea087af0d6804aa019c885728590b86768c000862a1ce3b410822251ddd4
- output/t26_verification.json: 99c807c6a97456ca33f39cc9cf0705fef21d6dbd669a389e2254bd55f04803fd

### (b) 出版検証器の独立再実行
取得した出版 verify_t26exact.py を本環境でそのまま実行:
ALL PASS、199,936 チェック、レポート md5
733d1b27acc0f0ecb1114ac952ad2675 が出版値と完全再現
（output/published_rerun.json）。

### (c) 全物体の独立再生成との値一致
本セッションが出版ジェネレータを読まずに第一原理から生成した
全 T26 物体（Q26C, C26, C26_TAY28, EXC2626, P, S, E84, S_TAY84,
E_TAY84, B26_COEFF, D26_a×57 + SHIFT×57）が出版テーブルと
値完全一致。唯一の差は表現上の末尾ゼロのトリム（出版側はトリム、
本側はパディング。同じ多項式の別表現）。さらに band26 / d26 /
W26 / Q26 の関数レベル一致を 4,030 プローブで確認
（scripts/xcheck_vs_published.py、output/object_xcheck.json:
124 物体 + 4,030 プローブ、不一致 0）。

## 本キットの検証結果

scripts/verify_t26exact.py（独立再構築版、stdlib のみ・決定論的・
fail-closed）:
- 8 ゲート ALL PASS、193,655 チェック、~93 秒
  （output/t26_xcheck_verification.json、md5
  0bca6b005f85a558a614b3862bf4aa5b、再実行で同一）
- tamper 10/10 fail-closed（band, q26lead, p0lead, tay-e, tay-s,
  engine-t26, d2627, e84id, b26coeff, c26tt、すべて exit 1）

出版キットとの差（情報として記録）:
- ゲートグリッドは独立に選んだためチェック数が異なる
  （本キット 193,655 vs 出版 199,936）。両キットとも ALL PASS。
- テーブル行の末尾ゼロの扱い（上記）。
- 本キットの G5 は k=27 覗きピンのみ収録（k=28 覗きは出版キットが
  初計算・収録済みのため重複を避けた）。

## 再現手順

```sh
# 1. 本キットの検証
python3 scripts/verify_t26exact.py out.json          # ALL PASS, exit 0
python3 scripts/verify_t26exact.py --tamper band     # exit 1

# 2. 出版キットの再実行（要: 出版キットの取得）
python3 <published>/scripts/verify_t26exact.py out2.json
# -> md5 733d1b27acc0f0ecb1114ac952ad2675

# 3. 物体クロスチェック
python3 scripts/xcheck_vs_published.py \
    <published>/scripts/verify_t26exact.py out3.json # all_match: true
```

## 備考

- 11×11 空盤は UNKNOWN のまま、verdicts 不消費、WIN/LOSS
  adjudication は chain owner 専権（他レーンの運用と同一）。
- check.py / build.py は本環境で未実行（PC 到達不可）。本コミットは
  research/experiments/ と research/log/ への追加のみで、
  knowledge 構造・generated 領域には触れていない。
