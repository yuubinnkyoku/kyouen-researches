---
id: K8395
title: 一等方双曲線の非平方パラメータでの外点入射最小値と達成点数
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification]
aliases: []
relations:
- type: extends
  target: K8262
  note: 一等方双曲線全点に対し外点入射数の非平方側極値を確定する。
- type: related
  target: K8266
  note: 等方放物線での外点入射公式との比較。
artifacts:
- path: research/experiments/one-isotropic-hyperbola-nonsquare-minimum-20270101/README.md
  role: proof
  note: 二次指標・判別式・フロベニウス置換型による全称証明。
- path: research/experiments/one-isotropic-hyperbola-nonsquare-minimum-20270101/check.py
  role: verifier
  note: 全非平方kで持ち上げ平面を直接列挙し閉式、極値、達成点数を照合。
- path: research/experiments/one-isotropic-hyperbola-nonsquare-minimum-20270101/output.txt
  role: data
  note: p=5,13,17,29,37、38544外点と180192三点平面。
- path: research/experiments/one-isotropic-hyperbola-nonsquare-minimum-20270101/independent.cpp
  role: verifier
  note: 元の直交座標の合同四点行列式を直接列挙。
- path: research/experiments/one-isotropic-hyperbola-nonsquare-minimum-20270101/independent-output.txt
  role: data
  note: p=13,17,29,37,41,53の各非平方k代表全外点。
scope: p≡1 mod4 の素数p≥13、k非平方、等方座標上v=u+k/uの全p−1点と曲線外点。整数格子・ゲームではない。
evidence: 指標の恒等式と三次判別式のフロベニウス置換型、二つの有限独立検査。
---

[先行する一般入射公式](K8368-one-isotropic-hyperbola-external-incidences.md)で未確定だった非平方k側を解決した。外点P=(r,s)に対する相異なる三点組の合同四点零行列式個数Nの厳密最小は

**min N = ceil((p−1)(p−6)/6)**。

- p≡1 mod12：原点のみ。
- p≡5 mod12：原点と、r=0、s≠0、χ(s²−4k)=−1、三次式 −sX³/k+3X²−k が既約である点。達成点は正確に **(p+4)/3** 個。

λ=(r−s)/k、J=1+χ(s²−4k)、H=三次式 λX³+3X²−3rX+rs−k の非零相異根数とすると、

6N=(p−1)(p−6)+10−4[r=s]−6[r=0]−4[rs=k]+pJ+2H.

外点条件から二つの二次式の判別式が非零かつ二次指標が逆符号なので、非零根数和は2−[r=s]−[r=0]−[rs=k]。原点でH=1+χ(3k)により下界の丸めに一致し、原点以外の補正項は4以上。p≡5 mod12のr=0、s≠0では判別式−27(s²−4k)の指標から一根または零/三根に分け、全sについての根数和p−1を用いて既約条件を満たすsが(p+1)/3個と分かる。

[完全証明と独立検査](../../experiments/one-isotropic-hyperbola-nonsquare-minimum-20270101/README.md)。平方側と合わせ両方の最小値が決まったが、一般整数格子の最大サイズや盤面勝敗を決める結果ではない。
