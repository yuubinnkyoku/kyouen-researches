# n9 ge19 レーン修正宣言: D4 lex-leader 対称性Breaking 符号化（2026-12-18 1200z）

2026-12-18 の再テイクオーバー宣言
（research/log/2026-12-18-n9-ge19-cdcl2-retakeover-declaration.md・分岐表 A-D 固定）
への修正宣言。**n9_ge19_sym.cnf の ge19 verdict を一切観測する前に**出版する。
キット: research/experiments/n9-ge19-sym-lexleader-1200z-20261218/

## 動機

plain grind（cdcl2 v2・チェックポイント連結）は ~11M conflicts で INDET、
strong は ~0.3M conflicts で INDET。盤面対称群 D4（8元）は本問題の明示的な
対称性であり、Crawford 型 lex-leader で探索を軌道代表に制限できる。
対照観測（ge19 以外）: n5_ge10 UNSAT 2.9倍・n7_ge15 UNSAT 2.0倍（時間2.2倍）の
conflicts 削減、n7_ge14 SAT 5.7倍速、n8_ge15 SAT 4.2倍遅（SAT 側はインスタンス依存）。

## 符号化と健全性（要点・全文はキット README）

- `n9_ge19_sym.cnf` = pinned plain `n9_ge19.cnf`（FNV `e7dfa0c0c01cbf81`）の全節 +
  D4 7非自明元の lex-leader 節 3,161（aux 528）。計 1,977 vars / 37,686 clauses、
  FNV-1a-64 `e35e43e95257c46b`、641,429 bytes。base 部は generator 内蔵チェックで
  gen_cnf_general.mjs 出力と毎回バイト同一検証。
- 健全性: base の cell 変数への射影「≥K石・禁じ4点組なし」は D4 不変。LL は各軌道の
  lex-min 元のみを残す。ゆえ safe 19石集合の存在 ⟺ 正準 safe 19石集合の存在。
- 有限全称検証: n=4 の 2^16 全列挙 ground truth に K=1..16 全てで cdcl2・minicdcl
  両実装一致（max safe = 7・K_4=7 は既知値 K0029/K2026 と一致）。SAT モデルは
  意味論的 safe + ≥K + D4軌道 lex-min をモデルから直接検証。n=5/7/8 既知5例も
  両実装一致（sym_battery.mjs 55/55 PASS・本宣言前実施）。

## 分岐表への追加（A-D は無変更・有効のまま）

- **E**: cdcl2 sym UNSAT ∧ minicdcl sym UNSAT → K_9 = 18 を repo 内確定として出版
  （同一符号化・2独立実装。分岐 A と同格）。
- **F**: cdcl2 sym UNSAT ∧（cdcl2 strong UNSAT ∨ cdcl2 plain UNSAT）→「同一実装・
  複数符号化」注記付きで出版（分岐 B と同格）。sym と plain は base を共有するため、
  この組の強度が「LL 健全性 + base バイト一致性」に依存することを本文に明記して出版。
- **G**: sym SAT → 19石証人を復号し、宣言の分岐 C と同じ独立検証
  （意味論的 safe + ≥19 + det4x4 C(19,4) 全組 + F_9=29,152 センサス交差 + D4 軌道確認）。
- **その他**（片側のみ UNSAT・INDET）→ 分岐 D 同様、進捗統計の記録のみ。
  不在・上界の主張は一切しない。

なお sym 節集合 ⊇ plain 節集合なので、LL 健全性の下で UNSAT(sym) ⟹ UNSAT(plain)
（この含意は出版時に明記する）。

## 運用（本宣言コミット後に開始）

- core1 = sym（新規・チェックポイント連結 ~285s セグメント・DRAT セグメント別）、
  core2 = plain（継続・~11M conflicts 積算済み）。strong はチェックポイント保持で
  一時停止（いつでも再開可能）。
- sym CNF 本体は repo に push しない（慣例: FNV pin + 再生成）。

## 限界・開示

- 削減率の対照観測は ge19 以外のインスタンスに基づく。ge19 への外挿は非主張。
- LL は D4 のみ。並進等の他対称は使わない。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
- 実行環境: node v22.23.5・外部ネット遮断・bash 呼び出し間でプロセス非生存。