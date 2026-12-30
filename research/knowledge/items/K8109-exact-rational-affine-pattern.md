---
id: K8109
title: 有理アフィン共円パターンの飽和階数による完全分類
kind: proposition
status: proved
topics: [geometry, variants, verification]
aliases: []
relations:
- type: extends
  target: K3682
  note: 指定円の同時実現から余分な円を許さない正確なパターン分類へ。
artifacts:
- path: research/experiments/exact-rational-affine-pattern-20261230/README.md
  role: proof
  note: 飽和条件と階数別の必要十分条件、有理回転による回避。
- path: research/experiments/exact-rational-affine-pattern-20261230/verify.py
  role: verifier
  note: 係数分類、Gram平方条件、直接変換行列式の独立照合。
- path: research/experiments/exact-rational-affine-pattern-20261230/audit.txt
  role: data
  note: 3×3格子の正確な20パターン。
- path: research/experiments/exact-rational-affine-pattern-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 任意有限有理点盤、可逆有理アフィン変換。非共線四点由来の射影係数類、ラベル付きパターン。
evidence: 線形Gram条件と飽和、階数1有理円回転の有限例外排除、階数2唯一射影解。3×3で全係数と直接整数変換を照合。
---

非共線四点Qの共円行列式を対称計量Gの3成分に関する線形形式v_Qとし、非零射影係数類数をhとする。指定集合Tが正確に共円となる必要十分条件はspan(T)で飽和、rank≤2、かつ階数1ではK3682の正定値有理Gram平方行列式条件（対角線係数のGaussian norm）、階数2では一意の射影直交解が正定値かつ行列式有理平方。階数0は一般位置の整数せん断で実現。階数1の単独実現解から対角基底で有理円の回転をパラメータ化し、他の係数の零点を高々二つずつ除くことで余分な共円を全排除できる。従って候補は高々1+h+C(h,2)、階数2の対ごとの閉包走査はO(h³)有理演算（素因数分解を含むbit計算量ではない）。

3×3格子はh=32、正定値階数2候補75のうち70は平方条件不成立、5パターン成立。階数1は14類、空1と合わせ正確に20ラベル付きパターン（対称性・ゲーム同型での商ではない）。既存盤の円・勝敗不変を主張しない。

[証明・監査](../../experiments/exact-rational-affine-pattern-20261230/README.md)
