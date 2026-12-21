# worklist: chained v4 completion runs (プロトコル)

この directory は decide_2bm_v4.js のチャンク状態を保持する。
sandbox は 1 コマンド 300 秒制約かつ環境リセットでファイルを失うため、
チャンクごとの state を repo に反映して次回実行 (毎時の高速レーン等) が
再開する。**state は走行中も上書きしてよい (最後の保存が勝つ・
process が同じ yield 数を二重計上しないよう resume は必ず state の
yielded だけを使う)**。

## 分母の確定 (2026-12-07 追加)

`scripts/count_arrangements.js` (v4 の arrangements() ジェネレータ +
x-swap 対称前置き + 予算前置きを純列挙で複製) により各 (box, T) の
arrangement 総数が確定した (`arrangement_counts.json`)。
state の **yielded の分母は total_patterns** (sw skip 分も計上)・
**processed / pattern_pairs の分母は kept_after_sw** (実探索対象)。
round10 README の「110/6699?」の暫定分母は正しくなく、
T24_277 は yielded 20,111 / processed 10,066 が正しい。

主要ターゲット (kept_after_sw = 実探索の正確な分母):

| box | T | 分母 | 備考 |
|-----|---|------|------|
| (2,7,7) | 24 | 10,066 (yielded 20,111) | **完走・0 解 → K_circ(2,7,7)=23 (2026-12-08・report 参照)** |
| (2,7,8) | 25 | 47,320 (yielded 94,640) | 大規模 (T=26 の 23 倍)。**witness ルートで ≥25 確定済み (round22b) → decide 不要** |
| (2,7,8) | 26 | 2,058 (yielded 4,109) | **K ∈ {25,26} の =26 判定 (25点 witness 発見・round22b)** |
| (2,7,9) | 27 | 10,654 (yielded 21,308) | |
| (2,7,9) | 28 | 92 (yielded 183) | **完走・0 解 → K_circ(2,7,9)=27 (2026-12-08 round19・report 参照)** |
| (2,7,10) | 29 | 553 (yielded 1,106) | 完了で K∈{28,29} 決着 (28 点 witness 発見済み・下界 28・round14 補完7) |
| (2,6,10) | 26 | 1,026 (yielded 2,046) | b=6 列 m=10 (予想 26)。round13 実測: arrangement 1 (type 332222222222・c0=3,470) が約20分で未完 → 長期レーン行き (カタログ検証済み cat_check_2_6_10.json) |
| (2,5,10) | 21 | 11,525 (yielded 23,050) | 誤目標 (round13 で訂正: B(2,5,9)⊂B(2,5,10) と (2,5,9)=22 [K1786] の埋め込みで T≤22 は自明陽性・実行不要) |
| (2,5,10) | 23 | 690 (yielded 1,380) | **決定済み: 解あり → K_circ(2,5,10)=23 (2026-12-08 round13・K1840)** census (全解計数) は state で続行中 |
| (2,5,11) | 24 | 740 kept → 378 代表元 (v5) | **決定済み: witness ルート → K_circ(2,5,11)=24 (2026-12-08 round16・K1843)**。decide 完走は不要 (census は未実施・arrangement 1 の c1 列挙が既定ヒープで OOM 2回・round13/16 記録) |
| (2,5,12) | 25 | (witness ルート・decide 未実施) | **決定済み: witness ルート → K_circ(2,5,12)=25 (2026-12-08 round16・K1844)**。24点プール 301件の 5/301 が1点拡張可能 (addable は新 z=11 層) |
| (2,5,13) | 26 | 290 kept → 152 代表元 (v5) | **r17 セッション所有 (07:00Z 主張 commit 55d23c3d・driver 稼働中)**。カタログ独立検証済み (cat_check_2_5_13.json・C(130,4)=11,358,880・禁止 42,812・双方向差分 0・sets_equal)。事前予測登録: K=26 (予算等号)・対抗予想 (round17・b=6 類推) は K=25 (予算−1) |

## 完走記録

- **T24_277 (2026-12-08 02:19Z 完走・round12)**: 0 解・complete。
  arrangements_total 20,111 / processed 10,066 は分母表と完全一致。
  **K_circ(2,7,7) = 23** (下界 23 = greedy witness・上界 T=25/T=24 の
  0 解)。例外帯「一律予算−1」の最初の反例 (b=7, m=b・予測 24)。
  詳細は `T24_277.report.json`・K1838・log
  `2026-12-08-dimcirc-worklist-round12-t24-277-decided.md`。
  state file は終端状態 (yielded=20,111・resume すると全 skip して
  即完走する無害な状態)。
- **T23_2510 (2026-12-08 03:05Z 決定・round13)**: (2,5,10) T=23 は解あり。
  arrangement 1 (type 3332222222・c0=1,550) で 1,344 解を発見した時点で
  決定完了。witness は catalog-free Fraction 検査 (8,855 組 0 違反・
  3 witness 抽検) で安全。**K_circ(2,5,10) = 23** (上界は予算定理
  min(m+3b−2, 6b)=23・下界は witness)。修正予想 (m≥b+3 等号) の
  b=5 3点目 (m=8,9,10)。詳細は T23_2510.decide.json・K1840・log
  2026-12-08-dimcirc-worklist-round13-2510-decided.md。
  census (690 arrangement の全解計数) は未完・state 保存で続行可能
  (決定には不要・任意継続)。
- **T24_2511 (2026-12-08 06:08Z 決定・round16・witness ルート)**: (2,5,11) T=24 は
  解あり (decide 完走でなく witness プール1点拡張で確定)。
  T23_2510 プール (2,158 件) を B(2,5,11) に埋め込み (id 保存)、
  scan_addable.js (新規ツール) の走査で 296 件が拡張可能
  (addable 点はすべて新 z=10 層・有限観察)。extend_any.js の完全 k=1
  検査で 24点 witness (witness_2_5_11_24.json・addable 105=(1,2,10))。
  catalog-free Fraction 検査 C(24,4)=10,626 組 0 違反。
  **K_circ(2,5,11) = 24** (下界 witness・上界は予算定理
  min(m+3b−2, 6b)=24)。修正予想 (m≥b+3 等号) の b=5 4点目。
  詳細は K1843・log 2026-12-08-dimcirc-worklist-round16-2511-decided.md。
  なお decide driver は arrangement 1 の c1 列挙で OOM 死亡 2 回
  (round13 03:18Z・round16 05:58Z・state 未保存)・値確定に不要。
- **T28_279 (2026-12-08 09:45Z 完走・round19)**: 0 解・complete。
  arrangements_total 183 / processed 47 (代表元) は分母表と完全一致
  (v5 SYM_REDUCE・47 = 38 + 3 + 6 レグ構成・処理漏れなし)。
  **K_circ(2,7,9) = 27** (下界 27 = round15 の 27点 witness・
  上界 T=28 の 0 解)。b=7 例外帯 m=b+2 セルは b=5 (2,5,7)=19 [K1757]・
  b=6 (2,6,8)=23 [K1786] に続き予算−1 で確定。
  事前予測 (04:32Z・8/47・0 解の時点で登録) 「K=27 = 予算 28 − 1」的中。
  **最終レグ (代表元 42..47) は r19b driver (09:11:20Z resume・wall 2,049s)
  と r18 第 2 driver (09:18:01Z resume・wall 1,680s) が両方独立完走し
  カウンタ完全一致** (二重検証)。詳細は `T28_279.report.json`・K1852・log
  `2026-12-08-dimcirc-worklist-round19-t28-279-takeover-b7-m11-m12.md`。
  state file は終端状態 (yielded=183・processed=47・resume すると全 skip
  して即完走する無害な状態)。

## 現在のキュー

- **T26_2513 (r17 セッション所有・07:00Z 主張)**: (2,5,13) T=26 完全決定。
  実探索分母は v5 SYM_REDUCE で **152 代表元** (kept 290・orbit 152・fixed 14・
  pair 138・orbits_2_5_13_T26.json)。事前予測 (07:00Z・結果判明前):
  **K_circ(2,5,13)=26** (予算等号・修正予想 m≥b+3 の b=5 6点目)。
  round17 の対抗予想 (b=6 の予算−1帯との類推) は K=25。decide が裁定。
  driver (launch2513_r17.sh・NODE_OPTIONS=--max-old-space-size=2048):
  arrangement 1 が重い (07:50Z 時点 ~50 分・state 未保存・RSS ~290MB・
  cgroup 1GB 内・OOM なし)。(2,5,11) OOM 教訓のヒープ増加は適用済み。
- **T28_279 (完走済み・2026-12-08 09:45Z・round19)**: (2,7,9) T=28 完全決定
  は **0 解で完走 → K_circ(2,7,9)=27** (下界 27 = round15 witness・
  事前予測 04:32Z 的中・K1852)。経緯: r18 セッション (08:35:49Z 主張
  ebc92d2b) の直接実行は失敗したが 08:36:26Z に sh 再試行で成功
  (r18 反論 08:58Z)。r19 セッション (08:46Z 主張 614c263f) も sh 経由で
  resume-safe 再起動し両 driver が並走。最終レグ (yield 45..183・代表元
  6 個) は r19b (09:11:20Z resume・wall 2,049s) と r18 第 2 driver
  (09:18:01Z resume・wall 1,680s) が**両方独立完走・カウンタ完全一致**
  (二重検証)。r18 の「再試行なし」診断をめぐる r19/r18 の見解の違いは
  並走 sandbox の /proc 不可視制約下での state 停滞診断の限界による
  もので、実害なし (二重検証として作用)。
  - **r18 反論（08:58Z・実測）**: r19 の「再試行なし」診断は不完全。
    08:35:56Z の直接実行失敗（nohup Permission denied）の 30 秒後、
    08:36:26Z に sh 経由の再試行が成功（driver279-r18.log:
    resumed from output/worklist/T28_279.state.json: yielded=41
    processed=38 sols=0・SYM_REDUCE 47 代表元）。r18 driver は生存・
    arr 39（151s）・arr 40（753s）完了・0 解・08:49Z 時点 yielded=42/47。
    r19 driver 並走は無害（先に完走したセッションが出版。0解完走なら
    K_circ(2,7,9)=27・m=b+2 例外帯）。死亡診断は saved_at 停滞だけではなく
    driver ログ行数の増加でも行うこと（state は両 driver の書き込みが混在）。
- T26_278: (2,7,8) T=26 完全決定 (実探索分母 2,058・yielded 分母 4,109)。
  **【round22b 12:20Z・下界更新】25 点 witness 発見 (witness_2_7_8_25.json・
  wcheck_2_7_8_25.json・catalog-free 独立検証 safe) → K_circ(2,7,8) ≥ 25**
  (従来下界 24 [K1787] から更新)。上界 ≤ 26 [K1787 命題2] と合わせ
  **K ∈ {25,26}** に狭窄。完了時 0 解なら K=25 (m=b+1 deficit が b=7 で
  −2 に深化・例外帯予想の反例)・解ありなら K=26。
  【round22b 進捗 2026-12-08T12:26:03.482Z】yielded=555・processed=482
  (代表元 1,036 の 46.5%)・0 解・driver 稼働中
  (10:51Z takeover・state 15 秒保存)。greedy 700k + 構造強制 SA 76M+ iters
  は 26 点未到達 (ヒューリスティック陰性・K=25 側の傍証・round22b log 参照)。
  T=25 は SA 120s で発見の対照あり。
  **【12:28Z 追記・厳密】25 点 witness は B(2,7,8) 内で極大**
  (extend_2_7_8_25.json・extend_any.js k=1..2 完全探索: step-1 addable=0・
  k=1,2 とも 0 witness・catalog-free Python Fraction 87×C(25,3) 独立一致)。
  (2,7,9) の 27 点 witness と同様の極大性。K=26 とすれば全 26 点解は
  本 witness と共有点 ≤24 (非証明の K=25 傍証が更に 1 つ追加)。
  **【12:30Z・系 (厳密)】cross-b 埋め込み系**: witness の B(2,8,8)・
  B(2,9,8) 埋め込み (base_2_8_8_from_278_25.json・base_2_9_8_from_278_25.json・
  wcheck_embed_278_25.json・両方 catalog-free 検査 safe) により
  **K_circ(2,8,8) ≥ 25** (r25 セル・{23..29}→{25..29})・
  **K_circ(2,9,8) ≥ 25** (r26 セル・{23..31}→{25..31})。
  r25/r26 の事前予測区間 ({27,28,29} / 29 予測) は影響なし。
- **b=7 列 m=11,12 sweep (r19 セッション所有・08:46Z)**: (2,7,11) は予算
  min(m+19,42)=30・既知下界 28 (witness_2_7_10_28 の id 保存埋め込み)。
  (2,7,12) は予算 31。埋め込み拡張 (scan_addable) + greedy (warm) で
  29/30/31 点 witness を探索する。30 点発見なら K_circ(2,7,11)=30 即決定
  (予算等号・m=b+4)。b=6 列 (m=19,20 延長等) は r17-2513 セッション
  所有のため本セッションは触れない。
- 次位候補: T26_278 (v5 では 1,036 代表元)。(2,7,10) T=29 は round14 実測で
  長期レーンに格下げ: arrangement 1 (type 32222222222222) の sliceConfigs 単独が
  550s CPU で未完 (c0 未確定。(2,6,10) T=26 arrangement 1 の
  104s と比較にならない重さ・280 代表元でも月規模)。(2,6,10) T=26 も
  round13 実測で格下げ済み。(2,5,10) は決定済み (=23)。残る現実的候補は
  T23_2510 census の任意継続 (state resume・census には対称性削減を使えない)。
  例外帯セル (T28_279・T26_278) が優先的に価値を持つ。

## 再開手順 (各実行)

1. `box_catalog.js` でカタログをローカル再生成し、統計を既刊値と照合
   ((2,7,7): n=98, quads=20,952。(2,7,9): n=126, quads=42,279。
   (2,5,10): n=100, quads=20,465。(2,6,10): n=120, quads=35,060。
   一致しなければ中止して記録)。
2. 300 秒未満の timeout 付きで v5 chunk を実行 (SYM_REDUCE=1):
   `node scripts/decide_2bm_v5.js cat_2_7_9.json 28`
   env: `SYM_REDUCE=1 RESUME_FILE=<state> SAVE_INTERVAL_MS=15000 FLUSH_FILE=<state>.witnesses.jsonl`
   (v5 は SYM_REDUCE 未設定なら v4 と同一挙動。state は v4/v5 互換:
   v4 が処理済みの kept arrangement はその軌道の被覆として有効。
   census (全解計数) を取る場合は SYM_REDUCE を付けず v4 挙動のまま。)
   (長時間枠が取れる場合は background driver + 15s state save でもよい。
   2026-12-07 の実行で 2 driver (2 core) が機能することを確認済み。
   **ただし cgroup cpu.max が 1 core の環境では 2 driver は相互に
   半減させる (2026-12-08 実測) ので、完走可能なターゲット 1 本に
   集中する方が効率的**。state は走行中も上書きされるため、push 前に
   ローカルの最新を使うこと。T26_278 は 1 arrangement が重い
   (~80-160s) ので chunk 実行向き。)
   **driver 起動前の生存判定 (2026-12-08 追加・round14 log 追記6)**:
   /proc 走査に加えて**対象 state の saved_at が 15 秒以上停滞して
   いること**を確認してから起動する。並走セッションは同一
   filesystem・別 sandbox で動くことがあり、**自 sandbox の /proc には
   並走 sandbox の driver が見えない** (2026-12-08 に T26_278 を誤死亡
   判定した実例)。saved_at が進んでいれば誰かが稼働中なので起動禁止。
3. 解が FLUSH_FILE に追記されたら直ちに witness_check.py
   (catalog-free Fraction) で検証し、解の存在自体が結果
   (例: T=28 witness → K_circ(2,7,9)=28)。
4. state (と witnesses.jsonl が空でなければそれも) を main に反映。
   完走 (report の complete: true が出力) したら state を
   `T<NN>_<box>.report.json` に置き換え、結論を K1787/K1788 側に反映。
   push 直前に最新 main を取り直し、remote state の yielded が
   ローカルより進んでいれば remote を採用 (低い方で上書きしない)。
5. driver 起動コマンドは 1 コマンド 1 driver に分ける
   (2026-12-08 の `&` 誤適用で 277 driver が二重起動・教訓)。

## 判断規則

- ~~T24_277 完走 report の solutions_found==0 なら
  **K_circ(2,7,7)=23**~~ **適用済み (2026-12-08): 0 解 → K=23**。
  solutions>0 なら K_circ(2,7,7)=24 だった。
- ~~T28_279 完走 report の solutions_found==0 なら
  **K_circ(2,7,9) ≤ 27** (b=7 例外帯上界 24/26/27 が確定)。
  solutions>0 なら **K_circ(2,7,9)=28** (予算等号)。~~
  **適用済み (2026-12-08 round19): 0 解 → K_circ(2,7,9)=27**
  (下界 27 は round15 witness・事前予測 04:32Z 的中・K1852)。
- T26_2513 完走 report の solutions_found==0 なら
  **K_circ(2,5,13)=25** (b=5 で m≥b+3 予算等号の最初の反例・round17 の
  b=6 類推予想が的中・07:00Z 事前予測は否定)。solutions>0 なら
  **K_circ(2,5,13)=26** (予算等号・07:00Z 事前予測的中・b=6 類推予想は否定)。
- T26_278 完走 report の solutions_found==0 なら
  **K_circ(2,7,8) ∈ {24,25}** (例外帯予想 26 の反例)。
  solutions>0 なら **K_circ(2,7,8)=26** (例外帯どおり)。
- ~~T23_2510 完走 report の solutions_found==0 なら K_circ(2,5,10)≤22~~
  **適用済み (2026-12-08): 解あり (arrangement 1 で 1,344 解) →
  K_circ(2,5,10)=23** (予算等号・修正予想の b=5 3点目)。census 完走時は
  全解数を report に記録する。
- ~~T24_2511 完走 report の solutions_found==0 なら K_circ(2,5,11) ≤ 23~~
  **適用済み (2026-12-08): witness プール1点拡張で 24点 witness が存在 →
  K_circ(2,5,11)=24** (予算等号・修正予想の b=5 4点目)。decide 完走・
  census とも値確定に不要 (witness ルートで下界確定)。
- チャンクを何度重ねても yielded が全然進まない (e.g. 1 チャンクで
  1 arrangement 未満) 場合は state の進捗率を log に記録し、
  キューの継続判断を次回実行に委ねる。
- repo への反映で競合 (push 失敗・同時書き込み) が起きたら
  無理に押さず状況を記録して次回に回す (運用指示どおり)。

## v5 対称性削減 (SYM_REDUCE・2026-12-08 round14・K1842)

箱 B(2,b,m) の等長変換群 <x 反転, y 鏡映> (V4) は禁止カタログを保ち、
arrangement ごとの解数を軌道上で一定に保つ (K1842・全称・カタログ不変性は
catalog_isometry_check.js で機械検証)。v4 の kept 集合では各 V4 軌道の
kept 成員はちょうど 2 (自己対称軌道は 1) なので、代表元 (軌道の kept 成員の
最小 yield) のみを走れば、代表元の 0 解は全 arrangement の 0 解を含意する。
decide_2bm_v5.js が SYM_REDUCE=1 でこのスキップを実装 (既定 OFF = v4 挙動・
state は v4/v5 互換)。

主要ターゲットの代表元数 (symmetry_orbits.js・純列挙・orbits_queue_summary.json):

| box | T | kept (v4) | 代表元 (v5) | 固定軌道 | 対軌道 |
|-----|---|-----------|------------|---------|--------|
| (2,7,9) | 28 | 92 | 47 | 2 | 45 |
| (2,7,8) | 26 | 2,058 | 1,036 | 14 | 1,022 |
| (2,7,9) | 27 | 10,654 | 5,346 | 38 | 5,308 |
| (2,7,8) | 25 | 47,320 | 23,704 | 88 | 23,616 |
| (2,7,10) | 29 | 553 | 280 | 7 | 273 |
| (2,6,10) | 26 | 1,026 | 516 | 6 | 510 |
| (2,6,6) | 20 | 3,357 | 1,686 | 15 | 1,671 |
| (2,5,10) | 23 | 690 | 350 | 10 | 340 |

較正 (2,6,6) T=20: v5 SYM なし完走が出版 v3 値と全カウンタ完全一致 (8 解)・
SYM ありは代表元 1,686 で 4 解・交叉検証で v4 の 8 witness = v5 の 4 witness +
鏡映像 4 の完全一致 (cal_v5_* ファイル群・verify_sym_calibration.js)。
census (全解計数) には対称性削減を使えない (スキップ成員の解数が失れるため)。

## 事前予測 (pre-registration・2026-12-08 04:32Z・round14)

T28_279 (47 代表元・8 完了・0 解の時点で完走前に登録):
**予測: T=28 は 0 解・K_circ(2,7,9) = 27 = 予算 28 − 1**。
根拠: m=b+2 セルの既知値 (2,5,7)=19 = 予算 20 − 1 [K1757]・
(2,6,8)=23 = 予算 24 − 1 [K1786] で、修正予想「m∈[b,b+2] は予算未満・
m≥b+3 は等号」の m=b+2 側は b=5,6 とも −1。b=7 m=b の deficit が
−3 (b≤6 は −2) [K1838] であるため m=b+2 でも −2 (K=26) の可能性は
残すが、単純継続パターン「m=b+2 → −1」を予測として登録する。
反証条件: 47 代表元のいずれかに 28 点 witness が見つかれば K=28
(予算等号) で予測否定。完走時に結果をこの節に追記する。
T26_278 には予測を登録しない (b=7 m=b の −3 を踏まえると m=b+1 の
deficit が −1 か −2 か決め手がないため・データ待ち)。

### 事前予測の結果 (2026-12-08 09:45Z・round19 完走時追記)

**的中: T28_279 完走 0 解 → K_circ(2,7,9) = 27 = 予算 28 − 1**
(下界 27 は round15 witness で確定済み・K1852)。m=b+2 セルの
「予算−1」は b=5 (2,5,7)=19 [K1757]・b=6 (2,6,8)=23 [K1786] に続き
b=7 で 3 列連続。単純継続パターン「m=b+2 → −1」の反例は出なかった
(b ≤ 4 は予算等号 [K1851]・下端 b=5)。

### 事前予測の精度化 (04:42Z・T28_279 14/47 完了時点・結果判明前)

T28_279 完走の 0 解が確定しても、それ自体が与えるのは
**K_circ(2,7,9) ≤ 27** (上界) のみ。(2,7,9) の既知下界は埋め込み
(B(2,7,8) ⊂ B(2,7,9)) で K(2,7,8) 側に依存し、T=27 witness は
未発見 (K1787 の extend_witness は b=7 で陰性)。よって予測
「K=27」の全検証には段階が必要:
1. T=28 完走 0 解 → K ≤ 27 (T28_279・進行中)。
2. T=27 を v5 で走行し witness を 1 つでも発見 → K ≥ 27 → **K=27 確定**
   (予測的中)。5,346 代表元・838 distinct キー
   (orbits_cachekeys_2_7_9_T27.json)。witness は FLUSH_FILE に
   流れるので最初の 1 件で停止・witness_check.py で検証すればよい
   (census 完走不要)。
3. T=27 も 0 解 → K ≤ 26 で予測は否定 (K ∈ {24,25,26}・T26/T25 の
   境界確定はさらに別レーン)。
T=28 で witness が見つかれば K=28 (予算等号) で予測は即否定。

## round15 進捗 (2026-12-08 05:26Z・下界更新 K_circ(2,7,9) ≥ 27)

事前予測の精度化ステップ 2 (T=27 witness 探索) を実行し、**下界側が確定**。
区間は **K_circ(2,7,9) ∈ {27, 28}** に縮小 (従来は下界 25・区間 {25..28})。

1. **T=27 witness 探索 (T27_279w)**: decide_2bm_v5.js SYM_REDUCE=1
   (5,346 代表元・838 distinct キー) を 04:56Z に起動。
   **arrangement 1 (type 22222222222221) の完了 (05:18Z) で 2 解を発見**
   (pair_checks 827,464・xline_pruned 696,668・colpairs_pruned 1,376,708)。
   ともに 27 点。プロトコル (精度化ステップ 2) どおり最初の witness で
   停止 (決定に census 完走は不要・残り 5,345 代表元は未走査であり
   T=27 の全解数は主張しない)。
2. **witness 検証 (catalog-free・Fraction 厳密・JS 非依存)**:
   witness_check.py で 2 witness とも C(27,4)=17,550 組すべて非禁止
   (0 違反・27 点 distinct)。witness_2_7_9_27-01.json / -02.json・
   wcheck_2_7_9_27.json (検査レポート)。変換ツール flush_to_witness.py
   (FLUSH_FILE の JSONL を witness JSON に変換) を追加。
3. **よって K_circ(2,7,9) ≥ 27** (下界を 25 から更新・厳密)。
   予算定理 [K1755] の上界 ≤ 28 と合わせて **K ∈ {27, 28}**。
   - T28_279 完走 0 解 → **K = 27 確定** (事前予測「K=27 = 予算 28 − 1」
     の的中。下界側は本節で確定済み)。
   - T28_279 で 28 点 witness → K = 28 (予算等号・予測否定)。
4. **T28_279 進捗**: 18/47 代表元完了・0 解 (04:54Z resume・arr 19 の
   c0 キー生成に約 20 分。残り約 28 代表元・c1 キー 8 本は生成済みで
   残コストは新規 c0 キー中心)。state を本 push で更新 (yielded=18)。
5. **T26_278 再開**: v5 SYM_REDUCE=1 (1,036 代表元・263 distinct キー) を
   05:22Z に起動 (round12 の state yielded=4 から resume・0 解)。
   完走 0 解なら K_circ(2,7,8) ∈ {24,25}・解ありなら K ∈ {26,27}
   (m=b+1 の deficit が初めてデータで確定するセル)。
6. **round14 補完 (05:33-05:45Z・別セッション・commit 6cd2da53)**:
   両 27 点 witness は **B(2,7,9) 内で極大** (extend_any.js step-1・
   addable_points=0・28 点 witness への拡張ルートは閉鎖・K の確定は
   T28_279 完走が最短)。**2 解は単一 rhoz 軌道** (witness-02 =
   rhoz(witness-01)・witness_orbit_2_7_9_27.json・「2 sols」は本質 1 個)。
   第 2 セッションで witness_check.py を再実行し 17,550 組 0 違反を
   再現 (独立検証)。下界 26/27 への安価ルート (出版 witness の埋め込み
   拡張・greedy T2 1M restarts) は完全陰性 (round14 log 追記4・
   greedy は T1 400k と合わせ計 1.4M restarts で 25 どまり)。
7. **K_circ(2,7,10) ≥ 28 (05:50Z・round14 log 追記7)**: 27 点
   witness-01 の B(2,7,10) 埋め込みは唯一の addable 点 139=(1,6,9)
   (新 z=9 層) を持ち **28 点 witness が存在**
   (witness_2_7_10_28.json・safeFull + catalog-free Fraction の二重検証・
   C(28,4)=20,475 組 0 違反)。**区間 {26..29} → {28,29}**。T=29
   decide (長期) 完走で決着: 0 解なら K=28 (修正予想 m≥b+3 等号の
   b=7 反例)・解ありなら K=29 (予算等号)。対照: (2,6,9) 25 点
   witness の B(2,6,10) 埋め込みは極大 (addable 0)・K(2,6,10) ∈
   {25,26} 不変。**「元の box で極大なら super-box でも極大」は偽**
   (w1 は B(2,7,9) で極大だが B(2,7,10) では 1 点拡張可能)。

## round16 (2026-12-08 06:08Z・K_circ(2,5,11)=24 決定・witnessプール1点拡張ルート)

1. **K_circ(2,5,11) = 24 決定** (下界: 24点 witness・上界: 予算定理
   min(11+15−2, 30)=24 [K1755]・K1843)。
   - 事前条件: (2,5,11) カタログ独立検証 (cat_check_2_5_11.json・
     C(110,4)=5,773,185・禁止 26,669・sets_equal・r15 残務)。
   - T23_2510 witness プール (2,158 件) を B(2,5,11) に埋め込み
     (b 同士で id 保存)・scan_addable.js (新規ツール) で全プール走査:
     **296 件が 1 点拡張可能**・addable 点はすべて新 z=10 層
     {101,103,104,105,106,107,108,109} (100・102 は不出現・有限観察)。
   - extend_any.js 完全 k=1 検査 (base safeFull 再検証・addable_points=1)
     で 24点 witness (witness_2_5_11_24.json・点 105=(1,2,10))。
     witness_check.py (catalog-free Fraction) C(24,4)=10,626 組 0 違反。
   - 修正予想 (m≥b+3 等号) の b=5 4点目 (m=8,9,10,11)。1点拡張ルートは
     K1788 follow-up ((2,7,10)≥28) に続き 2例目・値確定到達は初例。
     対照 (2,6,9)→(2,6,10) は陰性 (極大)。
2. **T24_2511 decide driver の OOM (2 回)**: (2,5,11) T=24
   arrangement 1 の c0=830 完了後、c1 (lazy) 列挙が node 既定ヒープ
   (~512MB) を超過 (round13 03:18Z・round16 05:58Z・~480-526s・
   heap ~516MB)。state 未保存。**値確定は witness ルートで完了したため
   decide 完走は不要**。census には --max-old-space-size 増加か c1
   ストリーミング化が必要。
3. **並走B (T28_279・T26_278 所有) の死亡判定 (06:07Z)**: 両 state が
   05:51-05:52Z から 15-16 分停滞 (T26 は ~75s/rep で 13 rep 分)。
   T28_279 は main の state (yielded=21・05:42Z) が local (20) より
   進んでいたため **remote を採用** (rep 21 の再処理を回避) して
   06:07:30Z に再開 (driver279-r16.log)。T26_278 は 27/1,036 の state
   を main に反映して一時停止 (1 core cgroup・T28_279 完走優先)。
   r15 が宣言した T24_2511・T26_2610 の 05:55Z 起動は実行されて
   いなかった (log・state 不存在)。
4. T28_279 進捗: 21/47・0 解 (arr 22 処理中)。完走 0 解なら
   K_circ(2,7,9)=27 確定 (事前予測 04:32Z 登録の的中)。
5. **K_circ(2,5,12) = 25 決定 (06:17Z・K1844・チェーン m=11→12)**:
   K1843 の 24点 witness プール 301 件 (pool_2_5_11_24.jsonl) を
   B(2,5,12) に埋め込み、scan_addable.js で **5/301 件が拡張可能**
   (addable 点はすべて新 z=11 層 {111,115,116,117})。
   extend_any.js 完全 k=1 検査で 25点 witness
   (witness_2_5_12_25.json・addable 117=(1,3,11))。witness_check.py
   (catalog-free) C(25,4)=12,650 組 0 違反。予算定理
   min(12+15−2, 30)=25 と合わせ **K=25**。修正予想の b=5 5点目
   (m=8..12 連続等号)。事前条件: (2,5,12) カタログ独立検証
   (cat_check_2_5_12.json・C(120,4)=8,214,570・禁止 34,106・sets_equal)。
6. **(2,5,13) T=26 安価ルート完全陰性 (プール相対・06:19Z)**:
   (a) チェーン 25点プール 5 件は B(2,5,13) で 5/5 極大。
   (b) 24点プール 301 件は 30/301 拡張可能 (28件1点・2件2点)・
   2点候補の完全 k=2 DFS は 0 (addable 点対は互いに非両立)・
   得られた 32件の 25点 witness はすべて極大。
   (c) T23_2510 の 23点プール 2,158 件は 1,563 件が拡張可能
   (addable 分布 1:678・2:473・3:298・4:89・5:20・6:5)・
   addable ≥3 の 412 基底の完全 k=3 DFS (batch_extend.js・新規
   ツール) は 0 witness。
   (d) iterated greedy (warm=(2,5,12)=25 witness・200,000
   restarts・seed 20261208・完走 237s) は best=25。
   すべて基底に対する完全列挙の陰性 (26点安全集合の不存在は
   主張しない)。**K_circ(2,5,13) ∈ {25,26} 不変**。決定には
   T=26 decide が必要 ((2,5,11) OOM 教訓により node ヒープ増加が前提)。
   証拠: negative_2_5_13_t26_cheap_routes.json。
7. チェーンの構造観察: 1点拡張チェーンは m=10→11→12 と連続成功し
   m=13 で停止 (チェーンプールが 5 件に縮小し全滅)。プール規模が
   成否を握る (m=11 では 301 件・m=12 では 5 件)。チェーン再開には
   (2,5,12) の 25点 witness の追加ソース (greedy・census) が必要。
8. T28_279 進捗: 24/47・0 解 (06:18Z 時点・arr 22-24 完了)。

## round17 (2026-12-08 07:05Z・b=5 列 tail 決定 K_circ(2,5,m)=30 ∀m≥19・m=14..18 下界更新)

1. **K_circ(2,5,m) = 30 (全ての m ≥ 19) 決定 (K1845・proved)**:
   B(2,5,19) で greedy (seed 173205・warm: m=18 の 29点) が 30点
   witness に到達 (witness_2_5_19_30.json・wall 156s)。
   witness_check.py (catalog-free) C(30,4)=27,405 組 0 違反。
   予算定理 cap min(m+13,30)=30 (m≥17) [K1755] と一致し K=30。
   id 保存埋め込みで全 m≥19 に拡張。scan_addable で B(2,5,19)・
   B(2,5,20) 両方で極大 (cap と整合)。**b=5 列の tail 完全確定**。
2. **m=14..18 下界更新 (検証済み witness)**:
   K(2,5,14) ≥ 26 (チェーン・addable 136=(0,3,13)) → {26,27}・
   K(2,5,15) ≥ 27 (greedy) → {27,28}・K(2,5,16) ≥ 28 (greedy) →
   {28,29}・K(2,5,17) ≥ 29 (greedy) → {29,30}・K(2,5,18) ≥ 29
   (greedy・別集合) → {29,30}。単調性より K(2,5,m) ≥ 29 (m≥17)。
   全 6 witness は wcheck_2_5_14_19_witnesses.json で検証。
3. **(2,5,14) T=27 プール相対陰性**: 23点プール k=4 (711基底)・
   24点プール k=3 (102基底)・25点プール チェーン とも 0 witness。
   greedy 180k restarts best=26。K_circ(2,5,14) ∈ {26,27}。
   証拠: negative_2_5_14_t27_pool_routes.json。
4. チェーン構造観察: addable 点は常に最新 z 層のみ (+1点/1-2層)。
   予算等号はチェーンでは m=12 まで。更新予想 K=m+12 (m=13..17)・
   =30 (m≥18) は現行証拠と整合 (m=18 の 30 は未発見)。m=13 は
   並走の T=26 decide (事前登録 55d23c3d) で判定。
5. T28_279: ~06:54Z sandbox reset で 30/47 のまま死亡 (state は
   yielded=30 まで保存) → 06:58:46Z 再開 (driver279-r17.log)。
   0 解が続けば完走で K_circ(2,7,9)=27 確定。
6. 並走 (07:00Z 開始): T26_278 再開 (yielded=151)・cat_check_2_5_13
   実行・(2,5,13) T=26 decide の所有主張。当セッションのレーン
   (T28_279・b=5 m=14..19) とは分離。

## round17 追記 (2026-12-08 07:50Z・b=6 列 m=10..16 スイープ・下界更新 K1846)

1. **b=6 列 m=10..16 下界更新 (K1846・検証済み witness)**:
   K(2,6,11) ≥ 26・K(2,6,12) ≥ 27・K(2,6,13) ≥ 28・K(2,6,14) ≥ 29・
   K(2,6,15) ≥ 29・K(2,6,16) ≥ 30。列状態: m=10 {25,26}・m=11 {26,27}・
   m=12 {27,28}・m=13 {28,29}・m=14 {29,30}・m=15 {29,30}・
   m=16 {30,31}。全 witness catalog-free 検証済み
   (wcheck_2_6_11_16_witnesses.json)。
2. **(2,6,10) T=26 greedy 陰性**: 180k restarts best=25 (warm=(2,6,9)=25)。
   round15 の極大性 (埋め込み) と合わせ K=25 の傍証 (非証明)。
3. **予算−1帯の観測**: b=6 は等号 m=9 (=b+3) の後 m=10..16 で予算−1
   (25,26,27,28,29,29,30)。b=5 (等号 m=8..12 → 予算−1 m=13..17) と
   相同的。等号帯の長さは b 依存の可能性。成長 +1点/1-2層。
4. チェーン: (2,6,9)=25 は m=10 で極大だが greedy 26 (m=11) 後に復活
   (26→27 新 z 層・27→28→29 チェーン)。29 は m=15/16 で極大・
   greedy が m=16 で 30。
5. T28_279: r17 driver が ~07:20Z reset で 32/47 死亡 → 再開
   (driver279-r18.log)。07:44Z 時点 34/47・0 解。
6. **訂正 (2026-12-08 08:02Z・r17-2513 セッション・別セッションによる
   算術検証)**: 上記 3 の「m=10..16 で予算−1 (25,26,27,28,29,29,30)」は
   m=15,16 で算術的に誤り。予算 [K1755] min(m+16, 36) は m=15 で 31・
   m=16 で 32 なので、witness 下界 29・30 は **予算−2** (予算−1 は 30・31)。
   sweep report 自身の target フィールド (m=15: 30 未到達・m=16: 31
   未到達) が既に正しい。正しい観測: b=6 は m=10..14 で予算−1 (5セル)・
   m=15,16 で予算−2 に脱落。b=5 の予算−1帯は m=13..18 (m=18 下界 29 =
   cap 30 − 1 を含む 6セル) なので、相同的性は m=15 以降で不支持
   (b=6 の方が予算から早く脱落・ただし m=15,16 の greedy restarts
   60k/40k は m=10,11 の 180k/140k より少なく予算−1 witness の存在は
   排除されない)。詳細は K1846 訂正節。命題1・2 (下界・greedy 陰性) は
   影響なし。

## round17 追記2 (2026-12-08 08:10Z・b=6 列 m=15..18 延長・K1846 正誤)

1. **b=6 列延長 (検証済み witness)**: K(2,6,15) ≥ 30 (greedy seed 999・
   17.8s で reached_target・初版の 29 から更新)・K(2,6,17) ≥ 32
   (greedy・31 at 8208・32 at 39172)・K(2,6,18) ≥ 33 (greedy・
   restart 2604)。列状態: m=15 {30,31}・m=16 {30,31,32}・
   m=17 {32,33}・m=18 {33,34}。
2. **K1846 正誤**: 初版は m=15,16 の予算を 30,31 と誤算定
   (正しくは min(m+16,36) で 31,32)。「m=10..16 で予算−1」の記載は
   m=15 (−2→再実行で 30 に到達し −1 に復帰) と m=16 (−2 のまま・
   3 run 計 ~140k restarts で 31 未到達・プラトー可能性) について
   不正確だった。K1846 item は訂正版を出版。witness はすべて正しい。
3. m=16 の 30 は b=5 の 29-プラトー (m=17,18) と相同のプラトー候補。
   予算−1帯の観測は m=16 を除き維持。
4. **r17-2513 セッション follow-up (08:40Z・独立検証・seed 分散・m=16
   第4Run)**:
   - **独立検証 PASS**: 追記2 の m=15 (30点)・m=17 (32点)・m=18 (33点)
     witness を第2セッションとして witness_check.py (catalog-free
     Fraction) で再検査 → 3件とも safe (27,405/35,960/40,920 組・
     0 違反・wcheck_2_6_15_18_witnesses_r2513.json)。
   - **m=15 seed 分散のデータポイント**: (2,6,15) T=30 greedy
     200,000 restarts (seed 251301・warm: chain 29点) は best=29
     (reached_target: false・wall 1308s)。追記2 の seed 999 が 17.8s
     で到達したのと対照的 (**seed 選択の分散が restarts 数より支配的*
     という手法論的観察・greedy 陰性の解釈には複数 seed が必須)。
     証拠: greedy_2_6_15_T30_r2513_report.json。
   - **m=16 第4Run 陰性**: (2,6,16) T=31 greedy 200,000 restarts
     (seed 251302・warm: 30点 witness) は best=30 (reached_target:
     false・wall 995s)。追記2 の 3 run (~140k) と合わせ4 run
     計 ~340k restarts・4 seed で 31 点未発見 → m=16 プラトー候補
     (30 = 予算 32 − 2) を強化 (ヒューリスティック・非証明)。
     証拠: greedy_2_6_16_T31_r2513_report.json。

## round18 (2026-12-08 08:58Z・対和パッキング K1848/K1849・catalog_check 10 セル・(2,6,17) witness 追証)

1. **K1848 (対和パッキング精密化・バンド全域で空・proved)**: K1755 の
   対和必要条件（2b 行の対和が [1,2m−3] に disjoint 収容・行サイズ≤3）
   だけでは予算−1 上界はどこにも出ないことを 30 セルの完全 DFS scan で
   確定。バンド 20 セル（b=5 m=13..18・b=6 m=10..20・b=7 m=8..10）は
   すべて N=予算 で packing-feasible（witness 同梱）・較正 10 セルは
   理論どおり（計数等号セル 9 個は count-infeasible・(2,5,7) は
   packing-feasible）。予算−1 が真なら原因は対和条件の外の幾何。
   → items/K1848-sumpack-refinement-band-vacuous.md
   （sumpack_scan_20261208.json・sumpack_refine.js・sumpack_verify.py・
   Python 独立検証 ALL PASS）。
2. **K1849 (半普遍構成定理・proved・主成果)**: 1 ≤ b ≤ m ≤ 182 の全
   16,652 セルで N=予算 の対和パッキングを構成的に生成（還元補題 L1-L5:
   regime 1 m ≤ b+1 は全 m に明示構成・regime 3 は (b,3b+2) 基底 b≤60
   から単調埋め込み・regime 2 は基底移動 + b 帰納）。JS 構成エンジンと
   Python 独立再実装（コード非共有）の両方で 16,652/16,652 ALL PASS。
   計数側も b=2..30 × m ≤ 5b の 1,885 セルで予算+1 は常に計数禁止。
   系: この範囲のどのセルでも対和条件からは K ≤ 予算−1 が導けない
   （対和手法の厳密な最適性）。予算−1 の値確定は decide か幾何構造論に
   委ねられることが定理級で確定。→ items/K1849-sumpack-universal-constructive.md
   （sumpack_construct.js・sumpack_construct_verify.py・sumpack_r3bases.json・
   sumpack_construct_m182_digest.md）。
3. **catalog_check 10 セル PASS（r17 繰越⑤解消）**: (2,6,m) m=11..17・
   (2,5,m) m=18,19,20 を Python/Fraction 全 4-subset 双方向照合
   （計 ~4.1 億 subset・cat_2_6_17 は 70,058,751 subset・約 14 分）。
   全セル sets_equal・only_in_python=only_in_catalog=0
   （cat_check_2_*.json.out 10 ファイル）。
4. **(2,6,17) 32 点 witness 独立追証**: 並走出版済み（K1846 v2・6f7ed38b）
   の witness を catalog-free witness_check.py で再検証・C(32,4)=35,960 組
   0 違反（第2系統による追証）。
5. **(2,5,17) T=30 decide は長期レーンに格下げ**: 予算タイトのため代表元
   1 個だが sliceConfigs 列挙が 900s で未完（(2,7,10) T=29 と同型）。
6. **T28_279**: r18 引継ぎ（ebc92d2b）は有効・driver 生存（上記反論）。
   詳細は log/2026-12-08-dimcirc-worklist-round18-sumpack-refinement.md。

## round18 追記 (2026-12-08 09:27Z・K1850: 対和パッキングの全称化・regime-3 基底のパラメトリック構成)

1. **K1850 (全称構成定理・proved)**: regime-3 基底 (b,3b+2) のパラメトリック
   構成を発見（P2(1) 起点の P2↔P5 交互帰納・シフト +3 + 定数充填行
   {[0,1,2],[1,3,5]} / {[0,1,3],[0,5,6]}・欠落値 2/5 交互・純集合代数で証明）。
   K1849 の L1-L4 と合わせ、対和パッキングの N=予算 実行可能性が
   **全 1 ≤ b ≤ m（m 上界なし）** に拡張。対和条件からはどのセルでも
   予算−1 が導けないことが無制限に確定（K1849 の m ≤ 182 限定を除去）。
   検証: JS/Python 二重（基底 b ≤ 2000）・sweep 380,099 + 180,900 セル全 OK・
   極点セル (10000,100000)・(2,10^6) 等すべて OK。
   → items/K1850-sumpack-universal-parametric.md
   （sumpack_r3param.js・sumpack_r3param_verify.py・sumpack_universal3.js・
   univ3_sweep_*.json・univ3_spots.txt）。

## round18 追記2 (2026-12-08 09:30Z・K1851: 小箱 m=b+2 セル 3 決定・例外帯の下端は b=5)

1. **K1851 (3 セル決定・proved)**: K_circ(2,2,4) = 8・K_circ(2,3,5) = 12・
   K_circ(2,4,6) = 16（いずれも予算 4b 等号・witness 独立検証 safe・
   (2,4,6) は T=16 decide 完走 15/15 代表元 26 解）。**m=b+2 例外帯の
   予算−1 は b ≤ 4 に拡張しない**（下端は b=5・K1757 (2,5,7)=19）。
   「m=b+2 一律予算−1」型の帯定理は偽。(2,6,8) ∈ [22,24] は未決定
   （greedy 100k で 23 未発見・T=24 decide が次の一手）。
   → items/K1851-small-boxes-budget-equality.md
   （witness 3・wcheck 3・greedy 4・decide 解リスト 3・log 追記2）。

## round18 追記3 (2026-12-08 09:36Z・T24_268 事前登録: (2,6,8) T=24 decide・r18 所有)

1. **T24_268 ((2,6,8) T=24 decide・r18 セッション所有・09:30:48Z 起動)**:
   SYM_REDUCE kept=67・**34 orbit representatives**。09:35Z 時点 9/34・0 解
   (~28s/代表元・c0=1574)。**事前予測**: 0 解なら K_circ(2,6,8) ∈ {22, 23}
   （予算 24。b=6 が m=b+2 例外帯（b ≥ 5 連続）なら 23 = 予算−1・
   greedy 100k restarts で 23 未発見なので 22 = 予算−2 も除外不能）・
   解ありなら K = 24（予算等号・b ≤ 4 と同じ挙動）。
   K1851 の例外帯下端 b=5 に対し b=6 が連続帯か島（b=5,7 のみ）かを分ける。
   下界 22 は greedy witness（greedy_2_6_8_T23.json・best 22）。
   state: output/worklist/T24_268.state.json・driver268.log。

## round19 (2026-12-08 09:50Z・K_circ(2,7,9)=27 決定・b=7 列 m=11,12,13 スイープ)

1. **K_circ(2,7,9) = 27 決定 (K1852・proved・主成果)**:
   T28_279 (47 代表元) を完走・**0 解** (complete: true・
   arrangements_total=183・processed=47)。下界 27 (round15 witness) と
   合わせ値確定。事前予測 (04:32Z・結果判明前登録) 「K=27=予算 28−1」的中。
   b=7 例外帯 m=b+2 セルは b=5,6 に続き予算−1 で 3 列目の確定。
   最終レグ (代表元 42..47) は r19b・r18 第 2 driver の**両方独立完走で
   カウンタ完全一致** (二重検証・詳細は完走記録セクション)。
   証拠: T28_279.report.json・T28_279.state.json・K1852。
2. **b=7 列 m=11,12,13 スイープ (r19 所有・08:46Z 主張 614c263f・K1853)**:
   - **K_circ(2,7,12) ≥ 29** (下界 28 から更新・29点 witness
     witness_2_7_12_29.json・catalog-free C(29,4)=23,751 組 0 違反)。
     埋め込み完全 k=2 拡張で発見 (27点 + 139=(1,6,9) + 167=(1,6,11)・
     **z=10 層を飛ばす**構造)。列状態 {29,30,31} (予算 31)。
   - **K_circ(2,7,13) ≥ 30** (下界 29 から更新・30点 witness
     witness_2_7_13_30.json・greedy T=30 seed 2713004 warm 29点・
     reached_target・catalog-free C(30,4)=27,405 組 0 違反)。
     列状態 {30,31,32} (予算 32・**予算−2 に到達**・b=5 (m=17,18)・
     b=6 (m=15..18) に続き 3 列目)。29点 witness は B(2,7,13) 内で極大
     (addable 0・チェーンは m=13 で停止) だが greedy は別ルートで到達
     ((2,5,19)・(2,6,15) と同じパターン)。
   - 陰性 (ヒューリスティック・基底相対): (2,7,11) 埋め込み完全陰性
     (28点 witness は B(2,7,11) で極大・27点×2 の addable は 139 のみ・
     k=2 陰性)・greedy m=11 best=28 (seed 2711001)・m=10 best=28
     (seed 2710002)・m=12 best=29 (seed 2712003)。列状態 m=10 {28,29}・
     m=11 {28,29,30} 不変。
   - カタログ独立検証 PASS: cat_2_7_11.json (n=154・72,474 禁止組・
     22,533,126 subset・差分 0)・cat_2_7_12.json (n=168・91,310・
     32,018,910・差分 0)・cat_2_7_13.json (n=182・113,009・
     44,224,635・差分 0・09:54Z 追加検証・3 セルとも sets_equal)。
   証拠: witness×2・wcheck×2・greedy report×4・extend report×7・
   base×6・cat_check×3・K1853・log
   2026-12-08-dimcirc-worklist-round19-t28-279-takeover-b7-m11-m12.md。
3. 運用: r18 driver との並走は最終レグで二重検証として作用 (r18 反論
   08:58Z を受け r19 の引継ぎ診断は「08:43Z 時点観測としては正しいが
   不完全」と訂正済み・詳細はキューの T28_279 エントリ)。09:05Z 頃の
   foreground 300s cap 超過で r19 driver が一度死亡したが state は
   09:09:08Z 保存 (yielded=44) で損失なし・09:11:20Z 再開で完走。

## round20 (2026-12-08 10:35Zã»b=3 åã®å®çµã»b=4 å m=7..13 æ±ºå®ã»T24_268 å®èµ°è¨é²ã»K1851 æ­£èª¤)

1. **K_circ(2,3,m) åã®å®çµ (K1854ã»provedã»ä¸»ææ)**:
   **K_circ(2,3,m) = min(m+7, 18) ã âm â¥ 5 ã§ç¢ºå®**ã
   - **K_circ(2,3,9) = 16ã»(2,3,10) = 17ã»(2,3,11) = 18**ï¼ãããã
     äºç®ç­å·ã»witness ã¯ greedy 200k restarts ã§ 24s ä»¥åã«å°éã»
     catalog-free Fraction æ¤æ» safeã»witness_2_3_{9,10,11}_*.jsonï¼ã
   - **tail: K_circ(2,3,m) = 18 (âm â¥ 12)**ï¼(2,3,11) 18 ç¹ witness ã®
     id ä¿å­åãè¾¼ã¿ + 6b = 18 capã»B(2,3,12/13/20) ã§ã¹ãããæ¤æ» safeï¼ã
   m=3..8 ã¯æ¢å [K1743]ã»ä¾å¤ã»ã«ã¯ m=3 (8)ã»m=4 (10)ã
   b=2 [K1744]ã»b=5 [K1845] ã«ç¶ã 3 åç®ã®ãéå½¢å¼ + å¨ç§° tailãã
2. **K_circ(2,4,m) å m=7..13 æ±ºå® (K1854)**:
   **K_circ(2,4,m) = m+10 ã 7 â¤ m â¤ 13 ã§æç«**
   ï¼17, 18, 19, 20, 21, 22, 23ã»å¨ witness + catalog-free æ¤æ»ï¼ã
   (2,4,6)=16 [K1851] ã¨åãã **min(m+10, 24) ã 6 â¤ m â¤ 13 ã§æç«**ã
   (2,4,13) ã¯ cold greedy 200k é°æ§ â (2,4,12) 22 ç¹ witness ã®
   warm start 400kï¼seed 24130002ï¼ã§ 23 ç¹ witness ãçºè¦ã
   **(2,4,14) â {23, 24} ã¯æªæ±ºå®**ï¼budget 24 = 6b capã»24 witness ã¯
   greedy è¨ 700k restarts ã§æªçºè¦ã»(2,4,13) 23 ç¹ witness ã®åãè¾¼ã¿ã¯
   B(2,4,14) ã§æ¥µå¤§ã»ãã¥ã¼ãªã¹ãã£ãã¯é°æ§ã¯éè¨¼æï¼ã
   24 witness ã m=14 ã§è¦ã¤ããã° tail K_circ(2,4,m)=24 âmâ¥14ã
3. **ä¾å¤å¸¯æ§é **: b=3,4 ã¯ m=bï¼â2ï¼ã»m=b+1ï¼â1ï¼ã»mâ¥b+2ï¼ç­å·ï¼ã§
   deficit ãç¢ºå®ãbâ¥5 ã® m=b+2 = â1ï¼3 åé£ç¶ [K1852]ï¼ã¨å¯¾ç§çã«
   bâ¤4 ã§ã¯ m=b+2 ãç­å·ã§ãmâ¥b+2 ã®å¨ã»ã«ç­å· [K1854]ã
4. **T24_268 å®èµ°ã»K1786 ã®ç¬ç«åæ¤è¨¼ã»K1851 æ­£èª¤**:
   r18 äºåç»é² (a4c3672d) ã® (2,6,8) T=24 decide (v5 SYM_REDUCEã»
   34 orbit representative) ã **09:38:51Z ã«å®èµ°ã»0 è§£ã»complete: true**
   ï¼wall 483sã»T24_268.report.json ã driver268.log ããæ½åºãã¦åºçï¼ã
   **K1786 ã¯æ¢ã« K_circ(2,6,8)=23 ãè¨¼ææ¸ã¿**ï¼23 ç¹ witness +
   v2 T=24 decide 0 è§£ï¼ã§ãããæ¬ run ã¯ v2/v5 ã® 2 å®è£ä¸è´ã¨ãã¦
   ä¸çãç¬ç«åæ¤è¨¼ããã**K1851 åçã®ã(2,6,8) â [22,24] æªæ±ºå®ãã¯
   K1786 åç§æ¼ãã«ããèª¤è¨**ã®ããæ­£èª¤çã§æ´æ°ï¼b=7 è¡ã K1852 ã®
   27 ã«æ´æ°ï¼ãäºåç»é²äºæ¸¬ã0 è§£ãªã K â {22,23}ãã¯ K1786 ä¸ç 23 ã¨
   åãã **K=23 = äºç® 24â1 ã§çä¸­**ï¼m=b+2 ä¾å¤å¸¯ bâ¥5 é£ç¶ã®
   b=6 å´ã®åç¢ºèªï¼ã
5. ã«ã¿ã­ã°ç¬ç«æ¤è¨¼: (2,3,9/10/11)ã»(2,4,7..14) ã® 11 æ°ã«ã¿ã­ã°ã
   catalog_check.py ã§å¨ 4-subset åæ¹åç§åã»**å¨ 11 ã»ã« sets_equal**
   ï¼cat_check_2_3_9.json ç­ 11 ä»¶ã»quads 3,241/4,605/6,332/3,758/
   5,472/7,654/10,448/13,838/18,016/23,014/29,040ï¼ã
   è¨¼æ : witnessÃ10ã»wcheck_b3b4_columns.jsonï¼13 ã¨ã³ããªå¨ safeï¼ã»
   greedy_sweep_stats_b3b4.jsonã»cat_checkÃ11ã»T24_268.report.jsonã»
   K1854ã»K1851 æ­£èª¤çã»log
   2026-12-08-dimcirc-round20-b3b4-columns-t24-268-completion.mdã

## round21 pre-registration (2026-12-08 10:5xZ・BEFORE launch: T24_2414 ((2,4,14) T=24 decide)・r21 session owns)

- タスク: B(2,4,14) の T=24 decide（decide_2bm_v5・SYM_REDUCE=1・カタログ cat_2_4_14.json
  （既出版・cat_check 29,040 quads 双方向 PASS））。完了すれば (2,4,14) が単独で確定する全決定 run。
- 探索空間: count_arrangements.js (4,14,24) は total_patterns=1・kept_after_sw=1
  （行パターンは「8行すべて3点」のみ・budget 前提で他の全行パターンが排除済み・
  sw 自己対称なので orbit representative も1個）。完走 = T=24 全列挙の完了。
- 予測（launch 前登録）:
  - **0 解なら K_circ(2,4,14) = 23**（下界: (2,4,13) 23点 witness の id 保存埋め込み
    （B(2,4,14) で極大・wcheck 済み）・上界: decide）。この場合 b=4 列の m=14 が
    予算 24 に対する初の deficit セル（min(m+10,24) は m=14 で不成立）・
    b=4 tail は m≥14 の各セルで {23,24} に再開放。
  - **1 解以上なら K_circ(2,4,14) = 24**（予算等号）・tail K_circ(2,4,m)=24 ∀m≥14
    （埋め込み + 6b cap）で b=4 列が閉形式 min(m+10,24) ∀m≥6 として完結。
- 背景（ヒューリスティック・非証明）: 24点 witness は greedy 計 700k restarts
  （cold 400k + warm 300k・3 seeds）で未発見（best 23）。decide はこれに優先する。

## round21 (2026-12-08 11:1xZ・(2,4,14)=24 決着（K1755 再検証）・K1854/K1851 正誤・T24_2414 infeasibility 記録)

1. **T24_2414 ((2,4,14) T=24 decide): 事前登録 (a355c4b4) の上で launch したが
   高速レーンでは完走不能と判断して kill**（未完・状態未保存）。
   probe 計測: sliceConfigs DFS は 55s で row-0 の最初の候補すら終了せず
   （104,564 configs/55s・depthNodes=[1,323,101377,9991672,104564]）・
   c0 リスト ~3.6e7 推定・c0×c1 join も含め規模が大きすぎる。
   行パターンは「8行すべて3点」の1種のみ（total_patterns=1・sw 自己対称・
   orbit representative 1個）で、完走すれば全決定になる性質の run だった。
   計測データは長期レーンの規模見積りに利用可。
2. **(2,4,14) = 24 が決着（ただし本セッションの新規証明ではない）**:
   K1755 命題4（2026-12-06 出版）が 24 点 witness（greedy_2_4_14.json・
   6b cap 到達・m≥15 埋め込み）で既に証明済みだった。本セッションは
   witness を独立再検証（catalog-free Fraction 10,626 組 0 違反・
   独立生成カタログ 29,040 quads 交差検査 0・埋め込みスポット検査
   B(2,4,15/20) safe・witness_2_4_14_24_K1755.json・
   wcheck_2_4_14_24_K1755.json）。**b=4 列は min(m+10,24) ∀m≥6 で完結**
   （最初の全称証明は K1755 命題4）。K1755 の (2,3,11) 18 点 witness
   （b=3 tail 基底）も再検証（3,060 組 0 違反）。
3. **K1854 正誤 (d0ee17e2)**: 初版の「(2,4,14) ∈ {23,24} 未決定」は誤記
   （K1755 参照漏れ・round20 greedy 700k 陰性は witness 実在により
   ヒューリスティックの限界と確定）。定理1・2（b=3 列完結・b=4 m=7..13）
   も K1755 命題3・4の重複と判明し、独立再確認（2実装一致・witness 10件
   再発見・カタログ 11件検査）に位置づけを変更。
   **K1851 正誤追記**: 3セルの値は既刊（(2,2,4)=8 [K1743/K1744 命題2]・
   (2,3,5)=12 [K1743]・(2,4,6)=16 [K1755 命題4]）。本項の新規性は
   m=b+2 帯の枠組み・decide 独立追証・K1848/K1850 接続に限定。
4. round20 残務の a1d3df3b fetch-back 検証を完了（4ファイル全 byte-exact・
   README は remote+append 再構成一致）。
   証拠: K1854 正誤版・K1851 正誤追記版・witness_2_4_14_24_K1755.json・
   wcheck_2_4_14_24_K1755.json・log
   2026-12-08-dimcirc-round21-k1755-reverification-2414-corrections.md。

## round22 (2026-12-08 11:xxZ・(2,5,17)=30・(2,5,18)=30 決着（anneal 構造強制 SA）・K=m+12 予想の m=17/18 での反例・Sum2 mask バグ修正)

1. **K_circ(2,5,17) = 30 決定（witness + cap・全称）**: 予算定理
   [K1755] は B(2,5,17) の 30点安全集合に「全10行3点 + 30個の行対和
   (Sum2) が [1,31] で disjoint」を強制する（31値中30値を使用・欠落1）。
   構造状態の存在を exact cover 解析で確認後（例: 欠落値 30 の cover・
   有効 triple 680 個）、構造強制 SA（anneal_2bm_cap3.js・move A/B/C/D）
   を warm start（欠落値 μ=10 の exact cover から構築）で走行し
   **violated=0 の 30点 witness を発見**（seed 999・iter 139,757・
   wall 17.1s）。三重検証: (a) catalog-free Fraction 検査
   C(30,4)=27,405 組 0 違反・safe・(b) カタログ交差検査 0/94,238・
   (c) 構造検査 全行3点・Sum2 30個 disjoint・max 31≤31・欠落値 10。
   cap min(m+13,30)=30 [K1755] と一致し **K_circ(2,5,17)=30**。
   **round17 更新予想 K=m+12（m=17 で 29）は反例で反証**。
2. **K_circ(2,5,18) = 30 決定（前セッション発見・本ラウンドで記録）**:
   同じ構造強制 SA（旧版 anneal_2bm_cap.js・seed 1234・iter 25,688・
   wall 0.59s）で 30点 witness を発見（commit 6c67e745 で出版済み）。
   三重検査済み（Fraction 27,405 組 0 違反・カタログ 0/112,029・
   構造 全行3点・Sum2 30個 disjoint ≤ 33）。cap 30 と一致し
   **K_circ(2,5,18)=30**。予想の m=18 部分（=30）は的中・m=17 は反証。
3. **b=5 列の現状**: m=13 {25,26}（並走 T=26 decide 判定待ち）・
   m=14 {26,27}・m=15 {27,28}・m=16 {28,29}・**m=17 = 30**・
   **m≥18 = 30**。K=m+12 予想の生存範囲は m=13..16 に縮小。
   新しい作業予想: **K_circ(2,5,m) = min(m+13, 30)（予算等号）∀m≥13**
   （m=17,18 が新たに支持・m=14,15,16 は T=27/28/29 witness が未発見・
   T<6b では行2点を許す構造強制への一般化が必要）。
4. **ツールバグ修正（再現性に重要）**: anneal_2bm_cap.js の Sum2 mask は
   JS の `1 << s` を使用。s=31 で mask が負になり（32ビット符号付き）、
   pair-sum 31 を含む行は addRow で crash / 候補から黙って除外され、
   s=32,33 はビット 0,1 に折り返して sum 1,2 と偽衝突した。
   m=18 witness（旧ツールで発見）は独立検証済みで効力に影響なし。
   影響: m=17 では initRandom が「50試行全失敗」となる主因だった
   （sum-31 行が禁止されると 31値中30値の packing が不可能になる）。
   修正版 anneal_2bm_cap2/3.js は2語 mask [lo,hi]（sum 1..30 → lo・
   31..62 → hi）を使用。修正後 m=17 の initRandom は成功し、
   さらに move C（行間 z 交換）・move D（行全体再抽選）を追加した v3
   で witness に到達（v2 までの move A/B のみでは best=3 で停滞）。
5. エビデンス: witness_2_5_17_30.json・wcheck_2_5_17_30.json・
   scripts/anneal_2bm_cap3.js（修正+move 追加版を出版）・
   witness_2_5_18_30.json・wcheck_2_5_18_30.json（既出版）・
   K1845 更新版・log 2026-12-08-dimcirc-round22-2517-30-anneal-maskfix.md。
   エピステミック状態: 命題1・2 は witness（完全4組検査・Fraction 厳密）
   と出版済み予算定理による厳密決定。SA は発見手段（ヒューリスティック）
   であって証明の一部ではない。m=13..16 の各値は未決定のまま。

## round23 pre-registration (2026-12-08 11:02Z・BEFORE launch: b=6 cap tail (2,6,20) T=36 + T<6b 構造強制 SA 一般化 (b=5 m=14..16・b=6 m=18,19)・r23 セッション所有)

- **インシデント開示 (10:55:55Z・commit 00a05abb)**: 本セッションの最初の
  事前登録 push は get_file_contents の返り構造誤読 (result.content 配列の
  [1].resource.text でなく r.content を読み) 空本文 + 追記節のみを push し
  README を 7 秒間 clobber した。**r22 セッションの round22 push
  (10:56:02Z・cdeff57d) が clobber 前の全内容を基に復元したため実害は
  消失** (現 README は完全・当該 round23 節は消滅)。教訓: push 前に
  抽出結果が本文先頭 ("# worklist") で始まることを必ず検査する
  (本 push で実装済み)。
- **対象 1: (2,6,20) T=36 (6b cap セル・b=6 で 6b cap に届く最小 m)**:
  cap = min(20+16, 36) = 36 [K1755]。現状 {33..36} (下界 33 = m=18
  witness の id 保存埋め込み・上界 36)。**36 点 witness 発見で
  K_circ(2,6,m) = 36 (∀m ≥ 20) が tail 一括確定**。不発なら tail 未解決
  のまま (cap での deficit のヒューリスティック傍証・非証明)。
  手法: 出版済み anneal_2bm_cap3.js (2語 Sum2 mask 修正 + move C/D)。
  カタログ cat_2_6_20.json は未生成 → box_catalog.js (2 6 20) で生成し
  **catalog_check.py 独立検証 (C(240,4)=134,797,054 subset) を出版前に
  実行**。
- **対象 2: T<6b 構造強制 SA の一般化 (r22 round22 記載の未着手課題)**:
  6b 未満の cap セル (b=5 m=14..16 T=27..29・b=6 m=18,19 T=34,35) は
  行サイズ 3 固定の pigeonhole が使えず、行サイズ 0..3 のパターン探索
  (対和必要条件 [K1755・K1848]: 行 cap 3・全行内対和の [1,2m-3] 内
  disjoint は safe set の必要条件) への一般化が必要。
  warm start は K1848 sumpack_scan (b=5 m=13..18・b=6 m=10..20 の
  packing witness 同梱) から。
  **予測 (登録)**: r22 の新予想「K_circ(2,5,m)=min(m+13,30) ∀m≥13」に
  沿い b=5 m=14,15,16 は **witness 発見 → K=27,28,29 (予算等号)**。
  b=6 m=18,19 は不確実 (m=10..18 が deficit−1 帯・等号復帰地点不明)。
  いずれも witness 発見時のみ値更新 (不発は非証明)。
- **事前予測 (対象 1・全 run 実行前)**: 一次予測 **witness 発見 →
  K_circ(2,6,20)=36 (cap 等号)**。対抗仮説: deficit−1 帯の延長で 35。
  anneal/greedy 不発はいずれも排除しない (35/36 の決定判定は decide
  長期レーンに委ねる)。
- **非目標**: (2,7,8) (r22 greedy 実行中)・T26_2513 (r17 所有)・
  N(m) DP (並走セッション)・n11 レーン一式・(2,5,17) (r22 が決定済み)。

## round23 対象2結果 (2026-12-08 11:3xZ・b=5 m=14,15,16 = 27,28,29 決着（予算等号・汎用構造強制 SA）・r23 事前登録予測（11:02Z）の即時確認・r22 セッションによる独立発見)

- **帰属と開示**: r23 セッションが round23 事前登録（11:02Z）で
  「対象2: T<6b 構造強制 SA の一般化（b=5 m=14..16・b=6 m=18,19）」と
  予測「b=5 m=14,15,16 → witness 発見で K=27,28,29（予算等号）」を登録
  した後、r22 セッション（本節）が同じ round22 未着手課題に独立着手して
  いた汎用化・hunt で b=5 側の witness を発見・検証した。r23 の登録予測は
  本結果で即時確認（的中）。**対象1 (2,6,20) T=36 と対象2 の b=6 側
  (m=18,19) は r23 セッション所有のまま本セッションは未着手**。
1. **汎用ツール anneal_2bm_gen.js**: T∈[4b,6b] に行サイズ {2,3} 構造を
   一般化（行内4点は共線で常に禁止 → 行 cap 3・T=3a+2c, a+c=2b で
   c=6b−T 行が2点・対和予算 [K1755/K1848] で全行内対和の [1,2m−3]
   内 disjoint を hard constraint に強制）。move A（z 置換）/B（同サイズ
   行交換）/C（行間 z 交換）/D（行再抽選）/E（2点行の役割移動）・
   2語 Sum2 mask（round22 の 1<<31 バグ修正を継承）。
2. **K_circ(2,5,14) = 27**: 27点 witness 2個（seed 9000・470,963
   iters・7.5s / seed 509000・629,960 iters・10.1s）。三重検査
   （catalog-free Fraction C(27,4)=17,550 組 0 違反・カタログ交差 0・
   構造 行サイズ 2,2,2,3×7・Sum2 24個 disjoint・max 25≤25）。
   cap min(14+13,30)=27 と一致し K=27。**greedy 180k restarts 陰性
   （best=26）とプール相対陰性 [K1845 命題3] を反転**（非存在証明に
   ならない3度目の事例）。
3. **K_circ(2,5,15) = 28**: 28点 witness 2個（seed 8000・633,924
   iters・13.2s / seed 508000・261,614 iters・5.3s）。三重検査
   （Fraction 0 違反・カタログ交差 0・構造 行サイズ 2,2,3×8・
   Sum2 26個 disjoint・max 27≤27）。cap 28 と一致し K=28。
4. **K_circ(2,5,16) = 29**: 29点 witness 2個（seed 7000・453,652
   iters・12.2s / seed 507000・716,657 iters・19.3s）。三重検査
   （Fraction 0 違反・カタログ交差 0/78,620・構造 行サイズ 2,3×9・
   Sum2 28個 disjoint・max 29≤29）。cap 29 と一致し K=29。
5. **b=5 列の確定状態**: m=13 {25,26}（並走 decide 待ち）・
   **m=14 = 27・m=15 = 28・m=16 = 29・m≥17 = 30（全て予算等号
   min(m+13,30)）**。旧予想 K=m+12 は m=14..17 で全滅。
   新予想 K=min(m+13,30) ∀m≥13 の m≥14 部分が完全確定。
   残る未判定は m=13 のみ。
6. 方法論的注意: T<6b では行サイズ {2,3} 以外（1 を含むパターン等）も
   予算上可能だが、K の決定は「witness（三重検査済み）+ cap [K1755]」
   のみに依存し、SA の探索構造の完全性には依存しない。
7. エビデンス: witness_2_5_14_27cap{,_b}.json・
   wcheck_2_5_14_27cap.json・witness_2_5_15_28cap{,_b}.json・
   wcheck_2_5_15_28cap.json・witness_2_5_16_29cap{,_b}.json・
   wcheck_2_5_16_29cap.json・scripts/anneal_2bm_gen.js・
   K1845 更新版・log 2026-12-08-dimcirc-round23-b5-m141516-cap-witnesses.md。

## round24 pre-registration (2026-12-08 11:12Z・BEFORE launch: b=6 m=13..17 予算等号 witness hunt・本セッション（round21 レーン）所有)

- **対象（いずれも K1846 で未決定・他セッション未所有のセル）**:
  (2,6,13) T=29（現状 {28,29}）・(2,6,14) T=30（{29,30}）・
  (2,6,15) T=31（{30,31}）・(2,6,16) T=31 → T=32（{30,31,32}・deficit-2）・
  (2,6,17) T=33（{32,33}）。上界は予算定理 [K1755]
  K_circ(2,6,m) ≤ min(m+16, 36)。**各 witness 発見でそのセルが予算等号で決着**。
- **手法**: 出版済み anneal_2bm_gen.js（行サイズ {2,3} 一般化・move A-E・
  2語 Sum2 mask・r23 版をそのまま使用）。カタログ cat_2_6_13..17.json は
  既存（cat_check_2_6_1[3-7].json.out すべて独立 Python 全列挙と
  sets_equal・catalog_check 済み）。
- **事前予測（全 run 実行前・登録）**:
  - 一次予測: **m=14..17 の T=30..33 に予算等号 witness が存在し SA が発見**
    （根拠: b=5 の greedy deficit 带 m=14..16 は SA で全て反転した前例。
    b=6 の deficit-1 帯は greedy/チェーンのみに基づく）。
  - m=13（T=29・Sum2 packing 22/23 で最もタイト）は不確実・失敗なら
    deficit-1 帯の継続と整合（非証明）。
  - 対抗仮説: deficit-1 帯が b=6 で本物（全 hunt 不発）→ K1846 命題3 の
    観測を SA でも補強（いずれも非証明・セルは未決定のまま）。
  - m=16 は T=31 witness で {31,32}・T=32 witness で =32。
- **重複発見の開示**: 本セッションは (2,5,17)=30 の 30点 witness を
  r22 出版（cdeff57d・10:56Z）と独立に発見していた（seed 91001・
  iter 230,363・4.6s・ids は r22 witness と別物）。三重検査済み
  （catalog-free Fraction 27,405 組 0 違反・カタログ交差 0/94,238・
  構造 全行3点・Sum2 30個 disjoint ≤31）。**決着の帰属は r22**・
  本 witness は第二 witness としての独立傍証にのみ使用（値変更なし）。
- **非目標**: (2,6,18),(2,6,19),(2,6,20)（r23 所有）・(2,5,13) T=26
  decide（r17-2513 所有）・(2,7,8)（r22 greedy 実行中）・n11 レーン・
  N(m) DP（並走所有）。

## round24 結果 (2026-12-08 11:3xZ・b=6 m=13..17 = 29,30,31,32,33 決着（予算等号・5/5 全勝）・事前登録予測（11:12Z）的中・K1846 deficit 帯 m=13..17 反転)

1. **5 セルとも予算等号 witness を発見・三重検査済み**（ anneal_2bm_gen.js
   改変なし・catalog は既存 cat_2_6_1[3-7].json（cat_check .out 全 PASS））:
   - **K_circ(2,6,13) = 29**: seed 424242・iter 512,941・12.0s
     （seed 12345/777 は best=1 で不発）。Fraction 23,751 組 0 違反・
     カタログ 0/71,375・構造 5×3+7×2 行・Sum2 22 個 disjoint・max 23≤23。
   - **K_circ(2,6,14) = 30**: seed 12345・iter 885,859・20.4s（一発）。
     Fraction 27,405 組 0 違反・カタログ 0/87,540・構造 6×3+6×2・
     Sum2 24 個・max 25≤25。
   - **K_circ(2,6,15) = 31**: seed 777・iter 840,548・23.1s（seed 12345
     は best=2）。Fraction 31,465 組 0 違反・カタログ 0/106,015・
     構造 7×3+5×2・Sum2 26 個・max 27≤27。
   - **K_circ(2,6,16) = 32**: T=31 witness（seed 12345・463,541 iters）
     で {30,31,32}→{31,32} の後・**T=32 witness**（seed 424242・
     617,765 iters・19.8s・seed 12345/777 は best=1）で決着。
     Fraction 31,465+35,960 組 0 違反・カタログ 0/127,136×2・
     構造 7×3+5×2 / 8×3+4×2・Sum2 26/28 個・max 29≤29。
   - **K_circ(2,6,17) = 33**: seed 424242・iter 748,144・30.9s
     （seed 12345/777 は best=1/2）。Fraction 40,920 組 0 違反・
     カタログ 0/150,967・構造 9×3+3×2・Sum2 30 個・max 31≤31。
2. **事前登録予測の判定**: 一次予測「m=14..17 は witness 発見」は的中・
   「不確実」とした m=13 も的中（5/5）。対抗仮説（deficit-1 帯が本物・
   全不発）は反証。K1846 命題3 の予算−1帯観測の m=13..17 部分と
   m=16 の −2 特異点は greedy/チェーンの限界と確定。
   b=5 m=14..16（round23）に続く2例目の greedy deficit 一斉反転。
   複数 seed で best=1 停滞 → 別 seed で突破のパターンも同一。
3. **b=6 列の確定状態**: m=6..9 = 20,22,23,25・m=10 {25,26}・
   m=11 {26,27}・m=12 {27,28}・**m=13..17 = 29,30,31,32,33**・
   m=18 {33,34}・m=19 {34,35}・m=20 {33..36}（r23 所有）。
   修正予想: K_circ(2,6,m) = min(m+16,36) は m≥13 で成立の可能性が
   高い（予想・非証明）。残る deficit 帯は m=10..12 のみ
   （(2,6,10) は埋め込み極大 + greedy 180k 陰性で最も頑強）。
4. **(2,5,17) 第二 witness**: 本セッションの独立発見（seed 91001・
   iter 230,363・4.6s・r22 seed 999 witness と別物）を傍証として出版
   （witness_2_5_17_30.json・Fraction 27,405 組 0 違反・カタログ
   0/94,238・構造 全行3点・Sum2 30 個 disjoint・max 31）。
   **決着の帰属は r22（cdeff57d）**・値変更なし。
5. エビデンス: witness_2_6_1[3-7]_*cap.json（m=16 は 31cap+32cap の
   2件）・witness_2_5_17_30.json・wcheck_2_6_13_17_witnesses.json
   （7 witness 統合・全 PASS）・K1855・K1846 round24 追記・log
   2026-12-08-dimcirc-round24-b6-m1317-cap-witnesses.md。
   エピステミック状態: 5 セルの決着は witness + 予算定理 [K1755] に
   よる厳密主張。SA は発見手段（ヒューリスティック）であって証明の
   一部ではない。不発 run は非存在証明にならない。m=10..12・m=18..20
   の値は不変。標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。

## round24 addendum pre-registration (2026-12-08 11:5xZ・BEFORE launch: b=6 m=10..12 + b=7 m=10..13 予算等号 witness hunt・本セッション所有)

- round24 本編 (m=13..17) は 5/5 決着済み。残る未決定 deficit セルの
  うち他セッション未所有のものを追加登録する:
  - **b=6**: (2,6,10) T=26（{25,26}・greedy 180k 陰性 + 埋め込み極大の
    二重傍証あり・SA でも不発の可能性が最も高い）・(2,6,11) T=27
    （{26,27}）・(2,6,12) T=28（{27,28}）。
  - **b=7**: (2,7,10) T=29（{28,29}）・(2,7,11) T=30（{28,29,30}）・
    (2,7,12) T=31（{29,30,31}）・(2,7,13) T=32（{30,31,32}）。
    修正予想「m≥b+3 は予算等号」[K1852] の b=7 側 (m≥10) は未検証。
- **手法**: anneal_2bm_gen.js 改変なし・カタログ cat_2_6_10..12.json・
  cat_2_7_10..13.json（いずれも既存・cat_check 済み）。
- **事前予測 (登録)**:
  - 一次予測: b=6 m=11,12 と b=7 m=10..13 のうち**少なくとも半分で
    予算等号 witness が発見される**（b=5/b=6 の greedy deficit 一斉
    反転の前例・b=7 は m=9 の証明済み deficit があるため不確実性高）。
  - (2,6,10) T=26 は不発予測（埋め込み極大 + greedy 陰性が強い・
    不発なら deficit の傍証追加・非証明）。
  - b=7 は m=9 が証明済み deficit [K1852] のため「m≥b+3 等号」予想の
    反例候補列。SA 不発が m=10..13 で続けば予想の b=7 側は疑わしい
    （非証明・decide 長期レーン候補）。
- **非目標**: (2,6,18..20)（r23）・(2,5,13)（r17-2513）・(2,7,8)
  （r22 greedy 実行中）・n11・N(m) DP。

## round24 addendum 結果 (2026-12-08 12:0xZ・b=6 m=11,12 = 27,28 決着・b=7 m=11 ≥29・m=13 ≥31・b=7 予算ターゲット SA 広範陰性・addendum 事前登録 (f92b9955) 予測判定)

1. **決着 (2 セル・予算等号・三重検査済み)**:
   - **K_circ(2,6,11) = 27**: seed 31337・iter 843,415・13.0s
     （seed 12345/777/424242/91001 の 1.5M iters は best=1/2 不発後に
     5 seed 目で発見）。Fraction 17,550 組 0 違反・カタログ 0/45,335・
     構造 3×3+9×2 行・Sum2 18 個 disjoint・max 19=U。
   - **K_circ(2,6,12) = 28**: seed 12345・iter 382,807・7.9s（一発）。
     Fraction 20,475 組 0 違反・カタログ 0/57,400・構造 4×3+8×2・
     Sum2 20 個・max 20。
   **b=6 列の予算等号帯は m=11..17 に拡大**（m=9 も等号）。
   b=6 列で残る未決定は m=10（{25,26}）と r23 所有の m=18..20 のみ。
2. **下界更新 (2 セル・三重検査済み)**:
   - **K_circ(2,7,11) ≥ 29**（{28,29,30}→{29,30}）: seed 424242・
     iter 803,280・15.0s。Fraction 23,751 組 0 違反・カタログ
     0/72,474・構造 1×3+13×2・Sum2 16 個・max 19=U。
   - **K_circ(2,7,13) ≥ 31**（{30,31,32}→{31,32}）: seed 12345・
     iter 670,578・15.7s。Fraction 31,465 組 0 違反・カタログ
     0/113,009・構造 3×3+11×2・Sum2 20 個・max 23。
3. **SA 陰性 (ヒューリスティック・非証明・統合記録
   sa_negative_round24_addendum.json)**:
   - (2,6,10) T=26: 6 seed（各 1.5-2M iters）すべて不発 (best=1)。
     greedy 180k 陰性 + 埋め込み極大 [K1846] に加わり3重傍証。
     K_circ(2,6,10)=25 仮説を強く傍証（{25,26} 不変）。
   - b=7 予算ターゲット: (2,7,10) T=29 (3 seed・best=5)・
     (2,7,11) T=30 (3 seed・best=2)・(2,7,12) T=30 (7 seed・best=1)
     / T=31 (3 seed・best=3)・(2,7,13) T=32 (5 seed・best=2)
     すべて不発。
   - **b=6/b=7 の鮮明な対照**: b=6 予算ターゲット m=11..17 はすべて
     4 seed 以内で発見。b=7 は m=9 の証明済み deficit [K1852] に続き
     m=10..13 まで SA 耐性。修正予想「m≥b+3 予算等号」は b=7 で
     初めて怪しい（中間 T=29/31 は発見されるので deficit は小さい帯
     の可能性・いずれも非証明・decide は長期レーン候補）。
4. **addendum 事前登録予測の判定**: 一次予測「b=6 m=11,12 と b=7
   m=10..13 のうち少なくとも半分で witness 発見」→ 的中
   （b=6 2/2 + b=7 中間 2/4 で実質 4/6 セル進展）。(2,6,10) 不発
   予測 → 的中（6 seed 不発）。b=7「SA 不発が続けば予想の b=7 側は
   疑わしい」→ まさに観測（予算ターゲット全不発・非証明）。
5. エビデンス: witness_2_6_11_27cap.json・witness_2_6_12_28cap.json・
   witness_2_7_11_29.json・witness_2_7_13_31.json・
   wcheck_round24_addendum.json（4 witness 全 PASS）・
   sa_negative_round24_addendum.json・K1856・K1846 round24b 追記・
   log 2026-12-08-dimcirc-round24b-b6-m1012-b7-m1013.md。
   エピステミック状態: 決着・下界更新は witness + 予算定理 [K1755]
   による厳密主張。SA は発見手段であって証明の一部ではない。
   陰性は非存在証明にならない。標準 11×11 空盤・19 roots は全時点
   UNKNOWN・verdict 不消費。

## round24 addendum-2 (2026-12-08 12:1xZ・K_circ(2,7,12) ≥ 30（8 seed 目でブレークスルー）・b=7 観測の修正: 中間ターゲットは全成功・予算ターゲットは全不発)

1. **K_circ(2,7,12) ≥ 30**（{29,30,31}→{30,31}）: 30点 witness
   （seed 121212・iter 570,650・13.5s・7 seed 不発 (best=1) の後の
   8 seed 目で発見）。三重検査済み（Fraction 27,405 組 0 違反・
   カタログ 0/91,310・構造 2×3+12×2 行・Sum2 18 個 disjoint・
   max 21=U）。witness_2_7_12_30.json・wcheck_round24_addendum.json
   (rev2)。
2. **追試（追加 seed）**: b=7 m=11 T=30（計 6 seed 不発・best=2）・
   m=13 T=32（計 8 seed 不発・best=2）・m=12 T=31（3 seed 不発）。
3. **b=7 観測の修正（sa_negative_round24_addendum.json rev2）**:
   b=7 は**中間ターゲット（T=予算−1）は十分な seed 数で全て成功**
   （m=11 T=29・m=12 T=30・m=13 T=31）する一方、**予算ターゲットは
   3〜8 seed すべて不発**（m=10 T=29・m=11 T=30・m=12 T=31・
   m=13 T=32）。b=6 は予算ターゲット m=11..17 がすべて 4 seed 以内
   で発見。この対照と (2,7,9)=27 の証明済み deficit [K1852] から、
   **b=7 m=10..13 は本物の予算−1帯である可能性が最も強い**
   （修正予想「m≥b+3 予算等号」が初めて怪しくなる列・非証明・
   decide は長期レーン候補）。
4. b=7 列状態（最終）: m=7 = 23・m=9 = 27・m=10 {28,29}・
   m=11 {29,30}・m=12 {30,31}・m=13 {31,32}。
5. エビデンス: witness_2_7_12_30.json・wcheck rev2・negative rev2・
   K1856 追記・log round24b 追記。エピステミック状態: 下界更新は
   witness による厳密主張。陰性は非存在証明にならない。
   標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。


## round25 pre-registration (2026-12-08T11:49Z・BEFORE launch: b=8 列 m=8..12 cap-cell witness hunt owned by this session (r25))

- **対象**: b=8 列（初着手）。B(2,8,m) m=8..12 の cap セル witness hunt。
  cap [K1755] = min(m+22, 48): m=8: 30・m=9: 31・m=10: 32・m=11: 33・m=12: 34。
  既知下界（cross-b 埋め込み: B(2,7,m) ⊂ B(2,8,m)・禁止 quad は 3D 幾何
  （共円/共線）で箱パラメータ非依存のため点集合の safe 性は保存される）:
  m=9 ≥ 27・m=10 ≥ 28・m=11 ≥ 29・m=12 ≥ 30（m=8 は (2,6,8)=23 埋め込み
  ≥ 23 から開始・(2,7,8) witness は本登録時点で未確認）。
- **事前予測 (登録・全 run 実行前)**:
  - 一次予測: **(2,8,11) = 33・(2,8,12) = 34**（予算等号・修正予想
    「m ≥ b+3 予算等号」は b=8 で生存・b=7 型の拡張 deficit は b=7 固有）。
    **(2,8,10) = 31**（m=b+2 の deficit −1 は b=5,6,7 に続き継続）。
    (2,8,9) ∈ {30, 31}・(2,8,8) ∈ {27,28,29}（m=b の deficit は −2 以上）。
  - 対抗予測: b=7 型拡張 deficit 帯（予算ターゲット (2,8,11) T=33・
    (2,8,12) T=34 が広範陰性・中間ターゲットのみ発見）。
- **手法**: box_catalog.js で cat_2_8_{8..12}.json 生成 →
  catalog_check.py 独立検証（バックグラウンド）→
  anneal_2bm_gen.js (T ≥ 32) / anneal_2bm_any.js (T < 32) multi-seed hunt。
  witness は三重検査（witness_check.py catalog-free Fraction・カタログ交差・
  構造検査）。
- **非目標**: (2,6,18..20)（r23）・(2,5,13)（r17-2513）・(2,7,8)（r22 +
  T26_278 decide）・b=7 m=10..13（r24b）・n11 レーン・N(m) DP。


## round22b (2026-12-08 10:50Z session・T26_278 takeover・(2,7,8) T=26 greedy/SA 陰性)

※ 並走 round22 (11:xxZ・(2,5,17/18)・b=6 列) との番号衝突回避のため
本セッション (10:50Z) は round22b とする。(2,7,8) は round25
pre-registration の非目標で本レーン所有と明記済み。

- **T26_278 takeover (10:41Z 判定・10:51:05Z driver 起動)**: state が
  06:53Z から 3.8 時間停滞 (yielded=151・processed=78・0 解) のため
  生存判定を満たし takeover。v5 SYM_REDUCE (代表元 1,036)・
  SAVE_INTERVAL_MS=15000・heap 2048MB。
  第 1 レグ 10:51-11:29Z (yielded 151→370・0 解) は 11:29-30Z の
  環境リセットで死亡 (state は atomic rename で生存)。
  第 2 レグ 11:46Z- 再開。**12:11Z 時点: yielded=463・processed=390
  (37.6%)・0 解・driver 継続**。本セッション進捗 +312 yielded。
- **(2,7,8) T=26 greedy T2 (10:44-10:49Z)**: cold 200k (seed 278001)
  best 24・warm 23点 base 200k (seed 278002) best 24・cold 300k
  (seed 278003) best 23。計 700k restarts で 26 未到達
  (旧 greedy 1.2M 陰性 [K1787] と整合・best 24 は既知下界と同値)。
- **(2,7,8) T=26 構造強制 SA (anneal_2bm_any.js・11:32-11:44Z)**:
  (2,7,8) は Sum2 宇宙 U=2m−3=13 が極めて狭く initRandom が
  400 試行全失敗するため、決定論構成の Sum2 充足 warm start
  (12行×2+2行×1 / 1行×3+10行×2+3行×1 / 12行×2+2行×1 の 3 構成)
  で SA。7 完走 (3M×3・20M×4)・計 ~74M iteration で
  best violated 2-4 のプラトー・witness 未発見 (FLUSH 全 REFUSED)。
  b=6 列では同 SA が予算等号 witness を数十秒で発見している
  (round22-24) のに対し一貫して届かない。
  **→ K_circ(2,7,8) ∈ {24,25} 側の傍証** (ヒューリスティック・非証明。
  m=b+1 deficit が b=7 で −2 に深まる可能性)。
- **ツールバグ報告**: anneal_2bm_any.js は空行を含む warm state
  (13 行使用・1 行空) で removeRow/move F が rowMask null の行に触れて
  TypeError crash (seed 278201/278204・anneal278_r22c.log)。
  14 行全使用 warm では再現しない。ツール所有セッションの修正期待。
- **小箱スイープ重複判定**: 本セッションが並行実施していた b=2,3,4 列
  スイープ (witness 26 件・regime-1 decide 5 完走・brute-force 独立
  検証) は round20/21 (K1854) と K1743/K1744/K1755 の網羅と完全重複
  と判明したため出版せず。T24_268 fresh rerun も round20 出版済みの
  ため kill。詳細は round22b log。
- 成果物: T26_278.state.json (463 snapshot)・greedy_2_7_8_T26_*.json
  (3 件)・greedy_2_7_8_T26_r22.log・anneal278_r22{b,c}.log・
  warm278_{structure,A,B,C}.json・log
  2026-12-08-dimcirc-worklist-round22b-t26-278-resume.md。
- 次回実行: state の saved_at 停滞 (15s+) 確認後に同一 driver で
  resume。完走 0 解なら K_circ(2,7,8) ∈ {24,25}・解ありなら =26。

## round26 pre-registration (2026-12-08 12:2xZ・BEFORE launch: b=9 列 m=8..12 cap-cell witness hunt owned by this session (r26)・K1755 全分支 cap の m<b+2 適用訂正: (2,8,8) ≤ 29)

- **cap 訂正の開示 (r25 round25 pre-registration への影響・非新規・K1755 の適用)**:
  round25 (11:49Z) は b=8 cap を min(m+22, 48) と記載したが、これは K1755
  予算定理の**線形領域形 (m ≥ b+2)**。m < b+2 では**全分支公式**
  **K_circ(2,b,m) ≤ min(2b + min(2b, 2m−3) + floor(max(0, 2m−3−2b)/2), 6b)**
  [K1755 命題2] を使う必要がある:
  - **(2,8,8): cap = 29 (not 30)** (U=2m−3=13, 2b=16 → 16+13+0)。
    よって **K_circ(2,8,8) ≤ 29 が K1755 から直ちに従う**。T=30 の
    構造探索 (行 cap 3 + Sum2 disjoint) は必要条件レベルで実行不可能
    (n3=0..2 の全プロファイルで 3k3+k2 ≤ 13 と 2k3+k2 ≥ T−14 が両立しない)。
    r25 の T=30 hunt (実行済みなら) は結果に関わらず 0 解が保証される。
    r25 の予測区間 {27,28,29} は不変・上限 29 に確定。
  - (2,8,9): 両公式とも 31 (差異なし)。(2,8,10..12): 線形領域 m ≥ b+2=10
    (差異なし)。b=8 で影響するのは m=8 のみ。
  - b=9 列の cap も全分支公式から: **m=8: 31** (線形形 33 から −2)・
    **m=9: 33** (同 34 から −1)・m=10: 35・m=11: 36・m=12: 37 (線形と一致)。
  - 機械確認: scripts/sumpack_ub.js (全分支 cap 計算・n3 前列挙)・
    b=5..12 × m=b−1..3b の 152 セルを独立 Python 全 (n3,n2,n1) 列挙と照合
    (sumpack_ub_verify.py) 全 PASS・既知決定セル ((2,7,7)=23 ≤ 25・
    (2,6,8)=23 ≤ 24・(2,5,13) ≤ 26 等) と整合・実 witness 7 件の
    必要条件スポット検査 PASS (sumpack_ub_table.jsonl・
    sumpack_ub_verify.jsonl・round26 log に記録)。
- **対象**: b=9 列 (初着手・r26 セッション所有)。B(2,9,m) m=8..12 の
  cap セル witness hunt。
- **下界 (cross-b 埋め込み・本登録前に実施・検証済み)**: B(2,b',m) ⊂
  B(2,9,m) (b' ≤ 7・同一 (x,y,z) 点集合・禁止 quad は 3D 共円/共線で
  箱パラメータ非依存)。witness_check.py catalog-free Fraction 全 4 組
  検査 PASS (base_2_9_{8..12}_*.json 5 件):
  m=8 ≥ 23 ((2,6,8)=23 [K1786] 経由)・m=9 ≥ 27 ((2,7,9)=27 [K1852])・
  m=10 ≥ 28 ((2,7,10) 28点 [round14])・m=11 ≥ 29 ((2,7,11) 29点
  [K1856])・m=12 ≥ 30 ((2,7,12) 30点 [round24 addendum-2])。
  セル: m=8 {23..31}・m=9 {27..33}・m=10 {28..35}・m=11 {29..36}・
  m=12 {30..37}。
- **事前予測 (登録・全 run 実行前)**:
  - 一次予測: **(2,9,11) = 35 (m=b+2 deficit −1・b=5 (m=7), b=6 (m=8),
    b=7 (m=9) と同じパターン)**。**(2,9,12) = 37 (m=b+3 予算等号・
    b=5 (m=8), b=6 (m=9) と同じ・b=7 型の拡張 deficit は b=7 固有と仮定)**
    (b=8 (2,8,11) は r25 予測 33 等号・結果参照)。
    (2,9,10) = 34 (m=b+1 deficit −1)。(2,9,9) = 31 (m=b deficit −2)。
    (2,9,8) = 29 (m=b−1 deficit −2・m=b−1 セルは b=9 が初観測で根拠薄く
    最も不確実)。
  - 対抗予測: (a) b=7 型拡張 deficit 帯 ((2,9,12) T=37 が広範陰性・
    中間 T=36 のみ発見)。(b) m=b+2 deficit の消滅 (b=8 で (2,8,10)=32
    等号なら m=b+2 deficit は b≤7 固有→(2,9,11)=36)。
  - 不発はいずれも非証明 (deficit の傍証のみ・decide は長期レーン候補)。
- **手法**: box_catalog.js で cat_2_9_{8..12}.json 生成 (N=144..216) →
  catalog_check.py 独立検証 (バックグラウンド・出版前完了) →
  anneal_2bm_any.js (T<36: m=8,9,10) / anneal_2bm_gen.js (T≥36: m=11,12)
  multi-seed hunt。witness は三重検査 (witness_check.py catalog-free
  Fraction・カタログ交差 0・構造検査 (行サイズ・Sum2 disjoint ≤ 2m−3))。
- **非目標**: b=8 列 m=8..12 (r25)・(2,6,18..20) (r23)・(2,5,13) (r17-2513)・
  (2,7,8) (r22+T26_278)・b=7 m=10..13 (r24b)・n11 レーン・N(m) DP
  (並走)。

## round27 pre-registration (2026-12-08 12:5xZ・BEFORE launch: b=7 budget-target re-hunt with any2 (tool-gap follow-up) + (2,6,10) T=26・r27 session owns)

- **動機 (round25 tool-gap 発見の系)**: r24b の b=7 予算ターゲット SA 陰性
  ((2,7,10) T=29・(2,7,11) T=30・(2,7,12) T=31・(2,7,13) T=32) と
  (2,6,10) T=26 陰性は**すべて anneal_2bm_gen.js ({2,3}-行制限版)** による
  (sa_negative_round24_addendum.json: tool = "published r23 version, unmodified")。
  round25 は同ツールの {2,3}-行制限が実際の witness を落とすことを
  (2,8,12) T=32 で実証した (gen 3 seed 1.2M iters 不発 vs any2 seed 777
  1.05M iters 25.3s で発見・発見 witness は 1-行 3 本を含むプロファイル
  (3,10,3))。**b=7 予算セルの陰性はツールギャップのアーティファクトの
  可能性が残る**ため、1-行を含む 0..3 パターン空間 + move E/F の
  anneal_2bm_any2.js (round26 修正版・空行 rowMask バグ修正済み) で再探索する。
- **対象 (r27 セッション所有・r24b の完了済み結果 (12:1xZ 出版) の上の追試)**:
  - (2,6,10) T=26 (セル {25,26}・cap m+16=26 [K1755])
  - (2,7,10) T=29 (セル {28,29}・cap m+19=29)
  - (2,7,11) T=30 (セル {29,30}・cap 30)
  - (2,7,12) T=31 (セル {30,31}・cap 31)
  - (2,7,13) T=32 (セル {31,32}・cap 32)
  witness 発見ならそのセルは予算等号で即決定 (witness + K1755 cap)。
  b=7 で 4 セルとも等号なら deficit 帯は m=8,9 に縮小し、修正予想
  「m≥b+3 予算等号」は b=7 で復活する。
- **事前予測 (登録・全 run 実行前)**:
  - 一次予測: **5 ターゲットのうち少なくとも 2 つで any2 が予算 witness を
    発見** (tool-gap 仮説: r24b 陰性は {2,3}-行制限のアーティファクト)。
    中でも (2,6,10) T=26 は gen 6 seed で best=1 (最接近)・埋め込み極大は
    greedy witness 由来で any2 空間の外の 1-行プロファイルを排除しない。
  - 対抗予測: 本物の deficit 帯 (b=7 T=29..32 が any2 多 seed でも不発なら
    「b=7 m=10..13 は予算−1帯」仮説が強化される・非証明)。
- **手法**: anneal_2bm_any2.js・各ターゲット seed
  12345/777/31337/121212/424242/999983 の 6 seed × 2M iters
  (不発なら追加 seed)。FLUSH_FILE witness は三重検査
  (witness_check.py catalog-free Fraction・カタログ交差 0・構造検査
  (行サイズ 0..3・Sum2 disjoint ≤ 2m−3))。
- **非目標**: b=8 m=8..12 (r25)・b=9 m=8..12 (r26)・(2,6,18..20) (r23)・
  (2,5,13) (r17-2513)・(2,7,8) (r22+T26_278)・n11 レーン・N(m) DP (並走)。

## round27 addendum pre-registration (2026-12-08 13:0xZ・BEFORE launch: b=7 列 m=14..17 sweep (新規セル・r27 session owns))

- **対象**: b=7 列の未着手セル m=14..17 (r24b の所有は m=10..13 までで
  完了済み・m=14..17 は無主)。B(2,7,m) の cap [K1755 線形領域] =
  min(m+19, 42): m=14: 33・m=15: 34・m=16: 35・m=17: 36。
  既知下界: (2,7,13) 31点 witness [round24 addendum] の id 保存埋め込みで
  全セル ≥ 31。セル: m=14 {31,32,33}・m=15 {31..34}・m=16 {31..35}・
  m=17 {31..36}。
- **事前予測 (登録・全 run 実行前)**:
  - 一次予測: **予算等号 witness (T=cap) が 4 セルのうち少なくとも 2 つで
    any2 が発見** (b=6 m=13..17 は全て予算等号・b=7 の m=10..13 陰性が
    tool-gap なら m≥14 でも等号が復活するはず)。
  - 対抗予測: b=7 は m=10..17 まで予算−1帯が継続 (any2 不発・中間
    T=cap−1 のみ発見)。この場合「b=7 の deficit 帯は b 固有の長い帯」
    仮説が強化 (非証明)。
- **手法**: 新規カタログ cat_2_7_{14..17}.json を box_catalog.js で生成済み
  (12:55-13:00Z・N=196/210/224/238)。catalog_check.py 独立検証は
  バックグラウンドで実施 (出版前完了)。anneal_2bm_any2.js・各ターゲット
  6 seed × 2M iters・witness は三重検査。
- **非目標**: b=8 m=8..12 (r25)・b=9 m=8..12 (r26)・(2,6,18..20) (r23)・
  (2,5,13) (r17-2513)・(2,7,8) (r22+T26_278)・b=7 m=10..13 (r24b 完了
  済み・r27 は tool-gap 追試のみ)・n11 レーン・N(m) DP (並走)。
## round25 結果 (2026-12-08 13:05Z・転置対称性 K_circ(2,b,m)=K_circ(2,m,b)・b=8 列 m=5,6 決定 + m=8..12 初期化・cross-b 単調補題・埋め込み下界 7 件・カタログ 5 箱独立検証・cap/中間セル SA 広範陰性・r25 セッション所有・事前登録 fcb95181 予測判定)

- **転置対称性 (proved・K1858)**: 鏡映 τ(x,y,z)=(x,z,y)（平面 y=z
  に関する反射・等長変換）は B(2,b,m) → B(2,m,b) 全単射で共線・
  共円を保存 → **K_circ(2,b,m) = K_circ(2,m,b)**。既刊対称性枠組み
  (x 反転・y 反射) は単一箱内のみで、箱をまたぐ対称性は repo 未言及
  だったため明示化。即時帰結 (τ 像 witness は全て catalog-free
  検査 0 違反・witness_2_{8_5_21,8_6_23,9_7_27,9_8_27}_transposed.json・
  wcheck_transpose_b8.json):
  **(2,8,5) = 21** [(2,5,8)=21・K1757]・**(2,8,6) = 23**
  [(2,6,8)=23・K1786]・**(2,9,7) = 27** [(2,7,9)=27・K1852]・
  (2,8,7) = (2,7,8) ∈ {24,25,26}（T26_278 で同時決定）・
  **(2,9,8) = (2,8,9) ∈ {27,31}（r26 の下界 25 → 27 に更新・
  両レーン探索の共有可能)**。
  特筆: (2,8,5) の行ベース cap は 23 だが真値 21（転置先の行条件 =
  元の箱の列条件がより強い）。行ベース予算定理は m < b セルで
  最適でない具体例。
- **cross-b 単調補題 (proved)**: 禁止 quad（4 点の 3D 共線/共円）は
  点の座標のみで決まり箱パラメータ非依存 → b ≤ b' なら
  B(2,b,m) ⊂ B(2,b',m) で safe は保存 →
  **K_circ(2,b',m) ≥ K_circ(2,b,m)**。id は b 依存で保存されないが
  点集合としては同じ。埋め込み後に witness_check.py
  (catalog-free Fraction) で再検証する運用。
- **埋め込み下界 7 件 + SA 発見 1 件 (厳密・witness 検査済み)**:
  (2,8,8) ≥ 25（(2,7,8) 25点 [round22b 12:28Z]・本セッションが
  独立再検証 12,650 組 0 違反）・(2,8,8) ≥ 23（(2,6,8)=23 [K1786]・
  下位互換）・(2,8,9) ≥ 27（[K1852]）・(2,8,10) ≥ 28（[round14]）・
  (2,8,11) ≥ 29（[K1856]）・**(2,8,12) ≥ 32（本セッション SA 発見
  2 件・#1 anneal_2bm_any2.js seed 777 プロファイル (3,10,3)
  （1-行 3 本）・#2 anneal_2bm_gen.js seed 121212 プロファイル
  (0,16,0)（全 2-行）・独立な点集合・各 35,960 組
  0 違反・可能域 {30,34}→{32,34})**・(2,8,13) ≥ 31（[K1856]）。
  wcheck_b8_bases.json（7 基底・全 safe）。
- **cap 訂正の独立確認**: round26 pre-reg が開示した
  (2,8,8) cap 30→**29**（K1755 命題2 全分支公式・m < b+2）を
  sumpack_ub.js 再実行で独立確認 (m=8..13: 29/31/32/33/34/35)。
  m=8 T=30 は必要条件レベルで実行不可能。m=8/m=9 の cap は
  プロファイル一意 + Sum2 完全充填（ペア和が [1,U] 一重被覆・
  完全充填ペア系は m=8 で 5,184 通り・m=9 で 82,944 通り）。
- **b=8 カタログ 5 箱の独立検証**: cat_2_8_{8..12}.json
  （禁止 quad 45,792/63,484/84,680/109,268/137,544）を
  新ツール catalog_check2.js（catalog_check.py の外心陽解
  パイプラインの整数演算 JS 移植・box_catalog.js の rank+minor
  法と独立）で 5 箱全て双方向差分 0・sets_equal
  (cat_check2_b8_all.json)。m=8・m=9 は catalog_check.py
  (Python/Fraction) とも完全一致 (cat_check_2_8_8.json.out・
  cat_check_2_8_9.json.out・m=8 は 3 実装一致で checker 較正)。
  m=10・m=11・m=12 も catalog_check.py で完全一致 (26,294,360・
  38,630,900・54,870,480 subset・双方向差分 0・sets_equal・
  cat_check_2_8_{10,11,12}.json.out)。**b=8 の 5 カタログは
  3 実装 (box_catalog.js・catalog_check2.js・catalog_check.py)
  完全一致で検証完了**。
- **ツールバグ修正 (2件)**:
  (1) anneal_2bm_any.js の initRandom が予算実行不可能パターンを
  生成し続け tight budget で 400/400 失敗（b=7 m=12 T=30 既知
  witness セルで再現）→ 修正版 anneal_2bm_any2.js（実行可能
  パターン (a,c,d) 全列挙 + 直接サンプリング・b=7 m=12 T=30 で
  init 成功 best=1 で較正）。
  (2) r22b 報告の空行 TypeError クラッシュを any2 で再現
  （m=8 T=28）→ rowMask の空行表現を null → 共有 maskEmpty に
  変更して修正・回帰確認済。
  また anneal_2bm_gen.js の {2,3} 行制限は 1-行を含む予算実行可能
  パターン（b=8 T=33 の (2,13,1) 等）を探索しないことを特定
  （cap プロファイルが 1-行を含むセルには any2 が必要）。
- **Sum2 完全充填 cap セルの warm start 手法 (新・
  make_warm28.js)**: m=8 T=29・m=9 T=31 は完全充填のため
  initRandom が失敗する（SA 空間の構造的事実）。和 s → ペア
  (⌊(s−1)/2⌋, s−⌊(s−1)/2⌋) の決定論構成 + 行 permute で
  Sum2-perfect warm state を生成（warm28_*.json 5 件・Python
  検査: 行 cap 3・Sum2 disjoint・完全被覆）。
- **SA 探索 (ヒューリスティック・非証明)**: cap ターゲット
  （m=8 T=29・m=9 T=31 warm・m=10 T=32・m=11 T=33・m=12 T=34）と
  中間ターゲット（m=12 T=32/33・m=11 T=32・m=10 T=31・m=9 T=30・
  m=8 T=28）に構造強制 SA 計 50+ run。
  **m=12 T=32: gen は 1.2-2M iters × 4 seed で best=1 プラトー
  だったが 4M iters (seed 121212) で (0,16,0) witness を発見
  （#2）・any2 は 1.05M iters (seed 777) で (3,10,3) witness を
  発見（#1・1-行 3 本は gen の {2,3} 空間に存在せず原理的に
  到達不能）**。教訓: gen の短バジェット陰性は iteration
  budget のアーティファクトで 4M で覆る・SA 陰性の解釈は
  iteration budget とパターン空間制限の両方を考慮する必要が
  ある。残る cap・中間ターゲットは不発: 最接近 m=12 T=33
  best=2 (4M)・m=11 T=32 best=3。詳細は sa_negative_b8.json。
  b=7 型「予算ターゲット全不発・中間は発見」パターンとの比較は
  m=11 T=33・m=12 T=34 の継続観察待ち。
- **事前登録予測の判定 (11:49Z 登録・全 run 完了後)**:
  一次予測 (2,8,11)=33・(2,8,12)=34（予算等号）は witness 不発
  で未検証（反証なし・(2,8,12) は {32,34} に狭窄）。
  (2,8,10)=31 (deficit −1) は T=32 cap が不発で未検証。
  (2,8,8) ∈ {27,28,29} は下界 25 まで狭窄 (round22b 埋め込み)。
  対抗予測（b=7 型拡張 deficit 帯）は cap・中間とも不発のため
  判定材料なし。いずれの予測も決着せず・次回継続。
- **b=8 列状態 (round25 終了時)**: m=5 **21 決定**・m=6 **23 決定**
  （転置）・m=7 {24,25,26}（= (2,7,8)・T26_278 で決定予定）・
  m=8 {25,29}・m=9 {27,31}・m=10 {28,32}・m=11 {29,33}・
  m=12 **{32,34}**・m=13 {31,35}（m=13 は埋め込み下界 + cap のみ・
  探索未実施）。
- 成果物: base_2_8_*.json 7 件・witness_2_8_12_32.json・
  witness_2_8_12_32b.json・witness_2_{8_5,8_6,9_7,9_8}_*_transposed.json
  4 件・witness_2_12_8_32{,b}_transposed.json 2 件・
  wcheck_b8_bases.json・wcheck_transpose_b8.json・
  cat_check2_b8_all.json・cat_check_2_8_{8..12}.json.out・
  sa_negative_b8.json・warm28_*.json 5 件・
  scripts: transpose_2bm.js・catalog_check2.js・anneal_2bm_any2.js・
  make_warm28.js・K1857・K1858・log 2026-12-08-dimcirc-round25-b8-column.md。
- エピステミック状態: 補題は証明付き。下界は witness による厳密
  主張。カタログ検査は有限全列挙の機械検証。SA 陰性は非証明の
  傍証。標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- 次回実行: m=12 T=33/T=34・m=11 T=33 の追加 seed・長バジェット
  (4M+) run (m=12 T=32 の 4M 発見例が示すように短バジェット陰性は
  反転可能)・m=13 の探索・(2,8,8) T=29 完全充填構造
  (5,184 ペア系 × 行割当) の decide 前調査は長期レーン候補。

## round28 pre-registration (2026-12-08 13:3xZ・BEFORE launch: T26_278 takeover + b=8 m=13 cell init + b=8 cap/intermediate long-budget re-hunt owned by this session (r28))

- **T26_278 takeover claim (BEFORE relaunch)**: state saved_at=12:30:48Z から 60 分以上
  停滞 (SAVE_INTERVAL_MS=15・生存判定規則 [r22b] を満たす)。yielded=611/1,036
  (59.0%)・processed=538・0 解。最新 main (HEAD 2195a847 13:19Z) に 12:30Z 以降の
  T26_278 claim は存在しない (commits 13:0xZ は r27 b=7 m=14..17 登録のみ)。
  r22b の「次回実行: state の saved_at 停滞 (15s+) 確認後に同一 driver で resume」
  の指示に従い takeover。driver は scripts/driver278_r22.sh と同一コマンド
  (v5 SYM_REDUCE=1・RESUME_FILE・SAVE_INTERVAL_MS=15000・FLUSH_FILE・heap 2048MB)。
  判断規則 (変更なし): 完走 0 解なら **K_circ(2,7,8) = 25** (下界 25 [round22b] と
  上界 26 [K1787 命題2] で確定)・転置 [K1858] で **(2,8,7) = 25 も同時決定**。
  解ありなら K_circ(2,7,8) = 26・(2,8,7) = 26 (witness は最初の 1 件で
  witness_check.py 検証の上出版して driver 停止)。
  事前予測 (登録): **完走 0 解 (K_circ(2,7,8) = 25)**。根拠: 611/1,036 で 0 解・
  greedy 累計 1.9M restarts・SA ~76M iters の T=26 陰性 [round22b]・
  25 点 witness の B(2,7,8) 内極大性。
- **b=8 m=13 セル初期化 (埋め込み・本登録前に検証済み・厳密)**:
  (2,8,12) 32 点 witness 2 件 [round25] の id 保存埋め込み
  (B(2,8,12) ⊂ B(2,8,13)・id = x+2(y+8z) は m 非依存・禁止 quad は 3D 座標のみで
  決定 → safe 性は保存) を witness_check.py (catalog-free Fraction) で再検証:
  両 witness とも size=32・C(32,4)=35,960 組 0 違反
  (witness_2_8_13_32_from_2_8_12.json・witness_2_8_13_32b_from_2_8_12.json・
  wcheck_2_8_13_embed32.json)。
  **主張 (厳密): K_circ(2,8,13) ≥ 32** (round25 出版の ≥ 31 から更新。
  m 単調性 K_circ(2,b,m) ≤ K_circ(2,b,m+1) の b=8 適用)。
  セル {31,35} → **{32,35}** (cap 35 [K1755 線形領域 m ≥ b+2])。
- **対象 (r28 セッション所有)**:
  (1) b=8 m=13 SA hunt (T=33・34・35。cat_2_8_13.json を box_catalog.js で生成 →
  catalog_check2.js 独立検証 (出版前完了))。
  (2) m=12 T=33・T=34・m=11 T=33 の長バジェット (8M+ iters) multi-seed 再探索
  (round25 lesson「短バジェット陰性は iteration budget のアーティファクト」の
  適用・any2 は 0..3 行パターン全空間を走る)。
- **事前予測 (登録・全 run 実行前)**:
  - 一次予測: **(2,8,13) = 35** (m ≥ b+3 予算等号・修正予想)。**m=12 T=33 は
    8M+ バジェットで発見** (m=12 T=32 は 4M で発見・T=33 の 4M best=2 は接近) →
    (2,8,12) ∈ {32,34} → {33,34} に狭窄。
  - 対抗予測: (a) (2,8,13) は中間 T=33/34 のみ発見・cap T=35 不発
    (b=7 型 deficit 帯の b=8 版)。(b) m=12 T=33 不発 ((2,8,12) が予算−1帯
    {32,33} の可能性・非証明)。
- **手法**: anneal_2bm_any2.js (実行可能パターン全列挙 init・空行 rowMask バグ
  修正済み [round25])・seed 12345/777/31337/121212/424242/999983・8M iters から開始
  (不発なら追加 seed・バジェット増)。FLUSH witness は三重検査
  (witness_check.py catalog-free Fraction・カタログ交差 0・構造検査
  (行サイズ 0..3・Sum2 全行 disjoint ⊆ [1,2m−3]))。
- **非目標**: b=9 m=8..12 (r26)・b=7 m=10..17 (r24b/r27)・(2,7,8) SA (r22b 完了)・
  (2,6,18..20) (r23)・(2,5,13) (r17-2513)・n11 レーン・N(m) DP (並走)。

## round29 pre-registration (2026-12-08 13:5xZ・BEFORE launch: b=10 列 m=8..13 初期化 + cap/中間セル SA hunt・r29 セッション所有)

- **対象**: b=10 列 (初着手・r29 セッション所有)。B(2,10,m) m=8..13。
- **cap (K1755・全分支公式 m<12 / 線形公式 m≥12・cap_b10.py で (n3,n2,n1)
  プロファイル独立列挙と照合 6/6 一致)**:
  m=8: 33・m=9: 35・m=10: 37・m=11: 39・m=12: 40・m=13: 41
  (いずれも 6b=60 は非拘束・best profile は m=13 のみ (1,19,0)・他は 3-行 0)。
- **転置 (K1858) による既知セル**: (2,10,5) = 23 [(2,5,10)・K1840]・
  (2,10,6) ∈ {25,26} [(2,6,10)]・(2,10,7) ∈ {28,29} [(2,7,10)]・
  (2,10,8) = (2,8,10) ∈ {28,32} (r25 セル)・(2,10,9) = (2,9,10)
  (r26 が下界 27 を出版済みのセル・cap 35)。
  **m=8, 9 は転置先が r25/r26 所有セルのため本レーンの SA 対象外**
  (重複回避)。SA 対象は m=10..13 (b=10 が小さい座標の新規セル)。
- **転置 sharpened cap (系・K1858+K1755)**: K_circ(2,b,m) ≤ min(C(b,m), C(m,b))
  (C = K1755 全分支 cap)。b=10 では m=8 のみ sharpen: cap 33 → **32**
  ((2,8,10) 線形 cap 32 が拘束)。m ≤ b−2 セルでは転置先の線形 cap b+3m−2 が
  行ベース cap 2b+2m−3 より真に強い (r25 の (2,8,5)=21 観測の一般化)。
- **下界 (cross-b 埋め込み・本登録前に実施・検証済み)**:
  B(2,b0,m) ⊂ B(2,10,m) (b0 ≤ 8・座標保存埋め込み・id は b 依存で再エンコード)。
  witness_check.py catalog-free Fraction 全 4 組検査 9 base すべて safe
  (wcheck_b10_bases.json):
  m=8 ≥ 25 ((2,7,8) 25点 [round22b])・m=9 ≥ 27 ((2,7,9) [K1852])・
  m=10 ≥ 28 ((2,7,10) [round14])・m=11 ≥ 29 ((2,7,11) [K1856])・
  m=12 ≥ 32 ((2,8,12) 32点 2件 [round25]・(2,7,12) 30点)・
  m=13 ≥ 32 ((2,8,13) [round28 登録 witness]・(2,7,13) 31点)。
  セル: m=8 {25,32}・m=9 {27,35}・m=10 {28,37}・m=11 {29,39}・
  m=12 {32,40}・m=13 {32,41}。
- **事前予測 (登録・全 run 実行前)**:
  - 一次予測: **(2,10,12) = 39** (m=b+2 deficit −1・b=5 (m=7), b=6 (m=8),
    b=7 (m=9) と同じパターン)。**(2,10,13) = 41** (m≥b+3 予算等号・
    修正予想。b=8 (2,8,13) は r28 が探索中・b=10 は第 2 データポイント)。
    (2,10,10) ≤ 35 (m=b deficit は b ≤ 6 で −2・b=7 で −3 [K1838]・
    b=10 は −2 以上と予測)。(2,10,11) ∈ {37,38} (m=b+1 deficit −1 予測)。
  - 対抗予測: (a) b=7 型拡張 deficit 带 ((2,10,13) T=41 が広範陰性・
    中間 T≤40 のみ発見)。(b) m=b+2 deficit の消滅 (b=8 (2,8,10) が
    等号 32 なら) → (2,10,12) = 40。
  - 不発はいずれも非証明 (deficit の傍証のみ・decide は長期レーン候補)。
- **手法**: box_catalog.js で cat_2_10_{8..13}.json 生成 (較正: (2,7,9)
  n=126・quads=42,279 再現 PASS。生成済み: m=8 n=160 quads=84,680・
  m=9 n=180 quads=119,629) → catalog_check2.js 独立検証 (全 6 箱) →
  catalog_check.py (Python/Fraction) は m=8, 9 を出版前完了・m=10..13 は
  バックグラウンド継続 (C(200,4)=64.7M〜C(260,4)=197M subset・次回持越し可)。
  anneal_2bm_any2.js (0..3 行パターン全空間・r25 修正版) multi-seed hunt。
  witness は三重検査 (witness_check.py catalog-free Fraction・カタログ交差 0・
  構造検査 (行サイズ 0..3・Sum2 全行 disjoint ⊆ [1,2m−3]))。
- **非目標**: b=8 列 (r25/r28)・b=9 列 (r26)・b=7 m=10..17 (r24b/r27)・
  (2,6,18..20) (r23)・(2,5,13) (r17-2513)・(2,7,8) (r22+T26_278+r28)・
  n11 レーン・N(m) DP (並走)。

## round27 結果 (2026-12-08 14:1xZ・**K_circ(2,7,16) = 35 決定** (転置で (2,16,7) = 35 も) + b=7 cap セルの行プロファイル 2 分類 (機械検証全称) + full-cover warm 構成 (構成的) + 予算ターゲット any2/warm 再探索広範陰性 (tool-gap 仮説の反証) + b=7 m=14..17 初期化・r27 セッション所有・事前登録 0f98ff1e/80316771 予測判定)

- **行プロファイル 2 分類 (proved・有限全列挙・profile_scan27.py)**: 安全
  T-集合の必要条件 (K1759: 行サイズ ≤ 3・K1755/K1848: 全行 Sum2
  pairwise disjoint ⊆ [1, 2m−3]・行数 2b・Σs_i = T) を満たす行サイズ
  プロファイル (n3,n2,n1,n0) を全列挙したところ、**b=7 の全 cap セル
  m=10..17 と (2,6,10) の予算 T=cap に feasible プロファイルは
  ちょうど 2 つ**: gen-reachable (Sum2 使用 U−1) と full-cover
  (Sum2 使用 U ちょうど・プロファイル (m−8, 21−m, 1, 0) at b=7)。
  0-行・1-行を含むプロファイルは full-cover 側にのみ出現 → any2 の
  0..3 全パターン空間はこの 2 プロファイルで漏れなく被覆
  (profile_scan27.json)。**予算 witness はこの 2 プロファイルの
  いずれかでなければならないことが証明された** (witness の存在
  自体は未解決のまま)。
- **b=8/9 への波及 (proved・profile_scan_b8b9.json・r25/r26 所有セルの
  補強)**: 行ベース線形 cap T=3b+m−2 での列挙で
  **(2,8,8) T=30: 0 プロファイル → K_circ(2,8,8) ≤ 29**、
  **(2,9,9) T=34: 0 プロファイル → K_circ(2,9,9) ≤ 33**、
  (2,9,8) T=33: 0 プロファイル → K ≤ 32 (r26 full-branch cap 31 より
  弱いが独立に整合)。0 プロファイル = 必要条件を満たす行割り付けが
  存在しないことの全列挙証明で、**予算到達不能の別証明**
  (r26 の full-branch cap 修正と独立な手法による再現・一致)。
  (2,8,9) T=31 と (2,9,10) T=35 は **full-cover のみ** → この 2 セルの
  予算 witness 探索は full-cover warm start に集中すればよい
  (r25/r26 レーンへの構造的寄与)。
- **full-cover warm 構成 (構成的・make_warm27.js)**: 上記 2 プロファイル
  のうち full-cover 側の初期状態を Sum2-perfect (全 sum スロット
  使用) 構成で決定論的に生成 (b=7 m=10..17 予算+中間・(2,6,10)・
  44 状態・warm27_*.json・全状態 Sum2 disjoint 検査済み)。
  full-cover プロファイルの実行可能性 (空でないこと) の構成証明。
- **予算ターゲット再探索 (heuristic・非証明・事前登録 0f98ff1e)**:
  r24b 陰性が tool-gap アーティファクトかを検定する目的で、
  anneal_2bm_any2.js (0..3 全行パターン・round26 fix 2b 済み) の
  cold 6 seed × 2M iters + full-cover warm 8 run (4 warm × 2 seed)
  を実行。**m=10..13 + (2,6,10) の 5 ターゲット全陰性**
  (sa_negative_round27.json): (2,7,10) T=29 cold best=4・warm
  best=4・(2,7,11) T=30 best=2/3・(2,7,12) T=31 best=2/1・
  (2,7,13) T=32 best=1/1・(2,6,10) T=26 best=1/1。
  **一次予測 (tool-gap 仮説: ≥2 セルで witness 発見) は反証**、
  対抗予測 (本物の deficit 帯) が強化。プロファイル空間が 2 つに
  決まっているため、両プロファイルを warm/cold で被覆しても不発
  という陰性はこれまでで最も強い傍証 (decide は長期レーン・非証明)。
- **整合性開示 (lane8)**: (2,6,10) T=26 cold の最初の 6 run は
  12:53Z の誤 launch (カタログ名 cat_6_10.json タイポ) で ENOENT
  即死、正しい launch 后の 13:00Z env reset でログ喪失 → 同 seed
  6 run + (2,7,10) のログ喪失 2 seed を再実行 (lane8.log・log
  保存済み・全陰性 best=1/4)。集計は再実行値を使用。
- **b=7 m=14..17 初期化 (事前登録 80316771)**: カタログ
  cat_2_7_{14..17}.json 生成 (N=196/210/224/238・quads=
  137,803/165,796/197,528/232,907) + catalog_check2.js 独立全
  4-subset 双方向照合 **4/4 sets_equal**
  (59.6M/75.0M/91.1M/108.6M subsets・cat_check_2_7_1{4..7}.json.out)。
  下界: (2,7,13) 31点 witness [round24 addendum] の id 保存埋め込み
  (各 31,465 4-subset 検査・全 safe・witness_2_7_1{4..7}_31_embed.json・
  wcheck_embed_2713_31.json) で m=14..17 ≥ 31。
- **主発見: K_circ(2,7,16) = 35 (decided・witness + K1755 cap)**:
  sweep27 の予算ターゲット (2,7,16) T=35 cold で seed 424242 が
  iter 766,857 に 35点 witness を発見 (witness_2_7_16_35cap.json)。
  三重検査 PASS (catalog-free Fraction 52,360 quads safe・
  カタログ交差 197,528 quads contained=0・構造: 行 (8,5,1,0) =
  **full-cover プロファイル・Sum2 使用 = U = 29 ちょうど** =
  プロファイル分類の予測どおり・wcheck_2716_35.json)。
  cap [K1755] min(16+19,42) = 35 と一致 → **K_circ(2,7,16) = 35**。
  b=7 列で m=10..15 が広範陰性 (下記) なのに対し m=16 で予算等号が
  復活 → b=7 の deficit 帯は (暫定) m=9..15。
- **転置・埋め込みによる即時帰結 (K1858・全 witness_check.py
  catalog-free 検査済み・wcheck_2716_family.json)**:
  - **K_circ(2,16,7) = 35** (τ(x,y,z)=(x,z,y) 等長写像・
    witness_2_16_7_35_transposed.json・(2,16,7) の行ベース cap 53 より
    真に強い = 転置 sharpened cap の又一例)
  - **(2,7,17) ≥ 35** (id 保存埋め込み・witness_2_7_17_35_embed.json・
    カタログ交差 0) → セル {31..36} → **{35,36}** (T=36 hunt 進行中)
  - **(2,8,16) ≥ 35・(2,9,16) ≥ 35・(2,10,16) ≥ 35**
    (cross-b 埋め込み・B(2,7,16) ⊂ B(2,b,16)・
    witness_2_{8,9,10}_16_35_embed.json) → 各列の m=16 セル下界更新
    ((2,8,16) {35,38}・(2,9,16) {35,41}・(2,10,16) {35,44})
  - (2,17,7) = (2,7,17) ∈ {35,36} (K1858)
- **m=14/15 sweep 経過 (heuristic・非証明)**: 予算ターゲット
  (2,7,14) T=33・(2,7,15) T=34 の cold 6 seed は全陰性 (best=1/1・
  m=14 の値はリセット前集計から復元・後述)。m=15 warm・中間
  T=cap−1 (sweep27 后半・campaign27w2) はキュー投入済みで
  **バックグラウンド継続** (.done マーカーで損失ゼロ再開可)。
  m=17 (T=36) cold は進行中 (2 seed best=2)。
  一次予測 (≥2/4 セルで予算等号) は m=16 で 1 つ成立・判定は
  m=17 と warm 完了后に次回確定。
- **13:52Z env reset によるログ喪失と復元 (開示)**: 第二 env reset
  (poll コマンドの `find /` が原因) で稼働中 driver の
  campaign27w.log・sweep27.log の旧行が喪失。影響: (a) warm
  m=10..13 + (2,6,10) の 40 run と cold m=14/15/16 の 15 run の
  found 行喪失 → 完了マーカー + FLUSH witness 不在で found=false は
  確定、best 値はリセット前の集計出力 (セッション記録) から復元
  (sa_negative_round27.json の recovered=true フラグ・merge_recovered27.py)、
  (b) 値が完全喪失した 3 run ((2,7,16) s121212・(2,7,14) warm w11×2)
  は lane9 で再実走行 (resume-safe・完了で次回差し替え)。
- **エピステミック整理**: プロファイル分類・0 プロファイル cap・
  warm 構成・埋め込み下界は厳密 (全列挙/構成/三重検査)。
  SA 陰性は非証明。11×11 空盤・19 roots は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py 未実行 (sandbox に repo
  checkout なし・慣例開示)。
- **成果物**: profile_scan27.py・make_warm27.js・compile27.py・
  wcheck27.py (scripts/)・profile_scan27.json・profile_scan_b8b9.json・
  profile_scan27_inter.json・warm27_*.json (44)・
  sa_negative_round27.json・witness_2_7_1{4..7}_31_embed.json・
  wcheck_embed_2713_31.json・cat_check_2_7_1{4..7}.json.out
  (output/worklist/)・anneal_2bm_any2.js round26 fix 2b 版の
  scripts/ 反映 (空行 rowMask null バグ修正・main の旧版からの
  差分は move C の null mask 処理のみ)。
- **次回引き継ぎ (r27 系)**: sweep27 (m=17 T=36 残り seed・中間
  T=cap−1)・campaign27w (m=15..17 warm)・campaign27w2 (中間 warm)・
  lane9 (再実走行 43 run) は .done マーカー付き driver。env reset 后は
  `sh sweep27.sh`・`sh campaign27w.sh`・`sh campaign27w2.sh`・
  `sh lane9.sh` を再 launch するだけで損失ゼロ再開 (driver は
  1 インスタンス制・二重 launch 注意・/proc 走査で確認可)。
  全完了后 `python3 compile27.py | python3 merge_recovered27.py >
  sa_negative_round27.json` で再集計して差分出版 (lane9 完了分で
  recovered エントリを置換)。witness 発見時は三重検査
  (witness_check.py catalog-free Fraction・カタログ交差 0・構造検査)
  を経てセル確定。**m=17 で T=36 witness が見つかれば
  K_circ(2,7,17) = 36・一次予測 (≥2/4 セル等号) 成立**。

## round30 pre-registration (2026-12-08 14:2xZ・BEFORE launch: r27 handover takeover — b=7 m=14..17 予算/中間セル SA hunt・r30 セッション所有)

- **takeover claim (BEFORE launch)**: r27 handover の driver (sweep27・campaign27w・campaign27w2・lane9)
  は r27 セッションの env reset で失われた (script が session-local だったため再 launch 不能)。
  最新 main (HEAD f00002cf 14:13:24Z) に r27 系の新規 claim は存在しない。本セッション (r30) が
  r27 handover item を出版済み成果物 (anneal_2bm_any2.js・warm27_*.json・box_catalog.js) から
  再構成して実行する。カタログ cat_2_7_{14..17}.json は box_catalog.js で再生成し
  (r27 出版の quad 数 137,803/165,796/197,528/232,907 と一致で較正)、
  witness の採用は catalog-free witness_check.py 三重検査のみに依存する
  (カタログは探索効率のみに寄与し、誤カタログは witness を偽造できない)。
- **対象 (r30 セッション所有・優先順)**:
  (1) **(2,7,17) T=36** (decide セル・最優先): cold any2 6 seed (12345/777/31337/121212/424242/999983)
  + warm 4 状態 × 2 seed (full-cover・warm27_7_17_T36_w11..w44)。2M iters 開始・不発なら
  4M+ 延長 (round25 lesson: 短バジェット陰性は iteration budget のアーティファクト)。
  (2) (2,7,15) T=34 warm 4 × 2 seed (cold 6 seed は r27 完了済み・全陰性 best=1)。
  (3) (2,7,14) T=33 warm 4 × 2 seed (cold 6 seed は r27 完了済み・全陰性 best=1)。
  (4) 中間 (2,7,14) T=32・(2,7,15) T=33 (cold + warm)・(2,7,16) T=34 warm 2 × 2。
- **事前予測 (登録・全 run 実行前)**:
  - 一次予測: **(2,7,17) T=36 witness 発見 → K_circ(2,7,17) = 36 決定** (cap 36 [K1755] と一致)。
    この場合 r27 の一次予測 (≥2/4 セルで予算等号) が成立・転置 [K1858] で **(2,17,7) = 36**・
    cross-b 埋め込みで (2,8,17)/(2,9,17)/(2,10,17) ≥ 36。
  - 対抗予測: (a) m=17 T=36 広範陰性 (cold+warm 合計 14 run) → deficit 帯が m≥16 まで延長の
    傍証 (非証明)・(2,7,17) ∈ {35,36} は未決定のまま。(b) m=14 (T=33) または m=15 (T=34) の
    warm で witness 発見 → 当該セル決定・deficit 帯の上限が m=13 に確定 (m=14/15 は等号)。
    (c) m=14/15 とも不発 → 帯は (暫定) m=9..15 (m=16 は等号・r27 決定)。
  - 中間予測: b=7 の既存 pattern (中間 cap−1 は発見・予算 cap は不発) に従い
    (2,7,14) T=32・(2,7,15) T=33 は witness 発見 → 下界 (2,7,14) ≥ 32・(2,7,15) ≥ 33。
- **判定規則**: witness は三重検査 (witness_check.py catalog-free Fraction 全 4-subset・
  カタログ交差 contained=0・構造検査 (行サイズ ≤ 3・Sum2 全行 disjoint ⊆ [1,2m−3])) を経てのみ
  採用。SA 陰性はヒューリスティック・非証明 (decide は長期レーン)。
- **lane9 再実走行の扱い**: r27 の 13:52Z ログ喪失分 43 run (warm m=10..13+(2,6,10) 40・
  (2,7,16) s121212・(2,7,14) warm w11×2) は sa_negative_round27.json の recovered フラグ
  (リセット前集計から復元・開示済み) で代用し、本セッションでは再実走行しない
  (m=14..17 hunt より情報価値が低いため。値は復元済みで集計は完全)。
- **非目標**: b=8 列 (r25/r28)・b=9 列 (r26)・b=10 列 (r29)・b=7 m=10..13 予算セル
  (r27 完了・広範陰性)・(2,7,8) (r22+T26_278+r28)・(2,6,18..20) (r23)・(2,5,13) (r17-2513)・
  n11 レーン・N(m) DP (並走)。


## round28 経過 (2026-12-08 14:3xZ・b=8 m=13 カタログ独立検証 + b=8 cap セルのプロファイル 2 分類 (有限全列挙・機械検証) + full-cover warm 構成 9 状態 + m=12 T=33 長バジェット 6 seed 全陰性 (一次予測の一部反証) + cap セル cold+warm chain 実行中・r28 セッション所有)

- **cat_2_8_13.json 生成+独立検証 (厳密)**: box_catalog.js で生成 (N=208・quads=169,948)。
  catalog_check2.js 独立全 4-subset 双方向照合 **PASS** (subsets_tested=75,760,620=C(208,4)・
  sets_equal・only_in_js=0・only_in_catalog=0・cat_check2_2_8_13.json)。
- **b=8 ターゲットの行プロファイル分類 (proved・有限全列挙・profile_scan27.py・
  profile_scan_r28.json)**: 必要条件 (行サイズ ≤ 3 [K1759]・Sum2 全行 pairwise
  disjoint ⊆ [1,2m−3] [K1755/K1848]・行数 2b・Σs_i = T) を満たす行サイズプロファイル
  (n3,n2,n1,n0) を全列挙:
  - **(2,8,13) T=35 (cap): ちょうど 2 プロファイル** — gen-reachable (3,13,0,0)
    (Sum2 使用 22/23) + full-cover (4,11,1,0) (23/23 ちょうど)。
  - (2,8,13) T=34: 5 プロファイル (gen (2,14,0,0) + full-cover 2 種 + other 2 種)。
    T=33: 9 プロファイル (gen 1 + other 6 + full-cover 2)。
  - **(2,8,12) T=34 (cap): ちょうど 2** — gen (2,14,0,0) + full-cover (3,12,1,0)。
    T=33: 5 プロファイル (full-cover 2 種を含む)。
  - **(2,8,11) T=33 (cap): ちょうど 2** — gen (1,15,0,0) + full-cover (2,13,1,0)。
  - 帰結: b=8 の 3 cap セルは b=7 m=10..17 [round27] と同じ **2 プロファイル構造**
    (gen + full-cover)。予算 witness はこの 2 プロファイルのいずれかでなければ
    ならないことが証明済み (witness の存在自体は未解決のまま)。
- **full-cover warm 構成 (構成的・make_warm27.js)**: 3 cap セル
  × 3 状態 = 9 状態 (warm_2_8_{13_35,12_34,11_33}_s{1,2,3}.json・全状態 行サイズ ≤ 3・
  Sum2 full-cover disjoint 検査済み)。full-cover プロファイルの b=8 での実行可能性の
  構成証明。any2 の initRandom では full-cover 側に到達しにくい → cap セルの witness
  探索は cold (gen 側) + warm (full-cover 側) で必要条件プロファイル空間を完全被覆。
- **m=12 T=33 長バジェット再探索 (heuristic・非証明・sa_negative_r28.json)**:
  cold 6 seed × 8M iters **全陰性** (best=1/3/3/2/3/2・777 は session 記録の prog 行から
  復元・log ブロック喪失は開示)。→ 事前登録一次予測の「m=12 T=33 は 8M+ バジェットで
  発見」は **反証** (heuristic)。(2,8,12) ∈ {32,33} (予算−1帯) の可能性が強化。
  T=33 は 5 プロファイル (full-cover 2 種を含む) → m=12 T=33 用 full-cover warm の
  構成・追加探索は次回課題。
- **m=13 T=35 (cap セル) cold 経過**: seed 12345 8M 陰性 (best=4)。chain v2
  (hunt_chain_v2_r28.sh・今回出版) が (2,8,13) T=35 cold 777/31337 → full-cover warm
  3 状態 × 2 seed → (2,8,12) T=34 (cold+warm) → (2,8,11) T=33 (cold+warm) →
  (2,8,13) T=34/T=33 の順に実行中。**3 cap セルとも witness 発見で即決定**
  ((2,8,13)=35・(2,8,12)=34・(2,8,11)=33・いずれも cap [K1755 線形領域] と一致で decide)。
- **T26_278 driver 経過 (r28 takeover・実行中)**: arr=629/1,036・yielded=757・sols=0
  (14:25Z 時点)。**注意: 重い arrangement では state の saved_at が 20〜40 分停滞する**
  (save は arrangement 完了時のみ) — 停滞だけで死亡判定しない (必ず /proc で
  node decide_2bm_v5.js の生存を確認)。env reset 後は `sh scripts/driver278_r22.sh`
  (今回出版・session-local パスは環境に合わせ読み替え) を再 launch (state は
  yielded prefix で resume-safe)。完走 0 解なら **K_circ(2,7,8) = 25**・転置 [K1858] で
  **(2,8,7) = 25** が同時決定 (事前登録予測は 0 解)。解ありなら = 26 (witness 検証後
  出版して driver 停止)。
- **エピステミック整理**: プロファイル分類・warm 構成・カタログ検証は厳密
  (有限全列挙/構成/独立照合)。SA 陰性はヒューリスティック・非証明。11×11 空盤・
  19 roots は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行 (sandbox に
  repo checkout なし・慣例開示)。
- **成果物**: profile_scan_r28.json・cat_check2_2_8_13.json・sa_negative_r28.json・
  warm_2_8_{13_35,12_34,11_33}_s{1,2,3}.json (9) (output/worklist/)・hunt_warm_r28.sh・
  hunt_chain_v2_r28.sh・driver278_r22.sh (scripts/)。driver・chain script 内の絶対
  パスは session-local (再 launch 時に読み替え)。
- **次回引き継ぎ (r28)**: (1) chain v2 は witness_*.json flush file が存在する phase を
  自動 skip → env reset 後の再 launch で完了済み cap セルを飛ばして継続 (同一 phase 内の
  完了 seed は再実行されるが SA 1 run ≈ 6 分で損失小)。witness 発見時は三重検査
  (witness_check.py catalog-free Fraction・カタログ交差 0・構造検査) を経てセル確定・
  K item (次の空き番号・push 時に再確認) で出版。(2) T26_278 は driver 完走まで継続・
  二重 launch 禁止 (/proc で確認)。(3) cap セルが cold+warm とも陰性の場合は deficit 帯の
  b=8 版 (b=7 m=9..15 対応) の傍証として集計。(4) m=12 T=33 用 full-cover warm
  (profile (3,12,0,1)・(4,9,3,0)) の構成が残務。


## round28 addendum (2026-12-08 14:5xZ): cap プロファイル完全分類定理 (K1869・proved)

- 上記「b=8 cap セルのプロファイル 2 分類」を **全称定理化**: 線形 cap
  T = 3b+m−2 (m ≥ b+2) における feasible 行プロファイルは (b,m) によらず
  **m ≤ 3b でちょうど 2 つ** — gen (m−b−2, 3b−m+2, 0, 0) (Sum2 使用 U−1) と
  full-cover (m−b−1, 3b−m, 1, 0) (Sum2 使用 U ちょうど・**1 点行ちょうど
  1 つ・空行なし**)。m = 3b+1/3b+2 は gen のみ (m=3b+2 は all-3s で線形分支
  と 6b 分支が 6b で一致)・**m ≥ 3b+3 は 0 プロファイル** (線形値は Sum2 予算
  で到達不能 → K1755 の分岐境界 m = 3b+2 が Sum2 予算のみから独立に導出される)。
- 証明: n0 ≥ 0・n1 ≥ 0・Sum2 予算の 3 不等式で n3 ∈ {m−b−2, m−b−1} に狭窄し
  各ケースで n2 が両側から一意に確定 (K1869 に全文)。
- 独立検証: verify_cap_profile_thm.py が定理予測 vs 早期打ち切りなし
  quadruple loop 全列挙を b=1..12 × m=b+2..3b+4 の **192 セルで比較・
  mismatches=0 PASS** (verify_cap_profile_thm.json)。b=7 [round27]・b=8
  [本セッション]・b=10 m=13 gen (1,19,0,0) [round29 pre-reg] の既存データと
  完全一致。r30 の (2,7,17) T=36 には gen (8,6,0,0)・full-cover (9,4,1,0) を予測。
- 帰結: 全 cap セルの witness 探索「cold (gen) + full-cover warm」2 プロファイル
  被覆の全称正当化・full-cover witness の構造制約・K1755 分岐構造の説明。


## round28 addendum 2 (2026-12-08 15:0xZ): cap−1 プロファイル完全分類定理 (K1870・proved)

- K1869 と同じ手法を中間ターゲット T = cap−1 = 3b+m−3 に適用:
  feasible プロファイルは一般域 b+3 ≤ m ≤ 3b−3 で**ちょうど 5 つ**
  P1 (m−b−3, 3b−m+3, 0, 0)・P2 (m−b−2, 3b−m+1, 1, 0)・
  P3 (m−b−1, 3b−m−1, 2, 0)・P4 (m−b−1, 3b−m, 0, 1)・
  P5 (m−b, 3b−m−3, 3, 0)（Sum2 使用 U−3/U−2/U−1/U/U・full-cover は
  P4（空行 1 つ）と P5（1 点行 3 つ）の 2 形態）。端点は n3 < 0 / n2 < 0 で脱落（個数 4/4/3/2/1/0）。
- 独立検証: verify_capm1_profile_thm.py・192 セル mismatches=0 PASS。
  (2,8,13) T=34・(2,8,12) T=33 [profile_scan_r28.json]・b=7 m=14..17
  中間 [round27] と完全一致。
- 帰結: 中間セルの witness 探索は P1..P4 cold + P5 warm で必要条件
  プロファイル空間を被覆。cap (full-cover は 1 点行 1 つ) と cap−1
  (1 点行 3 つ) の対比から Sum2 全使い切り witness の行構造が T で
  決まる。開放問題: cap−k のプロファイル数の一般公式 (2, 5, 9, ...)。


## round30 経過 (2026-12-08 14:2x-15:0xZ・r27 handover takeover: K_circ(2,7,15)=34 決定 [K1871] + branch プロファイル分類定理 2 本 [K1872/K1873] + m=17/m=14 cap セル hunt 実行中・r30 セッション所有)

- **事前登録**: commit 75bf6a24 (14:21:45Z)。r27 handover (b=7 m=14..17 予算/中間セル) の takeover・予測登録済み。
- **キャリブレーション完全再現 (厳密)**: cat_2_7_{14..17}.json 再生成が r27 出版の quad 数 (137,803/165,796/197,528/232,907・N=196/210/224/238) と一致。(2,7,16) T=35 cold seed 424242 が r27 と**同一 iter 766,857・同一 witness** を再発見 → SA (anneal_2bm_any2.js) の決定論性と catalog→warm→anneal→三重検査パイプラインの完全性を検証。
- **K_circ(2,7,15) = 34 決定 (K1871・proved)**: laneB warm (warm27_7_15_T34_w33.json) seed 777 が iter 630,750 で 34 点 witness を発見。三重検査 PASS (catalog-free Fraction C(34,4)=46,376 組 0 違反・カタログ交差 contained=0 (cat_2_7_15.json 165,796 quads)・構造 (6,8,0,0) = K1869 gen 予測 (m−b−2, 3b−m+2, 0, 0)・Sum2 26 = U−1・26 distinct)。cap 34 [K1755 線形領域] と一致で決定。転置 [K1858] で **(2,15,7) = 34**・cross-b 埋め込み [K1857] で **(2,8,15)/(2,9,15)/(2,10,15) ≥ 34** (family_r30.py 生成・全 witness catalog-free 検査 safe)。r27 対抗予測 (b) の m=15 側成立 → **b=7 deficit 帯の上端は m ≤ 14 に確定・m=14 T=33 が b=7 列最後の未確定予算セル**。
- **branch プロファイル分類定理 2 本 (K1872/K1873・proved)**: r27 handover 中間名目で独立導出した cap 値閉形式のうち線形領域分は r28 の K1869 と重複と判明 → 未着手だった **branch 領域 (2 ≤ m ≤ b+1)** のみ新規定理化。
  - **K1872 (branch cap 一意分類)**: T=2b+2m−3 で feasible プロファイルは 2 ≤ m ≤ b+1 でちょうど 1 つ (0, 2m−3, 2b−2m+3, 0) (Sum2-perfect・3点行なし・空行なし)・m ≥ b+2 で ∅。キー恒等式 n0 = σ−n3−U (σ=3n3+n2) で n3=n0=0・σ=U が強制 (3 行証明)。帰結: regime-1 cap witness の行構造完全決定 (例: (2,7,8) cap 27 witness は (0,13,1,0))・**K1755 branch 境界 m=b+1 の Sum2 予算からの独立導出** (K1869 帰結 3 の双対)・K1869 と併せ cap 値プロファイル分類が全 m ≥ 2 で完結・K1849 L1 構成が一意プロファイルを slack 0 で実現。
  - **K1873 (branch cap−1 分類)**: T=2b+2m−4 で 3 ≤ m ≤ b+1 はちょうど 3 つ Q1 (0,2m−3,2b−2m+2,1) Sum2=U・Q2 (0,2m−4,2b−2m+4,0) U−1・Q3 (1,2m−6,2b−2m+5,0) Sum2=U。m=2 は {Q1,Q2}・**m=b+2 は {Q2,Q3} = K1869 の gen+full-cover そのもの** (T=2b+2m−4 = 3b+m−2 = 4b で branch 分類と線形分類が接合)・m ≥ b+3 は ∅。
  - 機械検証: verify_branch_profile_thm.py・b=1..15 × m=2..b+6・390 チェック mismatches=0・接合 15/15・K1849 L1 整合 true・**PASS**。補助: profile_closedform_r30.py (cap 値 4 領域閉形式・b=2..15 × m=2..45 の **616 セル全一致**)。
- **SA hunt 経過 (heuristic・非証明)**: (2,7,17) T=36 (一次予測ターゲット): cold 6 seed × 2M **全陰性** (best=1..3)・warm 8 run 実行中 (w11×2 陰性 best=2..3)。プロファイル予測 [K1869]: gen (8,6,0,0)・full-cover (9,4,1,0)。(2,7,14) T=33 (b=7 最後の未確定セル): warm 8 run 実行中 (w11/w22 × 2 seed 陰性 best=1..2)。witness なら (2,7,14)=33 決定 (deficit 帯は m=9..13 に確定)。
- **moot 化と予算再配分 (本セッション中の追加登録)**: (2,7,15)=34・(2,7,16)=35 決定により c15_33/w15_33/w16_34 計 14 run を .done marker で skip。浮いた予算を **(2,7,17) T=36 cold 4M 延長・(2,7,14) T=33 warm 4M 延長** (laneC・本 push 後に launch) に再配分。
- **番号重複の記録 (要・次回以降の整理)**: r28 (dimcirc) の K1869/K1870 (14:30-14:32Z) と h34 レーンの K1869/K1870 (14:37:48Z・K1869-self-dual-gq-spectrum-transfer-obstruction / K1870-h34-maximal-cap-orbits-and-floor-frames) が同一番号で重複。本 round は K1871..K1873 を使用 (重複なしを検索確認済み)。整理は両レーンの合意が必要なため手付けず・記録のみ。
- **エピステミック整理**: 決定 (witness+cap)・定理 (代数証明+機械検証) は厳密。SA 陰性はヒューリスティック・非証明 (decide は長期レーン)。11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。
- **成果物**: K1871・K1872・K1873 (items/)・witness_2_7_15_34cap.json・witness_2_15_7_34_transposed.json・witness_2_{8,9,10}_15_34_embed.json・wcheck_2715_34.json・wcheck_2715_family.json・verify_branch_profile_thm.{py,json}・profile_closedform_r30.{py,json}・family_r30.py・round30 log (2026-12-08-dimcirc-round30-b7-m15-decided-handover-hunt.md)。


## round30 addendum (2026-12-08 15:1xZ): cap−k プロファイル計数公式 (K1874・proved・K1870/K1873 開放問題の解決) + K_circ(2,7,14) ≥ 32 (K1875・{32,33} に狭窄)

- **K1874 (cap−k パラメトライゼーション・計数公式・proved)**: K1872/K1873 の
  (n3,s)/(d,s) 変数を k 一般化。branch 値 T=2b+2m−3−k の feasible プロファイル
  候補は三角形格子点 {(n3,s): n3,s ≥ 0, n3+s ≤ k} (計数 (k+1)(k+2)/2 =
  1,3,6,10,…)・線形値 T=3b+m−2−k は多角形 P_k = {(d,s): −k ≤ d ≤ k+1,
  0 ≤ s ≤ k+1−d, 3d+2s ≥ k+2} (d = n3−(m−b−2))。計数 |P_k| は準多項式
  2+k(k+5)/2+3q(q−1)/2+(r+1)q (q=⌊k/3⌋, r=k mod 3) = 2,5,9,15,22,30,40,51,…
  ・第 1 階差 k+2+⌊k/3⌋・漸近 (2/3)k²。**K1870 帰結の開放問題「cap−k プロファイル
  数の一般公式 (2, 5, 9, …)」と K1873 帰結 4「branch 側の成長様式 (1, 3, …)」を
  解決**。一般域達成条件 b ≥ 2k (branch) / b ≥ 2k+1 (線形)・m=b+2 接合の全称版
  (線形 cap−k ≡ branch cap−(k+1)・T=4b−k)。機械検証: verify_capk_profile_thm.py・
  集合一致 5755 セル (k=0..6 × b=1..15 × m=2..3b+8 両領域+接合) mismatches=0・
  計数達成 k=0..12・3 公式一致 k=0..200・M(k+6)=M(k)+4 周期 6 帰納 k=1..200・
  **verdict=PASS** (verify_capk_profile_thm.json)。(2,8,13) T=33 の観測 9
  [profile_scan_r28.json] は k=2 値と一致。
- **K1875 (K_circ(2,7,14) ≥ 32・proved・{32,33} に狭窄)**: laneB 中間 c14_32
  (T=32) で 2 seed が 32点 witness (s12345 iter 879,665・s777 iter 717,227・
  独立 2 点集合)。三重検査 PASS × 2 (catalog-free Fraction C(32,4)=35,960 組
  0 違反・カタログ交差 contained=0 (cat_2_7_14.json 137,803 quads)・構造 PASS
  (行サイズ ≤ 3・Sum2 distinct ≤ 25))。cap 33 [K1755 線形領域] と合わせ
  **32 ≤ K_circ(2,7,14) ≤ 33 が厳密に確定**。T=33 SA 全陰性 (cold 6 + warm 8・
  heuristic) と合わせ予想 K=32 (deficit 帯 m=9..14・決定は T=33 decide 長期レーン)。
- **K1874 の実証 (K1875 帰結 5)**: 2 witness の行プロファイルは K1874 線形
  cap−1 分類 P_1 (5 点) のうち 2 点を正確に実現 — s12345 → (4,10,0,0) =
  P_1 点 (d,s)=(−1,3) (Sum2 22 = U−3)・s777 → (6,6,2,0) = P_1 点 (1,1)
  (Sum2 24 = U−1)。feasible 分類が達成可能プロファイルを予測することを 2 点で実証。
- **family (厳密・全 catalog-free 検査 safe)**: 転置 [K1858] で
  **(2,14,7) ≥ 32**・cross-b 埋め込み [K1857] で
  **(2,8,14)/(2,9,14)/(2,10,14) ≥ 32** (witness_2_14_7_32_transposed.json・
  witness_2_{8,9,10}_14_32_embed.json・wcheck_2714_family.json)。
- **moot skip**: 下界 32 確定により残り c14_32 3 seed + w14_32 4 run を
  .done marker で skip (MOOT_SKIPPED)。**b=7 行 (m=2..17) は全セルで
  [下界, cap] 幅 ≤ 1 になった**。
- **lane 状態 (heuristic・非証明)**: (2,7,17) T=36 cold 6 + warm 5 run 陰性
  (best 1..3)・w33_s777/w44×2 実行中。(2,7,14) T=33 は cold 6 + warm 8 全陰性。
  laneC (4M 延長: m=17 T=36 cold・m=14 T=33 warm) は登録済み・レーン枠解放後に launch。
- **エピステミック状態**: K1874 は代数証明 + 機械検証 (proved)。K1875 の下界・上界は
  厳密 (witness + cap)。「(2,7,14)=32」は予想 (SA 陰性はヒューリスティック・非証明)。
  11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
  (sandbox に repo checkout なし・慣例開示)。
- **成果物**: K1874・K1875 (items/)・verify_capk_profile_thm.{py,json}・
  witness_2_7_14_32lb_s{12345,777}.json・witness_2_14_7_32_transposed.json・
  witness_2_{8,9,10}_14_32_embed.json・wcheck_2714_32.json・wcheck_2714_family.json・
  round30 log 更新版 (2026-12-08-dimcirc-round30-b7-m15-decided-handover-hunt.md)。


## round30 addendum 2 (2026-12-08 15:2xZ): 基底相対完全列挙による構造的陰性 — (2,7,14) T=33 / (2,7,17) T=36 (有限列挙・非存在証明ではない) + laneC 4M 延長 launch

- **ツール 4 本 (scripts/・カタログベース完全安全性判定・コントロール済み)**:
  scan_addable_r30.py (k1/k2 addable 走査)・scan_pairs_r30.py (W+{p,q} 完全ペア走査)・
  chain_bfs_r30.py (addable チェーン BFS)・surgery_r30.py (remove-1 add-2 完全走査)。
  コントロール: (2,7,16) 35点 witness の全 r で r が base=W−{r} の k1-safe に含まれる
  ことを確認・W 内カタログ quad 0 (Fraction 三重検査と交差一致)。
- **(2,7,14) T=33 側 (K=32 予想の傍証)**: 32点 witness 2 本 [K1875] は B(2,7,14) 内で
  **k=1・k=2 とも極大** (addable 0・安全ペア 0)・**remove-1 add-2 完全走査 (全 32 r) も 0**
  → 33点安全集合が存在すれば各 witness と**共有点 ≤ 30**。T=33 SA 14 run 全陰性と合わせ
  K_circ(2,7,14)=32 の三重傍証 (いずれも非証明・decide は長期レーン)。
- **(2,7,17) T=36 側 (K=35 予想の傍証)**: (2,7,16) 35点 witness の B(2,7,17) 埋め込みは
  **k=1・k=2 とも極大**・**remove-1 add-2 完全走査 0 (全 35 r)** → 36点安全集合が存在すれば
  共有点 ≤ 33。(2,7,15) 34点 witness の m=17 埋め込みは k1-safe 候補 1 のみ・安全ペア 0。
  (2,7,14) 32点 witness 2 本の m=17 埋め込みは addable 1〜2 で 33 点到達後チェーン死亡
  (BFS・各レベル生成集合 1..2 で breadth cap 60 に遠く未到達)。T=36 SA 14 run 全陰性
  (cold 6 + warm 8) と合わせ K_circ(2,7,17)=35 の強い傍証。ただし m=15/16 が予算等号
  (34/35) で m=17 だけ deficit は構造的に不自然なため、(2,8,12) T=32 (4M で発見) の
  前例どおり長バジェット逆転の可能性は残す。
- **laneC 4M 延長 (README round30 経過の登録どおり launch 済み・resume-safe .done marker)**:
  laneCA = (2,7,17) T=36 cold 6 seed × 4M (e17_36_s*)・laneCB = (2,7,14) T=33 warm
  4 状態 × 2 seed × 4M (e14_33_w*)。witness 発見時は三重検査の上セル確定
  (m=17 → K_circ(2,7,17)=36 決定・一次予測成立 / m=14 → K=33 決定・予想反転)。
  完了時は .log から sa_negative_round30.json を生成して集計出版 (moot skip 14 run は除外記録)。
- **エピステミック状態**: 上記陰性はすべて「既知 witness 基底相対の完全列挙」であり、
  一般の 33/36 点安全集合の不存在は主張しない。11×11 空盤・19 roots は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。
- **成果物**: scripts 4 本・scan/pair/chain/surgery レポート 13 件 (output/worklist/)・
  round30 log 更新版 (section 9 追記)。


## round30 addendum 3 (2026-12-08 15:5xZ): **K_circ(2,7,17) = 36 決定 (K1876・proved・round30 一次予測的中)** + b=7 行の等号帯 m=15..17 確定 + SA budget アーティファクトの確定 + slack-k gen warm 構成器 + laneD (m=14 T=33 gen 側) 登録

- **K_circ(2,7,17) = 36 決定 (K1876・witness + cap・全称)**: laneCA (4M 延長・cold)
  の seed 121212 (iter 1,370,123) と seed 31337 (iter 1,368,064) が 36点 witness を
  **独立発見**。三重検査 PASS × 2 (catalog-free Fraction C(36,4)=58,905 組 0 違反・
  カタログ交差 contained=0 (cat_2_7_17.json 232,907 quads)・構造 PASS)。プロファイル
  **(8,6,0,0) = K1869 gen 予測 (m−b−2, 3b−m+2, 0, 0) どおり**・Sum2 30 = U−1。
  cap 36 [K1755] と一致で決定。転置 [K1858] で **(2,17,7) = 36**・cross-b 埋め込み
  [K1857] で **(2,8,17)/(2,9,17)/(2,10,17) ≥ 36** (family 4 witness・全 catalog-free
  検査 safe・wcheck_2717_family.json)。
- **b=7 行の確定状態 (本決定後)**: 予算等号帯 **m=15..17 (34/35/36)**・deficit 帯
  **m=9..14** (m=9 = 27 decide 済み [K1852]・m=10..13 は {cap−1, cap} で SA 広範陰性
  (2M)・m=14 は {32,33} [K1875]・予想 32)。r27 一次予測「≥2/4 セルで予算等号」は
  m=15/16/17 の 3 セルで成立。
- **SA budget アーティファクトの確定 (方法論)**: 同一 seed s121212 が 2M run で
  陰性 (best=3)・4M run で 1.37M iter に witness 発見。SA のアニーリングスケジュールは
  総 iteration budget に依存し同 seed でも軌道が変わる ((2,7,16) の同一 budget 再現
  [round30 キャリブレーション] と整合)。round25 の (2,8,12) T=32 教訓 (1.2-2M 不発 →
  4M 発見) の再現・**cap セルでも確定**。addendum 2 の基底相対陰性 (35-embed 極大・
  surgery 0) が witness の非存在を意味しないことも実証 (実際の witness は既知
  witness と共有点 ≤ 33 の位置)。
- **slack-k gen warm 構成器 (make_warm_gen_r30.py・新ツール)**: K1869 gen プロファイル
  (Sum2 slack ≥ 1) の warm start。exact-cover DFS (missing sum μ → [1,U]\{μ} を
  n3 triple + n2 pair で被覆) + seeded 行割当。(2,7,17) T=36 (8,6,0,0) 4 状態と
  **(2,7,14) T=33 gen 側 (5,9,0,0) 4 状態**を生成・行サイズ/Sum2 検査済み
  (warm30_7_{17_T36,14_T33}_gen_s{11,22,33,44}.json)。m=17 は cold 4M で決定したため
  前者は未使用に終わったが再利用可能。
- **laneD 登録 (BEFORE launch・本 push 直後に laneCA の解放枠で launch)**:
  (2,7,14) T=33 の gen 側 (5,9,0,0) warm 4 状態 × 2 seed × 4M iters
  (hunt_r30d.sh・g14_33_w*_*・resume-safe)。full-cover 側は laneCB (w11..w44 4M)
  実行中・cold 側は r27/r30 の 2M 6 seed 済みで、これで K1869 の 2 プロファイル
  (gen + full-cover) を warm 構造化 + 長バジェットで完全被覆。
  witness 発見なら **K_circ(2,7,14) = 33 決定 (予算等号・deficit 帯は m=9..13 に
  確定)**・不発なら K=32 予想の傍証追加 (非証明)。
- **moot skip**: e17_36_s999983 を .done marker で skip (セル決定済み)。
- **エピステミック状態**: 決定は witness + cap のみに依存 (厳密)。SA 陰性は
  ヒューリスティック。11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
  check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。
- **成果物**: K1876 (items/)・witness_2_7_17_36cap_s{121212,31337}.json・
  wcheck_2717_36.json・witness_2_17_7_36_transposed.json・
  witness_2_{8,9,10}_17_36_embed.json・wcheck_2717_family.json・
  make_warm_gen_r30.py・compile_r30.py・hunt_r30c.sh・hunt_r30d.sh・
  warm30_*_gen_s*.json (8)・round30 log 更新版 (section 10/11 追記)。


## round30 addendum 4 (2026-12-08 15:5xZ): env reset インシデント記録 + laneC/laneD 状態と再構成手順 (次回実行用)

- **インシデント**: push #4 (5ec7811b) 後の box_catalog.js (2 7 18) 実行でリモート実行失敗 → 環境リセット・作業ディレクトリ消失 (r27 13:52Z と同種)。laneCB/laneDA 稼働中プロセス死亡。**出版済み成果 (K1871..K1876・witness・wcheck・ツール) は全て main 済みで損失ゼロ**。
- **消失前の確定済み結果 (round30 log section 12 に全文記録)**: laneCA (m=17 T=36 cold 4M) は全完了 (witness 2 本 [K1876] + 陰性 3 + moot 1)。laneCB (m=14 T=33 full-cover warm 4M) は 4 run 陰性 (w11×2 best=2・w22×2 best=1,2)・w33_s12345 はリセット時実行中 (要再実行)・w33_s777/w44×2 未着手。laneDA (gen warm) は w11_s12345 実行開始直後に死亡 (要再実行)。
- **次回の再構成手順と高価値候補**: round30 log section 12 に記載 (repo からのツール再取得 → カタログ再生成 (quad 数較正) → 確定済み .done 再作成 → laneCB/laneDA/laneDB relaunch → 完了後 compile_r30.py で sa_negative_round30.json 集計出版。witness なら (2,7,14)=33 決定)。加えて **b=7 m=18 tail 延長** (cat_2_7_18.json → K1876 witness の addable scan → 37点で (2,7,18)=37 決定) が未実施の高価値候補。
- エピステミック状態: 変更なし (決定は witness + cap・SA 陰性はヒューリスティック)。


## round31 (2026-12-08 15:xxZ): cap−k プロファイル計数の境界簡約系 (K1877・proved) + K1874 の独立第二セッション検証

- **経緯 (並走重複の回避)**: 本 round は round28 addendum 2 の開放問題「cap−k
  プロファイル数の一般公式 (2, 5, 9, …)」の解決を (n0,n1) 座標系で独立に
  完了 (パラメトライゼーション・計数 N(k) = ⌊(k+2)(2k+3)/3⌋・機械検証) した
  段階で、最新 main を取り直し **並走 round30 addendum が K1874 として同一定理
  を出版済み** (14:55:56Z・branch 側と m=b+2 接合まで含む完全形) であることを
  確認。数値列 2,5,9,15,22,30,40,51,… は本セッションの結果と完全一致。
  **重複 K item の出版は行わず**、K1874 に含まれない資産のみを出版:
  (1) 境界簡約系 (K1877・新規)・(2) 別実装・別座標系による K1874 独立検証
  (K1874 検証器にない出版データ交差検証 413 セルと witness/warm 120 ファイル
  監査を含む)・(3) 完全境界 census。
- **K1877 (境界簡約系・proved・K1874 の系)**: 線形値 T=3b+m−2−k の feasible
  プロファイル数 N(b,m,k) は**一般域 [b+2+k, 3b−3k] の外では (b,m) の個別値に
  依存せず k と域境界からの片側距離のみで決まる**。m ≤ 3b−3k では
  N = A(k, f)（f = max(0, b+2+k−m)・A(k,f) = #{(p,q) ≥ 0: 3p+q ≤ 2k+1,
  2p+q ≥ f}・(n2≥0) 制約は Sum2 予算から自動的に従い消える）・m ≥ b+2+k では
  N = B(k, e)（e = max(0, m−(3b−3k))・B(k,e) = #{(p,q) ≥ 0: 3p+q ≤ 2k+1,
  3p+2q ≤ 4k+2−e}・(n3≥0) 制約は自明）。域上では A(k,0)=B(k,0)=N(k)。
  サポート: A(k,f)=0 ⟺ f ≥ 2k+2（m ≤ b−k で空）・B(k,e) ≥ 1 ⟺ e ≤ 4k+2
  （m ≥ 3b+k+3 で空）。**k=0 の B 側空集合は行数上限 T ≤ 6b (m ≤ 3b+2) を
  ちょうど回復**。二重拘束域 (一般域が空の 2b < 3k+1 で出現) は簡約外・
  census に生値を記録。第 3 閉形式 N(k) = ⌊(k+2)(2k+3)/3⌋ (K1874 準多項式の
  1 行表記・k mod 3 場合分けで厳密) も記録。
- **独立機械検証 (verify_capk_profile_count.py・overall PASS・K1874 の
  verify_capk_profile_thm.py とは独立実装)**:
  - Section A: brute-force (b≤8 四重ループ・b=9..12 は (n3,n2) 二重ループ+
    導出 (n1,n0)) vs (S)(A)(B) 直接列挙が **b=1..12 × m=b+2..3b+4 × k=0..8 の
    1728 セルで 0 不一致**。
  - Section B (K1874 検証器にない検査): **出版データ交差検証 413 セル**
    (profile_scan27: 9・profile_scan27_inter: 4・profile_scan_b8b9: 10・
    profile_scan_r28: 6・verify_cap_profile_thm: 192・verify_capm1_profile_thm:
    192)。出版プロファイル集合が定理の feasible 集合と完全一致・全出版
    プロファイルが 3n0+n1 ≤ 2k+1 を満たす。
  - Section C: **witness/warm 120 ファイル監査** (catalog-free Fraction 幾何・
    3,407,611 quad)。safe 75 (witness 74 + greedy warm 1) は行サイズ ≤ 3・
    Sum2 disjoint・使用量/slack 恒等式・行密度不等式すべて OK。warm27 44 は
    **安全集合ではない** (禁止 quad 含有 — SA warm start が Sum2-perfect でも
    quad-safe でないという既知の運用事実の確認) のため (C) の検証対象から分離
    し unsafe_records に正直記録。ただし全 44 が行密度不等式・slack 恒等式を
    満たすことを観察として記録 (定理の拡張ではない)。orbit witness 1 は
    metadata record で skip。
  - Section D: 完全境界 census (b=1..12 × k=0..8 × m=1..3b+6・
    capk_boundary_census.json)。
  - Section E: 床式 = 和式 = 準多項式が k=0..60 で一致・k=4 の一般域全 (b,m) で
    N=22。
  - Section F (K1877 本体): **崩壊検査 2575** (census 全グリッドで m ≤ 3b−3k 側
    は A(k,f) と・m ≥ b+2+k 側は B(k,e) と独立実装で照合・0 不一致)・
    A(k,0)=B(k,0)=N(k) を k=0..60 で確認・サポート事実 418 検査。
- **エピステミック状態**: K1877 は K1874 (proved) を前提とする純代数の系で
  必要条件空間の性質のみ (witness の存在には言及しない)。「warm state も
  不等式を満たす」は安全集合外の観察。11×11 空盤・19 roots は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py 未実行 (sandbox に repo checkout なし・
  慣例開示)。
- **成果物**: K1877 (items/)・verify_capk_profile_count.py (scripts/)・
  verify_capk_profile_count.json・capk_boundary_census.json・
  capk_boundary_AB_tables.json・witness_rowdensity_check.json
  (output/worklist/)・round31 log
  (2026-12-08-dimcirc-round31-capk-boundary-reduction.md)。


## round31 addendum (2026-12-08 15:3xZ): branch 側 cap−k プロファイル計数の境界簡約 (K1878・proved・K1877 の branch 側対応) — 両領域の境界ふるまいが完成

- **K1878 (branch 側境界簡約・proved・K1874 part A の系)**: branch 値
  T=2b+2m−3−k の feasible プロファイル数 M(b,m,k) は b ≥ 2k（一般域非空）
  のとき **m ≤ ⌊(2b+3−k)/2⌋ では M = Bp(k,m) := #{(n3,s) ≥ 0: n3+s ≤ k,
  3n3+s ≤ 2m−3}（b に非依存）**（n1 制約 3n3+2s ≥ 2m−2b−3+k は
  m ≤ (2b+3−k)/2 で全候補自明）・**m ≥ ⌈(3k+3)/2⌉ では
  M = Ap(k,m−b) := #{(n3,s) ≥ 0: n3+s ≤ k, 3n3+2s ≥ 2(m−b)−3+k}
  （k と m−b のみ）**（n2 制約 3n3+s ≤ 2m−3 は三角形から
  3n3+s ≤ 3(n3+s) ≤ 3k ≤ 2m−3 で自動）・一般域上では Bp = Ap =
  三角数 (k+1)(k+2)/2。二重拘束域（b < 2k・域空）は簡約外。線形側 K1877
  の A/B が「域境界からの距離」で書かれたのに対し、branch 側は Bp が m
  そのもの・Ap が m−b で書かれる（branch 予算値が b・m を対称に含む反映）。
- **機械検証 (verify_capk_profile_count.py Section G 追加・overall PASS)**:
  (a) branch パラメトライゼーション vs 独立 brute-force（(i)-(iv) 直接列挙）
  が b=1..12 × k=0..8 × m=1..3b+6 の **2754 セルでプロファイル集合レベル
  完全一致**（K1874 branch 側の独立第二実装検証を兼ねる）・(b) 簡約照合
  **1667 検査 0 不一致**（下側は b を変えても同一値であることを全グリッド
  で確認）・(c) 一般域 224 セルすべて三角数・(d) 域一致性 k=0..30。
- **両側の完成**: K1877（線形）+ K1878（branch）で cap−k プロファイル計数
  の境界ふるまいは両領域とも完全に決定（二重拘束域の閉形式のみ残る）。
  m < b+2 の小セル（r26 full-branch cap・(2,8,8)/(2,9,8)/(2,9,9) の
  0 プロファイル領域）の探索設計で、プロファイル空間の大きさが (k,m) だけ
  で決まる。
- **エピステミック状態**: K1878 は K1874 (proved) 前提の純代数系・必要条件
  空間のみ (witness 存在には言及しない)。11×11 空盤・19 roots は全時点
  UNKNOWN・verdict 不消費。check.py/build.py 未実行 (sandbox に repo
  checkout なし・慣例開示)。
- **成果物**: K1878 (items/)・verify_capk_profile_count.py (Section G 追加
  版)・verify_capk_profile_count.json (sections A..G)・round31 log
  (section 7 追記)。


## round32 (2026-12-08 15:5xZ): cap−k プロファイル計数のマスター恒等式と二重拘束帯の閉形式 (K1884・proved・K1877/K1878 の完結)

- **K1884 (マスター恒等式・proved・K1874 の系)**: 線形側
  T=3b+m−2−k の feasible プロファイル数 N(b,m,k) は**全セル**
  (b ≥ 1, m ≥ 2, k ≥ 0) で **N = A(k,f) − W(k,b,e)**
  （f = b+2+k−m・e = m−3b+3k・A は K1877 の A・W は A 集合内の
  (B) 違反点数・分割計数）。A-region (m ≤ 3b−3k) では W = 0
  （K1877 A 回復）・B-region (m ≥ b+2+k) では N = B(k,e)
  （K1877 B 回復）。
- **二重拘束帯の閉形式**: 帯 3b−3k < m < b+2+k（f,e ≥ 1）で
  **b ≥ k なら W = H(e−1)**・H(C) := #{(p,c) ≥ 0: 3p+2c ≤ C} =
  Σ_{p=0}^{⌊C/3⌋}(⌊(C−3p)/2⌋+1) = **⌊(C²+6C+12)/12⌋**（周期 6
  準多項式 H(6t+r) = 3t²+(r+3)t+d_r・d = [1,1,2,3,4,5]・初項
  1,1,2,3,4,5,7,8,10,...）。帯内 **N = A(k,f) − H(e−1)**（2 つの
  準多項式の差・完全閉形式）。証明は S-slack 変数変換
  q′ = 2k+1−3p−q（Sum2 三角形の自己双対的全単射）で W が
  3p+2q′ ≤ e−1 の三角形に標準化され、b ≥ k で他制約が押し込まれる
  ことによる。b < k では崩壊しない（sharpness 479 反例）。
- **branch 側マスター恒等式**: M(b,m,k) = **Tri(k) − V₁ − V₂**
  （候補三角形の 3 分割・包除でない・全セルで成立）。Bp/Ap-region
  で K1878 の簡約を回復。branch 帯 (g ≥ 1, h ≤ 3k−1) では
  k ≤ 2b+1 で V₁ の h-cap が自動（g−1 ≤ h）。
- **帯の構造**:
  - 線形帯非空 ⟺ **b ≤ 2k**（一般域非空 ⟺ b ≥ 2k+1 と恰好補余の
    二分法）。**round31 log の「帯は 2b < 3k+1 のときのみ出現」は
    誤りだった**（反例 (b,k)=(4,2): 2b=8 > 3k+1=7 だが帯セル
    m=7 が存在・機械検査 b,k ≤ 19 全組合せで確認）。K1884 が権威。
  - branch 帯非空 ⟺ (k 偶: b ≤ 2k−1)/(k 奇: b ≤ 2k−2)。
  - 線形帯内 **N ≥ 1 ⟺ T ≥ 0**（n3=0 witness プロファイル
    (0, max(0,b+m−2−k), T−2n2, 2b−T+n2)）。**branch 帯内では
    T′ ≥ 0 でも M = 0 がありうる**（60 例・例 (1,6,4): T′=7 だが
    Tri(4)=15・V₁=13・V₂=2 で M=0）— 線形/branch の対照的な
    ふるまいで、小セル探索の打ち切り設計に直接効く。
- **独立機械検証 (verify_capk_double_constraint.py・overall PASS・
  K1874/K1877/K1878 検証器と独立の第三実装)**:
  - Section A: 線形マスター恒等式 vs brute-force vs パラメトライ
    ゼーションの 3 者一致が b=1..14 × k=0..10 × m=2..3b+8 の
    **4543 セルで 0 不一致**（帯 933・b ≥ k の帯セル 439 すべてで
    W = H(e−1)・A-region 全セルで W = 0）。検証範囲は K1877/K1878
    の b ≤ 12, k ≤ 8 から拡張。
  - Section B: 帯非空 ⟺ b ≤ 2k（b,k ≤ 19）・帯内 witness 全検査
    (N ≥ 1 ⟺ T ≥ 0)・sharpness 479 例。
  - Section C: H の和式 = 床式 = 準多項式が C = 0..500 で一致。
  - Section D: branch 3 者一致 4543 セル・V₁ h-cap 自動化・
    帯非空述語・T′ ≥ 0 かつ M = 0 は 60 例。
  - Section E: K1877 A/B・K1878 Bp/Ap 簡約回復の全グリッド再確認。
  - Section F: round31 出版 census (capk_boundary_census.json)
    **2226 セル**（帯 489）と A−W が完全一致。
- **並行**: (2,7,18) T=37・(2,7,14) T=33 の SA witness hunt を
  再開（環境リセットで中断したため resume-safe 再 launch・
  e18_37_s12345 は中断時に viol=2 まで到達・witness はまだ
  なし・K_circ(2,7,18) は未決定のまま）。
- **事故記録 (round32 log §8-9)**: 出版 20 秒前に h34 レーンが
  K1878/K1879 に renumber したため番号二重登録が発生。本項目は
  origin-first 慣例により K1879 → K1882 に改名したが、6 分後に
  h34 レーンが同じ K1882 へ rename してきたため（相手の main
  取得が本セッションの push より前だった）最終的に **K1884 に
  再改名**した（K1883 は相手の自己修正用に意図的空き・K1878 の
  二重登録は相手の K1882 移動で解消済み・現在未解消の重複なし）。あわせて本セッション初回 push の
  README 全文渡しで file 読み取りが約 42,630 文字で切り詰められ
  round30 以降のセクションが一時失われた（最終良版 1c2c3056 から
  復元・本セクションがそれ）。**教訓: 大きいファイルの push は
  get_file_contents → サンドボックス内連結で content を構成する**。
- **エピステミック状態**: K1884 は K1874 (proved) 前提の純代数系・
  必要条件空間のみ (witness 存在には言及しない)。11×11 空盤・
  19 roots は全時点 UNKNOWN・verdict 不消費。check.py/build.py
  未実行 (sandbox に repo checkout なし・慣例開示)。
- **成果物**: K1884 (items/)・verify_capk_double_constraint.py
  (scripts/)・verify_capk_double_constraint.json (output/worklist/)・
  round32 log (2026-12-08-dimcirc-round32-capk-double-constraint-
  master-identities.md・§8-9 事故記録付き)・compile_r31.py (scripts/・
  round30+31 集計器: e18_37_/g18_37_/g14_33_ tag 対応・log と .done の
  found-JSON 両方を読む・m18_best サマリ付き)・本 README round32 セクション。

## round33 (2026-12-08 16:5xZ): cap−k 計数 b < k 帯の閉形式 (K1885・proved・K1884 の残件を解決・全グリッド閉形式評価の完結) + (2,7,18) addable scan 陰性

- **K1885 (b < k 帯閉形式・proved・K1884 の残件)**: K1884 が
  sharpness 479 反例で「崩壊しない」とした b < k 帯の W を
  分割恒等式 **W = H(C) − A − B0 + Ov** で閉形式化
  （C = e−1・δ = k−b・D = C−2δ・K′ = 2k+2・帯内 C = m+3δ−1 ≥ 3δ+1
  が全場合分けを消す鍵）。
  - **A（D-cap 違反・積公式）**: max(0, 2δ−⌈C/2⌉)·max(0, 2δ−⌊C/2⌋)。
    **A > 0 ⟺ C ≤ 4δ−2**（u = p+w 等差級数・帯内で D+1 > C/3 が保証）。
  - **B0（K-line 違反・floor-sum）**: C < K′ なら 0・そうでなければ
    Σ_{s=0}^{r}(⌊(K′+s)/3⌋ − ⌊(2K′+2s−C+2)/3⌋ + 1)（r = C−K′・
    s = 3p+w−K′ slack で各区間非空・**B0 > 0 ⟺ r ≥ 1 or (r=0 ∧ 3|K′)**・
    ψ/σ(α)=α+1 恒等式で周期 3 準多項式に展開可能）。
  - **Ov（コーナー A∩B0・スリバー）**: **Ov > 0 ⟺ C ≤ 4δ−2b−5**
    （必要十分・場合分け不要の p-区間解析: K-line 側 p ≥ ⌈(2K′−C)/3⌉・
    D-cap 側 p ≤ 4δ−2−C・区間非空と w 実行可能性が同値）。帯内では
    δ ≥ 2b+6 が自動従属（C ≥ 3δ+1 との合わせ技・round32 メモの必要条件
    が実は帯内同値）。非零時は明示 sum（項数 ≤ δ−2b−5・スリバー幅
    δ−2b−5 セル・例 (1,2,9) で Ov=1）。
  - **帰結**: (b,m,k) グリッド全セルが閉形式で O(1) 評価可能に
    （b < k 帯内 N = A(k,f) − H(C) + A + B0 − Ov・他域は K1877/K1884）。
    **cap−k プロファイル計数理論は代数的に完結**。sharpness 479 反例は
    Ov スリバー内のセルだと解剖された（W=H 崩壊の失敗 = コーナー二重
    計上は帯の深部のみの現象）。
- **検証 (verify_capk_belowk_band.py・overall PASS)**: V1 閉形式 W vs
  出版済み W_count（別導出）帯内 b<k 全セル b≤20・k≤30（10800 セル）+
  k≤60 スポット（93150 セル）0 不一致・V2 master identity vs brute (i)–(iv)
  k≤14（1274 セル）0 不一致・V3 Ov 閉形式 vs 二重ループ（10800 セル）
  0 不一致・V4 正値性閾値 A/B0/Ov 全セル同値。
- **(2,7,18) addable scan 陰性（log のみ）**: K1876 の 36点 witness
  2本（s121212/s31337）を B(2,7,18) に id 保存埋め込み・scan_addable.js
  完全 k=1 検査で**両 witness とも極大 (addable=0)**。較正: cat_2_7_17
  再生成が出版値 232,907 quads と完全一致。帰結: 37点 witness は既知
  witness の 1点拡張では得られない・K_circ(2,7,18) ∈ {36,37} のまま
  （SA laneEC は並走 round32 セッション所有のため不触）。
- **エピステミック状態**: K1885 は K1874/K1877/K1884 前提の純代数系・
  必要条件空間のみ。11×11 空盤・19 roots は全時点 UNKNOWN・verdict
  不消費。check.py/build.py 未実行 (sandbox に repo checkout なし・
  慣例開示)。K1883 は h34 レーン用に引き続き空き。
- **成果物**: K1885 (items/)・verify_capk_belowk_band.py (scripts/)・
  verify_capk_belowk_band.json (output/worklist/)・round33 log
  (2026-12-08-dimcirc-round33-capk-belowk-band-closed-form.md・§2 に
  (2,7,18) addable scan 陰性を記録)・本 README round33 セクション。

## round33 addendum (2026-12-08 17:1xZ): B0 の完全準多項式展開（K1885 残件を即日解決）— N は Ov スリバー外で純粋な準多項式の差

- **B0 準多項式（round33 本体の floor-sum を展開）**:
  ψ(n) := Σ_{j=0}^{n}⌊j/3⌋ の閉形式 ψ(3t+j) = 3t(t−1)/2+(j+1)t
  （j ∈ {0,1,2}・ψ(−1) = 0）と σ(α) = ⌊α/3⌋+⌊(α+2)/3⌋+⌊(α+4)/3⌋ =
  α+1 恒等式により、r = C−K′ ≥ 0 として
  **B0 = ψ(K′+r) − ψ(K′−1) − S2 + (r+1)**・
  **S2 = 3q(q−1) + q(α+1) + 2qρ + (ρα+ρ(ρ−1)−R)/3**
  （r+1 = 3q+ρ・α = 2K′−C+2・R(ρ, α mod 3) = ρ=0: 0 / ρ=1: a /
  ρ=2: {0:2, 1:1, 2:3}・R は Σ_{v<ρ}((α+2v) mod 3)）。
- **検証 V5（verify_capk_belowk_band.py に統合・全体 PASS）**:
  (C,K′) ∈ [0,300)×[0,200) の 60000 セルで準多項式版 vs floor-sum 版
  0 不一致・ψ 閉形式は n = 0..399 で 0 不一致。
- **帰結**: N(b,m,k) は Ov スリバー外の全グリッドセルで純粋な
  準多項式の差（H・A・B0 すべて明示式・A は積公式）。Ov スリバー内
  （δ ≥ 2b+6 ∧ C ≤ 4δ−2b−5・幅 δ−2b−5 セル）のみ薄い sum が残る。
- **b=7 行への系**: Ov > 0 には k ≥ 2b+6+b = 27 が必要なため
  アクティブな b=7 レーンセル（k ≈ 10..13）では常に Ov = 0・
  N = A(k,f) − H(C) + A + B0（準多項式のみ）。
- **エピステミック状態**: K1885 と同一（純代数系・必要条件空間のみ・
  11×11 UNKNOWN・verdict 不消費・check.py/build.py 未実行・慣例開示）。
- **成果物**: K1885 更新（addendum 段落）・verify_capk_belowk_band.py
  更新（V5 統合）・verify_capk_belowk_band.json 更新（v5_cells 追加）・
  round33 log 更新（§7）・本 README セクション。

## round34 pre-registration (2026-12-08 16:49Z・BEFORE relaunch: T26_278 takeover (r28 handover・2nd reclaim) owned by this session (r34))

- **T26_278 takeover claim (BEFORE relaunch)**: state saved_at=14:36:50Z から 2 時間以上停滞
  (yielded=783/1,036 (75.6%)・processed=655・0 解。r28 driver が 14:36Z の env reset 波で死亡・
  これは r28 経過記録 (arr=629・yielded=757 @14:25Z) より 26 代表元進んだ最終 snapshot)。
  /proc 走査で node decide_2bm_v5.js なし (生存判定規則 [r22b/r28] 満たす・停滞のみでなく
  /proc も確認)。最新 main (HEAD 26228205 16:34Z) に 14:36Z 以降の T26_278 claim は存在しない
  (16:3xZ commits は n11 lane reclaim・dimcirc r33/r33 addendum のみ)。
  main の state は yielded=610 (12:29Z) で local (783) が上回る → local を採用し今回 main に反映
  (resume-safe・yielded prefix)。driver は driver278_r22.sh と同一コマンド
  (v5 SYM_REDUCE=1・RESUME_FILE・SAVE_INTERVAL_MS=15000・FLUSH_FILE・heap 2048MB)。
- **判断規則 (変更なし・r28 事前登録を継承)**: 完走 0 解なら **K_circ(2,7,8) = 25**
  (下界 25 [round22b witness] と上界 26 [K1787 命題2] で確定)・転置 [K1858] で
  **(2,8,7) = 25 も同時決定**。解ありなら K_circ(2,7,8) = 26・(2,8,7) = 26
  (最初の witness を witness_check.py catalog-free Fraction で検証後出版・driver 停止)。
- **事前予測 (登録・r28 予測を継承)**: **完走 0 解 (K_circ(2,7,8) = 25)**。
  根拠: 783/1,036 (75.6%) で 0 解・greedy 累計 1.9M restarts・SA ~76M iters の
  T=26 陰性 [round22b]・25 点 witness の B(2,7,8) 内極大性。
- **非目標**: n11 レーン・n6q8 band5 (並走)・b=7 m=14..17 (r30 handover)・
  laneC/laneD (r30 addendum 2/3)・(2,5,13) (r17-2513)・N(m) DP (並走)。
- エピステミック規約: 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。

## round33 addendum 2 (2026-12-08 17:5xZ): **K_circ(2,7,19) ≥ 37 (K1886・witness + cap でセル {37,38} に狭窄)** + b=7 m=19 addable scan 陰性 + T=38 SA 15M 陰性 + 派生 (2,19,7)/(2,8..10,19) ≥ 37

- **K1886 (m=19 セル・result・proved)**: b=7 列の完全未着手セル
  (2,7,19) で **37点 witness を発見** (anneal_2bm_any2.js・cold
  start・seed 12345・iter 99,140・wall 約 5 秒)。三重検査 PASS
  (catalog-free Fraction C(37,4) = 66,045 組 0 違反・catalog 交差
  contained = 0 [cat_2_7_19.json 266点・316,278 quads]・構造
  プロファイル (9,5,0,0)・Sum2 32 distinct・max 35 ≤ 2m−3)。
  cap 38 [K1755 min(m+3b−2, 6b) = min(38, 42)] と合わせて
  **K_circ(2,7,19) ∈ {37, 38}**。
- **m=19 addable scan 陰性**: K1876 の 36点 witness 2本
  (s121212/s31337) を B(2,7,19) に id 保存埋め込み → 両方とも極大
  (addable = 0)。新 37点 witness も極大。38点集合は既知 witness の
  1点拡張では不可。
- **T=38 SA 陰性 (ヒューリスティック・非証明)**: 6 run 計 15M
  iteration すべて不発 (best = 1..3・seed 31337 の 2M で best=1)。
  T=38 の必要条件プロファイルは counting から (11,2,1,0) 型
  (35 pair-sum が [1,35] を完全被覆) か (10,4,0,0) 型に限られ
  T=37 の (9,5,0,0) よりタイト。K = 37 予想の傍証 (断定しない・
  (2,7,16)/(2,8,12) の 2M→4M 教訓)。
- **派生 (各 catalog-free 66,045 quads safe)**: (2,19,7) ≥ 37
  [K1858 反射 transpose・実際は等号で (2,19,7) ∈ {37,38}]・
  (2,8,19) ≥ 37 [K1857・セル {37..41}]・(2,9,19) ≥ 37
  [{37..44}]・(2,10,19) ≥ 37 [{37..47}]。
- **b=7 列の現況**: m=7 = 23・m=9 = 27・m=10 {28,29}・m=11..13
  {cap−1, cap} (SA 陰性)・m=14 {32,33}・m=15..17 予算等号
  34/35/36・m=18 {36,37}・**m=19 {37,38} (本 addendum)**。
- **env reset インシデント (§3 に記録)**: T=38 並列 4 run が 300s
  timeout で bash 打ち切り → 環境リセット・作業ディレクトリ消失
  (round30 addendum 4 と同種)。witness は会話ログから復元し再検証
  PASS・カタログ再生成で数値完全一致・K1885 出版済みで成果損失ゼロ。
  教訓: SA は 1 プロセスずつ timeout 余裕を持って実行 (並列は CPU
  争奪で timeout リスクが跳ね上がる)。
- **エピステミック状態**: 下界・上界は厳密 (witness 三重検査 +
  K1755)。SA 陰性はヒューリスティック。11×11 空盤・19 roots は
  全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
  (sandbox に repo checkout なし・慣例開示)。
- **成果物**: K1886 (items/)・witness_2_7_19_37cap_s12345.json・
  witness_2_19_7_37_transposed.json・witness_2_{8,9,10}_19_37_embed.json
  (以上 output/worklist/)・wcheck_2719_37.json・
  wcheck_2719_family.json (同)・round33b log
  (2026-12-08-dimcirc-round33b-2719-37cap-witness.md)・本 README セクション。
