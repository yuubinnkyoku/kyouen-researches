---
id: K1430
title: "PG(2,q) 6-arc計数定理 (#6-arcs=q²(q³−1)C(q+1,5)(q²−9q+21)/6)・q=8軌道分類 (conic 2,747,136 stab6 / hyperoval 4,120,704 stab4 / complete 2,060,352=3軌道×686,784 stab24≅S₄)・AG/PG全数census q≤9・奇数q円錐二分法のq=7成立・q=9反例 (PG不完全51,302,160 vs conic型12,383,280、非conic不完全38,918,880)"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- Lemma A: 5-arcの10割線の合併は10q−20点、拡張点はq²−9q+21=(q−4)+(q−5)²、非arc 2-secant交点は15点で相異
- Lemma B: 6-arcは6q−9直線と交わりq²−5q+10本を避ける
- Lemma C: #AG 6-caps = #PG 6-arcs × (q²−5q+10)/(q²+q+1)
- Theorem 1 [PROVEN]: #conics=q²(q³−1), #5-arcs=q²(q³−1)C(q+1,5), #6-arcs=q²(q³−1)C(q+1,5)(q²−9q+21)/6; q=5/7/8/9で直接全数と一致 (3,100/1,094,856/8,928,192/52,009,776)
- q=8分類 [PROVEN]: conic型2,747,136=|PGL(3,8)|/6 (1軌道 stab 6)、hyperoval型4,120,704 (1軌道 stab 4)、完全=2,060,352=3軌道×686,784 (setwise stab 24 ≅ S₄)。正則hyperovalの6点部分集合は一意の正則hyperovalにのみ含まれる
- PG census [EXHAUSTIVE]: q=7 完全625,632/不完全469,224、q=8 2,060,352/6,867,840、q=9 707,616/51,302,160
- AG census [EXHAUSTIVE]: q=7 460,992/271,656/189,336、q=8 4,158,336/959,616 (K1423/K1427/K1429と一致)、q=9 26,290,656/357,696/25,932,960
- 奇数q円錐二分法: q=7で全数二重実装で成立 (不完全469,224=conic型C(8,6)×16,758と厳密一致)、q=9で反例 (非conic不完全38,918,880; AG版19,673,280)。完全率は100%/57%/28%/1.4% (PG q=5/7/8/9) でq=7→9間に相転移、小フィールド現象
- AG q=7例外構造 [EXHAUSTIVE]: AG不完全189,336 = conic型197,568 − 8,232 (k=6円錐の全アフィン点=cap は完全)。NC_6(7)=263,424を回収
- 'q=9: NC_6(9)=20,030,976 (K1428ヒューリスティック76%が76.13%と確定)。PG(2,9)完全6-arc 707,616=|PGL(3,9)|/60、**全707,616個がPGL(3,9)単一軌道 (setwise安定化群60)** [PROVED: フレームincidences計算 (各フレームを含む完全6-arcはちょうど6個) + canon集合共役性 (F0を含む6個のcanon集合が完全一致)]。安定化群はA5に同型 (K1431・位数census {1:1,2:15,3:20,5:24}・点安定化群D5)'
relations:
- type: depends_on
  target: K1422
  note: PG(2,5) 全数3,100 (定理4・Secre q-arc⊂conic) を較正として回収・一致。
- type: extends
  target: K1427
  note: AG(2,7) census (460,992/271,656) とNC族をPGレベルに拡張し二分法をq=7で全数証明、AG例外構造 (189,336=197,568−8,232) を同定。NC_6(7)=263,424回収。
- type: extends
  target: K1429
  note: AG(2,8) census (4,158,336/959,616) からPGレベル3類と軌道分類を導出。DFS完全数2,060,352が軌道計算と独立に一致。
- type: related
  target: K1428
  note: AG(2,9) 3/4/5-cap計数とN_i=[23328,6480,29160]を完全一致で再現。q=9 NC率ヒューリスティック76%をNC_6(9)=20,030,976に確定。二分法の一般化はt=6で反例。
- type: verifies
  target: K1423
  note: AG(2,5) 6-cap 1,000 (完全1,000) を再現。
artifacts:
- path: research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/PROOF.md
  role: proof
  note: Lemma A/B/C・Theorem 1証明・census表・二分法検証/反例・宣言との全偏差・開発バグ開示
- path: research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/out/pg_census_dfs.json
  role: data
  note: PG(2,q) q=5/7/8/9 6-arc完全列挙census (総数・完全・不完全)
- path: research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/out/census_dfs.json
  role: data
  note: AG(2,q) q=5/7/8/9 census。q=9のfailedは事前登録予想 (二分法ベース) の反例記録
- path: research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/out/exp_pg6arc.json
  role: data
  note: Lemma A/B/C・Theorem 1・q=8軌道分類・hyperoval一意性の機械検証 (26 checks ALL_PASS)
- path: research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/out/verify_independent.json
  role: data
  note: 'Python独立実装: PG(2,5)/(2,7)再census・円錐k分布・q=9標本一貫・完全arc安定化群60 (7 checks ALL_PASS)'
- path: research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/out/pg9_single_orbit.json
  role: data
  note: PG(2,9)完全6-arc単一軌道証明の出力 (6 canon集合一致・stab60)
- path: research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/MANIFEST.json
  role: data
  note: 14ファイルsha256ピン・fetch-back byte-exact
scope: Theorem 1/Lemma A/B/C は全素体q≥4の全称。q=8軌道分類はq=8のみ。censusはq≤9の有限全数。二分法はq=5,7で有限全数成立・q=9で有限反例 (一般奇数qは未決定)。PG(2,9)完全arc単一軌道・安定化群60はPROVED (安定化群はA5・K1431)。q≥16は15(q+1)<q²+q+1より完全6-arc不存在のみ全称。
evidence: 'Node/Python二重独立実装 (PG(2,5)/(2,7)両実装で同一census)。較正: K1423/K1427/K1429公表値と全一致、K1428のq=9 3/4/5-cap・N_iと全一致、NC_6(7)回収。fresh_run ~50s byte再現・fetch-back 13/13 byte-exact・宣言からの算術誤り5件と反例1件を開示 (PROOF.md 10-11)。'
---

# PG(2,q) 6-arc計数定理・q=8軌道分類・q≤9全数census・奇数q二分法のq=7成立とq=9反例

## 主張

1. **Theorem 1 [PROVED・全q≥4]**: #6-arcs(PG(2,q)) = q²(q³−1)C(q+1,5)(q²−9q+21)/6。
   証明: 5点 (3点非共線) は円錐を一意に決定するので #5-arcs = #conics·C(q+1,5)、
   Lemma A (各5-arcの有効第6点 q²−9q+21) を6で割って数える。#conics=q²(q³−1) は
   非退化2次形式の全列挙で q=4/5/8/9 に機械検証。q=5/7/8/9 で直接DFS全数と一致。
2. **q=8 PG分類 [PROVED/EXHAUSTIVE]**: conic型 2,747,136 (1軌道, stab 6)、
   hyperoval型 4,120,704 (1軌道, stab 4)、完全 2,060,352 = 3軌道×686,784
   (stab 24 ≅ S₄)。正則hyperoval の6点部分集合は恰好一つの正則hyperovalに含まれる
   (6,867,840 incidences 全て相異)。
3. **二分法の確定 [COMPUTED]**: 「不完全6-arc ⟺ 円錐上」は q=5 (自明成立), q=7
   (完全数625,632・不完全469,224=conic型と厳密一致, 二重実装) で成立し、
   **q=9で反例** (不完全51,302,160 のうち非conic型38,918,880; AG版19,673,280)。
   15本の割線でq²+q+1点を被覆するのは q≤8 の小フィールド現象であり、
   完全率 (PG) は 100%→57%→23%→1.4% (q=5→9) と崩壊する。
4. **census [COMPUTED]**: AG(2,9) 6-cap 26,290,656 (完全357,696)、PG(2,9) 52,009,776
   (完全707,616=|PGL(3,9)|/60)。AG(2,9) conic型6-capは6,259,680 (k分布
   {8:29,160, 9:6,480, 10:23,328}円錐より厳密)、すべて不完全。NC_6(9)=20,030,976。
   PG(2,9)完全arcのsetwise安定化群は60 (サンプル5/5) [単一軌道はHEURISTIC]。

## 限界

- 二分法の一般奇数qでの成立範囲は未決定 (q=7成立・q=9反例のみ確定)。
- (K1431 で確定: 安定化群は A5 に同型。)
- q≥11 のcensusは実行不可 (Theorem 1の計数値のみ: q=11 913,438,680)。
- q≥16 では union bound 15(q+1)<q²+q+1 により完全6-arcは存在し得ない
  [PROVED・自明]、trichotomyは conic/hyperoval/不完全のみ。

## 宣言からの偏差 (開示済み)

hyperoval型 4,115,904→4,120,704、dedupe過剰4,800→0、q=8完全軌道 stab8単一→stab24×3、
AG(2,9) prose 3値の算術誤り、Theorem 3予想 (非conic完全) の反例。詳細は
PROOF.md §10-11。
