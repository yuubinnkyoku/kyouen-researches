# 2d-cap99-17-colprof6-0105z thirdparty xcheck 0150z

2026-12-13 0150z 長期レーンセッションによる 0105z レーンキット
`research/experiments/2d-cap99-17-colprof6-0105z-20261213/`
（cap(9,9) ≥ 17・(9,9)@17 SAT 431n・colprof6 checkpoint/resume エンジン・
K2221・K2201 amend・colprof5 再現アドエンダム）の第三者検証。

検証者: 0150z 長期レーン（0105z レーン・出版キットとコード共有なし）。
**XCHECK-0150Z OK**（全軸 PASS・下記参照）。

## 検証軸と結果

### X1 輸送 pin（22/23 byte-exact・1件は説明済み差異）

出版キット全 23 マニフェスト対象ファイルを GitHub main から取得し
sha256 を出版 MANIFEST-sha256 と照合: **22/23 byte-exact**。

- 唯一の不一致は README.md（manifest pin `007a2fa7…` ≠ 現行
  `7b199bb9…`）。**推測ではなく再構成で証明**: 現行 README の
  付録セクション（colprof5 再現アドエンダム）を除いた先頭 99 行が
  manifest pin と byte-exact（sha256 再計算一致）。マニフェスト生成後に
  README 付録のみが追記されたもので、他内容は無変化。キット衛生上の
  注記（主張には無影響・`output/pincheck_0150z.txt` 参照）。

### G 幾何 grounding（独立・新規軸）

独立検証器 `scripts/indep_geom_0150z.py` を新規実装（純 Python 整数・
分数なし Bareiss 4×4 行列式・外積による共線判定・エンジン族
ablib.js の Ptolemy/有理述語とも出版 verify_witness.py の余因子行列式
ともコード無共有）。

- G1: (9,9)@17 証人 17 点（cells `[0,1,2,9,13,15,19,26,34,42,48,56,57,
  67,75,77,80]`・row-major 復号）: **C(17,4)=2380 全クアッド・
  共線 4=0・非共線共円 4=0 → WITNESS-OK**（`output/indep_9x9_17.txt`）。
  cap(9,9) ≥ 17 の証人が第三者幾何検証で確定。
- G2: (8,9)@17 証人 17 点（`t89_r3`・出版 colprof5 較正と同一配列
  `[0,2,3,15,17,20,26,33,37,43,45,46,58,61,62,64,68]`）: 同様に
  **2380 全クアッド安全 → WITNESS-OK**（`output/indep_89_17.txt`）。
  cap(8,9) ≥ 17 の証人も独立確認。

### E エンジン再実行（全軸一致・ms 以外全フィールド）

- E1: colprof6 (9,9)@17: **SAT nodes=431 sumPruned=34799 checks=4912521**
  witnessVerified=true・証人配列一致（`output/xr_cp6_9x9_17.json`）。
- E2: colprof6 (7,7)@14: **SAT nodes=28074**（出版較正と全フィールド一致・
  `output/xr_cal_77_14.json`）。
- E3: colprof6 (7,7)@15 fresh: **UNSAT nodes=686004 sumPruned=21663467
  checks=3115332176**（出版値と完全一致・`output/xr_cal_77_15_fresh.json`）。
- E4: 再開完全性 (7,7)@15: **TIMEOUT(4s) 中断×3＋再開で完走**し、最終
  nodes/sumPruned/checks が非中断実行・出版 colprof5 値・出版 colprof6
  スイートの全てと完全一致（`output/compare_resume_77_15_xcheck.txt`・
  中断・再開各 `output/xr_t77_r1..r4.json`・ckpt `output/xr_ck_77_15.json`）。
  出版スイート（中断×3）の独立再現。
- E5: 出版 pin colprof5（1415z キットから別途取得・sha256 `894cb0ff…`
  をアドエンダム記載 pin と照合一致）で (9,9)@17 を再実行:
  **全フィールド一致**（`output/cp5_xr_9x9_17.json`）。アドエンダム軸
  （cap(9,9) ≥ 17 は新エンジン非依存）の独立再現。
- E6: colprof6 (8,9)@17 fresh: **SAT nodes=3036866 sumPruned=231770054
  checks=35096081793**・証人配列が出版 colprof5 較正・出版再開試験
  t89_r3 と完全一致（`output/xr_89_17_fresh.json`・
  `output/compare_89_17_xcheck.txt`）。
- E7: 出版 pin verify_witness.py 再実行: 出力が出版
  `output/verify_9x9_17_indep.txt` と byte-exact
  （`output/verify_9x9_17_replay.txt`）。

### M マニフェスト機械検査

- エンジン pin 3 件（ablib `04d82a10…`・twod_capacity3 `86fc5e20…`・
  verify_witness `9c1346e3…`）は当キットマニフェスト・1415z キット pin
  の両方と一致。colprof6.js `45abd6f0…` はキット新規。
- 主結果 pin（cp6_9x9_17.json・cp5_9x9_17_recheck.json・較正2・独立検証
  出力・再開スイート一式）は全て byte-exact。

## 帰結の独立再確認

- **cap(9,9) ≥ 17**（17 点安全証人の第三者幾何検証・G1）。
- **cap(8,9) ≥ 17**（同・G2）。cap(8,9) ∈ [17,19]・cap(9,9) ∈ [17,20]
  （上限は既存 locus kill・K2199 系のまま）。
- 対角線列 a=1..9 = 1,3,5,7,9,11,14,15,**≥17**（a+7 タイト性の a=9
  での不成立は出版どおり）。
- colprof6 の node-exact 性・再開完全性は第三者再現で確認（E1-E4・E6）。

## エピステミック状態

- **11×11 空盤は UNKNOWN のまま**・verdicts 不消費・WIN/LOSS 主張なし。
- 本検証は有限計算の第三者再現であり、いかなる無界命題も昇格しない。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
- 並走状況: 検証中の 0235z レーンが (9,9)@18・(8,9)@18 を ckpt 保護付きで
  実行中（本キットはそれらに触れていない）。
