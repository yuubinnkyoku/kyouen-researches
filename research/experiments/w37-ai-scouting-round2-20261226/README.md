# w37-ai-scouting-round2-20261226

Round 2 の opencode CLI 外部モデル探索の一次記録。K3293–K3295 の確定結果とは
区別する。出力は scratch から必要物だけを移して整理した。

## 呼び出し

| 探索 | 実モデル | 呼び出し | 結果 |
|---|---|---|---|
| Muse brainstorm | `opencode/muse-ember-1.1-free#max` | exit0, 140.0 s | 6 提案（下記） |
| Muse critique | 同上 | exit0, 116.5 s | 各提案を採否、実パイロット2件 |
| DeepSeek brainstorm | `opencode/deepseek-v4.1-flash-free#max` | exit0, 263.5 s | 4 提案、subagent が hostile critique と小パイロット |

生出力: `muse_brainstorm1.stdout.txt` (11,954 B), `muse_critique1.stdout.txt` (8,219 B),
`deepseek_brainstorm.stdout.txt` (12,991 B)。プロンプト・meta・stderr・ラッパも併存。
DeepSeek へのプロンプトは全事実を inline にし repo reading を禁止、<2500語を要求した。

## Muse round2 の評価

- **A2-1 S-orbit profile 分割**: 任意の素な Z を整数 S-軌道本数 u で分類する
  完全分割ではあるが、scout のパイロットで実用不能と判明。
  - `muse_tiny_pilot.py/json` は保存 N から rank_Q(N)=rank_Q(N^t)=9、nullity7 を確認。
  - Y0 profile c で N^t c=50·1 を確認。しかし clear した有理 nullspace basis の
    SNF は `[1,1,1,5,5,5,5]`、index625 で**飽和していない**。これを無視した
    27,649 profile は誤り。飽和整数核に直すと LP box は約2.06×10^9。
  - 2,000,000 一様サンプル中11,961が feasible（0.0059805±0.0000545）→
    約 **12,339,000±112,000** profiles と推定（推定であり全数ではない）。
    DRAT-per-cell の完全証明キャンペーンは非現実的。**停止判断**。
- **A1-1 C5不変 disjoint Z**: 標準 S の部分群 C5=<g1^5>。80軌道すべて長さ5、
  Y0 と交わらない軌道は F=21（105直線）。C5不変 disjoint Z は20軌道の和なので
  C(21,20)=21候補だけ。全件が2-coverでなく、最良 L1欠損210（直線検証）。
  `muse_tiny_pilot.py/json`。標準C5の1件のみで他の部分群は対象外だが、
  本roundの K3293 が全素数位数対称性を既に排除。
- A1-2 trade-walk / random m4 sampling は完全性なし、split-SATは開放問題と同難度。
  A2-2 joint refinement は既に大きい。B1/B2 Q9.1 は既知の盲目/弱伝播、SOS等も既知。
  Muse自身が「Q9.1に高レバレッジの新経路なし」と結論。完全性のないtrade-walkは
  proof戦略として不採用。**停止判断**。
- 教訓: 有理 nullspace の clear 基底を整数核と見なすと index625で過小計数する。
  飽和を確認せず profile 数を数えてはいけない。

## DeepSeek round2 の評価

- 提案1 **disjoint spreads packing**: Y0 に素な spread は K2947 で UNSAT 済み、
  2本の素な spread が q=7 に無いことも K1820/K1716等で既知。死案。
- 提案2 **位数7/5/3/2部分群不変の m=4 列挙**: 非Singerのm4を生成する具体策だが
  独立した非自明な道はまだ出ず、task-6の unfixed 探索と重複。半分（2-cover）を
  不変に限る誤りも指摘。優先度低。
- 提案3 **4-ovoid 内の 1-ovoid 分解**: 点側1-ovoidは存在しない（Thas）ので空虚。
- 提案4 **4変数 scalar-invariant F7 ideal**: 401単項式の厳密符号化ではあるが、
  proper idealの解がF7有理点{x∈{0,1}}を出す保証なし。計算も超重量級でcheap pilotなし。
- Scout小パイロット `deepseek_pilot_orbit_count_stab.py/json`:
  K3290 の Stab_GSp(Y0)=H（位数16）を使い、300自由直線のH-軌道本数 u に
  整数緩和 `M u=2|O_i|` を課すと **HiGHS feasible**（0.107s、u は合計100、
  M u=32·1 厳密）。H不変の実際の2-cover制限は infeasible（想定どおり）。
  位数8部分群もfeasible、位数4はmixed/timed out、位数2粗系はskip。
  よって Stab16 の軌道カウント整数性緩和は盲目で、証明に使えない。
  これは数値的負の知見であり K3293 の素数位数安定化群排除とは別。
- 正しい指摘: `t=16` の固定 H は Y0 の安定化群であって任意の disjoint Z の
  対称性ではない。orbit-count は探索の必要条件にすぎない。

## 結論

Round 2 でもモデル提案だけで Q9.1 や固定 Y0 の一般 m4 を解く新経路は得られず、
むしろ2件の「安易な緩和・profile数え上げ」の失敗を安価に検出した。
実際の前進は K3293（全素数位数対称性の排除）、K3294（擬対合不変2-coverの実在）、
および K3295（F7 Boolean Macaulay の低次数ゲート負）から来た。
