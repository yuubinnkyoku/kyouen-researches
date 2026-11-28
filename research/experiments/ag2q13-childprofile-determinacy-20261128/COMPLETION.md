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

## 第2環境による縮退witness独立検証 (同日)

- 自作C実装 `scripts/witverify_independent.c` (zig cc 0.13.0 pin) が
  `out/deg13.json` の縮退witness全33件 (k衝突2群の4 witness 含む) を検証:
  F={0,1,13}⊆S・|S|=k・cap・G・nc・縮退性 (全子同一profile)・
  profile vector が出版 `profile_vectors` と完全一致・M bitmask・
  単一Mパリティ則 G=(t−k) mod 2 — **33/33 PASS** (checker exit=0, bad=0)。
  出力: `out/witverify_independent.log`。
- profile は2つの独立方法で一致: (a) 割り算漸化式
  Σ_p profile(S+p)[t] = (t−k)·profile(S)[t] (fail-closed 整除検査,
  divViol=0, profile呼び出し4,129・状態1,463), (b) 子0の順序自由
  全列挙 + mask重複排除による真極大の直接計数 — 33/33 agree。
- K3崩壊の4 witness (6|2|8 G0 / 6|2|9 G1 / 6|4|8 G0 / 6|4|9 G1) は
  子profile多重集合 {10:1}² と {10:1}⁴ の (k=8, k=9) 横断同一性と
  G の k パリティ分岐 (M={10}, G=(10−k) mod 2) を直接確認。
  5126/2/904,344 の機構は witness level で正当。
- 開示: 並走の別計算環境 (C実装) による全錐計算は出版 cq13.json と
  cone_size・signature_g 93/33/1,589,600・maximal_counts・I=5134・
  K4=4908・較正 q=5..11 全項目で一致したが、K3 のみ 5128/0 を返した。
  本検証により出版値 5126/2/904,344 が正しいと確定した
  (当該実装の K3 キー構成の誤り: cross-kM 衝突群を分離できていなかった)。
  出版結果への影響なし。
- 教訓 (第2環境):
  1. 汎用ハッシュ (22bit mask) をサイズ違い (21bit) の重複排除表に
     流用すると h が表を超え領域外アクセス→ヒープ破壊
     (dedup計数デバッグprintf出力で特定、表を22bitに揃えて修復)。
  2. 「追加順制限付き」極大列挙は last 以上の候補がない局所終端を
     真の極大と誤計数する。真の極大は addable 空で再判定するか、
     順序自由列挙 + mask 重複排除を使う。
  3. コマンド引数内のカンマは区切り文字と衝突する
     (profile "9:6,10:17,12:1" が切れる; '+' 区切りに変更)。
- verdict: 標準 11×11 空盤・19 central-reply roots・二石root {60,27}・
  第三手 {100,108}・S2・全closure class は全時点 UNKNOWN・verdict 不消費
  (本成果は bookkeeping のみ)。
