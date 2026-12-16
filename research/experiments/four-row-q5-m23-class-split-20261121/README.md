# (4,23,5) class-split 掃引 — K1197 次前線の決着 (2026-11-21 高速レーン・決着済み)

## 位置づけ

K1197（4×22 witness-free）が明示した次前線。着手は単一オーナー宣言
[2026-11-21-four-row-q5-m23-frontier-single-owner-note](../../../log/2026-11-21-four-row-q5-m23-frontier-single-owner-note.md)
（2026-11-21T19:25Z・宣言時 HEAD `5a9cf304`）の下で実施。

- 判定: 全 piece UNSAT なら witness-free 幅集合 {21,22,23}・K0821 監査規約により
  **M_{4,5} = 21 または ≥ 25**。SAT なら M_{4,5} ∈ [24,140] に戻り witness を復号・検証する。
- 上界 U_{4,5} = 140（K0318 代入）は不変。witness 帯 m=5..20（K0833）・witness-free 21/22
  （K0857/K1197）は先行出版のままで本レーンは再検証しない。

## 器材

- 生成器: `scripts/sat.js`（md5 `0cc6021a…`）+ `sat2.js` + `sat3.js` + `sat4.js`(k-aware x2)。
  m21/m22 レーン出版正本と byte-identical（較正で CNF md5 3 件照合）。
- ソルバ: kissat 4.0.4 static linux-amd64（md5 `3a5eba830aa6008a604fcc9bbe99a325`・出版 pin 一致）。
- 較正（本環境・2026-11-21T19:20Z）: 陽性対照 (4,20,5) c0k3p1 CNF md5 `362034b2…` byte-exact 再生・
  kissat **SAT 375,415 conflicts bit-exact**（m21/m22/takeover 交差較正值）。
  (4,22,5) c0k3p0 CNF `bf26eee9…`・c0k3p0x2b1 CNF `7db59b4b…` byte-exact 再生。

## 被覆の完全性（m22 レーンと同一構造）

- 9 正準欠損クラス（mod V: 行 0↔3, 1↔2）:
  {0},{1},{0,1},{0,2},{0,3},{1,2},{0,1,2},{0,1,3},{0,1,2,3}。
- 単一クラスは k∈{0..3} × minpos p∈0..11（sound H-split: min(x1, 22−xk) ≤ 11。
  lex との併用は unsound なので全インスタンス lex なし）。
- multi は直接・INDET は krow ピンで追分解（m21 規約）。
- k3/k2 抵抗バケットは x2 第 2 石分割（k-aware: k=3→B≤21, k=2→B≤22）。
- 直接 81 + 対照 1 インスタンス。piece cap 260s（本 sandbox の bash call 上限 300s に由来。
  INDET は honest negative・不在主張ではない）。

## 運用

- runner: `runner23.sh`（resumable chunk 実行・records append-only・CNF 生成は決定的）。
- x2 driver: `x2gen23.sh <bucket>`。
- records: `output/records23.jsonl`（増分 push・append-only）。

## 結果 — 決着（2026-11-23 完走・全インスタンス UNSAT）

- **138 決定インスタンスすべて UNSAT**（直接 78 + x2 サブバケット 60）。
  陽性対照 (4,20,5) c0k3p1 は SAT（375,415 conflicts / 19.9s・較正どおり）。
- 決定 conflicts 総計 119,387,678。最難 c0k3p3 6,227,772 / 486.1s（cap 900）。
  multi 最難 c01 5,321,676 / 444.4s（cap 900）。x2 バケット和:
  p0=12,970,532（21 個）・p1=11,175,243（20 個）・p2=9,824,271（19 個）。
- c01 の 220s cap 到達 INDET（19:48Z セッション）は honest negative として保留・
  同一 CNF（`d0a54362`）の 900-cap UNSAT（11:01Z）で決定・置き換え。
- c0k2p0 は 2 セッションで UNSAT 739,879 conflicts bit-exact 再現（`302ebace`）。
- coverage_check.py（出版版・レコード連結）: claim_complete=true・139 keys・
  undecided=[]・sat_keys=[]（対照を除く）。
- **主張: witness-free 幅集合 {21,22,23}・M_{4,5} = 21 または ≥ 25**
  （M=22,23,24 不可能・m≥24 の存在・不在には無主張。上界は掃引時点の 140
  （K0318）から K1789（2026-12-07・per-stone 充填パリティ）で 138 に鮮鋭化済み。
  現在の併合形は **M_{4,5} = 21 または [25, 138]**）。

## 決着後の第三者検証と昇格（2026-12-16）

- 昇格先: **K2528**（`research/knowledge/items/K2528-four-row-q5-m23-deficient-nonexistence.md`）。
- 第三者 xcheck（掃引セッションと独立・本レーンの状態を一切再利用しない）:
  `output/xcheck-20261216.json` に全記録。
  - X0: キット全ファイルを main から byte-exact 取得（md5 pin 記録）。
  - X1: 出版 coverage_check.py をレコード連結に再実行 → claim_complete=true 再現。
  - X2: `scripts/audit_independent.py` — 期待インスタンス集合を自前再導出し
    139=139・138 決定 UNSAT・x2 バケット集合完全（21/20/19）・重複キー cnf_md5 整合。
  - X3: `scripts/regen_all.py` — レジャー全 CNF md5 をピン済み sat3.js/sat4.js から
    再生成し 138/138 byte-exact（不一致 0）。
  - X4: `scripts/census_check.py` — (4,23,5) センサスを独立整数演算で再導出し
    sat.js buildCensus と一致（直線 4 + 円 656 = 660 曲線・5点:212/6点:424/8点:20）。
  - 開示: 本検証環境では kissat 再実行不可（バイナリ無し）。決定層は出版決定論的
    レコード + CNF md5 レジャー + byte-exact 再生成 + 陽性対照較正 + m21/m22 レーンの
    環境横断 kissat 決定論性前例に依存。
- `claim-20261121.json` の status は決着済みに更新（宣言内容自体は不変）。
