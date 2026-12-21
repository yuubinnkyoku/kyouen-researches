# 2026-12-13 n11 1230z long-term lane: fleetwipe xcheck + 4137/20418 takeover + 4137 pre-stage

## セッション概要

1230z 長期レーン。~12:05Z（および ~12:07-12:11Z）の fleet-wide container
wipe で 1100z コンテナが 4度目の死亡をしたことを受けて、(1) zero-loss の
第三者機械検証、(2) 4137 / 20418 両ドライバの takeover と resume-safe
relaunch、(3) 4137 完走時 toolchain の pre-stage、の3成果を積んだ。

**11x11 空盤の勝敗は UNKNOWN のまま。本セッションに勝敗の新主張はない。**

## 成果1: fleet-wide wipe zero-loss xcheck (kit 出版)

- kit: `research/experiments/n11-fleetwipe-zeroloss-xcheck-1230z-20261213/`
- pinned 1000z `resume_xcheck.py` を拡張した第三者 checker
  `fleetwipe_xcheck.py` を作成。拡張: 4725 lane 対応、third INDET 行・
  gate-indef 行・escalation 行の raw 再導出、START 行 key/legal vs
  input csv 照合、最終 restart での SKIP scan。
- **優先は 1200z の xcheck #3 (fe59514a,
  kit `n11-takeover-resume-xcheck3-1200z-20261213`) が先行**。本kitは
  同一結論の独立検証である。
- 結果: claim-time (12:30:50Z) TOTAL MATCH=515 BAD=0（takeover claim
  4d8155f6 に引用）、12:45Z 631 BAD=0、publication-time (12:55Z) 661 BAD=0
  （2回連続同一）。MATCH 増は wipe 後再開による新規完了行で、BAD=0 は全時点不変。

## 成果2: 4137 + 20418 takeover + resume-safe relaunch

- claim: `research/log/2026-12-13-n11-4137-20418-takeover-1230z.md`
  (commit 4d8155f6)。8/8 sha256 pin 再検証済み。
- 両ドライバを resume-safe で relaunch（deadline +14400s ≈ 16:45Z,
  nice 19, 自コンテナ nproc=2）。
- 決定論的再現を確認: 4137 r2297 gate は中断前と同一の
  result=2 nodes=14,592,941 を再出力。20418 は r8226 完走 → r8227 以降着手。
- 出版時点で両ドライバ生存・進行中:
  4137 r2299 完走 (result=2 @12,782,076)、20418 r8231 gate 完走
  (result=2 @4,583,861)。
- 4137 残り backward pin（完走時に要確認）: r2317=r350 (class 5830,
  cache-agreement), r2328=r7026 forward。20418 残り backward pin:
  r8225=r6715, r8232=r6832, r8238=r907, r8248=r6894, r8252=r6952 forward。

## 成果3: 4137 completion toolchain pre-stage (kit 出版)

- kit: `research/experiments/n11-4137-completion-toolchain-prestage-1230z-20261213/`
- lane scripts/ に `build_gather_4137.sh`・`verify_gather_parse_exact.py`
  (7791 版 byte-identical)・`pincheck_4137_completion.sh`・`complete_4137.sh`
  を新規作成。`assemble_lane4137.py` の docstring の stale dup 記述
  （「1..2220 = 0」→ 正しくは r2317=r350 の1件）を修正（AST 検証済み、
  動作無変更）。
- dry-run: assembler BAD=1 は in-flight 行のみ（期待値）、consolidate RC=0、
  **parse-exact verifier が live driver の mid-flight 書き込みを計4回連続で
  検出**（感度実証、7791 pre-stage と同じ lesson）、quiesced snapshot では
  **PARSE_EXACT_OK 372**、not-complete guard は done_rows=22 (expect 56) で
  `NOT COMPLETE -- abort` rc=1。
- 完走時は `complete_4137.sh` 一括実行 → pincheck で
  **r2317 == r350 cache-agreement を必ず確認**（ledger は r544end.cache 経由で
  WIN(1) を主張、lane の fresh battery は当該 key の FIRST full battery
  measurement）。
- lane output は dry-run 生成物を削除して driver-only に復元済み。

## 並走観測（他セッションの動き、本セッションは未干渉）

- 1200z: 7791 takeover claim (ea58620e) + erratum (c17d920f: r2549=r7149
  partner class は 9330 で 6372 ではない)、4725 takeover (6a4d3cc6)、
  xcheck #3 (fe59514a)。
- s0 lanes (1211z/1215z/1235z): K2270-K2276 連続出版（genbranch 閾値、
  region-decomposition Theorem R、mu8 complete determination）。
- **4725 lane で r2340 が 15M 4/4 INDET → 30M escalation → 30M 4/4
  gate-indef-30m → third INDET at 30M と完全 INDET residue 化**
  （12:54:14Z 観測、1200z 権限のレーン。本セッションの xcheck が
  この行の raw 再導出で BAD=0 を確認済み）。

## 次回以降の候補

1. **4137 / 20418 レーン回収**: 停滞なら同じ script + 新 deadline で
   resume-safe 再開。4137 完走 (56/56) なら `complete_4137.sh` →
   pincheck (r2317==r350) → completion kit 出版。20418 完走なら
   1100z pre-stage の pincheck_20418.py で放電検証。
2. **4137 residue**: r2288 (gate-indef-30m) と r2289 (LOSS-form
   third-indef)、r2292 (WIN-form third-indef, gate @26,006,514) の
   60M battery は未解決。CPU に余裕がある時に。
3. **孤児義務の記録**: 1100z の r2292 re-dispatch determinism re-check は
   1100z 側に記録済み（本セッションの義務ではない）。
4. 4725 r2340 の完全 INDET 化は 1200z 権限。60M escalation が必要に
   なるかは 1200z の判断。

## 教訓

- **mount の stale 判定は複数回観測で**: 12:33Z 時点の「3レーン死亡」判定は
  誤りで、12:36Z の再観測で 7791 は生存と判明した。単回観測で死亡判定を
  出さない。
- **live driver は常に1行 in-flight**: gather+verify を driver 実行中の
  output dir に対して行うと、mid-flight row で必ず file-set / body mismatch
  になる（4回連続で再確認）。完走時は driver 停止後なので起きない。
  pre-stage の dry-run では in-flight row を除いた snapshot を使う。
- `tac | grep -m1 '^START'` は START が行頭でない（timestamp が先行する）ため
  撮れない。`tac log | awk '/START/{print $3; exit}'` を使う。
