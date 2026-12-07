# 2026-12-07 単独極値点補題（K1829）

## 経緯

K1828 出版（20:35Z・commit a785240f）の直後、同セッションで K1828 の
残課題「m=4 の lo 99円が包含窓で欠く count の特定」に着手した。

## 発見

1. **hole_probe**: m=4 の lo 99円は包含窓（n ∈ [20,32] の全窓）で
   常にちょうど count 3 のみを欠く（スペクトラム {0,1,2,4}）。
   m=8 の lo 全70円は常に {5,7} を欠く。過渡 n=19 では hi 側にも穴
   （m=4 hi 80円・m=8 hi 4円が未包含のため M_n<m）。
2. **一般化**: count m−1 の欠落が「単独極値点の不在」と完全に対応することに気づき、
   一般点集合について補題として証明（(a) 方向カット合併論法・(b) 明示窓構成）。
   K1828 母集団の m ≥ 2 全 18,395 円で n=32 の全数機械検証: 違反 0。
   交叉整合: m=4 の単独極値点なし 99円 = K1828 の kinds=4 lo 99円、
   m=8 の単独極値点あり 12円 = K1828 hi クラス、が完全一致。
3. m=8 の count 5 欠落（除外ちょうど3点の不可能性）は本補題で説明できず
   経験的観察として明示的に残した。

## 出版

- 実験 `research/experiments/point-set-extreme-lemma-20261207/`
  （README〔証明付き〕・scripts 3〔extreme_lemma_test.js・hole_probe.js・hole_probe2.js〕・
  output 3・MANIFEST-sha256）
- K1829 item（kind: proposition・status: proved・relations: related K1828/K0299）
- 本 log。K1828 の本文は不変更（逆リンクは生成器に任せる）。

## エピステミック状態

補題は一般 Z² 有限点集合の定理（証明は実験 README・人手検査済み）。
機械検証は K1828 母集団に限定。標準 11×11 空盤・19 roots・二石 root {60,27}・
第三手 {100,108}・全 closure class は全時点 UNKNOWN・verdict 不消費・
check.py/build.py 未実行（repo全体未取得・慣例開示）・パソコン到達不可（scheduled task 実行）。
作業dir `/home/user/knowledge/kyouen-research/_dimcirc7-mstab7/work/k0232/`（pub/ が出版原型）。
