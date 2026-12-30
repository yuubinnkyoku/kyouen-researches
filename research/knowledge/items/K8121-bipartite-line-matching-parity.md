---
id: K8121
title: 二部グラフの線グラフ残余に対する片側飽和マッチング偶奇認証
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: related
  target: K8035
  note: 極大マッチングの等長性から終端偶奇を導く多項式認証。
- type: related
  target: K8116
  note: 私有補充点容量分割とは異なる構造的十分条件。
artifacts:
- path: research/experiments/bipartite-line-parity-20261230/README.md
  role: proof
  note: 二部線グラフの認識と片側飽和条件の必要十分性。
- path: research/experiments/bipartite-line-parity-20261230/audit.js
  role: verifier
  note: 凍結実盤raw mex、全小二部グラフの独立極大マッチング比較。
- path: research/experiments/bipartite-line-parity-20261230/audit.json
  role: data
  note: 全認識・認証数。
- path: research/experiments/bipartite-line-parity-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 単点追加通常プレイの残余が単純二部グラフの線グラフで、各連結成分を独立に扱う。SG認証は終端偶奇一様の場合。
evidence: 閉近傍の共通部分からの星復元、マッチング被覆条件、増加路と終端偶奇帰納。実6367局面と全4608小二部グラフの有限照合。
---

禁止pairグラフGが単純二部Hの線グラフなら合法集合はHのマッチング。隣接u,vの閉近傍共通部分はHの共有端点の星に一致する（別端点を結ぶ辺は三角形となり二部性に反する）。各共通部分がクリーク、各G頂点の星所属数≤2を検査し、不足端点を新規葉で埋め、復元したHの重複辺なし・隣接関係一致・二部性を確認する。この認識は多項式。

連結成分H=(X,Y,E)でX飽和マッチングが存在するとする。x∈Xを未飽和とする極大マッチングの存在と、xを除外してN(x)の全頂点を被覆するマッチングの存在は同値。前者なら極大性によりN(x)全頂点が被覆済み。後者なら貪欲に延長してもxは永久に塞がれる。全xで後者が存在しない場合、全極大マッチングがXを飽和し終端サイズ|X|、SG=|X| mod2。存在するなら非最大極大マッチングに増加路を適用すると既被覆頂点を保つため極大のまま1辺増え、終端偶奇は不均一。後者のSGは未知。片側飽和不能もSGは未知。成分ごとに認証してXORする。

K_n,nのn!個の極大マッチングを列挙せず多項式認証できる。凍結実終盤6367合法局面中、pairのみ5638、二部線グラフ4922、SG認証4166、根1/27、活性候補6以上20。全認証値が独立raw mexと一致。全512個の3×3二部グラフおよび4096個の3×4二部グラフで復元成功、認証200/1264は有限列挙の全極大等長個数と一致。実時間改善・11×11勝敗なし。既存マッチング理論に対する新規性は主張しない。

2026-12-30補足（既知定理による完全性）：任意の有限グラフで非最大の極大マッチングが存在すれば、増加路で1辺増やして既被覆頂点を保つため極大性も保存される。従って全極大マッチングのサイズ偶奇が一様であることと、全極大マッチングが同一サイズであること（equimatchable）は同値。Lesk・Plummer・Pulleyblank (1984) の二部equimatchableグラフの特徴付け（Deniz・Ekim, [Edge-Stable Equimatchable Graphs, arXiv:1602.09127v1, Lemma 21および直後のHall条件の帰結](https://arxiv.org/pdf/1602.09127v1#page=12)、[Critical Equimatchable Graphs, Corollary 2.4](https://arxiv.org/pdf/2202.07929#page=3) に明記）によれば、連結二部グラフでは小さい側の全頂点が全極大マッチングで飽和することがequimatchableと同値。よって本項の片側飽和検査を含む手続きは、二部線グラフと認識された全残余に対し終端偶奇一様性の必要十分判定となる。両側飽和不能なら一様でない。空成分は自明。独立成分の一つで終端偶奇が異なれば他成分の極大選択を固定して全体の偶奇も異なる。否定結果は一様性の否定であり、SGや勝敗の否定ではない。元実験のコード変更・新たな実時間改善なし。

[証明・独立監査](../../experiments/bipartite-line-parity-20261230/README.md)
