---
id: K3709
title: "七点盤・五点曲線なしの禁止四点数上限6と双対Fano障害"
kind: proposition
status: proved
topics: [geometry, verification, variants, statistics]
aliases: []
relations:
- type: related
  target: K1932
  note: "局所blockingのFano不可能性ではなく全7点の普通円三つ組と補集合による双対Fano障害。"
- type: related
  target: K3690
  note: "等号盤は反転と整数化により全禁止を真円に変換できる。"
artifacts:
- path: research/experiments/seven-point-dual-fano-20261229/README.md
  role: proof
  note: "上界の全称証明と等号構成。"
- path: research/experiments/seven-point-dual-fano-20261229/scripts/verify.py
  role: verifier
  note: "有限組合せ・整数行列式による独立監査。"
- path: research/experiments/seven-point-dual-fano-20261229/output/audit.json
  role: data
  note: "監査の対象範囲と結果。"
scope: "相異なる実平面7点、5点以上を含む一般化円なし。整数部分盤で等号可能。"
evidence: "対の奇数残余、Fano Steiner系、実数Gale双対の行列式矛盾。球面直方体の立体射影と反転による等号証人。"
---

相異なる実平面7点で5点以上の共円共線を許さないとき、禁止四点組は高々6個。各対の残余5点の奇数性から普通一般化円は少なくとも7個、禁止四点は高々7個。等号7なら普通円三つ組はFano平面をなし、禁止四点はその補集合。放物面持上げ行列の核基底による双対表現で実数上にFano平面が表現され、標準的な行列式 -2 非零で矛盾する。

球面上の直方体(±1,±2,±2)から1頂点を除き立体射影して整数化すると6禁止組、5点曲線なしを得る。さらに反転整数化で6組すべて真円かつ共線三点なしの等号盤にできる。

[証明・整数監査](../../experiments/seven-point-dual-fano-20261229/README.md)
