---
id: K1384
title: 3枝REMO決定性のサイズ境界cap≤16拡張（16≡1 (mod 3)の剰余では新キー族は出現せず・非坍縮は定理H15の110のまま）
kind: computation
status: computed
topics: [multiplayer, variants, strategy-length]
aliases: [three-branch REMO cap16 size boundary]
relations:
- type: depends_on
  target: K0886
  note: 定理H15（cap≤15・r=3の110非坍縮キー）・r=3 packed出版レコード189,864件（D_15部分列位置で全件再現・sha256ピン付き照合）・監査JSONの110キーmixed_partition（sha256ピン付き照合で完全不変を確認）・検証器の機械変換元（verify_cap15_REFERENCE.py byte clone）
- type: depends_on
  target: K0883
  note: r=3 packed出版レコード123,272件（D_14部分列位置で全件再現・順序保存連鎖D_14⊂D_15⊂D_16の位置合成機械検証込み）・52キー分割表（sha256ピン付き照合）
- type: depends_on
  target: K0876
  note: 監査JSONのr=3 22キー分割表（定理Hキーはcap≤16でも同値・sha256ピン付き照合）と検証器系譜（packed読み取り修復版）
- type: depends_on
  target: K0862
  note: 定理Hの22キー・出版44 witness（本項でもverbatim再検証）
- type: depends_on
  target: K0872
  note: 第1敗者剰余レンズ（非坍縮⇒剰余対{0,2}の必要条件観察のサイズ16へのアウトオブサンプル拡張・110キー全部で{0,2}）
- type: depends_on
  target: K0864
  note: 全称補題FL（可能第1敗者=={C_i mod r}）のcap≤16全285,252プロファイルでの違反0拡張
artifacts:
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/README.md
  role: data
  note: 宣言7a1008623の実行記録・sweep段階と検証段階の結果・再現手順
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/scripts/verify_remo_k_branch_cap16_boundary.py
  role: verifier
  note: 29機械チェック+3 liveチェック・committed packed records（6部分・per-part shaピン）照合・K0886/K0883出版レコードの部分列全件再現・K0886/K0883/K0876監査との交差照合・Python twin live checks・assemble二重実行byte同一・stdlibのみ・決定的
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/scripts/transform_cap15_to_cap16.py
  role: source
  note: verify_cap15_REFERENCE.py（K0886検証器byte clone・sha256ピン fe146541…）からcap16検証器を生成する機械変換script（shaピン入力+アンカーassert付き置換群19グループ・--checkで再生成byte同一を確認）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/scripts/measure_cap16_constants.py
  role: source
  note: 検証器に埋め込むcap16定数の測定script（出力output/measure_cap16_constants.json）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/scripts/tamper_battery_cap16.py
  role: verifier
  note: fail-closed tamper電池（レコード改変3・検証器改変3・交差アーティファクト改変2の8ケース・出力output/tamper_battery.json）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/scripts/mask_engine_fast.js
  role: solver
  note: 決定的JavaScript maskエンジン（K0876系譜・cap15 kit出版blobとsha同一・改変なし・r=3・正準cap≤16列挙285,252プロファイル一括スイープ・2走byte identical）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/js_cap16_r3.packed.jsonl.part1of6
  role: data
  note: r=3決定的sweepレコード第1部47,542件（sha256 2ac96f37b9c20e518b53f47ace5d40145d7b613cf3f961da5ea20a8eaac1dc83）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/js_cap16_r3.packed.jsonl.part2of6
  role: data
  note: r=3決定的sweepレコード第2部47,542件（sha256 9e818a55ffc98dbebd0aa3323160c7c0e66466827d0814606c401125007b4d3e）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/js_cap16_r3.packed.jsonl.part3of6
  role: data
  note: r=3決定的sweepレコード第3部47,542件（sha256 eb3cae0b07f734f5083cc331a7b196a6f342845b84bce650b2955a70596e9b5c）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/js_cap16_r3.packed.jsonl.part4of6
  role: data
  note: r=3決定的sweepレコード第4部47,542件（sha256 7c90155f7bb8a4b53e7243ee03827ea0bbfd6defec2dedf21f53d09486d13680）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/js_cap16_r3.packed.jsonl.part5of6
  role: data
  note: r=3決定的sweepレコード第5部47,542件（sha256 c65756b43095e85a9117a08c6b3e4375866cfc5a938cf7e21f72dcc457a03329）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/js_cap16_r3.packed.jsonl.part6of6
  role: data
  note: r=3決定的sweepレコード第6部47,542件（sha256 92d75d0975e29accb52bd308e2306bfb035b564bab948021bd9362c7b15f56c1）。6部分join byte正確でpacked blob（285,252件・sha256 7fe1ea792524edb8b91ae316b24c53a1c203e1b89d8d8fe566045cc9571dbeac）と一致
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/remo_k_branch_cap16_boundary_audit.json
  role: data
  note: 29機械チェック・cap16センサス・cap15部分センサス再現・110キー構造・剰余レンズ・枝サイズ統計・K0886/K0883/K0876交差照合の全記録
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/tamper_battery.json
  role: data
  note: tamper電池8ケースの実行記録（すべてfail-closed検出）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/output/measure_cap16_constants.json
  role: data
  note: 検証器埋め込み定数の測定記録（センサス・新キー観察・位置写像・交差照合の事前確認）
- path: research/experiments/remo-k-branch-cap16-boundary-20261128/MANIFEST-sha256.txt
  role: manifest
  note: 実験dir内全成果物のsha256一覧
- path: research/log/2026-11-29-remo-cap16-completion.md
  role: log
  note: wave 5の実行順・判断・発見（CRLF二段sha照合・FL計上範囲・変換バグ修正）・引き継ぎ
scope: "3枝REMO、r=3、枝サイズ≤16（正準形285,252プロファイル・3,876キー）の有限完全列挙。r≥4で枝サイズ13以上を含むキーは本項では未走査。枝サイズ≥17は未走査。順位決定性は扱わない。"
evidence: "決定的JavaScript maskエンジンで生成したコミット済みsweepレコード（285,252件・packed出版形式・6部分割コミット・per-part sha256照合・joined sha256 7fe1ea79…・検証器内で無損失再構成）を、出版済みK0886検証器から機械変換（transform_cap15_to_cap16.py・shaピン+アンカーassert・再現可能）で派生した検証器で検証。29機械チェック（Burnside一致・レコード形式・センサス・mixed=定理H15 110キー完全一致・新キー0・H22/H14 52/H15 110残留・cap15部分センサス完全再現・per-key分割・ndet生存者集合・決定側一様P_1・FL違反0（全285,252プロファイル全域）・剰余類計数・枝サイズ統計）に加え、順序保存連鎖D_14⊂D_15⊂D_16を位置合成で機械検証し、K0886出版レコード189,864件とK0883出版レコード123,272件をD_15/D_14部分列位置で全件再現（0不一致・per-part+joined sha256ピン）、K0886監査JSONの110キー分割表・K0883監査の52キー・K0876監査の22キーと突合（いずれもsha256ピン付き・完全不変）。live checkとしてcap≤7全域2,048 verdictsでverbatim==mask twin==committed、stride 32層化サンプル8,915 verdicts、K0862出版44 witnessをverbatimエンジンで再検証。assemble二重実行で監査byte同一。tamper電池8ケース（レコード・検証器・交差アーティファクト改変）すべてfail-closed検出。ピン付き読み取りはraw→CRLF→LF正規化の二段sha照合で、autocrlf checkout環境でも監査バイトは環境非依存。"
---

## 主張

**定理H16（cap≤16・r=3・有限完全）**: 3枝点族で全枝サイズ C_i≤16・任意γ のとき、生存者決定性が (sorted sizes, γ) に坍縮しないキーは**ちょうど110個**であり、その集合は定理H15（cap≤15）の110キーと**完全に同一**である。

- **サイズ16境界で新キー族は出現しない**。16≡1 (mod 3) は新キー族の観察されていなかった初の剰余だったが、K0886 限界節の検証課題に対する答えは**不在**（有限完全列挙の事実）。サイズ14・15と続き出現した新キー世代は15で止まった。
- cap16 で新しく現れるキーは **816個**（3,876−3,060）で、サイズ16枝を含むキー全体に一致し、**すべて坍縮する**。mixed キーの枝サイズ構造は不変（min≥2・max∈{8,9,14,15}・全 mixed キーがサイズ8/9/14/15枝を含む）。
- 110キーの per-key det/ndet 分割・非決定側の可能生存者集合・決定側一様 P_1 は**完全不変**（K0886 監査 mixed_partition と sha256ピン付き照合で一致）。
- 定理Hの22キー・定理H14の52キーもすべて mixed のまま（K0876・K0883 監査との交差照合で分割完全不変）。

付随する確定事実:

- 軌道数は cap 16 で **285,252**（Burnside fix(id),fix(trans),fix(cyc)=(1,624,314, 28,770, 444)・直接正準化列挙と一致）。キー数 **3,876** = 一様決定 **513** + 一様非決定 **3,253** + mixed **110**。
- **cap15 センサスの完全再現**: D_16 内の最大枝サイズ<16 のキーで、キー数3,060・一様決定399・一様非決定2,551・mixed 110・det/ndet プロファイル 23,954/165,910・状態総数 1,545,731,088・最大 120,202 が出版済み cap15 センサスと完全一致（受入条件3）。
- **順序保存部分列連鎖 D_14⊂D_15⊂D_16**: D_14 の123,272位置が D_15 経由で D_16 に完全合成し、K0886 出版 cap15 レコード 189,864 件・K0883 出版 cap14 レコード 123,272 件をそれぞれの部分列位置で全件再現（sv/fl/states 不一致0）。
- 剰余類計数: 1剰余651・2剰余2,550・3剰余675。1剰余・3剰余はすべて坍縮。2剰余の非坍縮は110個のみ（すべて剰余対{0,2}）。**「非坍縮⇒2剰余{0,2}」必要条件観察はサイズ16でも無反例**（新剰余1を含むキー540個+126個+150個も含め816キー全部が坍縮）。
- 補題FL（可能第1敗者=={C_i mod 3}）は cap≤16 **全 285,252 プロファイルで違反0**（cap15 検証器は mixed キーのプロファイルのみ計上していた。cap16 検証器は全域で検査し注記に明記）。
- 最大状態数 **190,106**（"16,16,16|3" のプロファイル・状態総数 **3,336,543,435**）。
- 検証器は K0886 検証器（verify_cap15_REFERENCE.py・shaピン fe146541…）からの機械変換（transform_cap15_to_cap16.py・単独性アンカーassert付き19置換群・再現可能）で、29機械チェック+3 live チェック・assemble 二重実行 byte 同一・tamper 電池 8 ケースすべて fail-closed。

## 限界

r=3のみ。r≥4で枝サイズ13..16を含むキーは本項では未走査（K0876はr=4,5,6・cap≤12）。**枝サイズ≥17は未走査**。17≡2 (mod 3) は8・14と同剰余で、新キー族の再開有無は次の検証課題。「サイズ16で新キーなし」はサイズ≤16の有限完全列挙の事実であり、17以上での出現を否定しない（H14→H15 で52→110と増えた系列の反例になり得るため全称昇格しない）。「非坍縮⇒2剰余{0,2}」は必要条件の有限観察であり一般の証明ではない。K0886 のγ窓拡張・ndet生存者{0,1}初出現などの有限観察は cap≤15 の事実のままで、本項では変更されない。11×11空盤はUNKNOWNのまま。順位決定性は本項で扱わない。本項の有限観察を全称定理へ昇格させない。
