# ab-search-engine-fix-20261212 — 列満杯探索器の健全性バグ2件の発見・修正と前方刈り3種（K2151 キットの増補）

## 位置づけ

K2151（`research/knowledge/items/K2151-ab-box-saturation-parity.md`）の探索器
`absearch.js` に対する**健全性バグ2件の発見と修正**、および**0ノード〜葉近傍の前方刈り3種**のキット。
**K2151 の出版済み結論（m_sat 8箱確定・定理1/2・組分類補題）はすべて不変**:
下限は紙証明（K2150 定理A・系A1・定理1）、上限は明示証人の独立全文検査
（2述語・全 C(3ab,4) 組・違反0）であり、探索器の挙動に依存しない。
影響を受けるのは探索器自身の較正数値（下記）のみ。

## バグ1（pairs 配列の再帰跨ぎ破壊・published エンジンに存在）

`absearch.js` は hot-quad のペアマスク配列 `pairs` を**モジュールレベル変数**とし、
`dfs` の冒頭で `pairs.length = 0` + refill する。子再帰 `dfs(i+1)` は同じ配列を
depth i+1 用に書き換えるため、**再帰から戻った親のオプションループは
別深さの hot リストで検査を続ける**。

- 偽受理: 親深さで誤って通過した列が、その列を maxCol とする hot-quad
  （2ビットペア）を完成させうる → 検証で badPtolemy>0 になり得る無効 witness。
- 偽拒絶: 逆に有効候補を誤って刈る → 探索の完全性（UNSAT 完走の意味論）が欠落。
- **腐敗計装（orig_absearch_meter.js）**: (3,3)@15 完走（520,437 nodes・SAT）で
  **全 236,796,923 trials 中 29,468,375 trials（12.4%）が stale な pairs で検査**
  されていた（深さ別: [0,0,21,5875,654956,8167765,17458608,3181150,0]・
  meter_c33.json）。計装は受動的（探索挙動・ノード数は非計装と同一）。
- 今回の再実行では原典も偶然クリーンな witness を出した
  （verify_orig_c33.log: badPtolemy=0）——バグは「常に無効 witness を出す」のでは
  なく「検証に依存する健全性欠落」であることの実例。
- 修正（absearch2.js）: `pairs` を dfs ローカル変数化。

## バグ2（tripleToOpt のシャッフル前構築・seed モード限定）

`absearch.js` は sum-triple → オプション索引の Map `tripleToOpt` を
**オプションシャッフル（ABSEARCH_SEED>0）の前に構築**する。シャッフル後に
`lastColumnOptions()` がこの Map を使うと**無効な旧索引**を返し、LAST 列・
LAST−1 lookahead の候補がまったく別の列を指す。seed>0 の探索は
「壊れた空間」を走っていた（発見 witness は検証で必ず曝露されるが、
有効な完成を見逃す完全性欠落）。

- 出版済み結論への影響: なし（出版 witness はすべて seed=0 + 独立検査）。
- 修正: Map/索引を**シャッフル後に**構築（absearch2.js は文字列 Map、
  absearch3.js は数値キーのフラット Int32Array）。
- 帰結の記録: 2026-12-12 早朝の (2,7)@23 seed スイープ（seeds 48/85/122+
  各590s・リセット前の未出版セッション）は壊れた空間を探索していたため
  「未発見」は**弱められた経験的証拠**としてのみ記録する（本キットの
  hunt は修正済みエンジンでやり直し）。

## 前方刈り3種（absearch2.js に実装）

1. **budget exit（0ノード・K2150 定理A1 の適用）**: 3ab > 2m−3 なら即 UNSAT。
   `ABSEARCH2_RAWBUDGET=1` で無効化（生探索の較正用）。
   例: (2,2)@7（3ab=12 > 11）・(2,3)@10（18 > 17）。
2. **column-parity 構造検査（0ノード・K2151 定理1機構の前方化）**:
   各列（k=3・高さ互いに distinct）の奇数ペア和個数はちょうど 0（3高さ同パリティ）
   または 2（混合）→ 使用奇数和値数は偶数必须。slack-0 なら nOdd 偶、
   slack-1 なら nOdd − (u奇?1:0) 偶を要求（u の奇偶は定理2で強制）。
   **(3,5)@24 が 0 ノードで UNSAT**（odd sums used = 23 が奇）——
   定理1の独立機械交叉検査（前セッションの ~3.3B trials 探索失敗を 0 ノードに短縮）。
3. **sum-coverage 完成刈り（葉+LAST−1）**: 最終列の 3 和は残値から逆算
   （和三元組 ↔ 高さ三元組は全単射）。slack-1 では偶数制約付きで u を落とす候補列挙。
   最終から2番目の列は「最終列への合法な完成が ≥1」を割り込む lookahead で刈る。

## absearch3.js（R-enum・高速化）

残値が14個以下の深さでは、次列の候補を「残値集合からの3つ組の直接列挙」
（C(|R|,3) ≤ 364 vs 全オプション走査 1771@23）で生成。各候補は
実現可能性（パリティ・z 範囲）→ mask 構成 → ban/hot 検査 → 数値索引で解決。
seed>0 では残値順序をノードごと決定論シャッフル（多様化）。
(2,6)@20 で全オプション走査 570,143,899 trials → 46,336,807 trials（8.1%）。
ただし本質的な仕事（assign/undo・再帰）は同じなので (2,6) では時間横ばい。
(2,7)@23 の単一コア実効速度: absearch2 6,266 nodes/s / absearch3 6,658 nodes/s
（60s 実測・rate_r27_*.json）。

## 較正結果（すべて修正版エンジン・seed=0 自然順）

| ケース | 結果 | 計測 |
|---|---|---|
| (2,2)@7 | UNSAT（budget exit） | 0 nodes・0 ms |
| (2,2)@7 raw | 完走 UNSAT | 463 nodes・16,205 trials・13 ms |
| (2,3)@10 | UNSAT（budget exit） | 0 nodes |
| (3,5)@24 | UNSAT（column-parity） | 0 nodes |
| (3,3)@15 | SAT・検証クリーン | 376,869 nodes・6,035 ms |
| (2,6)@20 | SAT・検証クリーン・u=21（奇・uParity=1 整合） | 500,132 nodes・38,698 ms |
| (2,6)@20 absearch3 seed1 | SAT・検証クリーン | 31,102 nodes・3,518 ms |
| (2,6)@20 prefix replay（11列固定） | 既知 witness を正確に復元 | 12 nodes・3,304 ms |

- 原典（バグ1あり）の (2,2)@7 raw 完走も同じく 463 nodes・16,205 trials
  （このインスタンスでは腐敗はノード数中立）。原典 (3,3)@15 は 520,437 nodes。
- 較正バグ2件の発見手法（本キットの方法論的成果）:
  ①**既知 SAT 値での較正**（(3,3)@15 の witness 検証失敗がバグ1を曝露）、
  ②**seed モードの end-to-end 検証**（(2,6)@20 seed1 witness の全文検証が
  バグ2修正を確認）、③**prefix リプレイ**（既知 witness の部分固定で探索器が
  受理するか）——再実装・改修時の必須較正として K2152 第16成果と同型。

## (2,7)@23 の hunt（進行中・非証拠）

m_sat(2,7) ∈ {23,24} の 23 側（未解決・K2151 実験的予想の検証対象）。
修正済み absearch3 で seed スイープ実行中（sweep_worker.sh・2 worker・
seed 101..140 / 201..240・各300s）。**タイムアウト・未発見は証拠として使わない**。
自然順 seed0 の完走 UNSAT は推定 10^2-10^3 時間オーダーで本レーンの範囲外
（深さヒストグラム: コストは深さ10-12に集中・深さ0-7はほぼ一意接頭辞）。
witness が発見された場合は verify_ab.js の全文検証（badPtolemy=0・
badRational=0・disagree=0・sumsDistinct・u 偶）を経て K2151 を amend する。

## 証明と有限計算の区別

- バグ1/2の修正: コードレビュー+腐敗計装（12.4% 実測）+較正（有限実行）。
- budget exit・column-parity 検査: **紙証明（K2150 定理A1・K2151 定理1/2）の
  適用**であり、探索とは独立に正当化される。
- 完走 UNSAT: 有限完全列挙（タイムアウトなし・(2,2)@7 raw のみ）。
- witness: 構成的存在証明（全文3D・2述語検査・違反0）。
- 探索の失敗・タイムアウト: 一切主張に使わない。
- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費。WIN/LOSS 裁定は chain owner 専限。
- check.py/build.py 未実行（repo checkout なし・scheduled task 実行でパソコン到達不可・慣例開示）。

## ファイル

- `scripts/orig_absearch.js` — K2151 出版版（バグ1/2 あり・参照・差分の基準）。
- `scripts/orig_absearch_meter.js` — 腐敗計装版（受動的・staleTrials/staleByDepth を出力）。
- `scripts/absearch2.js` — 修正+前方刈り3種の本命エンジン。
- `scripts/absearch3.js` — absearch2 + R-enum。
- `scripts/ablib.js`, `scripts/verify_ab.js` — K2151 キットと同一（自己完結化のため同梱）。
- `scripts/sweep_worker.sh` — (2,7)@23 seed スイープ駆動。
- `output/` — 較正 JSON・検証ログ・meter 結果・速度計測。
- `output/witnesses/` — (3,3)@15・(2,6)@20×3 の witness（全て検証クリーン）。

## 再現手順

```sh
node scripts/orig_absearch_meter.js 3 3 15 120 /tmp/m.json   # バグ1の腐敗実測
node scripts/absearch2.js 3 5 24 60 /tmp/p.json               # 0ノード parity UNSAT
node scripts/absearch2.js 3 3 15 120 /tmp/w.json               # SAT・較正
node scripts/verify_ab.js 3 3 15 /tmp/w.json                  # 全文検証
ABSEARCH_SEED=1 node scripts/absearch3.js 2 6 20 150 /tmp/s.json  # seed モード較正
ABSEARCH_PREFIX=7,49,98,... node scripts/absearch2.js 2 6 20 60 /tmp/r.json  # リプレイ
```
