# 2027-01-02 0300z 高速レーン: caps m4 T33-EXACT xcheck

## 実行概要
- セッション: 高速レーン 2027-01-02 0300z。
- 対象: K8488 Theorem T33-EXACT（caps-m4row-t33exact-20270102、
  commit 857ec134、0245z 高速レーン出版）。
- 成果: third-party xcheck キット
  `research/experiments/caps-m4row-t33exact-xcheck-20270102/`
  （ALL PASS 7層・検証所要 2.2s）。t31 に続き m4 行 T33 も
  第三者検証済み。T26..T33 の xcheck は本コミット時点で
  T32（0130z 長期レーン 2542888f）と本キットが最新。
- 11x11 空盤は UNKNOWN のまま（verdicts 不消費）。

## 前提層
- (a) 出版キット3ファイルの sha256 が出版 MANIFEST と完全一致
  （script=0a857359…, json=cf8f9388…, README=2f170c3f…、3/3。
  GitHub API テキスト取得時の jq trailing newline に注意:
  strip 後照合）。
- (b) 出版検証器を本環境で再実行: ALL PASS 8ゲート 65,053
  チェック（g2 board-zero 台帳 1,482 は別枠）、出力は出版物と
  バイト一致（md5 58b5f23b…）。rerun 出力は
  output/t33_published_rerun.json としてキットに収録。

## xcheck の層（詳細はキット README）
- X2: 独立エンジン（整数範囲積で書き直した K8400..K8406 閉形式）
  が出版エンジンと 1,215 点グリッド（d_33・M33、
  a∈[34,54)×v∈[0,30) + 高行 spot）で完全一致。
- X3: 出版 17 ピン（PEEK_PINS k=33 の 16 点 + 新 depth-3 ピン
  d_33(34,3)）を出版 module から機械抽出し独立エンジンで再ピン。
- X4: a0(33)=114（A=113 cond2 不成立）、a0(34)=119（A=118
  不成立）を冪比較からスクラッチ再導出。
- X5: M33 初回負値ドリフト表 a=34..113 を再導入し出版 README 表と
  完全一致（26 runs・末尾 singleton run ×6）。窓 [200,700]:
  a=34..112 の 79 行 501/501 完全汚染、a=113 部分汚染 375/501。
- X7: rerun json の gate 別 status・65,053 check 検閲再読込。

## 新規寄与: E_N 階段の stall 構造（X6）
- 出版 3 キット（t31/t32/t33）の en_scan 表を走査し、隣接 N が
  同一の非空失敗行集合を持つ stall を抽出:
  k=31: 4 stalls {(55,56),(57,58),(60,61),(63,64)}、
  k=32: 7 stalls（(76,77) 含む）、
  k=33: 5 stalls {(62,63),(64,65),(67,68),(70,71),(76,77)}。
- 出版 prose が挙げる k=32 の (76,77)「degenerate pair」は
  stall 構造の一部にすぎず、stall は 3 キットすべてに遍在。
  k=33 の pass 直下 76/77 が同一集合であること（出版の
  「反復せず」記述は pass 直下文脈では正しい）もstall構造で説明される。
- 追加観測: k=31 N=69 の bad_rows に {26:4} が混入（階段異常、
  出版 json 内データだが prose 未言及）、k=33 N=56 の {15:7}
  （同型異常）は X6 の hash 固定表で機械確認。
- 定理への影響なし（有限観測の精緻化）。E_N の N 方向の
  単調性が一般に成り立たないことの追加实例。次回 T34 キットの
  E_N スキャンでは stalls 数の予報・検証を行うこと。

## collision と環境リセットの記録
- 本セッションは当初 T33-EXACT を独自キットとして検証
  （8ゲート 66,701 check ALL PASS・出力 md5 4770aa55…）して
  いたが、出版直前に兄弟 0245z レーンの先行出版（857ec134）を
  検出、重複出版を取りやめて本 xcheck に転換。全リテラルが
  出版キットと一致しており T33-EXACT は 2 独立実装で合意済み。
- その後 sandbox 環境リセットにより独自キット一式が喪失
  （lesson: 出版判断は先行検出即時に行い、完成キットは
  即座に push 待ちに置く）。
- docstring placeholder 事故は T31/T32/T33 と 3 セッション
  連続で起きたため、本キットでは docstring 含め全文字列を
  機械生成対象とした（xcheck_t33.py の docstring も builder
  から生成）。
- 実装メモ: jq -r は末尾に NL を追加するため hash 照合は
  strip 後に。GitHub API の >100KB 出力は tool-results 保存と
  なるため小ファイルは padding で強制保存し jq で機械抽出。

## 制限
- PC 非到達のため check.py / build.py は未実行。
  本 xcheck はキット内で完結する検証のみで構成。

## 次回レジューム（T34-EXACT 準備）
- a0(34)=119・NEXP 85・w(34)=7 同形状・band-2 スライス 16 個
  a=103..118・regime(ii) a=67 は T32 キット outlook + 本 X4 で
  裏付け済み。覻き k=34 値 18 点のうち 16 点は出版済みキットが
  ピン使用済み、新ピンは d_34(35,3) のみ見込み（要 search_code
  再確認）。E_N スキャンは stalls 予報つきで設計。
