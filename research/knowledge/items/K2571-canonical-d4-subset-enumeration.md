---
id: K2571
title: "D4部分集合正準列挙の実装と全検証: pin安定化群Hによる自由部分集合の辞書式最小フィルタで閉鎖集合を軌道単位に列挙し、多重度補正 |H|/|stab| の総和 closedMultSum が直接列挙の閉鎖総数を厳密再構成。公刊run66on65全1,009割当でclosedMultSum/cyclicが1009/1009完全一致（sumClosedMultSum 10,994,600厳密一致・cyclic全0・正準葉237,835,848=直接977,225,994の24.3%・18秒）。7ケース×4チェック（集合一致/brute多重度/公刊値/軌道-安定化群総数再構成）全PASS・変異電池8チェック（DROPG/MULTSTAB検出・PERMSWAP無害・葉完了バグ修正を開示）。実測net速度4.38〜4.65x（|H|=8・leafRatio 7.46-7.52）。canon-plan65（軌道分解+e昇順rep表）・canon-run65（resume・maxNodes裏止め）・canon-slice65（DP計数駆動適応スライス・分割不変式c0+c1=c機械検証）も実装。旧実装はサンドボックスリセットで喪失、本項は再実装"
kind: computation
status: computed
topics:
- symmetry-reduction
- curve-size-census
- counting-bound
- implementation
- verification
aliases:
- canonical subset enumeration under the D4 pin stabilizer (runCaseCanon): lex-min decision-string filter, multiplicity bookkeeping |H|/|stab(S)|, leaf-completion fix
- full validation vs published run66on65.jsonl: 1009/1009 rows, closedMultSum 10,994,600 exact, cyclic all 0, canonical leaves 237,835,848 (24.3% of direct 977,225,994), ~18s wall
- selftest battery: n70 k4/k3/k2 (4/28/184, |H|=8), 66on65 idx9=258 / idx11=360 (|H|=4) / idx83=1, n4-m8 (closed 1, cyclic 1, positive control); checks SETEQ (canonical DFS sets == bruteCanon-filtered sets), MULTSUM (vs brute multiplicity sum), PUBLISHED (vs anchors), PARTITION (all-closed count == closedMultSum, orbit-stabilizer reconstruction)
- mutation battery: BASE 2 anchors pass; DROPG detected (non-integer mult 3/2, 7/2 or over-count 7>4); PERMSWAP benign (g<->g^-1, H inverse-closed); OFFBYONE / PERMCORRUPT not-detected (documented empirical); MULTSTAB detected (mult=1 gives 117!=360, 1!=4); POS n4m8 cyclic=1 found canonically
- measured net speedup 4.56x/4.65x/4.38x on 66on65 idx421/153/0 (|H|=8), leafRatio 7.51/7.52/7.46, canonical leaf rate 11.4-19.4M/s vs direct 19.5-32.0M/s
- tooling: canon-plan65 (census -> orbit reps, orbitKey6565, machine checks e-invariance / |H|*size=8 / totalE, e-ascending rep table), canon-run65 (multi-prefix, resume, maxNodes backstop, budget), canon-slice65 (DP-count-driven adaptive slicing: c(p) = xr2Count(suffix, need-S, effBound-sF), exact split invariant c0+c1=c, c=0 slices discarded without DFS, done/split record resume)
relations:
- type: extends
  target: K2565
  note: K2565が未着手としていた第2段階（部分集合正準化）の実装・検証。理想極限 totalE/8 の実測への第一歩で、|H|=8ケースで実測net 4.38〜4.65x（正準化オーバーヘッド込み）
- type: related
  target: K2564
  note: m=65-on-65 grind（maxCircle(65)<=64）の計算量削減基盤。canon-plan65/run65/slice65 が軌道代表grindの道具群
- type: related
  target: K2562
  note: 公刊run66on65.jsonl（1,009割当・sumClosed 10,994,600・cyclic 0）が本項の全検証の照合対象
artifacts:
- path: research/experiments/circle-65-canon-enum-0830z-20261217/scripts/canon_section.js
  role: implementation
  note: 公刊grind65_precompute.js（blob e697ced8）のhead -1421への追加セクション。runCaseCanon（applyDec/undoTo・compacted active list・葉完了fix・多重度assert）・bruteCanon・collectAllClosed・canon-selftest/canon-mut/canon-validate66on65/canon-plan65/canon-run65/canon-bench/canon-slice65・dispatch
- path: research/experiments/circle-65-canon-enum-0830z-20261217/README.md
  role: documentation
  note: ビルド手順（canon65.js = head -1421 + canon_section.js・sha256 451556e1…）・意味論・検証結果・開示（サンドボックスリセットによる旧実装喪失と再実装・葉完了バグ）・再現コマンド
- path: research/experiments/circle-65-canon-enum-0830z-20261217/output/canon-selftest.json
  role: data
  note: 7ケース全PASS（決定性byte-identical 2回確認）
- path: research/experiments/circle-65-canon-enum-0830z-20261217/output/canon-mut.json
  role: data
  note: 変異電池8チェック（決定性byte-identical 2回確認）
- path: research/experiments/circle-65-canon-enum-0830z-20261217/output/canon-validate66on65.json
  role: data
  note: 1009/1009完全一致・sumClosedMultSum 10,994,600・sumCyclic 0（決定性byte-identical 2回確認）
- path: research/experiments/circle-65-canon-enum-0830z-20261217/output/canon-bench.json
  role: measurement
  note: 測定値（決定性対象外）。net 4.56x/4.65x/4.38x・closedAgree全true
- path: research/experiments/circle-65-chordr-prune-1100z-20261217/scripts/patch_canon65b.js
  role: implementation
  note: 1100z追記。canon65.js→canon65b.js導出パッチ（8置換・出現回数検証付き）。予算結合変位枝刈りP1/P2（R=effBound−消費済みskip floが残りchord変位を束縛・SM[i][rem]が残りtaken変位を束縛）を追加。派生canon65b.js sha256 2d3b1916…
- path: research/experiments/circle-65-chordr-prune-1100z-20261217/output/ab-tier3.json
  role: measurement
  note: 1100z追記。m=65-on-65 tier-3実rep（1000/98822）の参照⇔pruned完全実行A/B: 葉0.9016/0.9073・実時間1.218x/1.089xで純損失。closed/mult/cyclic完全一致
scope: 標準65×65整数格子盤のdirection-pinned閉包ワークロード（m=66-on-65全1,009割当での全検証、m=65-on-65用道具群実装）。grind本体はtier 1（e≤1e8・69,329軌道）が0915zセッションで完走（K2574）、tier 2/3は未着手。maxCircle(65)<=64 は open、11×11空盤は UNKNOWN 不変。1100z追記: 予算結合変位枝刈りP1/P2（canon65b）は検証済みだが測定で純損失のため不採用（下記追記）
evidence: full_implementation_with_four_gate_validation_selftest_seteq_mut_battery_1009_row_exact_match_against_published_table_and_measured_net_speedup
---

# D4部分集合正準列挙の実装と全検証

## 実装

K2565の第2段階圧縮（部分集合正準化）を実装した。割当 A=(k, extras) の pin 安定化群
H（D4内で pinned 多重集合を固定する要素・恒等含む）は自由位置に作用し、閉包条件
（加重和=0）は D4 同変なので、H は閉じた E' 集合を閉じた E' 集合に写す。
runCaseCanon は決定列（take=1/skip=0 の DFS 順ビット列）が H 軌道内で辞書式最小の
E' 集合だけを数える。比較は各 g ごとの pointer+状態スタックで増分実行
（applyDec/undoTo・compacted active list・swap-pop・厳密undo）し、first-diff で
S 側が負けた枝は即刈る。閉鎖葉ごとに多重度 mult=|H|/|stab(S)|（整数性assert）を
計上し、closedMultSum が直接列挙の閉鎖総数を厳密再構成する
（H軌道ごとに正準元はちょうど1個・軌道-安定化群）。

**葉完了バグ（開示）**: cnt===nE で i<nF の葉では残り位置は暗黙 skip(0) なので、
活性 g の比較を nF まで完了させないと、first-diff が葉境以降にある非正準集合が
通って過大計上する（旧実装で13件の過大計上として発見・修正済み。再実装でも
最初から組み込み）。

## 検証（4ゲート）

1. **canon-selftest**: 7ケース（n70 k4/k3/k2・66on65 idx9/idx11/idx83・n4-m8）×
   4チェック（SETEQ/MULTSUM/PUBLISHED/PARTITION）全PASS。PARTITION は
   「全閉鎖集合数 == closedMultSum」という軌道-安定化群による総数再構成の機械検証。
2. **canon-mut**: 8チェック。破壊変異（DROPG・MULTSTAB）は検出、PERMSWAP は
   無害（H の逆元閉性）、OFFBYONE/PERMCORRUPT は電池ケースでは非検出と開示。
3. **canon-validate66on65**: 公刊 run66on65.jsonl 全1,009行と
   closedMultSum/cyclic が**完全一致（不一致0）**。sumClosedMultSum 10,994,600
   厳密一致・cyclic 全0。正準葉合計 237,835,848（直接 977,225,994 の24.3%）・約18秒。
4. **canon-bench**: |H|=8 の idx421/153/0 で closedAgree 全true・
   **net 4.56x/4.65x/4.38x**（leafRatio 7.51/7.52/7.46）。

selftest/mut/validate は2回実行で byte-identical（決定性確認済み）。

## 道具群

- canon-plan65: census から D4 軌道分解（orbitKey6565）し、e 不変性・
  |H|·size=8・totalE を機械検証、e 昇順の rep 表（rep/k/size/h/e/extras/members）を出力。
- canon-run65: plan から軌道代表を grind（複数prefix・resume・maxNodes 裏止め・時間予算）。
- canon-slice65: DP 計数駆動の適応スライス。prefix p の正確な上界計数は
  c(p) = xr2Count(接尾辞, need − S, effBound − sF)（全整数演算・float64 で厳密）。
  分割は不変式 c0+c1 === c を機械検証し、c=0 のスライスは DFS なしで廃棄する。
  done/split レコードで窓をまたいで resume 可能。whale（例: rep 96599・|H|=4・
  e=1,343,013,188,128）はこのスライスで閉じる設計。

## 開示

旧実装（2026-12-17 0830z セッション前半）は検証途中でサンドボックスリセット
（プロジェクト史上4回目）により喪失した。本項は仕様とバグ知識を引き継いだ
再実装であり、検証電池は同等以上の強度で再構成した。ベンチ net は旧実測 3.43x
を上回る 4.38〜4.65x。grind 本体は tier 1（e≤1e8・69,329軌道・cyclic 0）が 0915z セッションで完走（K2574・0830z喪失実績の数値完全一致再現）。tier 2/3 は未着手（maxCircle(65)<=64 は open）。
**11×11 空盤は UNKNOWN 不変**。

## 1100z追記: 予算結合変位枝刈りP1/P2（canon65b）— 検証済み・測定で不採用

参照DFSのflo予算枝刈り（SM）と座標区間枝刈り（mnX/mxX）が独立に働いている点に着目し、
両者を結合する2枝刈りを実装した（kit circle-65-chordr-prune-1100z-20261217・
patch scriptでcanon65.jsから導出・canon65b.js sha256 2d3b1916…）。

- **P1（chord側）**: 残りchord位置は閉包でちょうど(SUFx[i]−(TX−sx), SUFy[i]−(TY−sy))
  に一致し、|ΣC| ≤ Σ|C| ≤ (R+ncf)/1e12（R=残りchord予算・ncf=残りchord数・
  floor切り捨て緩み）。必要変位ノルムがR超なら予算内完了は存在しない⟹刈る。
- **P2（taken側）**: 残りtaken（rem個）のflo合計は高々SM[i][rem]なので
  |(TX−sx,TY−sy)| ≤ (SM+rem)/1e12 超なら刈る。
- 健全性: 閉鎖集合は定義により予算内で、P1/P2が閉鎖集合を落とすことはない
  （Math.sqrt+絶対緩み+1で丸めが刈りを強めない）。closed/closedMultSum/cyclic不変。
- 検証: canon-selftest 7/7・canon-validate66on65 1009/1009完全一致
  （sumClosedMultSum 10,994,600厳密一致・cyclic全0・正準葉 237,835,848→211,747,619）。
- **測定（否定結果）**: 葉削減9〜11%（66on65 idx421/153/0で0.9089/0.9015/0.8923・
  m=65-on-65 tier-3実rep 1000/98822で0.9016/0.9073）に対しノード単価増が上回り
  実時間で純損失（idx421 net 4.66→4.07・tier-3実rep 1.218x/1.089x遅い）。
  Math.hypot版は葉速度3分の1（V8のhypot高コスト）・sqrt版でも純損失は不変。
- **機構的説明**: 原始ベクトル域l²≤265は小ベクトルを全て含むため任意の変位dが
  Σ|c|≈|d|で達成可能（x軸方向は(1,0)のみ原始なのでd=(16,0)は16本の(1,0)で
  三角形束縛ちょうど）。予算結合三角形束縛はこの域で飽和しており、刈れる枝は
  木の深部のわずかな割合にとどまる。**予算結合変位枝刈り族はm=65-on-65で
  大幅な計算量削減を与えない**という測定ベースの結論。grindは参照エンジン継続。
  whale攻略はcanon-slice65+並列化+複数セッション配分が現実的経路。
