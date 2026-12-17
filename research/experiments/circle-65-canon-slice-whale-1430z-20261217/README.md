# circle-65-canon-slice-whale-1430z-20261217 — m=65-on-65 whale軌道（e>1e12・46軌道）canon-slice65攻略の開始

1430z長期レーンセッション。並走1200z（tier-3 mid 2e9-5e9）・1230z（tier-3 hi
5e9-1e10）との帯衝突を避け、**だれも未着手のwhale帯（e>1e12・46軌道・sumE
2,065,395,675,857,104 = 残作業量の約98%）**をcanon-slice65（DP計数駆動適応
スライス・K2571実装）で攻略開始した。本キットは進捗push（リセット耐性）。

## 着手時点の再構築（すべて公刊blobから・検証済み）

- エンジン: `grind65_precompute.js`（blob e697ced8…）1-1421行 + `canon_section.js`
  （0830z kit）→ `canon65.js` sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
  （公刊値と一致）。
- census65on65再生成 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  （K2564公刊値と一致）。canon-plan65再生成 71,571軌道・sumRepE
  2,109,423,046,364,023（K2565公刊値と一致）。
- resume証書の実働消費: 1215z compact3 4 part + donerows=70,787 → done 70,787行
  再構築（rebuiltSumClosed=1,010,357,032・rebuiltSumMult=1,052,322,777）→
  `canon-run65 --emax 2e9` が attempted=0・budgetStop=false・集計完全一致。

## whale帯の構造（output/whales.tsv・46行・e昇順）

| rep | k | size | h | e |
|---|---|---|---|---|
| 96597 | 3 | 4 | 2 | 1,343,013,188,128 |
| 96599 | 3 | 2 | 4 | 1,343,013,188,128 |
| 269442/269443/269445/269450 | 2 | 4-8 | 1-2 | 1,343,020,270,392 |
| … | | | | |
| 269330 | 2 | 4 | 2 | 167,951,951,946,304 |
| 96554 | 3 | 1 | 8 | 360,031,560,721,264 |
| 269329 | 2 | 1 | 8 | 1,029,816,560,841,112 |

sumE=2,065,395,675,857,104。最大単独whale rep 269329が全体の約50%。
本セッションは最小2 whale（rep 96597・96599・ともに e=1.343e12）から着手。

## 検証ゲート（whale実行の前に実施・全PASS）

1. **既知結果との一致**: tier-3 low rep 1000（k=4・h=1・e=1,042,012,900・
   公刊record closed=1,156,207 / closedMultSum=1,156,207 / cyclic=0 /
   leaves=97,119,508）に対し `canon-slice65 --thresh 1e8` を完走
   （118 slices・429 splits・complete=true・root DP count==plan e）。
   **全フィールド完全一致**（output/slice-gate-1000.jsonl・547 records）。
2. **決定性**: ゲートの再実行（新規outファイル）がbyte-identical。

## 進捗（このセクションはprogress pushごとに更新）

- **96599は1500z長期レーンセッションに譲渡**（同セッションが完走を主張・
  14:56Z push）。本セッションの96599レコード（796 done slices・進捗push 1時点）
  は `output/whale-96599.jsonl` に公開済みで、1500z側のレコードとmerge可能
  （done/split recordは決定的で同一sliceの重複は冪等）。
- **96597**: 進行中 35.98%（827 done slices・doneC=483,225,911,493・cyclic 0・
  closed=186,763,357・closedMultSum=373,526,714・不変式OK）。
- **96603**: 進行中 16.85%（381 done slices・cyclic 0・不変式OK）。
- **269443**: 1窓のみ実施（1.68%・41 done slices・cyclic 0）でpark。
  レコードはresume証書として公開（k=2 h=1はレートがk=3 h=2の約1/3で
  単独完走に約4時間・将来セッション向け）。

## 実行コマンド（再現・resume）

```sh
node canon65.js canon-slice65 --plan plan65.jsonl --rep 96597 \
  --out whale-96597.jsonl --thresh 1000000000 --budget-ms 265000
# budgetStop=true の間繰り返す（done/split recordで自動resume）
```

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは
  証明基盤の grind 進捗記録であり、勝敗の断定要素を含まない。verdicts 不消費。
- 進捗pushは数窓ごと（リセット耐性）。未完のwhaleレコードは証明値でない。