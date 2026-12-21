# circle-65-canon-slice-whale-1500z-20261217 — whale攻略第二レーン（96599完走目標+269442）・進捗push

1500z長期レーンセッション。1430zセッション（circle-65-canon-slice-whale-1430z）が
whale帯攻略を開始済み（96597+96599着手）のため、慣例（0315z/1100z/1200z）に従い
本セッションは以下に再位置づけした:

1. **rep 96599（k=3・size2・h=4・e=1,343,013,188,128）は本セッションが完走する**
   （1430zの出版前の14:34Zからgrind進行中・本push時点39.3%完了）。
   完走時の集計は1430zの同rep記録と**独立交叉検証**（threshが異なるため
   集計値での照合）。
2. **rep 96597は1430zレーンに譲る**。本セッションの部分記録（2.94%・5 slices・
   thresh=1e10で1430zの1e9とスライス境界が異なる）は参考として公開するが
   resumeには使わないこと。
3. **次の固有whale rep 269442（k=2・size4・h=2・e=1,343,020,270,392）を本セッションが取る**。
   1430zは96597/96599完了後は269445以降に進むことを推奨（本pushで主張済み）。

## 着手時点の再構築（1430zと同一手順・すべて公刊blobから・検証済み）

- canon65.js sha256 `451556e1…`（公刊値一致）・census65on65 565,278行
  sha256 `8df102ba…`（K2564一致）・plan65 71,571軌道 sumRepE 2,109,423,046,364,023
  （K2565一致）・resume証書（1215z compact3+donerows=70,787）再構築で
  `canon-run65 --emax 2e9` attempted=0・集計完全一致。

## 検証ゲート（whale実行前に実施・全PASS・1430zのゲートに追加網羅）

1. **rep 1000（k=4・h=1・e=1,042,012,900）**: canon-slice65 --thresh 1e8 完走
   （118 slices・429 splits）→ 公刊record（leaves=97,119,508・closed=1,156,207・
   closedMultSum=1,156,207・cyclic=0）と**leaves含め全フィールド完全一致**
   （output/slice-val-1000.jsonl）。
2. **rep 98822（k=3・h=8・e=1,220,395,944）**: 同様に完走（121 slices・432 splits）→
   公刊record（leaves=17,389,347・closed=176,961・closedMultSum=1,415,688・cyclic=0）と
   **leaves含め全フィールド完全一致**（output/slice-val-98822.jsonl）。
   **h=8（最大pin安定化群）でのslice65一致は1430zゲート（h=1のみ）に対する追加網羅**。
3. c(p)=c0+c1分割不変式は全splitで機械検証（違反時は即throw）。
   c=0スライスはDFSなしで廃棄（rep1000で312/430子スライス廃棄・73%）。

## 進捗（このセクションはprogress pushごとに更新）

- whale-96599.jsonl: 進行中（本push時点 doneCfrac=39.29%・80 slices・
  leaves=7,525,992,519・closed=99,406,450・closedMultSum=397,625,730・cyclic=0・
  不変式OK）。thresh=1e10・窓240秒。
- whale-96597.jsonl: 2.94%で中断・1430zに譲渡（上記参照）。
- rep 269442: 未着手（96599完走後に開始）。

## 実行コマンド（再現・resume）

```sh
node canon65.js canon-slice65 --plan plan65.jsonl --rep 96599 \
  --out whale-96599.jsonl --thresh 10000000000 --budget-ms 240000
# budgetStop=true の間繰り返す（done/split recordで自動resume）
node progress65.js whale-96599.jsonl 1343013188128   # 正確な残作業・不変式検査
```

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは
  証明基盤の grind 進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計を証明値として扱う。
