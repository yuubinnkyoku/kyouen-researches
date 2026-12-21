# 2026-12-08 dimcirc worklist round16: K_circ(2,5,11)=24 の決定（witnessプール1点拡張ルート）— b=5 列 4点連続等号・T24_2511 decide の OOM 記録・並走B死亡判定と T28_279 再開

高速レーン実行 (round15 の直接継続・05:56Z 開始)。主成果は **K_circ(2,5,11)=24 の決定**
（下界: 24点 witness・catalog-free 検証済み・上界: 予算定理 24）。
修正予想 (m≥b+3 等号) の b=5 4点目。T28_279 は継続中 (21/47・0解)。

## 経緯 (発見順)

1. 最新 main・AGENTS.md・items (最大 K1842・次の空き K1843)・
   worklist README・state を確認。並走の n11 長期レーンの push は
   本レーンと無衝突 (458f38a7・0e425cc4)。
2. **r15 セッションの driver 2本 (T24_2511・T26_2610) は未起動だった**:
   r15 の knowledge 記録は 05:55Z 起動を宣言しているが、driver log
   (driver2511-r15.log・driver2610-r15.log) も state file
   (T24_2511.state.json・T26_2610.state.json) も存在せず、
   r15 sandbox は起動直前に終了したと判定。本セッションが高速レーン系の
   後継として所有を引き継いだ。
3. **(2,5,11) カタログの独立検証 (r15 残務)**: catalog_check.py で
   全 C(110,4)=5,773,185 サブセット検査・双方向差分 0・sets_equal
   (cat_check_2_5_11.json)。禁止 26,669。これで (2,5,11) の結果出版の
   事前条件を満たした。
4. **T24_2511 decide driver 起動 (05:58Z) → OOM 死亡 (06:0xZ)**:
   launch2511_r15.sh 経由で起動 (SYM_REDUCE=1・kept=740・代表元 378)。
   arrangement 1 の c0=830 完了 (t=67s) 後、c1 (lazy) 列挙で
   node 既定ヒープ超過 OOM (最終ヒープ約 516MB・開始後約 480s)。
   **round13 の driver2511-r13.log (03:18Z) に同一失敗が既にあった**
   (c0=830 完了後 t=526s に OOM)。同一箇所の 2 回の OOM により、
   (2,5,11) T=24 arrangement 1 の c1 列挙は既定ヒープで完了不能と
   記録した (census には --max-old-space-size 増加か c1 ストリーミング化
   が必要)。state は未保存 (arr 1 未完)。
5. **並走B (T28_279・T26_278 所有) の死亡判定 (06:07Z)**:
   T28_279 state は 05:52:12Z (yielded=20)・T26_278 state は
   05:51:15Z (yielded=27) から 15-16 分停滞。T26_278 は実測 ~75s/rep
   で 13 rep 分の停滞・T28_279 の重い rep (575-787s) を超える両 driver
   の同時停滞 → sandbox 死亡と判定 (driver-liveness rule・round14 追記6)。
   **main の T28_279 state (yielded=21・05:42:06Z) が local (20) より
   進んでいたため remote を採用** (低い方で上書きしない規則・rep 21 の
   再処理を回避) し、06:07:30Z に resume 再開 (driver279-r16.log)。
   T26_278 は state (yielded=27) を main に反映して一時停止
   (1 core cgroup 環境なので T28_279 に集中・再開は次回以降)。
6. **witness プール1点拡張ルートの適用 (06:08Z)・K_circ(2,5,11)=24**:
   T24_2511 decide が OOM で塞がったため、(2,5,10)=23 [K1840] の
   witness プール (T23_2510.witnesses.jsonl・2,158 件) を
   B(2,5,11) に埋め込み (b 同士で id 保存)、scan_addable.js
   (新規ツール・extend_any.js step-1 のプール版) で全プールの
   addable 点を走査。**296/2,158 件が拡張可能**・addable 点はすべて
   新 z=10 層 {101,103,104,105,106,107,108,109} (100・102 は不出現)。
   最初の拡張可能 witness に対して extend_any.js の完全 k=1 検査を
   実行し 24点 witness を取得 (addable_points=1・点 105=(1,2,10)・
   base/候補とも safeFull 再検証)。
   witness_check.py (catalog-free・Fraction 厳密) で
   C(24,4)=10,626 組 0 違反・24点 distinct。
   **よって K_circ(2,5,11) ≥ 24**。予算定理 [K1755] の上界
   min(11+15−2, 30)=24 と合わせ **K_circ(2,5,11)=24 確定**
   (修正予想の b=5 4点目・m=8,9,10,11 の4点連続等号)。
   このルートは K1788 follow-up ((2,7,10)≥28) の2例目で、
   値確定まで到達した初例。対照 (2,6,9)→(2,6,10) は陰性 (極大)。
   **T24_2511 decide 完走は値確定に不要になった** (解の存在が witness
   で確定・census は任意)。
7. T28_279 進捗: 21/47・0 解 (arr 22 処理中・c0=476 は t=67s で完了・
   c1 lazy)。残り 26 代表元。state は本 push で更新。

## エピステミック状態

- K_circ(2,5,11)=24 は witness の catalog-free 検査 (下界) と
  予算定理 (上界・全称証明) による厳密主張。census (全解計数) は主張しない。
- プール走査の統計 (296/2,158・addable 点の偏り) は有限観察。
- K_circ(2,7,9) ∈ {27,28} は不変 (T28_279 進行中・21/47・0解・
  完走時のみ上界確定)。K_circ(2,7,8) ∈ {24,25,26} は不変
  (T26_278 27/1,036・0解・一時停止中)。K_circ(2,7,10) ∈ {28,29} 不変。
- 標準 11x11 空盤・19 roots・全 closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py 未実行 (repo checkout なし・慣例開示)。
- パソコン到達不可 (scheduled task 実行)。

## 次回レジューム

1. T28_279 driver の生存確認 (tail driver279-r16.log・state saved_at。
   死亡時は launch279_r15.sh 経由で resume-safe 再起動・c1 キー再生成
   ~15-25 分)。完走 0 解なら **K_circ(2,7,9)=27 確定** (事前予測の中)。
   witness 発見なら K=28 (予測否定・FLUSH_FILE を witness_check.py)。
2. T26_278 の再開判断 (27/1,036・0解・1 core では T28_279 完走優先。
   T28 完走後に起動)。
3. (2,5,12) T=25 (予算 25・埋め込み下界 24) が次の b=5 候補。
   まず (2,5,11)=24 の witness プール (本項の 24点 witness から
   greedy/scan で増やせる) で scan_addable.js ルートを試す
   (cat_2_5_12.json は生成済み・catalog_check.py 未実施 → 先に実施)。
   陰性なら T=25 decide (OOM 教訓: NODE_OPTIONS=--max-old-space-size=2048
   を付けて起動)。
4. (2,6,10) T=26 は長期レーン格下げのまま (round13 実測・arrangement 1
   が重い)。1点拡張ルートは (2,6,9) witness プールで陰性確認済み
   (K1788 follow-up) だが、プールが 1,344+ 件に増えた場合は再走査価値あり。


## 追記 (同セッション後半・06:12-06:19Z・チェーン m=12 と (2,5,13) 陰性)

8. **K_circ(2,5,12)=25 決定 (K1844)**: K1843 の 24点プール 301 件を
   B(2,5,12) に埋め込み → 5/301 拡張可能 (addable は新 z=11 層) →
   extend_any k=1 で 25点 witness (addable 117=(1,3,11)) →
   witness_check.py 12,650 組 0 違反 → 予算 25 と合わせ K=25。
   b=5 列は 16,18,19,21,22,23,24,25 (m=8..12 の5点連続等号)。
   (2,5,12) カタログ独立検証も完了 (8,214,570 サブセット・sets_equal)。
9. **(2,5,13) T=26 の安価ルートはすべて陰性 (プール相対)**:
   チェーン 25点 5 件は極大・24点プールからの k=1/k=2 で得られる
   25点 32 件も極大・23点プール 412 基底の k=3 完全 DFS は 0・
   greedy 200k restarts (warm=25) は best=25。
   K_circ(2,5,13) ∈ {25,26} 不変。決定は T=26 decide 待ち
   (ヒープ増加前提)。negative_2_5_13_t26_cheap_routes.json に統合。
10. ツール: batch_extend.js (プール一括 k 点拡張 DFS・カタログ1回
    読み込み) を追加。scan_addable.js と合わせ witness プール運用の
    2本柱。
