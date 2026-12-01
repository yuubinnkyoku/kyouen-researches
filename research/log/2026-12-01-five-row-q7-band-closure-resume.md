# 2026-12-01 (5,7) 帯閉包レーンのレジューム — m=61 record 復元・m=85..87 完走・CAP=1500 直列化

高速レーン。five-row-q7-band-closure-35-157-20261115 の続き（前回 2026-11-21
m=84 完走・records-split 70行）。

## 実施

- **環境再構成**（全 pin 一致）: genfast3.js（sha256 `07265e61dd9e7b71556295d76d7a5cd1a291a0d2d4d1c4db8d5eed5fd848b2c1`・
  main six-row-q8-band-closure kit と同一 blob）・sat.js（`fcc0cfd8...`）・sat2.js（`14ceb854...`・3 kit 間で同一）・
  kissat 4.0.4 official linux-amd64（md5 `3a5eba830aa6008a604fcc9bbe99a325`・出版 pin 一致）。
  SEVEN_SCRIPTS は直下 seven/scripts に再構成。
- **較正（決定性錨）**: m=35 def CNF 再生成で meta 完全一致（vars 9604・clauses 34349・curves 244）→
  kissat 再実行 **conflicts 2,809,004 が出版 record と bit-exact**（3環境目）。
- **m=61 の喪失 record を復元**: m=61 は README 進捗（2026-11-18 継続2節）に「def-mode UNSAT・
  conflicts 3,353,888・203.5s・curves 528」と記録されたまま、record 行と raw log が
  環境リセットで失われていた。再測定: UNSAT・**conflicts 3,353,888・process-time 208.9s・curves 528
  （予測表一致）で README 記載値と全桁一致**。record を records.jsonl に追記し raw を push。
  これで {19..84} の全 witness-free 幅が再び record 裏付け済み。
- **帯掃引 m=85..**: rowfixed 3クラス（rowY=2,1,0）split-first。旧 CAP=230 では
  m=85 rY=1 が cap 到達（2,226,225 conflicts INDET）したため **CAP=1500 に引き上げ直列実行**。
  結果（全 UNSAT・curves 全て第三系予測表と一致）:
  - m=85: rY2 131,693 / rY1 2,326,093（process-time 245.55s） / rY0 1,463,601（curves 928）
  - m=86: rY2 141,077 / rY1 1,953,404 / rY0 1,494,437（curves 945）
  - m=87: rY2 141,351 / rY1 1,987,253 / rY0 1,523,161（curves 962）
  - m=88 進行中（rY2 137,755・rY1 1,977,516 まで UNSAT）。
  **witness-free 幅集合は {19..87} に拡大。M_{5,7} = 19 または ≥ 89。**
- **85/1 の決定論的再現**: 混乱期を除く独立 2 run（片方は CPU 競合下）が
  ともに conflicts 2,326,093 で完全一致。

## 障害と開示（重要 lesson）

1. **並行 solver の禁止**: 本実行環境は CPU 総枠が厳しく、kissat を並行 2 実行すると
   `timeout` の壁時計が伸びて 230s cap が process-time ~115s で発火した偽 INDET や、
   SIGTERM 殺しが発生した。暫定 INDET 行（85/1 2,226,225・86/1 1,050,848・86/0 1,134,244・
   87/1 871,425・全て rc=124）はこの期間の artifact として破棄し、決着 UNSAT run で
   置き換えた（レーン README の「並行2実験は直列で」の注意の再確認）。
2. **背景 driver の生存**: 通常 nohup の背景 driver は tool call を跨げるが、
   起動方法によって環境に殺されることがあった。`setsid nohup ... < /dev/null` で
   完全 detach すると安定して生存した。ps aux は他の tool call の背景プロセスを
   表示しないため、状態確認は /proc scan・ファイル mtime・records 行数で行う。
3. push 前に最新 main を再取得し並走の追記がないことを確認（records-split 70行・
   records 27行のまま変化なし）。

## レジューム

- m=88..157 の掃引継続（CAP=1500・直列・rowfixed split-first）。
  rY=1/0 の conflicts は m=84..88 で 1.46M..2.33M の平台帯（難度の急増はまだ無い）。
  環境が生きている限り driver が records-split.jsonl に追記する。
  INDET が出た幅は cap 引き上げか --lex 交差符号化で継続。
- 全幅 UNSAT なら **M_{5,7} = 19 exact**（README スコープ節の予定どおり・
  K0332 の更新と knowledge item 化はその時点で）。
- SAT 幅が出たら停止・witness を dual-verify・下界更新。

**標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は
全時点 UNKNOWN・verdict 不消費。**

## 2026-12-01 08:19 追記（訂正と環境リセット開示）

- **curves 値の訂正**: 初版に m=85..88 の curves を「877/894/911/928」と誤記していた
  （これは m=82..85 の値であった）。正しくは **928/945/962/979**（m=85..88・
  全て第三系予測表と機械照合済み・誤記は本訂正で修正）。records 側は最初から正しい値で
  出版されており、実験結果への影響はない。
- **環境リセット（08:18 JST 換算 2026-12-01）**: チェックポイント push
  （m=85..87 完走分）の直後に実行環境がリセットされ、m=88 の rY=1/rY=0 の
  ローカル record・raw log（rY=1 は UNSAT 1,977,516 conflicts 完走済み）を喪失した。
  出版 byte から全面再構築（全 pin 一致）し、**m=87 rY=2 を再較正**
  （conflicts 141,351 が出版値と bit-exact・第4環境の決定性錨）してから
  m=88 から掃引を再開した。喪失した 88/1・88/0 は unpublished ゆえ再測定する。

## 2026-12-01 08:50 追記（チェックポイント2）

- m=88..92 完走・全 UNSAT（詳細はレーンREADMEの同日継続節）。witness-free {19..92}。
- 88/1 の再測定 conflicts 1,977,516 がリセット前喪失 run と全桁一致
  （環境リセットを跨いだ決定論的再現の追加証拠）。
- m=88..93 の raw log・records-split 95行を出版。
