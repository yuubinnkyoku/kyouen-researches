# caps-m4row-t2829exact-xcheck-20270102 (K8483/K8484 third-party xcheck)

Theorem T28-EXACT (K8483, kit caps-m4row-t28exact-20270102, commit
150eea14) と Theorem T29-EXACT (K8484, kit caps-m4row-t29exact-20270102,
commit 0ec5836a) の独立検証による third-party xcheck。長期レーン
2027-01-02（0130z セッション、第1成果物）。T26-EXACT xcheck
（caps-m4row-t26exact-xcheck-20270101, commit 69d252794a）と同じ形式。

## 検証内容（4層）

### (a) 出版アーティファクトの完全性
両出版キットの全ファイルを取得し、出版済み MANIFEST.sha256 と
sha256 完全一致を確認（T28: scripts/verify_t28exact.py =
ee2c8b24…, output/t28_verification.json = 2474e949…, README.md =
aa90ea3f…。T29: verify = 33d57837…, json = 422a44c5…, README =
90255a43…）。さらに Layer B の入力原典（覗きピンの出典）も現行
main と git blob SHA 完全一致を確認:
- K8478 README (caps-m4row-t26exact-20270101/README.md) = 1b503dc9…
- K8481 README (caps-m4row-t27exact-20270101/README.md) = 7c5994c4…
- K8483/K8484 README = f7bd51b2… / ff53765b…（erratum commit
  78b6f481 込みの現行版）

### (b) 出版検証器の独立再実行
取得した出版 verify_t28exact.py / verify_t29exact.py を本環境で
そのまま再実行: 両方 ALL PASS 8 ゲート（~35s/~38s）、出力 json は
出版物とバイト完全一致:
- t28_verification.json md5 = 65d6ec29989f4649f0e4e1170e4a7b4d
- t29_verification.json md5 = e638745d827973dc66ce5baecb6b4eff
（output/t28_published_rerun.json, output/t29_published_rerun.json
として本キットに収録）

### (c) 独立エンジン・独立導出経路による全文xcheck（主成果物）
scripts/xcheck_t2829.py（stdlib のみ・決定論的・fail-closed）。
出版キットのコードは読まず、出版 README の主張だけから独立実装:
- エンジン: NumL/d/band/M/W を異なるコード構造で再実装し、
  出版キットのモジュールと値一致（~2万グリッド点）
- 多項式物体: Q/W は独立実装の厳密除算、s-置換物体
  （C28/R28/S27, C29/R29/S28）は「有理値補間」というキットの
  記号置換 (subst_lin) と異なる導出経路で再構築して値一致。
  S-side 規約 (mult_pow = t = k-1、deg(Q) ではない) は出版記載
  どおり再現
- E_N 最小性スキャン: 本側で直接計算した s-物体から N=55..64
  (T28) / 55..68 (T29) の全行スキャンを再現し、出版
  output json の失敗テーブル（bad_rows の行・個数）と全フィールド
  完全一致。N = 64/67 = a0(k)-k が最初の all-nonneg であることも
  独立確認
- S/E 証明書: Newton AND Taylor とも非負・定数項正（Taylor は
  Stirling 数によるキット実装と異なる累積二項多項式で実装）
- 指数bound・PAIR・main chain・bracket 恒等式 (d = M + B, B >= 0)
  を使用グリッド上で数値確認
- 定理リテラル: 例外値 9+9 点、clean pin、a0(5..30) 全表
  （出版閉形式チェック 28^(A-2) <= 27^(A-1) かつ 27^A < 28^(A-1)
  との同値性を独立スキャンで確認）、B28/B29 リスト vs 閉公式、
  band 構造・band-2 slice 数 7/8、regime-ii first-nonempty 55/57
- 有限コア: センサス [29,92)×[0,150] / [30,96)×[0,150]（例外行構造
  込み）、per-a 完全恒等式 v=0..a+1、M28/M29 first-negative
  drift リスト全 63/66 行、[200,700] 窓汚染（501/501、a=91 は
  450/501）、base 以上の清浄性

結果: ALL PASS、54,965 チェック、~45 秒、失敗 0
（output/t2829_xcheck.json）。

### (d) 覗きピンの原典照合（94原典ピンの確定）
出版覗きピンの原典を機械抽出し、独立エンジンで再現:
- K8478 README: k=27 覗き 15 ピン + k=28 覗き 15 ピン
  （d_28(36,2) は原典覗きには存在しない）
- K8481 README: k=29..32 覗き 16 ピンずつ
- 計 94 原典ピン。スクリプト内 ORIG_PINS 表（手転写）と機械抽出
  の二重 Anchor が完全一致、かつ独立エンジンが全 94 点を再現
- 両キットの PEEK_PINS（95 点）は 94 原典を値完全一致で含み、
  追加の 1 点はキット README に明記された (28,36,2) エンジン再計算
  行で、その値も本エンジンと一致

## tamper 試験（fail-closed 性）
4/4 が exit 1 で検出（すべて本キットの定数を1点改変）:
1. ORIG_PINS 1 点の値改変 → 4 failures
2. T29 の E_N minimality (67→66) → 5 failures
3. a0 表 1 点改変 (28:92→91) → "a0(28)=92 want 91"
4. センサス例外行構造改変 (v==1→v==3) → 6 failures

## 再現手順

```sh
# 1. 出版キットの再実行（要: 出版キットの取得）
python3 <published-t28>/scripts/verify_t28exact.py   # ALL PASS
python3 <published-t29>/scripts/verify_t29exact.py   # ALL PASS
# -> md5 65d6ec29… / e638745d…

# 2. 本キットの xcheck（要: 出版キットと K8478/K8481 README）
python3 scripts/xcheck_t2829.py \
    <published-t28> <published-t29> \
    <k8478-readme> <k8481-readme> out.json
# -> ALL PASS 54,965 checks, exit 0
```

## 備考

- 11×11 空盤は UNKNOWN のまま、verdicts 不消費、WIN/LOSS
  adjudication は chain owner 専権（他レーンの運用と同一）。
- 本成果は caps m4 行（証明基盤）の第三者検証であり、11×11
  勝敗の進展ではない。
- check.py / build.py は本環境で未実行（PC 到達不可）。本コミットは
  research/experiments/ と research/log/ への追加のみで、
  knowledge 構造・generated 領域には触れていない。
- セッション中に T30-EXACT (K8485, commit cb12cd7c) が 0145z
  高速レーンにより出版された。T30 の xcheck は次回候補。
