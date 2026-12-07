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
| (2,7,7) | 24 | 10,066 (yielded 20,111) | K ∈ {23,24} を決定 |
| (2,7,8) | 25 | 47,320 (yielded 94,640) | 大規模 (T=26 の 23 倍) |
| (2,7,8) | 26 | 2,058 (yielded 4,109) | K ∈ {24,25,26} の =26 判定 |
| (2,7,9) | 27 | 10,654 (yielded 21,308) | |
| (2,7,9) | 28 | 92 (yielded 183) | 完了で K ≤ 27 (例外帯 m=b+2 上界) |
| (2,7,10) | 29 | 553 (yielded 1,106) | 完了で =29 (m=b+3 等号) または ≤28 |
| (2,6,10) | 26 | 1,026 (yielded 2,046) | b=6 列 m=10 (予想 26) |
| (2,5,10) | 21 | 11,525 (yielded 23,050) | b=5 列 m=10 (予想 21) |

## 現在のキュー

- T24_277: (2,7,7) T=24 完全決定 (K1787 は K ∈ {23,24} を残す)。実探索分母 10,066 (yielded 分母 20,111)。
  2026-12-07 04:2xZ 時点で yielded は chunk 1 (110) + 本日の background driver
  進行分 (state 参照)。0 解。type "22222222221111" (511) 進行中。
- T28_279: (2,7,9) T=28 完全決定 (実探索分母 92・yielded 分母 183・type "22222222222222" が 1 と
  "32222222222221" が 91)。完了時 0 解なら **K_circ(2,7,9) ≤ 27**
  (例外帯 m=b+2 の上界が b=7 で確定し b=7 例外帯上界 24/26/27 が揃う)。
  解ありなら K=28 (予算等号・例外帯予想の反例)。2026-12-07 04:10Z 開始。
- T26_278: (2,7,8) T=26 完全決定 (実探索分母 2,058・yielded 分母 4,109)。完了時 0 解なら
  K_circ(2,7,8) ∈ {24,25} (例外帯予想 26 の反例)・解ありなら K=26。
  2026-12-07 に 3 arrangements 実行後、T28_279 を優先して一時停止
  (state 保存済み・再開可能)。実測 ~80-160s/arrangement で長期戦。

## 再開手順 (各実行)

1. `box_catalog.js` でカタログをローカル再生成し、統計を既刊値と照合
   ((2,7,7): n=98, quads=20,952。(2,7,9): n=126, quads=42,279。
   一致しなければ中止して記録)。
2. 300 秒未満の timeout 付きで v4 chunk を実行:
   `node scripts/decide_2bm_v4.js cat_2_7_7.json 24`
   env: `RESUME_FILE=<state> SAVE_INTERVAL_MS=15000 FLUSH_FILE=<state>.witnesses.jsonl`
   (長時間枠が取れる場合は background driver + 15s state save でもよい。
   2026-12-07 の実行で 2 driver (2 core) が機能することを確認済み。
   ただし state は走行中も上書きされるため、push 前にローカルの最新を
   使うこと。T26_278 は 1 arrangement が重い (~80-160s) ので
   chunk 実行向き。)
3. 解が FLUSH_FILE に追記されたら直ちに witness_check.py
   (catalog-free Fraction) で検証し、解の存在自体が結果
   (例: T=28 witness → K_circ(2,7,9)=28)。
4. state (と witnesses.jsonl が空でなければそれも) を main に反映。
   完走 (report の complete: true が出力) したら state を
   `T<NN>_<box>.report.json` に置き換え、結論を K1787/K1788 側に反映。
   push 直前に最新 main を取り直し、remote state の yielded が
   ローカルより進んでいれば remote を採用 (低い方で上書きしない)。

## 判断規則

- T24_277 完走 report の solutions_found==0 なら
  **K_circ(2,7,7)=23** (予算 25・例外帯予想 −1 (24) の反例)。
  solutions>0 なら **K_circ(2,7,7)=24** (予想どおり)。
- T28_279 完走 report の solutions_found==0 なら
  **K_circ(2,7,9) ≤ 27** (b=7 例外帯上界 24/26/27 が確定)。
  solutions>0 なら **K_circ(2,7,9)=28** (予算等号)。
- T26_278 完走 report の solutions_found==0 なら
  **K_circ(2,7,8) ∈ {24,25}** (例外帯予想 26 の反例)。
  solutions>0 なら **K_circ(2,7,8)=26** (例外帯どおり)。
- チャンクを何度重ねても yielded が全然進まない (e.g. 1 チャンクで
  1 arrangement 未満) 場合は state の進捗率を log に記録し、
  キューの継続判断を次回実行に委ねる。
- repo への反映で競合 (push 失敗・同時書き込み) が起きたら
  無理に押さず状況を記録して次回に回す (運用指示どおり)。
