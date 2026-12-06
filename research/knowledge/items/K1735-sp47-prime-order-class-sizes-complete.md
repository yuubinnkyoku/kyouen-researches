---
id: K1735
title: "Sp(4,7) の素数位数元の共役類を類 BFS で確定し、位数ごとの完全な類表を得た: 位数 3 が 2 類（各 137200）、位数 5 が 1 類（5531904）、位数 7 が 6 類（1200, 1200, 67200, 50400, 2822400, 2822400）。位数 7 の 6 類の総和が 7^8-1 = 5764800 に一致することで類表の完全性が証明される（q=3 の全 51840 元列挙で |G^uni| = q^8 を較正済み）。K1734 のインスタンス 12 個は 9 類に落ち、位数 7 の 9 個は 6 類（p7_03=q7_211a、p7_04=q7_22b、p7_05=q7_4b）で、同サイズだが非同値な対（q7_211b vs p7_03、q7_4a vs p7_05）も確定した"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- Sp(4,7) has 2 classes of elements of order 3, each of size 137200
- Sp(4,7) has 1 class of elements of order 5, of size 5531904
- Sp(4,7) has 6 classes of elements of order 7, of sizes 1200 1200 67200 50400 2822400 2822400
- the six order-7 classes exhaust all 7^8 - 1 = 5764800 order-7 elements
- "|G^uni| = q^8 for Sp(4,q), calibrated at q=3 by enumerating all 51840 elements"
- the transvection conjugacy-class BFS gives the full Sp-class, not a subgroup orbit
- K1734's twelve instances realise nine conjugacy classes, not twelve
relations:
- type: verifies
  target: K1734
  note: "K1734 は相似類の完全列挙から位数 3 が 2 類・5 が 1 類・7 が 6 類と述べたが、類の大きさも完全性も検査していなかった。本項は transvection 全体を生成系とする共役類 BFS で各類の大きさを確定し、位数 7 の 6 類の総和が 7^8-1 に一致することを示して完全性を証明する。K1734 の個数（2,1,6）は正しく、私が途中で疑った Wall の分割則（全パートが偶数のときのみ 2 類）は (2,1,1) 型にも分裂があるため誤用だった。位数 7 の 6 類のうち 3 類は K1736 により証明で排除される"
- type: related
  target: K1731
  note: "K1731 は位数 3 で全 collineation 群が 51840 であることを扱った。本項の |Sp(4,7)| = 2^9·3^2·5^2·7^4 = 276595200 と、位数 5 の類について n_5 = 230496 ≡ 1 (mod 5) が成り立つことは同じ数え上げの整合性を与える。位数 5 の部分群の個数は 1382976/6 = 230496 で Sylow の定理と一致する"
- type: related
  target: K1714
  note: "K1714 は非中心的対合が m ∈ {0,8} を強制することを示して偶位数の安定化群を閉じた。本項は残る奇位数の類を大きさまで確定し、K1736 と合わせて 9 類のうち 5 類を排除する。ただし位数 5 の類（5531904 元）は K1736 の補題が空になる（固定点 0・固定直線 0）ので、なお計算に残る"
artifacts:
- path: research/experiments/w37-trivial-stabiliser-20261206/calibrate_unipotent.py
  role: verifier
  note: "q=3 で symplectic 基底を全列挙して |Sp(4,3)| = 51840 元を構成し（重複なしを assert）、位数スペクトル {1:1,2:91,3:800,4:1620,5:5184,6:8000,8:6480,9:5760,10:5184,12:12960,18:5760} を数える。位数 1,3,9 の和が 6561 = 3^8 であることを確認し、Steinberg の |G^uni| = q^{dim G - rank G} = q^8 を q=7 で使う前にかいりびょうする。初版は基底の対を (e1,f1) と取り違えて位数 26,80 という不可能な値を出したが、不可能値の assert で検出して修正した"
- path: research/experiments/w37-trivial-stabiliser-20261206/classes7.c
  role: solver
  note: "400 個の transvection t_u(x) = x + <x,u>u を生成系とした共役類 BFS。transvection は Sp(4,q) を生成するので subgroup orbit ではなく真の Sp 類が返る。各生成元について B(gx,gy)=B(x,y) を 10 個の基底対で assert し、minv で逆元を作る。行列は 0..6 の 16 成分を 3 bit ずつ詰めた 48 bit key とし、open addressing の hash に class id も持たせて、後の代表元が先行する類に共役かを判定する"
- path: research/experiments/w37-trivial-stabiliser-20261206/run_classes7.py
  role: source
  note: "K1734 の classes.json と extra_classes.json から代表元を読み、位数順に並べて classes7.exe に渡すドライバ。--stride 20（20 個の transvection）と --stride 1（400 個）が p3_00 で同じ 137200 を返すことを確認してから全 12 代表元を stride 20 で回した"
- path: research/experiments/w37-trivial-stabiliser-20261206/assemble.py
  role: source
  note: "BFS の出力、特性多項式の (g-1)^k の階数から出した Jordan 型、K1734 の軌道プロファイルと m=3 判定を 1 枚の表にまとめ、位数 7 の総和が 7^8-1 に一致することを assert する。(g-1) の核の次元から固定点の個数も出すが、これは巾零元にのみ正しい（半単純元では固有空間の和が固定点になる）ので、半単純な位数 3 には fixed_shapes.py の直接計算を使う"
- path: research/experiments/w37-trivial-stabiliser-20261206/output/classes7_stride20.txt
  role: data
  note: "12 代表元の BFS 生出力。9 類（位数 3 が 2、5 が 1、7 が 6）と各サイズ、および p7_03=q7_211a・p7_04=q7_22b・p7_05=q7_4b の 3 組の共役判定"
- path: research/experiments/w37-trivial-stabiliser-20261206/output/class_table.json
  role: data
  note: "代表元ごとの類 id・Jordan 型・類サイズ・m=3 点側 DFS の完走フラグ・ILP の infeasible フラグを並べた表と、位数ごとの類数・元数の checks"
---

## 命題

`G = Sp(4,7)`、`|G| = 2^9 · 3^2 · 5^2 · 7^4 = 276595200`。素数位数の元の共役類は次の表で尽くされる。

| 位数 | 類数 | 各類の大きさ | 元の総数 |
|---|---|---|---|
| 3 | 2 | 137200, 137200 | 274400 |
| 5 | 1 | 5531904 | 5531904 |
| 7 | 6 | 1200, 1200, 67200, 50400, 2822400, 2822400 | 5764800 |

## 完全性の証明

位数 7 の元の総数は `7^8 - 1 = 5764800` である。理由: `7` は `q` 自身なので位数 7 の元はちょうど非自明な巾零元であり、Steinberg の定理から Sp(4,q) の巾零元の総数は `q^{dim G - rank G} = q^{10-2} = q^8`。`q = 3` では全 51840 元を列挙して位数 1,3,9 の元が 6561 = `3^8` 個あることを直接確認した（`calibrate_unipotent.py`）。

BFS が返す類は互いに素である（hash に既出の key を入れないため）。したがって 6 類の大きさの和が `7^8 - 1` に一致することは、**位数 7 の元がこれら 6 類で尽くされる**ことを意味する。7 類目の存在は和を超えてしまうので不可能である。これが K1734 が主張だけして検査していなかった完全性の証明にあたる。

位数 3・5 については同種の「総数との一致」による完全性証明は使っていない。位数 3 は相似類の完全列挙（K1734）が、位数 5 も同様に既約な四次多項式 `Φ_5` が F_7 上既約（`ord_5(7) = 4`）であることからの 1 類で、類の分裂がないことは半単純類が GL 類と一致することによる。位数 5 については `n_5 = 230496 ≡ 1 (mod 5)` という Sylow の整合性も確認した。

## K1734 のインスタンスとの対応

12 個のインスタンスは 9 類に落ちる。位数 7 の 9 個は 6 類で、3 組が重複していた。

- `p7_03 = q7_211a`（類 4、大きさ 1200、(2,1,1) 型）
- `p7_04 = q7_22b`（類 5、67200、(2,2) 型）
- `p7_05 = q7_4b`（類 6、2822400、(4) 型）

一方、**大きさが等しいのに非同値**な対も確定した。`q7_211b`（類 7、1200）は `p7_03`（類 4、1200）と共役でなく、`q7_4a`（類 9、2822400）は `p7_05`（類 6、2822400）と共役でない。BFS は 400 個の transvection 全体を生成系にしているので、これは部分群軌道ではなく真の Sp 類の判定である。`--stride 20` でも `p3_00` の類サイズが 400 個の場合と一致することを確認してから全数を回した。

## 限界

- 類の大きさは `|G|/|C_G(g)|` を暗黙に使っているが、中央化群の位数を独立に計算してはいない。完全性は「和が総数に一致する」ことのみで担保している。
- 位数 3・5 の完全性は相似類の列挙と半単純類の非分裂に依存しており、位数 7 のような元数の一致による証明ではない。
- 本項は存在・分類の話で、3-ovoid の存在には何も言わない。類ごとの排除は K1736。
