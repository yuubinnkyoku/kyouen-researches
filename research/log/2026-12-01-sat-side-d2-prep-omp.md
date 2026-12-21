# 2026-12-01 W53: SAT側 D2（d=194, 1003, 188）の実行準備

成果物は本log 1件のみ（準備のみ、本番実行なし・pushなし・repo内既存ファイルの変更なし）。
数値は実測ファイル（`output/walksat-d1-20261117/`下のJSON / `tasks/w39-deep-chain.log`）からの転記。
推測には `[INFERENCE]` を付ける。

## 結論（要約）

- D2 の実行条件は D1 と同一パラメータで d と seed 数だけが変わる（§1）。実行コマンド列と
  チェーン脚本の下書きを §2 に用意した。出力先は新規 `output/walksat-d2-20261201/` で、
  D1 の出力には触れない。
- 再起動耐性は runner 仕様上確認済み（(d, seed, noise, run) 単位のアトミック保存、
  `--resume` で streak replay 再開、`--max-seconds` で cleanly 打ち切り; §3）。
- 所要時間: D2 の上界（240 ユニット全部走る場合）は保守 103k fps で **6.5 h**、
  D1 実測平均 151.9k fps で **4.4 h**。ただし D1 は block-patience により 600 単位中
  212 単位（35%）で全ブロック停止したので、同様の早期停止なら **1.5〜2.5 h** 程度に
  短縮される見込み[INFERENCE]。W39 教訓どおり長め（**計画 6.5 h**）で見積もる。
- D1 の decay 曲線（§5）からの示唆: 深掘りで best は 20前後 → 13〜16 に改善したが
  その後 plateau。0 までのギャップは観測減衰傾斜からは埋まらない[INFERENCE]。
  D2 の d は pilot での出発点が更に悪い（allmin 24/27/27）。実行可否の判断は §5 の
  材料次第で、本logでは結論しない。

## 0. 出典

- W35 設計: `research/log/2026-11-17-a2647-sat-side-deep-design-omp.md`
  （Tier 2 = 194, 1003, 188 × 4 seed ペア。W35 §3 の見積もり 2.4×10^9 flips ≈ 5.1 h）
- W39 実装・D1 手順: `research/log/2026-11-17-a2647-sat-side-deep-pilot-omp.md`
  （deep runner 仕様、実測 fps、再起動耐性テスト、フル D1 投入手順）
- D1 実行結果: `research/experiments/parabola-ternary-selection-20261109/output/walksat-d1-20261117/`
  （deep-report.json: 212 units, solved なし, per-d best 13〜16。
  D1 チェーン: `~/workspace/kyouen-omp/tasks/w39-deep-chain.sh` および `w39-deep-chain.log`）
- 実装: 同 experiment フォルダの `walksat.cpp`, `walksat_pilot.py`

## 1. D1 の実行条件の正確な抜き出し（D2 はこれを踏襲）

W39 §6 の D1 起動コマンド（w39-deep-chain.sh の batch ループと同一）:

| パラメータ | 値 | 備考 |
|---|---|---|
| ds | 602 1166 488 717 147 | D2 では **194 1003 188** に差し替え |
| seeds | 1 2 3 4 5 6 | D1 は 6 seed。D2 は W35 どおり **4 seed**（1 2 3 4 を想定） |
| noises | 0.1 0.2 | 1 ブロック = 同一 (d, seed) を noise 0.1/0.2 のペアで |
| runs | 10 | run 偶数 = warm、奇数 = random。per-unit seed = `seed*1000003 + run` |
| flips-per-run | 10,000,000 | 1 ユニット = 10^7 flips |
| lam | 1000 | λ 変更は W35 §2 で禁止 |
| bound | 3 | 空 ≤ 3 |
| block-patience | 3 | d 単位 global best が 3 再起動不更新でブロック打ち切り |
| max-seconds | 5400 | 1 ジョブ 90 分上限（VM 再起動窓） |
| trace-every | 1,000,000 | |
| restart-every / stagnation | 指定なし（既定 0） | **D1 は walker 内再起動なしで走っている**。1 ユニット = walker 1 プロセス 10^7 flips。D2 も同一にする（flips_run は全 212 ユニットが 10^7 で、W35 §2 の「10^7 × 10 再起動」は run 単位の外側で実現されている点に注意） |

前置手順（1 回だけ）: `output/walksat-d2-20261201/bin/walksat` を `g++ -O2` でビルドし、
`check-eval --ds 194 1003 188 --seeds 1 2 3 --states 3` で評価器 3 系統検証
（`eval-check.json` の `all_ok: true` を確認）してから投入。

## 2. D2 実行コマンド列とチェーン脚本の下書き

出力先: `output/walksat-d2-20261201/`（新規。D1 の `walksat-d1-20261117` には書かない。
問題・warm の `problem-d{d}.txt` / `warm-d{d}.txt` も D2 ディレクトリ内に初回実行時に生成される）。

投入コマンド（90 分ジョブ。これを resume 付きで繰り返す）:

```sh
cd research/experiments/parabola-ternary-selection-20261109
nohup python3 walksat_pilot.py deep \
  --ds 194 1003 188 \
  --seeds 1 2 3 4 \
  --noises 0.1 0.2 \
  --runs 10 --flips-per-run 10000000 \
  --lam 1000 --bound 3 \
  --block-patience 3 --max-seconds 5400 \
  --trace-every 1000000 \
  --output output/walksat-d2-20261201 \
  --exe output/walksat-d2-20261201/bin/walksat --resume \
  >> output/walksat-d2-20261201/job.log 2>&1 &
```

チェーン脚本の下書き（w39-deep-chain.sh の D2 版。総ブロック = 3d × 4seed × 2noise = 24、
総ユニット = 240。`~/workspace/kyouen-omp/tasks/w53-deep-d2-chain.sh` として想定）:

```sh
#!/usr/bin/env bash
# SAT-side D2 deep run chain (W53 draft). 24 blocks / 240 units max.
# Completion signal: 24 deep-stop markers (robust; D1's job.log-tail grep
# was the fragile part that stalled the D1 chain at 2026-11-18 23:37).
set -uo pipefail
export PATH=$HOME/.local/bin:$PATH
TASKS=$HOME/workspace/kyouen-omp/tasks
LOG=$TASKS/w53-deep-d2-chain.log
EXP=$HOME/workspace/kyouen-omp/full/research/experiments/parabola-ternary-selection-20261109
OUT=$EXP/output/walksat-d2-20261201
cd "$EXP" || exit 1
log() { printf '%s %s\n' "$(date -Is)" "$*" >> "$LOG"; }
count_units() { ls "$OUT"/deep-d*.json 2>/dev/null | wc -l; }
count_stops() { ls "$OUT"/deep-stop-*.json 2>/dev/null | wc -l; }
log "d2-chain start; blocks 24, max units 240"
if [ ! -x "$OUT/bin/walksat" ]; then
  mkdir -p "$OUT/bin"
  g++ -O2 -o "$OUT/bin/walksat" walksat.cpp >> "$LOG" 2>&1 || { log "STOP: build failed"; exit 1; }
fi
if [ ! -f "$OUT/eval-check/eval-check.json" ]; then
  uv run --locked --with python-sat==1.9.dev21 python walksat_pilot.py check-eval --ds 194 1003 188 --seeds 1 2 3 --states 3 \
    --output "$OUT/eval-check" --exe "$OUT/bin/walksat" --cnf-dir output >> "$LOG" 2>&1
  python3 -c "import json;d=json.load(open('$OUT/eval-check/eval-check.json'));assert d.get('all_ok'),d" >> "$LOG" 2>&1 || { log "STOP: check-eval not all_ok"; exit 1; }
fi
stall=0; prev=$(count_units)
for i in $(seq 1 40); do
  log "batch $i start (units: $prev/240, stops: $(count_stops)/24)"
  uv run --locked --with python-sat==1.9.dev21 python walksat_pilot.py deep --ds 194 1003 188 --seeds 1 2 3 4 \
    --noises 0.1 0.2 --runs 10 --flips-per-run 10000000 --lam 1000 --bound 3 \
    --block-patience 3 --max-seconds 5400 --trace-every 1000000 \
    --output "$OUT" --exe "$OUT/bin/walksat" --resume >> "$OUT/job.log" 2>&1
  log "batch $i exit rc=$? units $prev->$(count_units) stops $(count_stops)/24"
  if grep -q 'SOLVED ' "$OUT/job.log" 2>/dev/null; then
    log "D2 SOLVED: witness found (W35 §4 手順へ: verify_subset.cpp 独立幾何検査)"; exit 0
  fi
  if [ "$(count_stops)" -ge 24 ]; then log "ALL DONE: 24 blocks stopped/patience-done ($(count_units) units)"; exit 0; fi
  now=$(count_units)
  if [ "$now" = "$prev" ]; then stall=$((stall+1)); log "stall $stall"; [ "$stall" -ge 2 ] && { log "STOP: stalled twice"; exit 4; }; else stall=0; fi
  prev="$now"; sleep 5
done
log "d2-chain stopped: max batches, units $(count_units)/240"; exit 6
```

D1 版からの変更点:
- `--ds 194 1003 188`、`--seeds 1 2 3 4`、出力先・LOG を D2 用に。
- 完了判定を job.log 末尾の `"blocks_skipped_done": 60` grep から **stop マーカー数
  （`deep-stop-*.json` = 24）** に変更。D1 では batch 2 の summary 行が tail 5 行に入らず
  「stalled twice」で誤停止（2026-11-18 23:37、実害なし: 60/60 ブロック完了後だった）。
- SOLVED 判定は runner が `SOLVED {…}` 行を出すのでそれで grep（D1 版の
  deep-report.json grep より早い段階で拾える）。

進捗確認（いつでも）:

```sh
python3 walksat_pilot.py deep-report --ds 194 1003 188 --seeds 1 2 3 4 \
  --noises 0.1 0.2 --runs 10 --flips-per-run 10000000 \
  --output output/walksat-d2-20261201
```

`solved=true` が出た場合の入口は W35 §4（best → candidate → `verify_subset.cpp`
独立幾何検査 → A(2647)=1322 確定判定）。失敗しても UNSAT の証拠にはならない（W35 §4 の境界）。

## 3. 再起動で途中から再開できること（runner 仕様からの確認）

`walksat_pilot.py` の `cmd_deep`（実装を読んで確認。W39 §1・§5 の記述と整合）:

- 1 ユニット = (d, seed, noise, run) = walker 1 プロセス（10^7 flips）。終了後に
  `deep-d{d}-seed{s}-noise{n}-run{rr}.json` を tmp → rename の**アトミック書き込み**。
  kill されても失うのは実行中ユニット 1 件のみ。
- `--resume`: 存在するユニット JSON を skip。`block_progress` が既存 JSON を run 順に
  replay して streak（d 単位 best 不更新回数）を再構築し、**未完の最初の run 番号**から
  再開するので、patience の進捗も失われない。
- `deep-stop-…-seed…-noise….json` マーカーのあるブロックは skip。
- `--max-seconds 5400` 到達時はユニット境界で cleanly 終了
  （summary に `stopped_by_time_cap`）。残りは同一コマンドの再実行で継続。
- walker の best 状態は改善毎に `beststate-d{d}-seed{s}-noise{n}-run{rr}.txt` へ flush
  （W39 §5 の SIGKILL テストで、flush 済み best だけは正しく読めることを実証済み）。
- W39 §5 の実テスト: SIGKILL で損失 run01 のみ、同一 `--resume` コマンドで run01 から
  再開して完走。D2 でも同一コマンドの再実行が再開手順のすべて。

## 4. 所要時間見積もり（W39 実測 fps からの再計算）

D2 の上限予算: 3 d × 4 seed × 2 noise × 10 run × 10^7 flips = **2.4×10^9 flips**
（240 ユニット）。

fps の実測根拠（D1 212 ユニットの deep-report.json）:
min 103,190 / median 158,947 / max 209,558。D1 全ユニットの合計は
2.12×10^9 flips を 13,957 s で走っており、**平均 151,891 fps（65.8 s/ユニット、計 3.88 h）**。

| 速度仮定 | 240 ユニット完了まで |
|---|---|
| min 103,190 fps（D1 busy 時実測下界） | **6.46 h** |
| W35 保守 130,000 fps | 5.13 h（W35 の 5.1 h と一致） |
| D1 実測平均 151,891 fps | **4.39 h** |
| D1 median 158,947 fps | 4.20 h |

ただし block-patience=3 の効果で D1 は 600 単位中 **212 ユニット（35.3%、平均 3.53
ユニット/ブロック）** で全 60 ブロックが停止した。D2 が同密度なら 24 ブロック × ~3.5 ≈
85 ユニット ≈ 8.5×10^8 flips ≈ **1.5〜2.3 h**[INFERENCE]。
D2 の d は pilot での出発違反が大きく（§5）、改善頻度が低いぶんブロックが早く死に、
240 ユニット上限には届かない可能性が高い[INFERENCE]。逆に言えば 240 全走りの
4.2〜6.5 h はほぼ上界。

**計画値: 6.5 h で見る（W39 教訓どおり長め）。早く終わればその分浮く。**
なお 1 ジョブ = 90 分分割なので、VM 再起動運用で 5〜6 ジョブ程度。

## 5. D2 を実行すべきかの判断材料（D1 decay 曲線から）

D1 の実測（deep-report.json + ユニット JSON から再集計。cum-best = 実行順の累積 d best）:

- per-d best と cum-best trajectory（実行順、`→` は改善）:
  - 717: best **13**。24→20→17→15→14→13（改善は先頭 ~24 ユニット集中、以降 22 ユニット不改善）
  - 602: best **14**。19→15→14（改善は先頭 ~9 ユニット、以降 31 ユニット不改善）
  - 488: best **15**。22→21→20→18→16→15（以降 ~18 ユニット不改善）
  - 147: best **15**。23→21→19→15（改善は先頭 ~22 ユニット、以降 22 ユニット不改善）
  - 1166: best **16**。17→16（改善は run 数個、以降 ~25 ユニット不改善）
- W32 pilot（1M flips × 4 ラン/d、best 20〜22）→ D1（10^7 × ~40 ユニット ≈ 100×の
  flips）で best は −4〜−7 改善。**その後の plateau は長く、減衰傾斜は最終ユニット
  までにほぼ 0**[INFERENCE: block-patience が効いているとはいえ、d 単位 best は
  各 d の後半 15〜30 ユニットで一度も動いていない]。
- 13〜16 → 0 のギャップを観測された減衰傾斜で外挿しても埋まらない[INFERENCE]。
  witness が見つかる見込みについて正のシグナルは D1 には無い。
- noise A/B（(d, noise) 別 best）: 602 が 0.1:14 vs 0.2:18、717 が 13 vs 16 で
  **noise 0.1 が優位、488 は 0.2 が +1、147・1166 は同点**。noise 0.2 の優位性は
  D1 では示されなかった[INFERENCE: 5 d × 4 seed 規模では判断材料として弱い]。
- D2 の d は pilot での出発点が Tier 1 より悪い（allmin: 194=24, 1003=27, 188=27。
  Tier 1 は 20〜22）。同一機械で走らせても best は Tier 1 と同水準かそれ以上に
  なるとは予想しにくい[INFERENCE]。
- コスト面: §4 のとおり上界 6.5 h、期待値 1.5〜4 h 程度で、Tier 1 より安い。
- 前提の再確認（W35 §1）: Tier 分けは探索難度指標であって SAT の所在予測ではない。
  D1・D2 全滅は UNSAT の証拠にならず、1296 ≤ A ≤ 1322 は不変。

まとめ: decay 面からの「やる価値が高い」シグナルは無いが、コストが小さく、
Tier 2 の d が 10^8 flips 級でどこまで下がるかという分布情報自体は
D3 判断（W35 §6）の入力になる。実行するなら §2 の脚本どおり。判断は本logの外で。

（完）
