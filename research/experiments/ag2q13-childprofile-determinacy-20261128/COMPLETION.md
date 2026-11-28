# COMPLETION — ag2q13-childprofile-determinacy-20261128

高速レーン・publish-then-execute・単一オーナー。

- 宣言: `d9e51f97` (HEAD pin `f0d60c57`)。宣言前scratchは
  「単一実装Cで q5..13 各1走」を実行済みで、宣言に事前登録値として開示した。
- 宣言後 fresh 実行: q=5,7,9,11,13 各2連続実行が **全出力 byte-identical**
  (V7)、かつ scratch 出力 (cq*.json) とも byte-identical。
  q=13 は1走 ~2分 (DFS ~25s・profile 割り算漸化式・キーPass・
  サブマスク全列挙 139,215,232 lookups)。

## ゲート結果 (全PASS)

- V1 q=5,7,9,11 の12キー (classes/mixed_classes/mixed_positions) が
  出版 K1405 kit `shallow_q{q}.json` (py・7キー) と `node_q11.json`
  (node・12キー) に完全一致 — PASS
- V2 q≤11 の cone_size/max_g/cone_maximal_counts が出版
  AG(2,q) スペクトラム kit と一致 — PASS
- V3 q=13 の cone_size=10,845,290・max_g=5・cone_maximal_counts・
  positions_by_k_g・signature_g (93クラス・完全一致)・mixed_signatures (33)・
  parity 0 が出版 q13 kit node2 出力と完全一致 — PASS
- V4/V6 q=13 の12キー・補助値 (distinct_profiles=2,508・distinct_M=46・
  submask_work=139,215,232) が宣言の事前登録値と完全一致 — PASS
- V5 全q: profile_bruteforce_violations=0・profile_divisibility_violations=0・
  profile_bruteforce_missing=0・sechist_formula_mismatches=0・
  uniform_parity_violations=0 — PASS
- V7 2連続実行 byte-identical + scratch一致 — PASS
- V8 セカント閉形式 vs 直線掃引 (q≤11 全位置) — PASS
  (verify_keys13.py 出力: VERIFY-PASS)

## 教訓・開示

1. **キーarenaのNUL終端**: クラスキーを arena に格納する際に終端NULを
   書かず、出力側の atoi/strchr が未終端メモリを読む事故
   (signature_g が「5|」のような空M文字列になる形で顕在化)。
   `arena[off+len]=0` を格納時に書くことで修復。較正ゲート (V3c) が即捕捉。
2. **M文字列の最初のドット**: `%s%d` のフォーマットで最初の要素にも
   `.` が付く typo (`f1?".":""`) → 「10|.10」。これも V3c/V3d が即捕捉。
3. **垂直線の二重列挙**: 直線掃引の垂直線を (x,a) 2重ループで列挙して
   q² 個生成 → line count assert が即捕捉 (fail-closed設計が効いた)。
4. **>300s 実行は setsid バックグラウンド + ポーリング**: bash 300s
   timeoutで環境リセットされるリスクを回避。2走を連鎖実行して完了を
   ファイル出力で確認。
5. メモリ: q13 は KM 402MB + HV 67MB + Prof 303MB + dense 補助 ~90MB ≈
   900MB 峰で cgroup 1.04GB 内に収まった。プロファイル割り算漸化式は
   サブマスク列挙 (出版法) と比較して q13 で 139M lookups と安価で、
   以後の大錐キー計算 (q=17 等) に再利用可能。

## verdict 規約

標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本成果は bookkeeping のみ)。
有限錐計算の主張であり一般 q への外挿はない。

## Addendum (同日)

- 宣言 `DECLARATION-addendum.md` (縮退「全子同一profile」掃引) →
  fresh 2連続実行 (q=5,7,9,11,13) が全出力 byte-identical・
  scratch とも byte-identical。
- verify_addendum.py 全ゲート PASS
  (A: q≤11 縮退群 2/2/9/15・位置 7/240/4,471/107,457・k 衝突 0。
  B: q13 31 群・1,829,283 位置・k 衝突群ちょうど 2 (profile {10:1})・
  904,344 位置・(k=8,G=0)/(k=9,G=1) 分割。C: profile 全検証 0 違反)。
- 開示: 宣言の事前登録値 (107,457) は scratch 実測からの機械取得で正しかった。
  verify_addendum.py の初稿に手計算由来の誤定数 (110,457) を書き込んだが、
  実行の fail-closed で即検出し scratch 実測値に修正してから出版した
  (短縮shaや手計算でなく実測を登録する既知教訓の再確認)。
