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
scope: 単点追加通常プレイの残余が単純二部グラフの線グラフで、各連結成分の少なくとも片側がマッチングで飽和可能な場合。
evidence: 閉近傍の共通部分からの星復元、マッチング被覆条件、増加路と終端偶奇帰納。実6367局面と全4608小二部グラフの有限照合。
---

禁止pairグラフGが単純二部Hの線グラフなら合法集合はHのマッチング。隣接u,vの閉近傍共通部分はHの共有端点の星に一致する（別端点を結ぶ辺は三角形となり二部性に反する）。各共通部分がクリーク、各G頂点の星所属数≤2を検査し、不足端点を新規葉で埋め、復元したHの重複辺なし・隣接関係一致・二部性を確認する。この認識は多項式。

連結成分H=(X,Y,E)でX飽和マッチングが存在するとする。x∈Xを未飽和とする極大マッチングの存在と、xを除外してN(x)の全頂点を被覆するマッチングの存在は同値。前者なら極大性によりN(x)全頂点が被覆済み。後者なら貪欲に延長してもxは永久に塞がれる。全xで後者が存在しない場合、全極大マッチングがXを飽和し終端サイズ|X|、SG=|X| mod2。存在するなら非最大極大マッチングに増加路を適用すると既被覆頂点を保つため極大のまま1辺増え、終端偶奇は不均一。後者のSGは未知。片側飽和不能も未知。成分ごとに認証してXORする。

K_n,nのn!個の極大マッチングを列挙せず多項式認証できる。凍結実終盤6367合法局面中、pairのみ5638、二部線グラフ4922、SG認証4166、根1/27、活性候補6以上20。全認証値が独立raw mexと一致。全512個の3×3二部グラフおよび4096個の3×4二部グラフで復元成功、認証200/1264は有限列挙の全極大等長個数と一致。片側飽和条件のない一般完全性・既存マッチング理論に対する新規性・実時間改善・11×11勝敗なし。

[証明・独立監査](../../experiments/bipartite-line-parity-20261230/README.md)
