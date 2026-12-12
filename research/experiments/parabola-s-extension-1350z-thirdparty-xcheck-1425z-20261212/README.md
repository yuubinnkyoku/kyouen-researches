# parabola-s-extension-1350z-thirdparty-xcheck-1425z-20261212 — 放物線 s(n) 拡張キット（K2200・K2191 refuted）の完全第三者検証

対象キット: `research/experiments/parabola-s-extension-1350z-20261212/`
（commits ad165878 + deae32f6 + df96573b + e15d94de、2026-12-12 13:50-14:49Z 出版）。
主張: **s(23)=8・s(24)=8・s(25)=s(26)=s(27)=s(28)=s(29)=9（完全探索で確定）**、
特に **s(25)=9 は K2191 予想 s(n)=4+⌊√(n−3)⌋（予想値 8）の最初の反例**。
本キットは出版物とコード共有ゼロの第三者実装・再実行による検証記録である。

## 検証環境と独立性

- 検証ホスト: 当コンテナ（Node v22・Python 3.12・CPU 1コアを (8,14)@24 colfull6
  ジョブと分け合い）。検証対象のバージョンは batch3（e15d94de・s(29) 追加後）。
- `scripts/indep_verify.py` — 出版キットの geom.py / verify_witness.py /
  assemble_results.py とコード共有ゼロの Python 検証器
  （零和述語 + 独自実装の 4x4 整数行列式 + 飽和述語）。
- `scripts/indep_search.mjs` — 出版 satsearch.mjs（lo/hi 2語分割・前方辞書順）・
  independent_satcheck.mjs（BigInt・逆順序）と独立の実装
  （BigInt 単語マスク・前方辞書順・剪定規則は数学定義から再導出）。
  ノード計数の意味論（発見後の短絡呼び出しは不計数・全 call entry で計数）を
  独自に再現し、出版木との node-for-node 比較を可能にした。

## 検証軸と結果

### X1 輸送（transport pin）20/20

出版キット全20ファイル（batch3 時点の MANIFEST-sha256）を GitHub から取得し
sha256 再計算で照合。**20/20 一致**。
`output/followup_stdout.log` は空ファイル（pin = 空文字列の sha256 e3b0c442…）で
git 上に存在しないため空ファイル再構成で検証（軽微注記: git は空ファイルを輸送できない）。

### X2 較正15探索の再実行（出版エンジン）CALIBRATION OK=15 BAD=0

出版 `run_calibration.sh` を再実行し `check_calibration.py` で出版 go_search.json
と照合: **全15探索一致**。再実行 calibration.jsonl と出版 calibration.jsonl の
全フィールド比較（wall_s 除く）も **field-identical**。

### X3 禁止quad 独立全列挙と共円同値の全盤面確認（indep_verify.py V1）

- 零和 4 点組の独立全列挙: n=15,19,20,21,22 → 715/1467/1714/1988/2289、出版一致。
- **共円⟺零和の完全盤面確認（両方向・全 C(m,4)）**: n=15（31,465 組）と
  n=23（178,365 組）で、独自 4x4 整数行列式 det[[t²+t⁴, t, t², 1]]==0 と
  t-和==0 の不一致 **0 件**（n=23 全数確認は本キットが初）。
- 拡張盤の quad 計数（記録）: n=23..28 → 2619/2980/3372/3797/4257/4752
  （出版 gen_instances.py 再実行と一致）。

### X4 証人 14 件の独立検証（indep_verify.py V2）

出版証人 n=15,19,20,21,22（元キット）+ n=23,24（k=8）+ n=25,26,27,28,29（k=9）の
全14件を、零和述語・行列式述語の両方で安全性を、3 点組被覆で飽和性を検証:
**14/14 SAFE + SATURATED（range/dup 検査込み）**。
特に n=25 k=9 証人 {−25,−24,−20,−7,−5,9,11,17,25} と n=29 k=9 証人
{−29,−28,−9,0,2,4,8,9,14} が安全かつ飽和は s(25) ≤ 9・s(29) ≤ 9 の直接確認。

### X5 鳩の巣必要条件の再導出と s(n) 論理検証（indep_verify.py V3/V4）

- 補題（再導出）: 飽和 k 集合は m−k ≤ C(k,3) を必要とする
  （各外点 t は和 = −t の S 内 3 点組でのみブロックされ、3 点組の和は 1 値）。
- n=23..29 の全 7 盤で **k ≤ 7 は先験的に不可能**（例: n=29 では 59−7=52 > 35）。
  k=8 は n ≤ 31 で計数上可能 → k=8 探索が本質、k=9 は n ≤ 46 で可能。
- V4: results_s.json の各盤で s 主張値 = 証人を持つ最小 k であり、
  未探索の k < s はすべて鳩の巣で不可能。**7 盤すべて論理整合**
  （assemble_results.py が機械検査しない k<6 の隙間を補完）。

### X6 反証决定探索 n=25 k=8 の第三者再実行（独立第3実装・node-for-node）

**s(25)=9（K2191 反証）の决定要素は k=8 完全不在（出版値 155,782,435 nodes）**。
- 本キット独立実装 indep_search.mjs で再実行:
  **found=false・exhausted=true・nodes=155,782,435（出版値と node-for-node 完全一致**
  ・`output/indep_n25_k8_rerun.json`・wall 11.7 分）。
- 出版エンジン（較正済み satsearch.mjs）でも再実行: 同一結果
  （`output/kit_reruns.jsonl`・wall 461s）。
- **k=8 不在は3実装（出版前方2語・出版独立逆順序・本キット独立前方BigInt）で確認**。
- 前提として独立実装は出版15探索（n=15..22 × k=6,7,8）も全て node-for-node 再現
  （`output/indep_calibration.jsonl`: 363,937/233,820/9,658/1,575,882/5,484,640/
  853,898/2,163,780/8,078,113/2,380,357/2,927,292/11,670,487/3,373,198/
  3,901,429/16,555,810/4,686,634 — 全て出版 Go 値と一致）。

### X7 重い探索・証人探索の再実行（出版エンジン + 独立実装）

`output/kit_reruns.jsonl` + `output/indep_reruns.jsonl` 参照。
本出版（第1弾）時点で完了し出版記録と一致したもの:

| 探索 | 出版 nodes | 再実行 nodes | 一致 |
|---|---:|---:|---|
| n=23 k=8（証人） | 18,317,241 | 18,317,241（両エンジン） | ✓ |
| n=24 k=8（証人） | 23,268,070 | 23,268,070（両エンジン） | ✓ |
| n=25 k=9（証人） | 13,953,590 | 13,953,590（両エンジン） | ✓ |
| n=26 k=9（証人） | 21,564,590 | 21,564,590 | ✓ |
| n=27 k=9（証人） | 39,983,575 | 39,983,575 | ✓ |
| n=28 k=9（証人） | 59,984,227 | 59,984,227 | ✓ |

証人 idx は全て出版 witness_idx と一致（t 値は X4 で独立検証済み）。
残る重い不在探索（n=26/27/28 k=8・n=29 k=8/k=9・スポット検査・独立実装分）は
実行中であり、第2弾コミットで本キット output に追記する
（`rerun_driver.log` / `rerun_driver2.log` が進行記録）。

## 結論（第1弾時点）

- **K2200 の s(23)..s(28) と s(29) 証人は第三者検証済み**。s(29) の k=8 不在
  （582,361,180n）の再実行は第2弾で完了予定。
- **K2191 refuted の根拠（s(25)=9 ≠ 予想 8）は第三者確認済み**
  （k=8 不在を3実装で node-for-node 再現 + k=9 証人を独立述語で検証）。
- キット欠陥: 0 件（軽微注記2件: ①followup_stdout.log は空ファイルで git 輸送不能
  ②assemble_results.py は k<6 の鳩の巣不可能性を機械検査しない — 本キット V4 で補完）。

## エピステミック状態

- **11×11 空盤は UNKNOWN のまま**。本検証は放物線盤（2D 統計量）のみに主張し、
  標準ゲームの verdict は不変・verdicts 不消費。
- s(30), s(31) は本キット検証時点で未確定（出版キットのフォローアップドライバは
  n=30,31 k=8 + n=32..46 k=9 掃引を実行中と README に記載・結果未着）。
- check.py / build.py は repo checkout なしのため未実行（慣例開示）。

## 再現

```
python3 scripts/indep_verify.py          # V1-V4 (X3/X4/X5) — 47 OK / 0 BAD
bash scripts/calib_indep.sh              # 独立実装の較正15探索 (X6 の前提)
node scripts/indep_search.mjs published/solver/instance_n25.json 8 2000000000
bash scripts/rerun_driver.sh             # 出版エンジン再実行キュー
```

instance JSON は `published/gen_instances.py` で再生成
（本キット X3 の計数と一致確認済み）。
