---
id: K1382
title: PG(2,4) size-9 極大safe 3軌道の完全構造同定 (2直線+横断3点型 10,080・三角形 1,120・AG(2,3) 埋め込み 280) と minimal 2重ブロッキング12点の鏡像3型
kind: proposition
status: proved
topics: [blocking-sets, double-blocking, finite-geometry, pg24, mirror-duality, steiner-triple-system, ag23-embedding]
aliases: [PG(2,4) size-9 maximal safe orbit characterization, AG(2,3) subgeometries of PG(2,4), two-line transversal-triple double blocking]
relations:
- type: depends_on
  target: K1365
  note: 補集合双対 (t = q+1−s = 2 ⟺ s = 3)。size-9 極大safe と size-12 minimal 2重ブロッキングの鏡像。
- type: depends_on
  target: K1370
  note: t≥2 双対性の6盤スイープ・PG(2,4) s=3 census (9:11,480 / 12:11,480) が計数の前提。
- type: depends_on
  target: K1372
  note: PG(2,4) 極大safe/minDB 3軌道の出版値 (10,080/1,120/280・stab 6/54/216) と較正。
- type: extends
  target: K1380
  note: K1380 系3 (三角形族 = 1,120軌道) を含む PG(2,4) 3軌道の完全特徴付け。
    K1380 レジューム (a)「残り2軌道 (10,080/280) の構造同定」を解決。
- type: related
  target: K1375
  note: PG(2,5) では line_hist が完全不変量でなかった (同値対 15-2/15-3) のに対し
    PG(2,4) size-9 では hist が完全不変量 (3軌道すべて hist 相異なる)。
- type: related
  target: K1383
  note: 型III (AG(2,3) 埋め込み) の一般q掃引・計数公式・q ≢ 2 mod 3 予想。
    本項の280軌道は q=4 較正として使用された。
artifacts:
- path: research/experiments/pg24-size9-orbit-structure-20261128/README.md
  role: document
- path: research/experiments/pg24-size9-orbit-structure-20261128/out/verification.json
  role: data
- path: research/experiments/pg24-size9-orbit-structure-20261128/scripts/verify_pg24_structure.js
  role: solver
scope: PG(2,4) 有限全数 (2^21 全走査・C(21,9) 掃引・構成全列挙)。一般q への外挿なし。
evidence: 宣言 (0987787a・publish-then-execute・宣言前scratch開示) 後の fresh 機械検証
  (TS sandbox fresh実行 + 出版スクリプトの native Node 実行 exit 0 ALL-PASS の二重実行・
  core 全field一致・出版K1372計数との較正一致)。型III の
  「STS(9) ≅ AG(2,3)」部分は古典的分類への言及。候補の minimal 性は全数機械検証。
---

# PG(2,4) size-9 極大safe 3軌道の完全構造同定

## 主定理 (PG(2,4)・有限全数)

PG(2,4) の size-9 極大 safe (s=3) 集合は PGL(3,4) (60,480) 作用下ちょうど3軌道
(11,480 = 10,080 + 1,120 + 280) で、それぞれ次の明示構造をもつ:

1. **型I (10,080個・stab 6・hist {0:2, 1:3, 2:6, 3:10})**:
   S = P ∖ (ℓ1∪ℓ2∪E)。ℓ1≠ℓ2 は直線・v = ℓ1∩ℓ2・E は v を通る残り3直線を
   ちょうど1点ずつ刺す3点で E∩(ℓ1∪ℓ2) = ∅・E は非共線。
2. **型II (1,120個・stab 54・hist {0:3, 2:9, 3:9})**:
   三角形 (3本の非共点直線) の補集合 (K1380 系3)。
3. **型III (280個・stab 216・hist {1:9, 3:12})**:
   **AG(2,3) 埋め込み**。すなわち S の任意の2点を結ぶ直線は常に S 内にちょうど3点をもち
   (0/1/2/4-secant なし)、3-secant 12本が S の点対 C(9,2)=36 をちょうど1回覆い
   (STS(9))、各点はちょうど4本の3-secant に属する。

鏡像 (補集合双対・K1365): PG(2,4) の minimal 2重ブロッキング12点集合もちょうどこの3型の補集合で
T = ℓ1∪ℓ2∪E (10,080)・三角形3辺和 (1,120)・AG(2,3) 埋め込みの補集合 (280・hist {2:12, 4:9})。

## 証明の構成

- **列挙・較正**: 2^21 全走査で size-9 safe+極大は 11,480 個 (K1372 出版値と一致)。
  生成元BFSの軌道分解は 10,080/1,120/280・stab 6/54/216 (出版値と一致)。
- **型Iの計数 (二重計数)**: (ℓ1,ℓ2) は C(21,2)=210 通り・E は各直線4点 (v・ℓ1∪ℓ2 上を除く)
  から1点ずつなので 4³ = 64 通り、計 13,440 候補。E が共線なら T は三角形となり
  各三角形 (1,120 = C(21,3)−21·C(5,3)) はちょうど3回計上される (3辺の対どれを
  ℓ1,ℓ2 に選んでも残り3点が条件を満たす)。よって distinct T は
  13,440 − 2·1,120 = 11,200 = 10,080 (非三角形) + 1,120 (三角形)。
  構成の逆: T が全直線をちょうど2本含めば v = ℓ1∩ℓ2 を通る他の直線の T 点は v のみ
  なので、2重ブロッキング性は残り3点が v を通る残り3直線を各1点で刺すことを強制する
  (hist {5:2} は 12点 minDB の型Iで機械確認済み)。
  全 11,200 個の minimal 2重ブロッキング性 (各点除去でブロッキング崩壊) は全数機械検証。
- **型IIIの全数掃引**: C(21,9) = 293,930 個の9点集合すべてについて
  「3-secant が点対をちょうど1回覆う」を判定すると**ちょうど280個**が該当し、
  280軌道と集合として一致。各点ちょうど4本の3-secant・12 triple も 280 個全てで成立。
  2点を結ぶ直線の一意性より secant はすべて3-secant であることも従う。
  STS(9) の同型類は AG(2,3) 唯一 (古典)。
- **系**: PG(2,4) size-9 極大safe では line hist が軌道の完全不変量
  (3つの hist {0:2,1:3,2:6,3:10} / {0:3,2:9,3:9} / {1:9,3:12} は相異なる)。
  PG(2,5) (K1375/K1378) では hist 同値軌道対が存在したのと対照的で、
  (hist, 軌道) の単純さは q に対して単調ではない。

## AG(2,3) 埋め込みの補足

- 280 = 60,480/216 (stab 216 = |AGL(2,3)| 432 の指数2)。GF(4) は F3 を含まないため、
  この埋め込みは体の包含を経由しない (PG(2,4) 直線21本のうち12本で AG(2,3) の
  incidence が実現される)。
- 280 という計数は、STS(9) 埋め込みの個数として導かれた (全数掃引)。
  一般 q での AG(2,3) ⊂ PG(2,q) 埋め込み可能条件は本項では決定しなかったが、
  K1383 が q≤13 の全数掃引と「q ≢ 2 mod 3 ⟺ 存在」予想を与えた。

## 限界

- PG(2,4) のみの有限全数結果。PG(2,5) (13軌道・K1378/K1380) と違い PG(2,4) は
  3型で閉じているが、これは q=4 の特殊性 (21点の小ささ・三角形とBaer部分平面の関係) で、
  一般qへの構造外挿は主張しない。
- 型IIIの「STS(9) ≅ AG(2,3)」は古典的分類の引用であり、本項の新規証明ではない。
- 型I候補の minimal 性のうち t ∈ ℓi∖{v} の除去の場合分けは手証明を与えず機械検証で代用。
- 標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・
  全closure class は全時点 UNKNOWN・verdict 不消費。
