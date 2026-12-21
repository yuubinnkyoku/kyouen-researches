# circle-65-m65-grind-tier1-0930z-20261217 — m=65-on-65 grind tier e<=1e8 完走（69,329軌道・cyclic 0）

maxCircle(65)<=64 への m=65-on-65 grind（K2564 ワークロード 565,278割当 → K2565 D4軌道 71,571 →
K2571 正準列挙）の第1段階。**e<=1e8 の全 69,329 軌道を正準列挙で完走し、全閉包集合が非円循環
（cyclic 0）であることを確認した。閉鎖集合の多重度補正総和 closedMultSum = 139,130,599。**
これは 0830z セッションがサンドボックスリセット（4回目）で喪失した旧実績
（69,329軌道・closedMultSum 139,130,599・cyclic 0）の完全再現である。

## エピステミックな位置づけ

- m=65-on-65 全体（71,571軌道）は未完。残り 2,242 軌道（1e8<e）。**maxCircle(65)<=64 は open のまま**。
- 11x11 空盤は **UNKNOWN 不変**。本キットは証明基盤の部分計算であり勝敗の断定要素を含まない。
- tier 内の主張「e<=1e8 の全割当（軌道代表 69,329）の閉包は非円循環」は有限計算として確定。
  軌道の closed/cyclic 不変性（K2565・run66on65 163軌道で実証済み）により、代表の cyclic==0 は
  軌道全メンバー（tier 内 565,278割当のうち size 加重 552,008割当）に波及する。

## 環境復旧（byte-exact）

- `grind65_precompute.js`: 公刊 kit circle-65-m65-grind-groundwork-0635z から取得。
  git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca` 一致。
- `canon_section.js`: 公刊 kit circle-65-canon-enum-0830z から取得。sha256 `44dbb5fa…` 一致。
- `canon65.js` = `head -1421 grind65_precompute.js` + `canon_section.js`。
  sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c` 一致。
- 検証ゲート再実行: canon-selftest 7/7 PASS・canon-validate66on65 1009/1009
  （sumClosedMultSum 10,994,600 厳密一致・約19秒）。
- census 再生成: `census65on65 --out census65on65-full.jsonl`（174秒・565,278行）が公刊 K2564 値と
  **byte-identical**（sha256 `8df102ba…`）。
- plan 再生成: `canon-plan65` 71,571軌道・sizeHist {1:14,2:52,4:1720,8:69785}・
  totalE 4,218,855,878,118,032・sumRepE 2,109,423,046,364,023（K2565 出版値と全一致）。

## grind 実行

```sh
node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl --emax 100000000 --budget-ms 240000
# budgetStop=true の間くりかえし（resume は --out の complete レコードで自動）
```

6ウィンドウで完走（各240秒予算・最終窓は予算内で終了）。実行約25分。
結果（`output/tier1-summary.json`）:

- orbits 69,329（byH {1:67828, 2:1461, 4:35, 8:5}）・closedPositive 35,528
- sumClosed 134,555,728 / **sumClosedMultSum 139,130,599**（旧実績値と完全一致）
- **sumCyclic 0**・sumLeaves 12,671,757,980・sumNodes 41,636,325,430

## 検証

1. **旧実績アンカー一致**: closedMultSum 139,130,599・軌道数 69,329・cyclic 0 が
   0830z ログ記録のリセット前実績と完全一致（リセット前の個別レコードは喪失済みのため
   総合値での一致）。
2. **direct vs canon 標本交叉検証**（`scripts/xcheck_sample_tier1.js`・`output/sample-xcheck.json`）:
   tier から 85 軌道（closed>0 40件・h>1 15件・closed=0 の無作為30件・決定的LCG・e<=3e6）を
   抽出し、直接枝刈り列挙 `runCasePruned` と正準列挙記録を照合。
   **85/85 PASS**（directClosed == canonMultSum・cyclic 一致・directLeaves >= canonLeaves）。
   ビルド: `head -2201 canon65.js > lib65.js && cat xcheck_sample_tier1.js >> lib65.js && node lib65.js`。
3. **決定性**: `--emax 1000000` の再実行（6,848軌道）が本番 run65-out.jsonl の
   先頭 6,848 行と byte-identical（mismatch 0）。
4. エンジン・census・plan の SHA はすべて公刊値と一致（上記）。

## 残ワークロード（次回レジューム）

残り 2,242 軌道（ΣrepE 2,109,318,909,167,182・正準仕事量 Σe/h 527,256,256,342,184 ≈ 155M/s で約40日）:

| tier | 軌道数 | Σe |
| --- | --- | --- |
| 1e8–1e9 | 1,212 | 430,796,113,262 |
| 1e9–1e10 | 602 | 1,951,455,888,859 |
| 1e10–1e11 | 287 | 9,572,010,683,675 |
| 1e11–1e12 | 95 | 31,968,970,624,282 |
| >=1e12 (whale) | 46 | 2,065,395,675,857,104 |

hHist {1:1957, 2:259, 4:17, 8:9}。1e8–1e9 tier は約46分（12窓）で完走可能。
whale 46軌道は canon-slice65（DP計数駆動スライス）で個別に閉じる設計（rep 96599 から）。

## 開示

- run65-out.jsonl（12,533,042 bytes・69,329行・sha256 `a58db821…`）はサイズ超過のため
  kit 外 REGENERABLE 参照（`output/run65-out-ref.txt`）。上記コマンドで byte-identical 再生成可能
  （決定性は先頭 6,848 行で機械検証済み）。
- 本セッション開始時点（09:33Z）の最新 main は eb60ce2b（0830z パート2）。出版前に
  80949279（高速レーン0945z・K2572）を確認し、新規 item は K2573 に採番した。
