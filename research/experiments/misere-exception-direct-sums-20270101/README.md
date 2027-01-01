# 6頂点swap例外169型のmisère直和

## 設定

入力は `research/experiments/game-structure/output/game_structure_20261003_complexes.json` の
`censuses[5].exception_isomorphism_classes` にある169同型クラスである。
`output/results.json` に記録した入力SHA-256は
`0f80e0af49da7f2fba3792e8a3109fce0f89bf4ff80f0c1dc047262bec19c47e`。
各クラスについて `minimal_forbidden` から安全族を再構成し、公開済みの
`safe_mask` と完全一致することを計算前に確認する。一点削除に対する閉性も
全169クラスで検査するので、安全状態数の積が到達可能状態数に等しい。

ゲームは、禁止集合を含まない限り未選択点を一つ追加する配置ゲーム。
直和は各成分を互いに素な6頂点コピー上で独立に動かす disjunctive sum である。
通常Grundy値 `g` は終端0、misère補助値 `h` は終端1で、それ以外はどちらも
子供の値のmexとする。したがって `h=0` がmisère P、`h>0` がNである。
以下では公開クラスの配列順のindexを使い、index 8を `C6` と呼ぶ
(`safe_mask=133430449439`, `minimal_forbidden=[5,6,9,18,40,48]`)。

## 結果

| 対象 | 個数 | 根 `h` | 訪問状態数 | 性格 |
|---|---:|---|---:|---|
| 単一クラス | 169 | 全て0（`g`も0） | クラスごとに全安全状態 | 完全計算 |
| 順序を同一視したペア `i<=j` | 14,365 | 全て0 | 11,469,267 | **完全計算** |
| 同型3コピー `(i,i,i)` | 169 | 全て0 | 4,063,067 | **完全計算** |
| 二型混合三つ組 `(i,i,j)`（`i≠j`） | 28,392 | 全て0 | 654,452,408 | **完全計算** |
| 相異なる3型の固定seed標本 | 200 | 全て0 | 4,664,950 | seed 20270101の標本 |
| C6の1〜4コピー（Python） | 4 | 全て0 | 18 / 324 / 5,832 / 104,976 | 指定ケースの完全計算 |
| 元のC++指定ケース | 33件・32 distinct | 全て0 | 19,428,532 | 指定ケースの完全計算 |

二型混合三つ組は、重複する型 `i` と単独の型 `j` を `i≠j` で全部選ぶ
`169×168=28,392` 個である。`(i,i,j)` と `(j,j,i)` は別のmultisetとして両方を含み、
重複なく各multisetを一度ずつ計算する。相異なる3型の全 `C(169,3)` 個は
**未列挙**で、200個の固定seed標本だけである。

元のC++の33ケースは、C6の1〜5コピー、8個の同型4コピー、20個の固定seed
（20270102）ランダム4型の組合せである。`C6_x4` と `same_quad_8` は同じindex列なので、
33件中32個が異なるケースである。C6の5コピーは1,889,568状態を全て訪問して
`h=0` で、`--slow` のPython再計算でも同じ値と状態数を得た。個別の値は
`output/verification.json` の `python_recomputed_case_results` にも記録する。

## 独立実装と検査の強度

- `scripts/compute.py`: 安全族を層別にした反復DP。
- `scripts/sum_dp.cpp`: 6ビット/成分のキーを使うhash再帰DP。アルゴリズム上は
  反復DPと独立だが、終端・mex・安全手のモデルは共有する。`K>10` はexit 2で拒否する。
- `scripts/verify.py`: `minimal_forbidden` から直接作る7ビットlaneの再帰。
  ペアの `pair_reverse` はindex順の回帰検査であり、独立したアルゴリズムではない。
  ペアの訪問状態は実測し、各件をsafe-countの積と照合する。
- `scripts/mixed_triples.cpp`: 二型混合三つ組の全数を計算するdense反復DP。
  未計算の子を読めばexit 4で停止する。
- `scripts/output_manifest.py`: 出力のraw SHA-256とCRLF→LF正規化SHA-256を記録し、
  バイト同一性と改行に依存しない内容同一性を分けて検査する。

したがって「独立」は**実装の独立**であり、ゲームのモデル化の独立ではない。
また例外データでは全ての根 `h` が0なので、`h` の一致だけでは識別力が限られる。
負荷のかかっている検査は、全安全積状態数、`child_normal_values`（2/3を含む）、
root assert、censusとC++入力maskの一致、下方閉性、および次の対照実験である。

- 元の `verify.py --slow`: **30,251チェック**、不一致0、skip 0。
  census mask・実際のC++入力mask・状態積・seed・source hashを個別に検査する。
  14,365ペアそれぞれについて、`pair_reverse` の実測訪問状態数も積と一致した。
  C++の33ケースをPythonで再計算したが、重複を除くdistinct gameは32件である。
- 二型混合の `mixed_triples.py verify`: **58,079チェック**、不一致0。
  全28,392件の状態数を検査し、固定seed 20270103の256件を8ビットlaneのPython再帰と
  既存のhash再帰C++で独立に再計算する。非零ケースがあればそれもPythonで再計算する。
- `differential.py`: 合成した下方閉ゲーム80組で、pairに**51非零**、tripleに**47非零**を
  含む **1,616チェック** が全て一致した。`verify` は保存されたproduction結果を信用せず、
  `compute.py` のpair/triple/sum_dpを再実行して新たなbrute forceと比較する。
  さらに現在の `sum_dp.cpp` と `mixed_triples.cpp` をtemporary directoryでcompile・実行し、
  freshな結果を検査に使うとともに保存出力との一致を必須にする。`sum_dp.cpp` はK=4/5を含む
  全33 battery casesも再実行する。両入力ファイルは全文一致を検査し、verify開始時に旧reportを
  削除するので、compile失敗等があっても古いpassing reportは残らない。したがって古い出力だけを
  読んで壊れた現行engineを通すことはできない。
  同じ80個の `(a,b,a)` を `mixed_triples.cpp` にも入力し、**47非零**を含む全件が一致した。
  したがって dense mixed engine 自身も、全て0を返す実装では通らない対照になった。
- `tamper_mask.py`: popcountを保存するmask置換を temporary copy に適用したところ、
  `census_masks` と `input_masks` の両方を検出してexit 1になった。

## 再現

repo rootで次を実行する。

```bash
Exp=research/experiments/misere-exception-direct-sums-20270101
python "$Exp/scripts/compute.py"
python "$Exp/scripts/mixed_triples.py" generate
python "$Exp/scripts/differential.py" generate

tmp=$(mktemp -d)
g++ -O3 -std=c++17 -Wall -Wextra -Werror "$Exp/scripts/sum_dp.cpp" -o "$tmp/sum_dp"
g++ -O3 -std=c++17 -Wall -Wextra -Werror "$Exp/scripts/mixed_triples.cpp" -o "$tmp/mixed"
"$tmp/sum_dp" < "$Exp/output/cpp_cases.txt" > "$Exp/output/cpp_results.txt"
"$tmp/mixed" < "$Exp/output/mixed_cases.txt" > "$Exp/output/mixed_results.txt"
"$tmp/sum_dp" < "$Exp/output/mixed_sample.txt" > "$Exp/output/mixed_sample_cpp_results.txt"
"$tmp/sum_dp" < "$Exp/output/differential_cases.txt" > "$Exp/output/differential_cpp_results.txt"
"$tmp/mixed" < "$Exp/output/mixed_differential_cases.txt" > "$Exp/output/mixed_differential_results.txt"

python "$Exp/scripts/verify.py" --slow
python "$Exp/scripts/mixed_triples.py" verify
python "$Exp/scripts/differential.py" verify
python "$Exp/scripts/tamper_mask.py"
python "$Exp/scripts/output_manifest.py" write
rm -rf "$tmp"
```

`differential.py verify` 自身も両C++ engineと全33 battery casesを再compile・実行するので、
保存出力の検査だけを行う場合にも `g++` が必要である。上の明示的な実行は保存出力を作り、
verifyはそれらとfreshな結果の一致を検査する。verify開始時には旧 `differential.json` を削除し、
異常終了時に古いpassing reportを残さない。compile・実行errorにはstderrを含めて報告する。

別directoryへ再生成した出力を公開manifestと比較するには、次を使う。

```bash
python "$Exp/scripts/output_manifest.py" check --output-dir "/path/to/regenerated/output"
```

`check` には外部の再生成directoryを明示する。公開 `output/` 自身との比較は `self_check=true`
として記録され、内容が一致しても証拠としては `all_pass=false` になる。公開される検査報告は
外部の一時copyとの比較による `self_check=false` である。

比較用copyは `research/experiments/` 直下のtemporary directoryへ `scripts/` と `output/` を置き、
上の再現コマンドの `Exp` をそのdirectoryへ置き換える。各scriptがrepo rootを `parents[4]` で
解決するため、任意の `/tmp` へ余分にネストしない。

`output_manifest_check.json` の `canonical_all_pass` はCRLF→LF正規化後の内容一致、
`raw_all_pass` はバイト列まで一致することを意味する。`all_pass` はさらに `self_check=false`
を要求する。raw判定は実行hostと改行設定に依存するので、移植性のある再現判定にはcanonicalを使う。

## Re-review addendum (2027-01-01)

独立re-reviewの指摘を受け、混合engineへの非零対照、productionの再実行、ペア実測状態数、
機械可読フィールド名、出力hash manifestを追加した。計算対象・seed・根の値・主張の範囲は変わらない。

`04cda4fe51` のコミットメッセージにあった「16 outputs byte-identical」は、repo内のmanifestを
伴わないセッション内の比較であり、host非依存の恒久証拠ではなかった。以降は上のraw /
canonicalの区別と `output_manifest.json`・`output_manifest_check.json` を証拠とする。

続くre-reviewでは、`differential.py verify` が保存C++出力だけを読み、現行engineの破壊を
見逃し得ることが指摘された。そのためverify内での両engineのcompile・実行とsaved/fresh一致検査を
必須化した。計算対象・seed・根の値・主張の範囲はこの追加でも変わらない。

Focused re-reviewの残余指摘も反映し、manifestのself-check拒否、異常時の旧report削除とstderr表示、
K=4/5を含む全33 battery casesの再実行、reproductionの `-Werror`、`differential_cases.txt` の
全文検査を追加した。

## 主張の範囲

**完全に列挙したのは、順序を同一視した2成分14,365個、同型3成分169個、
二型混合3成分28,392個までである。** 相異なる3型の三つ組は200標本だけで、
四つ組以上とC6コピー列も指定ケースである。全三つ組・全四つ組や任意個数への
証明ではない。

「169例外型の**初期空配置**から選んだ成分による**空でない**任意有限直和は
すべてmisère P」という全称命題は、これらの結果が支持する**未証明の予想**
（K8448）である。空直和は終端で `h=1` なので除外する。各成分の任意後続局面、
他の盤サイズ・他の禁止族・通常プレイへは拡張しない。
