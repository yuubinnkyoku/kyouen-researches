---
id: K1387
title: 3枝REMO決定性のサイズ境界cap≤17拡張（17≡2 (mod 3)の8・14と同剰余でも新キー族は再開せず・非坍縮は定理H15の110のまま）
kind: computation
status: computed
topics: [multiplayer, variants, strategy-length]
aliases: [three-branch REMO cap17 size boundary]
relations:
- type: depends_on
  target: K1384
  note: cap≤16出版物（r=3 packed出版レコード285,252件をD_16部分列位置で全件再現・joined sha256 7fe1ea79…ピン付き照合・6部分per-partピン）・監査JSONの110キーmixed_partition（sha256 a6527a6c…ピン付き照合でcap17境界を通じて完全不変を確認）・cap16センサス（3,876 = 513 + 3,253 + 110）のD_17内完全再現の参照先・検証器の機械変換元（verify_remo_k_branch_cap16_REFERENCE.py byte clone・sha256ピン07a0b5a4…）
- type: depends_on
  target: K0886
  note: 定理H15（cap≤15・r=3の110非坍縮キー）・r=3 packed出版レコード189,864件（D_15部分列位置のD_17内深部連鎖で全件再現・sha256ピン付き照合）
- type: depends_on
  target: K0883
  note: r=3 packed出版レコード123,272件（D_14部分列位置のD_17内深部連鎖で全件再現・順序保存連鎖D_14⊂D_15⊂D_16⊂D_17の位置合成機械検証込み）・52キー分割表（sha256ピン付き照合）
- type: depends_on
  target: K0876
  note: 監査JSONのr=3 22キー分割表（定理Hキーはcap≤17でも同値・sha256ピン付き照合）と検証器系譜（mask_engine_fast.jsのK0876系譜エンジン）
- type: depends_on
  target: K0862
  note: 定理Hの22キー・出版44 witness（本項でもverbatim再検証）
- type: depends_on
  target: K0872
  note: 第1敗者剰余レンズ（非坍縮⇒剰余対{0,2}の必要条件観察のサイズ17へのアウトオブサンプル拡張・110キー全部で{0,2}）
- type: depends_on
  target: K0864
  note: 全称補題FL（可能第1敗者=={C_i mod r}）のcap≤17全419,181プロファイルでの違反0拡張
artifacts:
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/README.md
  role: data
  note: 宣言ef9d0e57cの実行記録・sweep段階と測定検証段階の結果・再現手順
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/verify_remo_k_branch_cap17_boundary.py
  role: verifier
  note: 31機械チェック+3 liveチェック・committed packed records（7部分・per-part shaピン）照合・K1384/K0886/K0883出版レコードの部分列全件再現・D_14⊂D_15⊂D_16⊂D_17位置合成・K1384/K0886/K0883/K0876監査との交差照合・Python twin live checks・assemble二重実行byte同一・stdlibのみ・決定的
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/transform_cap16_to_cap17.py
  role: source
  note: verify_remo_k_branch_cap16_REFERENCE.py（K1384検証器byte clone・sha256ピン07a0b5a4…）からcap17検証器を生成する機械変換script（shaピン入力+アンカーassert付き置換群18グループ・--checkで再生成byte同一を確認）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/measure_cap17_constants.py
  role: source
  note: 検証器に埋め込むcap17定数の測定script（出力output/measure_cap17_constants.json）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/tamper_battery_cap17.py
  role: verifier
  note: fail-closed tamper電池（レコード改変3・検証器改変3・交差アーティファクト改変4＝K1384 cap16主要交差2＋K0886 cap15副次交差2の10ケース・出力output/tamper_battery.json）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/mask_engine_fast.js
  role: solver
  note: 決定的JavaScript maskエンジン（K0876系譜・cap15/cap16 kit出版blobとsha同一136ca880…・改変なし・r=3・正準cap≤17列挙419,181プロファイル一括スイープ・2走byte identical・セグメント連結性はエンジン文書化仕様）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/js_cap17_r3.packed.jsonl.part1of7
  role: data
  note: r=3決定的sweepレコード第1部59,883件（sha256 5960986fcd0204f9fdcf05e7c9b635f0c5ec7897d56047188c43bc6c2e2d426e）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/js_cap17_r3.packed.jsonl.part2of7
  role: data
  note: r=3決定的sweepレコード第2部59,883件（sha256 b99a4613d32e24d3e9cfc4a21984533c3ea8124a03a4bf2b728ade0cc6c4b3c8）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/js_cap17_r3.packed.jsonl.part3of7
  role: data
  note: r=3決定的sweepレコード第3部59,883件（sha256 780c320df0c30f24cd6ea28210b433052585018fe20f119c37a9dfb53779a2e3）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/js_cap17_r3.packed.jsonl.part4of7
  role: data
  note: r=3決定的sweepレコード第4部59,883件（sha256 15a1a69aaca29fefcb149ffd3762037dca3d89609fa15309443bee6168225c17）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/js_cap17_r3.packed.jsonl.part5of7
  role: data
  note: r=3決定的sweepレコード第5部59,883件（sha256 de93d9157770899d91797a3d466b8fff2b52a530b62a5daf2ce7595822d1591f）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/js_cap17_r3.packed.jsonl.part6of7
  role: data
  note: r=3決定的sweepレコード第6部59,883件（sha256 378b5ffeca0ea51228f53628dacac5e3e41649decc1bcdb8af70bbfd8605af60）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/js_cap17_r3.packed.jsonl.part7of7
  role: data
  note: r=3決定的sweepレコード第7部59,883件（sha256 ea72fc174ab2238b1764e75e28ad7a74c33c8e00cdd844a875e3db1d21382cc1）。7部分join byte正確でpacked blob（419,181件・sha256 c06b70ab51c22bc14caca3d0a29fdf67a793e9636e4635c4dcc25be33b4521d9）と一致
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/remo_k_branch_cap17_boundary_audit.json
  role: data
  note: 31機械チェック・cap17センサス・cap16部分センサス再現・110キー構造・剰余レンズ・枝サイズ統計・K1384/K0886/K0883/K0876交差照合の全記録
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/tamper_battery.json
  role: data
  note: tamper電池10ケースの実行記録（すべてfail-closed検出）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/output/measure_cap17_constants.json
  role: data
  note: 検証器埋め込み定数の測定記録（センサス・新キー観察・位置写像・交差照合・top states の事前確認）
- path: research/experiments/remo-k-branch-cap17-boundary-20261129/MANIFEST-sha256.txt
  role: manifest
  note: 実験dir内全成果物のsha256一覧
- path: research/log/2026-11-29-remo-cap17-completion.md
  role: log
  note: 実行順・判断・発見（sweepセグメント再開・7部分等分割採用・node SIGHUP特性）・引き継ぎ
scope: "3枝REMO、r=3、枝サイズ≤17（正準形419,181プロファイル・4,845キー）の有限完全列挙。r≥4で枝サイズ13以上を含むキーは本項では未走査。枝サイズ≥18は未走査。順位決定性は扱わない。"
evidence: "決定的JavaScript maskエンジンで生成したコミット済みsweepレコード（419,181件・packed出版形式・7部分割コミット・per-part sha256照合・joined sha256 c06b70ab…・検証器内で無損失再構成）を、出版済みK1384検証器から機械変換（transform_cap16_to_cap17.py・shaピン07a0b5a4…+アンカーassert・再現可能）で派生した検証器で検証。31機械チェック（Burnside一致・レコード形式・センサス・mixed=定理H15 110キー完全一致・新キー0・H22/H14 52/H15 110残留・cap16部分センサス完全再現・per-key分割・ndet生存者集合・決定側一様P_1・FL違反0（全419,181プロファイル全域）・剰余類計数・枝サイズ統計）に加え、順序保存連鎖D_14⊂D_15⊂D_16⊂D_17を位置合成で機械検証し、K1384出版レコード285,252件・K0886出版レコード189,864件・K0883出版レコード123,272件をD_16/D_15/D_14部分列位置で全件再現（0不一致・per-part+joined sha256ピン）、K1384監査JSONの110キー分割表・K0883監査の52キー・K0876監査の22キー・K0886監査の110キーと突合（いずれもsha256ピン付き・完全不変）。sweepは同一正準列挙に対する2走でbyte-identical（sha256 f5e439bc…・実行環境の外生的中断により155,520レコードの検証済み完全prefixから両走とも同一セグメント境界で再開・エンジン文書化のセグメント連結性に基づきフルファイルがbyte-identical）。live checkとしてcap≤7全域2,048 verdictsでverbatim==mask twin==committed、stride 32層化サンプル13,100 verdicts、K0862出版44 witnessをverbatimエンジンで再検証。assemble二重実行で監査byte同一・別プロセス再生成でもコミット済み監査（sha256 1e9fbeed…）とbyte一致。tamper電池10ケース（レコード改変3・検証器改変3・交差アーティファクト改変4）すべてfail-closed検出。ピン付き読み取りはraw→CRLF→LF正規化の二段sha照合で、autocrlf checkout環境でも監査バイトは環境非依存。"
---

## 主張

**定理H17（cap≤17・r=3・有限完全）**: 3枝点族で全枝サイズ C_i≤17・任意γ のとき、生存者決定性が (sorted sizes, γ) に坍縮しないキーは**ちょうど110個**であり、その集合は定理H15（cap≤15）の110キーと**完全に同一**である。

- **サイズ17境界で新キー族は再開しない**。17≡2 (mod 3) は定理Hのサイズ8枝・定理H14のサイズ14枝と同じ剰余（新キー族が観察された2つの剰余）だったが、K1384 限界節の検証課題に対する答えは**不在**（有限完全列挙の事実）。サイズ15で止まった新キー世代は、サイズ16境界（K1384）に続きサイズ17境界でも不在が続いた。
- cap17 で新しく現れるキーは **969個**（4,845−3,876）で、サイズ17枝を含むキー全体に一致し、**すべて坍縮する**。mixed キーの枝サイズ構造は不変（min≥2・max∈{8,9,14,15}・全 mixed キーがサイズ8/9/14/15枝を含む）。
- 110キーの per-key det/ndet 分割・非決定側の可能生存者集合・決定側一様 P_1 は**完全不変**（K1384 監査 mixed_partition と sha256ピン付き照合で一致）。
- 定理Hの22キー・定理H14の52キーもすべて mixed のまま（K0876・K0883 監査との交差照合で分割完全不変）。

付随する確定事実:

- 軌道数は cap 17 で **419,181**（Burnside fix(id),fix(trans),fix(cyc)=(2,399,943, 38,031, 525)・直接正準化列挙と一致）。キー数 **4,845** = 一様決定 **648** + 一様非決定 **4,087** + mixed **110**。
- **cap16 センサスの完全再現**: D_17 内の最大枝サイズ<17 のキーで、キー数3,876・一様決定513・一様非決定3,253・mixed 110・det/ndet プロファイル 34,082/251,170・状態総数 3,336,543,435・最大 190,106 が出版済み cap16 センサスと完全一致（受入条件3）。
- **順序保存部分列連鎖 D_14⊂D_15⊂D_16⊂D_17**: D_14 の123,272位置が D_15・D_16 経由で D_17 に完全合成し、K1384 出版 cap16 レコード 285,252 件・K0886 出版 cap15 レコード 189,864 件・K0883 出版 cap14 レコード 123,272 件をそれぞれの部分列位置で全件再現（sv/fl/states 不一致0）。
- 剰余類計数: 1剰余798・2剰余3,192・3剰余855。1剰余・3剰余はすべて坍縮。2剰余の非坍縮は110個のみ（すべて剰余対{0,2}）。**「非坍縮⇒2剰余{0,2}」必要条件観察はサイズ17でも無反例**（サイズ17枝を含むキー969個を含め、1剰余・3剰余クラスの拡大分もすべて坍縮）。
- 補題FL（可能第1敗者=={C_i mod 3}）は cap≤17 **全 419,181 プロファイルで違反0**。
- 最大状態数 **273,719**（"17,17,17|4" のプロファイル・状態総数 **6,942,570,194**）。
- 検証器は K1384 検証器（verify_remo_k_branch_cap16_boundary.py・shaピン07a0b5a4…・改変禁止 REFERENCE）からの機械変換（transform_cap16_to_cap17.py・単独性アンカーassert付き18置換群・再現可能）で、31機械チェック+3 live チェック・assemble 二重実行 byte 同一・別プロセス再生成 byte 一致・tamper 電池 10 ケースすべて fail-closed。

## 限界

r=3のみ。r≥4で枝サイズ13..17を含むキーは本項では未走査（K0876はr=4,5,6・cap≤12）。**枝サイズ≥18は未走査**。18≡0 (mod 3) はこれまで境界測定の行われていない剰余で、新キー族の再開有無は次の検証課題。「サイズ17で新キーなし」はサイズ≤17の有限完全列挙の事実であり、18以上での出現を否定しない（H14→H15 で52→110と増えた系列の反例になり得るため全称昇格しない）。「非坍縮⇒2剰余{0,2}」は必要条件の有限観察であり一般の証明ではない。K0886 のγ窓拡張・ndet生存者{0,1}初出現などの有限観察は cap≤15 の事実のままで、本項では変更されない。11×11空盤はUNKNOWNのまま。順位決定性は本項で扱わない。本項の有限観察を全称定理へ昇格させない。
