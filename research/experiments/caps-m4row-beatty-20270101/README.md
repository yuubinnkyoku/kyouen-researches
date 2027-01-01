# caps-m4row-beatty-20270101

CAPS クロス除数問題 t=0 列・近対角フロンティアの統一 Beatty 閉形式
(CONJ-BEATTY) と、v=2 ディップ窓の発見を支えるキット。

## 主張 (K8445 を参照)

  k_frontier(j,v) = ⌊(p_v·j + C_v)/q_v⌋ + 1
  v=1: (p,C,q) = (13, 2, 3)   ≡ ⌈13j/3⌉+1 (CONJ-FRONT1 と恒等的)
  v=2: (p,C,q) = (47, 24, 7)  (K8442 の7項 e-table を崩壊)
  v=3: (p,C,q) = (446, 380, 27) (slip law + master則27n−4 + g閉形式を崩壊)

例外は「局所有限窓」: v=1 は過渡 {1:+4, 4:−1} のみで j∈[5,300] は例外ゼロ、
v=2 はバンプ窓 [16,51] (j≡2 mod 7, +1) に加え **ディップ窓 [166,250+]**
(j≡5 mod 7, −1, 13点連続・開放) を新発見、v=3 はバンプ窓 [48,129]
(j≡21 mod 27, +1)。バンプ・ディップとも Q 干渉でなく P-root シフト
(P-flip == D-frontier、境界 |W|<|U|)。

## 内容物

- `scripts/probe_beatty.py` — 統一式の計算・剰余構造の確認プローブ。
- `scripts/verify_beatty.py` — fail-closed 検証器 (G1..G12、全PASSでexit 0、
  一つでも失敗すれば exit 1)。
- `scripts/tamper_beatty.py` — 改竄テスト (N変体すべてが verify 失敗でなければ
  ならない)。
- `output/beatty_extract.json` — 公開キット2種から抽出した基礎データ
  (deep frontier テーブル v1/v2/v3 + columns 階段テーブル v1/v2/v3)。
  元: caps-m4row-frontier-deep-20270101/output/deep_census.json、
  caps-m4row-columns-20270101/output/columns_census.json (独立コードベース)。
- `output/beatty_data.json` — 本キットの掃引データ (assemble.py が生成)。
  評価器: caps-m4row-frontier-deep-20270101/scripts/fastfront.py
  (sha256 e28ff84972281e035082a9491df661e53e4fdf4a50f83ac82f8a890445fe6ce0、
  MANIFEST と照合済み・リセット後に再取得し再照合)。

## データの出所とエピステミックな注意

- `provenance: "fresh"` — リセット後の再実行による生の掃引出力。
- `provenance: "transcribed"` — リセット前セッションの生ログは失われたが、
  セッション記録に保存されていた値の転写。うち重要な値(ディップ13点・
  斑点検査6点・ディップ機構4点)は fresh な再実行で再検証済み
  (kind=recheck / kind=mech のレコード)。壁時間等の副次フィールドは
  保存されていないため含めない。
- 1215z レーンが出版した追跡掃引表(6点)は同レーンの公開値の埋め込みで
  あり、本キットの掃引とは独立。

## 実行方法

    python3 scripts/verify_beatty.py        # 全ゲート PASS で "ALL PASS"
    python3 scripts/tamper_beatty.py        # 10/10 の改竄が検出されれば成功

11x11 empty board UNKNOWN / verdicts NOT consumed / WIN/LOSS adjudication is
the chain owner's exclusive right. check.py/build.py not run (PC unreachable,
scheduled task).
