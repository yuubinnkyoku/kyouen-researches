# w37-y0-ai-scouting-20261226

opencode CLI 経由の外部モデル探索の一次記録。2026-12-26 02:xx JST に
`opencode run --standalone --auto -m <model> --format default <prompt>` で実行。
ここでの数値・提案は探索記録であり、K3273–K3275 の確定結果と区別する。

## 実際に使ったモデルと終了状態

| 探索 | 実モデル ID | 呼び出し | 結果 |
|---|---|---|---|
| Muse brainstorm | `opencode/muse-ember-1.1-free#max` | exit0, 355.0 s | 固定 Y0 の 5 提案 + 枠列挙監査 |
| Muse critique/refine | 同上 | exit0, 155.3 s | 自分の level-2 主張を撤回、cross-row LP 提案 |
| DeepSeek round1 | `opencode/deepseek-v4.1-flash-free#max` | exit0, 570.8 s | 約80 K項目を読み 7 提案（既知/再符号化が多い） |
| DeepSeek round3 | 同上 | exit0, 359.1 s | 厳しい時間制約の独立 moonshot 3 提案 |
| DeepSeek round2 critique | 同上 | exit1, 4.6/10.7 s | 接続 ETIMEDOUT。批評は subagent 自身が実施 |

生出力は `muse_raw_*.stdout.txt`, `deepseek_round*.raw.txt`、整形版は
`muse_*_final_clean.md`, `deepseek_proposals_assessment.md`。ツール実行の
記録・stdout は各 `muse_*meta.json`, `deepseek_transcript.md` を参照。
元 scratch 名との対応: `muse_brainstorm_final_clean.md` = brainstorm_final_clean.md、
`deepseek_pilot_p1_result.json` = pilot_p1_result.json。

## 実際に効いた成果

1. **Muse が正準リフト欠陥を発見。** `frame_min_overlap2.c` は各枠で
   `M=Q P^{-1}` の1個だけを検査し、枠固定群の対角トーラス216通りを落としている。
   `muse_audit_frame_lifts.py/json` は基準枠 P の Gram 非零成分 G03=1,G12=6、
   Y0 の84直線が該当 Plücker 座標を両方非零、20 回中19回で similitudes は
   100/100 直線を等方へ移すのに正準リフトは16/100、を記録。枠数は343ではなく
   **216**。この指摘は auditor が独立確認し、旧 `NONE`/最小3の主張を撤回、
   全216ツイストと全 GSp 軌道の再計算（K3273）へ直結した。
2. **行ローカル SA2-LP は証明にならない（実際に計算）。**
   `muse_sa2_lp_pilot.py/json`: 300 x + 6000 X、2800等式、18000 McCormick、
   6300変数。HiGHS 9.258 s で feasible、全300 x が分数（min .027758,max .698650,
   sum100）、X平均1/15、max residual 7.2e-13。一様疑似モーメント x=1/3,
   X=1/15 が厳密に可行。モデルは初回「level2 は一様を排除」と誤ったが、批判呼び出し
   で撤回。これは K3273–3275 の証明には使わない。
3. **cross-row SA2-LP は保留。** `muse_sa2_crossrow_lp_pilot.py/json`:
   45,150 vars,120,400 eq,134,550 ub,1,153,950 nnz。HiGHS 90s cap に91.307sで到達、
   status1 Time limit reached、primal_status Infeasible。実行不能証明・双対 ray は
   無く **inconclusive**。証明書が出るまで路線を延長しない。
4. **K1717 MIP witness は別 2-cover。** 正しい添字同型で Y0 との重なりは28。
   初期 raw の20は添字ラベル取違えで撤回。seed1/2 は別スペクトル。
   5000 random PSp 像ずつ（Y0,Y1,seed1,seed2）で Y0 との最小重なりは
   9,9,8,8、素な像なし（探索観測）。`muse_pilot_other_2covers.py/json`。
5. **DeepSeek P1 パイロットは小さい構造補題。** `deepseek_pilot_p1.py` 実行60.2s。
   4 個の Singer 不変点側 2-ovoid A_i に対し a_i=4·1_{A_i}−1、V0=span(a_1..a_4)
   （dim3）を取ると V0⊂{y∈E_{-8}:Π6(y*y)=0}。整数 rank は generic で172=175−3、
   m=2/6 のブール点で98、m=4 で172（4点）・160（相補対2点）、78点走査で
   98/160/168/172。これは二次緩和 X の局所構造で Q9.1 の攻撃ではなく、
   DeepSeek 自身も「generic V0 は滑らかで自成分、Q9.1 には空虚」と評価。
6. **DeepSeek の他の提案は主に既知/再符号化。** Singer Fourier-lattice は K1704 が
   実は全25ブロックを計算済み、edge-isoperimetric 恒等式は自動、one-point census は
   K1695 済み、prism は König 分解で再符号化、古い lattice は K1752/K2947 の壁。
   残る耐磨耗候補は F7 上 Boolean 理想の低次数 Macaulay membership と
   Y0–4 色 2-factor overlay だが、どちらも未実行の高リスク案。Q9.1 に対する
   新しい決定打は出ていない。詳細は `deepseek_proposals_assessment.md`。

## 再実行・入力

`muse_runner.py --prompt muse_prompt_brainstorm.md --out ... --timeout 480` が
使ったラッパ（元名 runner.py）。プロンプト内の相対パスはリポジトリ root 基準。
DeepSeek は `deepseek_prompt_round1.md`, `deepseek_prompt_round3.md`。
生のモデル出力には思考表示や途中の読み込みログが混ざる。確定事実は
K3273–K3275 と各監査 README を参照し、本ディレクトリの提案文を証拠として
引用しないこと。
