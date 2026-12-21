# 2026-12-08 dimcirc worklist: (2,5,13) T=26 decide レーン取得・カタログ独立検証 PASS・driver 起動（arrangement 1 重い）・K1836 follow-up 3 並列実行

高速レーン実行 (06:50Z 開始・r17)。主作業は **T26_2513 ((2,5,13) T=26
decide)** レーンの取得・前提検証・起動。並走セッションの稼働レーン
(T28_279・T26_278・b=5 チェーン m=14..19・b=6 スイープ) には非干渉。

## 1. レーン所有主張と事前予測 (07:00Z・起動前出版・commit 55d23c3d)

- **予測: K_circ(2,5,13) = 26** (予算等号・修正予想「m≥b+3 は予算等号」の
  b=5 6点目・m=8..12 に続き m=13)。上界は行対和予算定理
  min(13+15−2, 30) = 26 [K1755]・下界 25 は (2,5,12)=25 witness の埋め込み
  [K1844]。
- **対抗予想との対立**: round17 (07:50Z・並走) の b=6 類推予想は
  K=25 (予算−1)。両予想とも結果判明前に登録済みで、decide が裁定する。
- 分母: total 570 / kept 290 / **v5 代表元 152** (orbit 152・fixed 14・
  pair 138・count_arrangements.js + symmetry_orbits.js・純列挙・
  orbits_2_5_13_T26.json・arrangement_counts_2_5_13_26.json 出版)。
  driver 起動時の SYM_REDUCE 表示 (kept=290 orbit_representatives=152)
  と完全一致 (交叉検証)。

## 2. (2,5,13) カタログ独立検証 PASS (06:58-07:02Z)

catalog_check.py (Python/Fraction・幾何パイプライン独立実装) で
cat_2_5_13.json (n=130・quads=42,812・circles 22,046・lines 152) を全
4-subset 検査: **subsets_tested 11,358,880 (= C(130,4))・
python_forbidden 42,812 = catalog_forbidden 42,812・only_in_python 0・
only_in_catalog 0・sets_equal true** (cat_check_2_5_13.json)。
r16 残務「catalog_check 未実施は13以降」の m=13 を解消。
m=14..18 の検証は b=5 チェーン所有セッションに委ねる (彼らの witness
出版の前提)。

## 3. driver 起動 (06:58:56Z) と arrangement 1 の重さ

- launcher: launch2513_r17.sh (SYM_REDUCE=1 RESUME_FILE=
  output/worklist/T26_2513.state.json SAVE_INTERVAL_MS=15000
  FLUSH_FILE=output/worklist/T26_2513.witnesses.jsonl
  NODE_OPTIONS=--max-old-space-size=2048 node scripts/decide_2bm_v5.js
  cat_2_5_13.json 26)。driver log: driver2513-r17.log。
- (2,5,11) T=24 の OOM 教訓 [round16] のヒープ増加 (2048MB) を適用。
  実測: VmPeak ~1.25GB (2048MB 制限内)・RSS は 07:50Z 時点 ~290MB
  (cgroup memory.max ~1.04GB 内・単調増加だが OOM なし)。
- **arrangement 1 は ~50 分で未完** (07:50Z 時点・CPU ~28 分・K1836 の
  DP と core 分担)。(2,5,11) T=24 arrangement 1 (c0=830・~500s で c1
  OOM) より大幅に重い。c0/c1 生成が支配的と推定 (pair ループは
  T28_279/T26_278 実績で数百〜千/arrangement 程度)。
- **次回レジューム**: state の saved_at が 15 秒以上停滞かつ driver log
  (driver2513-r17.log) の prog 行が止まっていたら死亡診断して
  launch2513_r17.sh を setsid nohup で再起動 (state は yielded だけを
  使う・resume-safe)。arrangement 1 完了で state 保存開始。
  witness が FLUSH_FILE に流れたら witness_check.py (catalog-free
  Fraction) で即検証し K=26 として出版 (K番号は push 直前に
  list_commits で再確認・07:50Z 時点で K1847 が次の空き候補・要再確認)。
  cgroup 1GB を RSS が脅かす場合はヒープ上限を 4096MB に上げるより
  c1 ストリーム化 (コード変更・較正必須) を検討。

## 4. K1836 follow-up 3 (並列作業・出版済み commit a7ecb6fe)

- N(39)..N(42) を multiset JS (T=37..40) で計数
  (msjs_dp_T37_40.json・実行 499/598/665/718 秒・blocks=N/2 全単射・
  byRS 総和一致・較正 T=8..10 公表値完全一致)。
- A(39)..A(42) は事前予測登録 (prediction_A_m39_42.json・06:59Z) に対して
  **3/4 帯内・A(42) 帯外 (下側)**。
- **主観察: δ(m) = ρ(m−1) − 2(m−1) の単調増加が m=42 で初めて破れた**
  (+0.2264 → +0.1921・δ 増分は m=40 から減速し m=42 で負に転じる)。
  比 A(m)/A(m−1) の増分も3ステップ連続減少で follow-up 2 の
  「≈+0.00035 一定」読みは棄却。A(m) 自体は m=32 極小後 10 ステップ
  連続増加 (A(40) で 5×10⁻⁷ 超過)。
- A(43), A(44) の予測を T=41..42 起動前に登録
  (prediction_A_m43_44.json・07:45Z・減速継続予測)。T=41..42 の計数は
  本セッション内で継続中 (結果は次回セッションまたは本 log の追記で
  判定・msjs_dp_T41_42.json)。

## エピステミック状態

- K_circ(2,5,13) ∈ {25, 26} (下界 25・上界 26 とも厳密)。decide 進行中
  (有限探索・全称主張は完走時のみ)。事前予測 (K=26) と対抗予想 (K=25) が
  ともに登録済み。
- N(39)..N(42) は multiset JS 単独の DP 計数 (blocks=N/2 全単射・byRS
  総和・T2・ブロック不変量で CE 性担保・Py 照合は今後課題)。
  δ 減少の観察は有限観察 (m=42 時点) で全称主張ではない。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行 (repo checkout なし・慣例開示)・
  パソコン到達不可 (scheduled task 実行)。
