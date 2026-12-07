# worklist: chained v4 completion runs (プロトコル)

この directory は decide_2bm_v4.js のチャンク状態を保持する。
sandbox は 1 コマンド 300 秒制約かつ環境リセットでファイルを失うため、
チャンクごとの state を repo に反映して次回実行 (毎時の高速レーン等) が
再開する。**state は走行中も上書きしてよい (最後の保存が勝つ・
process が同じ yield 数を二重計上しないよう resume は必ず state の
yielded だけを使う)**。

## 現在のキュー

- T24_277: (2,7,7) T=24 完全決定 (K1787 は K ∈ {23,24} を残す)。
  chunk 1 完了 (yielded=110, processed=110, pair_checks=14580, sols=0)。

## 再開手順 (各実行)

1. `box_catalog.js` でカタログをローカル再生成し、統計を既刊値と照合
   ((2,7,7): n=98, quads=20,952。一致しなければ中止して記録)。
2. 300 秒未満の timeout 付きで v4 chunk を実行:
   `node scripts/decide_2bm_v4.js cat_2_7_7.json 24`
   env: `RESUME_FILE=<state> SAVE_INTERVAL_MS=15000 FLUSH_FILE=<state>.witnesses.jsonl`
3. 解が FLUSH_FILE に追記されたら直ちに witness_check.py
   (catalog-free Fraction) で検証し、解の存在自体が結果
   (T=24 witness → K_circ(2,7,7)=24・published T=25 0 解と併せて確定)。
4. state (と witnesses.jsonl が空でなければそれも) を main に反映。
   完走 (report の complete: true が出力) したら state を
   `T24_277.report.json` に置き換え、結論を K1788/K1787 側に反映。

## 判断規則

- 完走した report の solutions_found==0 なら
  **K_circ(2,7,7)=23** (予算 25・例外帯予想 −1 (24) の反例)。
  solutions>0 なら **K_circ(2,7,7)=24** (予想どおり)。
- チャンクを何度重ねても yielded が全然進まない (e.g. 1 チャンクで
  1 arrangement 未満) 場合は state の進捗率を log に記録し、
  キューの継続判断を次回実行に委ねる。
- repo への反映で競合 (push 失敗・同時書き込み) が起きたら
  無理に押さず状況を記録して次回に回す (運用指示どおり)。
