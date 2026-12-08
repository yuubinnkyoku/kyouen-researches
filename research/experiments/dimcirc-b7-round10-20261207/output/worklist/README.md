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
| (2,7,8) | 25 | 47,320 (yielded 94,640) | 大規模 (T=26 の 23 倍) |
| (2,7,8) | 26 | 2,058 (yielded 4,109) | K ∈ {24,25,26} の =26 判定 |
| (2,7,9) | 27 | 10,654 (yielded 21,308) | |
| (2,7,9) | 28 | 92 (yielded 183) | 完了で K ≤ 27 (例外帯 m=b+2 上界) |
| (2,7,10) | 29 | 553 (yielded 1,106) | 完了で =29 (m=b+3 等号) または ≤28 |
| (2,6,10) | 26 | 1,026 (yielded 2,046) | b=6 列 m=10 (予想 26)。round13 実測: arrangement 1 (type 332222222222・c0=3,470) が約20分で未完 → 長期レーン行き (カタログ検証済み cat_check_2_6_10.json) |
| (2,5,10) | 21 | 11,525 (yielded 23,050) | 誤目標 (round13 で訂正: B(2,5,9)⊂B(2,5,10) と (2,5,9)=22 [K1786] の埋め込みで T≤22 は自明陽性・実行不要) |
| (2,5,10) | 23 | 690 (yielded 1,380) | **決定済み: 解あり → K_circ(2,5,10)=23 (2026-12-08 round13・K1840)** census (全解計数) は state で続行中 |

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

## 現在のキュー

- **T28_279 (次回の首位)**: (2,7,9) T=28 完全決定 (実探索分母 92・
  yielded 分母 183・type "22222222222222" が 1 と "32222222222221" が 91)。
  2026-12-07 時点で 7/92・0 解。実測 ~7-14 分/arrangement (1 core では
  ~15-30 分)・完走は複数セッション規模。完了時 0 解なら
  **K_circ(2,7,9) ≤ 27** (例外帯 m=b+2 の上界が b=7 で確定)。
  解ありなら K=28 (予算等号)。
- T26_278: (2,7,8) T=26 完全決定 (実探索分母 2,058・yielded 分母 4,109)。
  完了時 0 解なら K_circ(2,7,8) ∈ {24,25} (例外帯予想 26 の反例)・
  解ありなら K=26。2026-12-07 に 4 arrangements 実行後一時停止
  (state 保存済み・再開可能)。実測 ~80-160s/arrangement で長期戦。
- 次位候補: (2,7,10) T=29 (553・m=b+3 等号セル)。(2,6,10) T=26 は
  round13 実測で長期レーンに格下げ (上表)。(2,5,10) は決定済み (=23)。
  残る現実的候補は T23_2510 census の任意継続 (state resume) か
  (2,7,10) T=29。例外帯セル (T28_279・T26_278) が優先的に価値を持つ。

## 再開手順 (各実行)

1. `box_catalog.js` でカタログをローカル再生成し、統計を既刊値と照合
   ((2,7,7): n=98, quads=20,952。(2,7,9): n=126, quads=42,279。
   (2,5,10): n=100, quads=20,465。(2,6,10): n=120, quads=35,060。
   一致しなければ中止して記録)。
2. 300 秒未満の timeout 付きで v4 chunk を実行:
   `node scripts/decide_2bm_v4.js cat_2_7_9.json 28`
   env: `RESUME_FILE=<state> SAVE_INTERVAL_MS=15000 FLUSH_FILE=<state>.witnesses.jsonl`
   (長時間枠が取れる場合は background driver + 15s state save でもよい。
   2026-12-07 の実行で 2 driver (2 core) が機能することを確認済み。
   **ただし cgroup cpu.max が 1 core の環境では 2 driver は相互に
   半減させる (2026-12-08 実測) ので、完走可能なターゲット 1 本に
   集中する方が効率的**。state は走行中も上書きされるため、push 前に
   ローカルの最新を使うこと。T26_278 は 1 arrangement が重い
   (~80-160s) ので chunk 実行向き。)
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
- T28_279 完走 report の solutions_found==0 なら
  **K_circ(2,7,9) ≤ 27** (b=7 例外帯上界 24/26/27 が確定)。
  solutions>0 なら **K_circ(2,7,9)=28** (予算等号)。
- T26_278 完走 report の solutions_found==0 なら
  **K_circ(2,7,8) ∈ {24,25}** (例外帯予想 26 の反例)。
  solutions>0 なら **K_circ(2,7,8)=26** (例外帯どおり)。
- ~~T23_2510 完走 report の solutions_found==0 なら K_circ(2,5,10)≤22~~
  **適用済み (2026-12-08): 解あり (arrangement 1 で 1,344 解) →
  K_circ(2,5,10)=23** (予算等号・修正予想の b=5 3点目)。census 完走時は
  全解数を report に記録する。
- チャンクを何度重ねても yielded が全然進まない (e.g. 1 チャンクで
  1 arrangement 未満) 場合は state の進捗率を log に記録し、
  キューの継続判断を次回実行に委ねる。
- repo への反映で競合 (push 失敗・同時書き込み) が起きたら
  無理に押さず状況を記録して次回に回す (運用指示どおり)。
