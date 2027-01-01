---
id: K8447
title: 6頂点swap例外169型の初期配置の全ペア・同型及び二型混合三つ組のmisère直和はP
kind: computation
status: computed
topics: [variants, residual-games, grundy, verification]
aliases: []
relations:
- type: extends
  target: K0309
  note: 6頂点で初めて現れる169例外型について、単一ゲームを超える直和を有限完全計算する。
- type: related
  target: K0319
  note: swap則が全後続で成り立つ部品への既存定理とは別に、例外型そのものの根だけを計算する。
- type: related
  target: K8005
  note: 任意文脈を保存する双子圧縮とは異なる、例外型直和の有限計算である。
- type: supports
  target: K8448
  note: 全ペア・同型及び二型混合三つ組と高次の指定ケースが証明済みの根のみの命題を補強する。証明本体はK8479の有限商帰納法である。
artifacts:
- path: research/experiments/misere-exception-direct-sums-20270101/README.md
  role: source
  note: 定義・結果・再現手順・独立実装の限界・主張の範囲。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/compute.py
  role: solver
  note: 安全族と下方閉性の再構成、反復DP、ペア訪問状態の実測、seedとscopeの記録。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/sum_dp.cpp
  role: verifier
  note: 6ビット/成分のhash再帰DPと成分数ガード。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/verify.py
  role: verifier
  note: census/input mask・状態積・下方閉性・C6_x5を含む独立実装検査。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/mixed_triples.cpp
  role: solver
  note: 二型混合三つ組28,392件のdense完全計算。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/mixed_triples.py
  role: verifier
  note: 全件の入力・状態数検査と256件の独立再計算。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/differential.py
  role: verifier
  note: production・現行C++・全33 battery casesの再実行、saved/fresh一致、旧report削除、非零合成対照。
- path: research/experiments/misere-exception-direct-sums-20270101/scripts/output_manifest.py
  role: verifier
  note: rawとLF正規化のSHA-256を分離し、外部directory必須・self-check拒否で内容一致を検査する。
- path: research/experiments/misere-exception-direct-sums-20270101/output/results.json
  role: data
  note: 元の全ペア・同型三つ組・固定seed標本の値とstate countの根拠。
- path: research/experiments/misere-exception-direct-sums-20270101/output/verification.json
  role: data
  note: 30,251チェック、全ペアの実測状態数、C6_x5を含むPython再計算結果と32 distinct game。
- path: research/experiments/misere-exception-direct-sums-20270101/output/mixed_verification.json
  role: data
  note: 二型混合三つ組の58,079チェックと全状態数。
- path: research/experiments/misere-exception-direct-sums-20270101/output/differential.json
  role: data
  note: production・現行C++ engine・全33 battery casesの再実行、saved/fresh一致を含む非零合成ゲーム1,616チェック。
- path: research/experiments/misere-exception-direct-sums-20270101/output/tamper_mask_substitution.json
  role: data
  note: popcount保存mask置換のfail-closed検出記録。
- path: research/experiments/misere-exception-direct-sums-20270101/output/output_manifest.json
  role: data
  note: 各出力のrawとLF正規化SHA-256。manifest自身とcheck報告は自己参照を避けて除外。
- path: research/experiments/misere-exception-direct-sums-20270101/output/output_manifest_check.json
  role: data
  note: 外部再生成出力とのcanonical/raw一致を分け、self_check=falseを記録する検査結果。
scope: "K0309の6頂点swap例外169同型クラスそれぞれの初期空配置を成分とする直和。完全列挙は順序を同一視した2成分14,365個、同型3成分169個、二型混合3成分28,392個。相異なる3型は200標本のみで、各成分の任意後続局面への量化ではない。"
evidence: "minimal_forbiddenからの安全族・下方閉性の再構成、反復DPとhash再帰DPと最小禁止辺からの再帰、census/input mask一致、全安全積状態被覆、ペア訪問状態の実測、production・現行C++ engine・全33 battery casesの再実行、saved/fresh一致、両入力全文検査、異常時の旧report削除、sum_dpとmixed engineの両方への非零合成対照、mask置換tamper、外部限定のraw/LF正規化hash比較。実装は独立だがゲームモデルは共有する。"
---

# 例外型のmisère直和：完全計算した有限範囲

終端を `h=1`、非終端を子 `h` のmexとする補助値を使い、`h=0` をmisère Pとする。
169クラス全てで単一初期配置は `(g,h)=(0,0)` であり、`child_normal_values` も再計算と一致した。

完全に列挙した直和は次の三族である。

- 順序を同一視した2成分 `(i,j)`（`i<=j`）の全 **14,365個**：根 `h` は全て0。状態総数 **11,469,267**。
- 同型3成分 `(i,i,i)` の全 **169個**：根 `h` は全て0。状態総数 **4,063,067**。
- 二型混合3成分 `(i,i,j)`（`i≠j`）の全 **28,392個**：根 `h` は全て0。状態総数 **654,452,408**。
  `(i,i,j)` と `(j,j,i)` を別のmultisetとして両方を含み、重複なく各multisetを一度ずつ計算した。

さらに、seed 20270101で選んだ相異なる3型の200標本、C6（class index 8）の1〜5コピー、
同型・ランダム四つ組を含む元のC++指定33ケースも全て `h=0` である。相異なる3型の
全 `C(169,3)` 個や全四つ組は列挙していない。

元の検証は **30,251チェック**、二型混合の検証は **58,079チェック** で不一致0である。
全14,365ペアについて訪問状態を実測し、safe-countの積と各件で一致した。
非零を含む合成ゲームの **1,616チェック** では、`verify` がproduction・現行の両C++ engine・
K=4/5を含む全33 battery casesを再実行し、保存出力との一致と両入力の全文一致を必須にした。
verify開始時には旧reportを削除する。`sum_dp.cpp` だけでなく `mixed_triples.cpp` にも
同じ80個の `(a,b,a)` を通して47非零を再現した。popcount保存mask置換のfail-closed検出と
外部限定のraw/LF正規化hash比較を併せ、
全て0を返す実装・maskのすり替え・改行だけの差を見分ける。これらは**実装の独立**で、
終端・mex・安全手のモデルは共有する。詳細は
[実験記録](../../experiments/misere-exception-direct-sums-20270101/README.md) を参照。
本項目の `computed` は上の明示された有限範囲だけに適用する。根だけの空でない任意有限直和については、
K8479の有限商帰納法からK8448が証明されている。これらの有限計算はその補強証拠であり、証明の代わりではない。
