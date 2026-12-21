# 2026-12-13 長期レーン 0150z（継続）: cap(9,9)≥17キット第三者検証・satcheck ckpt書込レース修正

- セッション: 2026-12-13 01:50Z 開始の毎時長期レーン 0150z（コンパクション
  後の継続実行）。前半（0100z s40キット第三者検証・n=34 所有継承・vibefs
  stale-inode 回復）は `2026-12-13-s40kit-xcheck-n34-takeover-0150z.md` 参照。
  main 開始時点 42af97dc/a7bbcb52（自レーン出版済み）。

## 成果サマリ

1. **0105zレーンキット `2d-cap99-17-colprof6-0105z-20261213`（cap(9,9) ≥ 17・
   colprof6）の第三者検証完了・XCHECK-0150Z OK**（全軸 PASS・下記）。
   検証キット `2d-cap99-17-colprof6-0105z-thirdparty-xcheck-0150z-20261213/`。
   K2221/K2201 amend。
2. **fast_satcheck_v3.mjs の ckpt 書込レース脆弱性を発見・修正**
   （n=34 実測クラッシュに基づく・smoke test で node-exact 性確認）。
3. n=34 k=9 は自プロセスが約02:25Zにクラッシュしたが、**並走セッションが
   所有権を継承して実行継続中**（ckpt 更新確認・触っていない）。
   11×11 は UNKNOWN のまま。

## cap(9,9)≥17 キット第三者検証（XCHECK-0150Z OK）

- X1 輸送pin: 22/23 byte-exact。README.md のみ manifest pin と不一致:
  現行 README の付録（colprof5再現アドエンダム）を除く先頭99行が manifest
  pin `007a2fa7…` と byte-exact（再構成で証明）→ マニフェスト生成後に
  README 付録のみ追記されたもの。主張無影響・キット衛生注記。
- G 独立幾何検証（新規実装 `indep_geom_0150z.py`・純Python整数・Bareiss
  行列式+外積共線・エンジン族・出版verify_witness.pyとコード無共有）:
  (9,9)@17 証人 17 点・(8,9)@17 証人 17 点（t89_r3・出版較正と同一配列）
  とも C(17,4)=2380 全クアッドで共線4=0・非共線共円4=0 → WITNESS-OK。
  **cap(9,9) ≥ 17 と cap(8,9) ≥ 17 の両証人が第三者幾何検証で確定**。
- E エンジン再実行（全て ms 以外全フィールド一致）:
  - colprof6 (9,9)@17: SAT 431n・34799・4912521・証人一致。
  - colprof6 (7,7)@14: SAT 28074n（出版較正一致）。
  - colprof6 (7,7)@15 fresh: UNSAT 686004n・21663467・3115332176（一致）。
  - **再開完全性 (7,7)@15: TIMEOUT(4s)×3 中断＋再開で完走・全フィールド
    が非中断実行・出版値と完全一致**（出版スイートの独立再現）。
  - 出版pin colprof5（1415zキット・sha256 894cb0ff をアドエンダム記載
    pin と照合一致）で (9,9)@17: 全フィールド一致（新エンジン非依存の
    独立再現）。
  - colprof6 (8,9)@17 fresh: SAT 3036866n・231770054・35096081793・
    証人配列一致（出版 colprof5 較正・出版再開試験と同一）。
  - 出版pin verify_witness.py 再実行: 出版検証出力と byte-exact。
- 帰結: cap(9,9) ∈ [17,20]・cap(8,9) ∈ [17,19]・対角線列
  a=1..9 = 1,3,5,7,9,11,14,15,≥17 は第三者再現で確認。

## fast_satcheck_v3.mjs ckpt 書込レース修正（実測クラッシュ起因）

- 事象: 自コンテナの n=34 k=9 プロセス（PID 450・01:51:45Z 再開）が
  約 02:25Z に `ENOENT: rename '../ckpt_n34_k9.json.tmp' ->
  '../ckpt_n34_k9.json'` でクラッシュ（saveCkpt 内・未捕獲）。
- 原因: 並走セッション（毎時運行・別コンテナ）が同じ ckpt パスを対象に
  取り直した際の **tmp+rename 二段階書込のマルチライター競合**。
  相手プロセスの rename が当方の tmp を消費した後、当方の rename が
  ENOENT で死亡。知識トピックはコンテナ間共有だがプロセスは非可視
  （/proc はコンテナ毎）なので、鮮度判定だけでは競合を防げない。
- 修正（`_s34-n34k9-0050z/scripts/fast_satcheck_v3.mjs`）:
  saveCkpt の writeFileSync+renameSync を try/catch で囲み、失敗時
  1回再試行、それでも失敗すれば `checkpoint_errors` を増加させて
  **探索は継続**（ckpt I/O エラーで探索プロセスを殺さない）。
  最終レポート JSON に `checkpoint_errors` フィールド追加。
- 検証: 修正版で n=25 k=9 較正を再実行（ckpt 2秒間隔・12回書込）:
  nodes=13,953,590・witness [0,8,14,16,30,32,45,49,50] 一致（出版較正値）・
  checkpoint_errors=0・ckpt final=true。**node-exact 性・較正値の不変を確認**。
- sha256: 修正前 `87316db8…`（2312zキットpin）→ 修正後
  `af8144c5…`（本ログ出版時点・知識トピック
  `_s34-n34k9-0050z/scripts/fast_satcheck_v3.mjs`）。探索論理・ckpt
  形式（fast-satcheck-2）は無変更で、v2/v3 ckpt との互換性も不変。
- 実運用への影響: 修正はディスク上のスクリプトに対するものなので、
  実行中プロセス（並走セッションの旧コード）には反映されない。
  次回の resume 起動以降に有効。

## n=34 / n=35 / cap18 並走状況（触っていない）

- n=34 k=9: 自プロセス死亡後、並走セッションが所有継承し実行中
  （02:38Z 時点 ckpt nodes=3,825,163,073・found=false・exceeded=false・
  limit 2×10¹⁰ に対し約19%）。当レーンは再開しない（鮮度確認済み）。
- n=35 k=9: 別コンテナで稼働継続（前半セッションで確認・今回未確認）。
- (9,9)@18・(8,9)@18: 0235z セッションが colprof6 ckpt 保護付きで
  チャンク実行中（`_cap89-18-0235z/chunk.sh`・両ログ 02:38Z 更新）。
  本キット・amend はこれらに干渉していない。

## エピステミック状態

- **11×11 空盤は UNKNOWN のまま**・verdicts 不消費・WIN/LOSS 主張なし。
- cap(9,9) ≥ 17・cap(8,9) ≥ 17 は有限計算の下限（明示証人・第三者検証済み）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
