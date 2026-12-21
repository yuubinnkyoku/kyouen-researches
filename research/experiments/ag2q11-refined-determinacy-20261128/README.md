# AG(2,q) s=2 — refined Grundy 決定性 (q=5,7,9,11)

- 実験ID: `ag2q11-refined-determinacy-20261128`
- 宣言: 同 dir `DECLARATION.md`（commit `720b751c`、base HEAD pin `cd3a26d3`）
- 完了: 全 accept 条件 PASS（下記「検証」）。fresh 再実行 log: `out/fresh_run.log`

## 主結果（K1404）

K1388 のレジューム課題「q9 例外の個数プロファイル拡張決定性は q=11 で成り立つか」の決着。

1. **プロファイルだけでは決定性は回復しない（負結果・有限全計算）**。
   profile(S) =「S を含む極大キャップのサイズ別個数」まで拡張しても、
   AG(2,11) には G が決まらない refined クラスが **7 クラス・錐内 1,680 位置**
   残る（全盤換算 22,360,800 局面 = 0.719%）。7 つの混合 (k,M) シグネチャのうち
   5 個（`5|8.9.10`, `5|8.9.10.12`, `6|7.8.9`, `6|8.9.11`, `6|8.9.12`）は
   プロファイルで完全分離するが、`6|8.9` と `6|8.9.10` は残る。
   3 値混合 `6|8.9`（G∈{0,1,3}）はプロファイルで {1,3} 混合（240 位置）と
   {0,3} 混合（120 位置）に分裂し、3 値のままのクラスはなくなる。
   witness は `out/refined_q11.json` の `witnesses_kM_profile`。
2. **depth-2 拡張（子の M 多重集合）は q=11 でほぼ完全**:
   B = (k, M(S), multiset{M(S∪p)}) は q=5,7,9 で完全決定、q=11 では
   **唯一の混合クラス 90 位置**（シグネチャ `5|8.9.10.12`、G∈{1:30, 2:60}、
   子 39 個の M 多重集合 {8.9 ×11, 8.9.10 ×21, 8.9.12 ×7}、
   全盤換算 2,395,800 局面 = 0.077%）だけを残す。
   D = 純子シグネチャ多重集合（S 自身の k/M を含まない）でも同一の 90 位置。
3. **完全決定キー（q=5,7,9,11 すべて）**:
   C = (k, M(S), profile(S), multiset{M(S∪p)}) は混合クラス 0。
   すなわち **G(S) は「S を含む極大キャップのサイズ別個数」と
   「各合法手で伸ばした位置の極大キャップサイズ集合の多重集合」という
   ゲーム独立な幾何データの関数になる**（depth 2 で十分）。
   AGL(2,q) 三角形推移性により三角形を含む全盤位置に転写される
   （キーの値は F の選択に依存しないため）。
4. 基準値: (k, M) だけでは q=11 で全盤 513,473,180 局面（16.51%）が未決定
   （K1389 と一致、再計算で確認）。

## 手法

K1353/K1354/K1388 と同じ錐法（F={0,1,q}、メモ閉包 DFS、全子再帰）。
プロファイルは錐内極大位置の submask 列挙で蓄積（work = Σ 2^{|T|}、
q=11 で 34,688,256）。level2 の子 M 多重集合は DP メモから直接構成。
D キーは (k+1, M) の数値順ソート多重集合（点ラベル順を含まない盤不変量）。

## 検証（すべて PASS、`out/fresh_run.log` 参照）

1. V1: 自前 DP の全集計が出版 `cone_ag2q{q}_py.json`（K1388/K1389 kit、
   kit 内 `out/` に sha256 pin 付きで同梱）と完全一致（q=9,11）。
2. V2: プロファイル二重計数恒等式
   Σ_{|S|=k} profile(S)[t] = (#size-t 錐内極大) × C(t-3, k-3)（全 (k,t) で厳密。
   F⊆S 制約のため C(t-3,k-3)、C(t,k) ではない）。
3. V3: 独立アルゴリズム（増加順 DFS、各極大キャップをちょうど 1 回数える）
   による profile 直接再計算: q=11 は混合クラス全 1,680 位置 + 無作為 3,000 位置、
   q=9 は 2,000 位置、全件一致。
4. V4: 全混合 refined クラスの構成員再列挙（g_values 集合・位置数・56 witness
   mask のキー再導出）一致。
5. node BigInt 独立実装（盤構築・DP・プロファイル DFS がすべて別実装）:
   refined（k∈{5,6} 全 42,204 位置）の混合 7 クラスが py と同一、
   level2 B/C/D（全 476,720 位置）の混合クラス集合が py と同一（4 盤すべて）。
6. fresh 再実行（宣言出版後）の全出力が宣言前 scratch と byte-identical、
   事前登録値（宣言 `720b751c`）と完全一致。

## 教訓（scratch で発見・宣言に開示済み）

- プロファイル和の二重計数は C(t−3, k−3)（F を含む制約）。初版の C(t,k) は誤りで
  battery が即捕捉した。
- 独立プロファイル DFS は「追加点を増加順に限定」して各極大キャップ T⊇S を
  ちょうど 1 回数えさせる。非順序 DFS は T を (t−|S|)! 回数える。
- node 初版は Fmask のビット演算ミスで別の錐を計算し、出版 JSON との較正が
  fail-closed に捕捉した（意図どおり動作）。
- level2 の D キーを「点ラベル順」で作ると 40,494 クラスに細分化され見かけ上
  決定性が成立するが、これはラベル順を含む人工的なキーで AGL 不変でない。
  数値順ソート多重集合（313 クラス）に直すと q=11 に 1 混合クラスが現れる。
  「不変量として自然なキーで判定しないと決定性を過大主張する」例。

## 再現

```sh
python3 scripts/refined_determinacy.py 9  0,1,9  out/refined_q9.json
python3 scripts/refined_determinacy.py 11 0,1,11 out/refined_q11.json
python3 scripts/verify_refined.py 9  0,1,9  out/cone_ag2q9_py.json  out/refined_q9.json  2000
python3 scripts/verify_refined.py 11 0,1,11 out/cone_ag2q11_py.json out/refined_q11.json 3000
for q in 5 7 9 11; do python3 scripts/level2_determinacy.py $q 0,1,$q out/level2_q$q.json; done
node scripts/verify_refined_node.js out/cone_ag2q11_py.json out/refined_q11.json out/refined_q11_node_verify.json
for q in 5 7 9 11; do node scripts/level2_node_verify.js out/level2_q$q.json out/level2_q${q}_node_verify.json $q; done
```

所要: py 側 ~2 分（q11 refined 12s・verify 70s・level2 33s）、node 側 ~5 分。

## 11×11 bookkeeping

本実験は標準 11×11 盤の verdict を消費しない。標準 11×11 盤は全時点 UNKNOWN。

## ファイル

- `scripts/`: refined_determinacy.py、verify_refined.py、verify_refined_node.js、
  level2_determinacy.py、level2_node_verify.js、build_boards.py（gf_new 依存）
- `out/`: cone_ag2q{5,7,9,11}_py.json（出版較正アンカー・sha256 pin）、
  refined_q9.json / refined_q11.json、level2_q{5,7,9,11}.json、
  refined_q11_node_verify.json、level2_q{5,7,9,11}_node_verify.json、fresh_run.log
- `DECLARATION.md` / `COMPLETION.md` / `MANIFEST-sha256.txt`
