---
id: K1974
title: "E2 master-validity統一判定定理: 分岐上の点(w,r)の4点円再構成が整数となるのは (P−Q)|(r+3w) [pos] / (p+q)|(r+3w) [neg] のときかつそのときに限る（K1946 L1の2条件「τ(r+3w)∈ℤ ∧ 偶奇」は単一線形条件に崩壊、偶奇条件が可除性を含む）。閉形式d2、rフリップは(r−3w)。系1: pos(2,1)はP−Q=1ゆえPell(10)全解が無条件master-valid、in-grid実現はちょうどk=0..5（44行完全記述、独立掃引確認）、k≥6はgrid外だが円は存在しmaster阻害は空集合。系2: neg(5,4)=分岐Cは三分法 u≡−w（mainのみ=S1鎖）/ u≡w（フリップのみ=S2鎖）/ 3|u,w（両側=族軌道）、neither不可能、76行=20+20+36、フリップ有効36/76、K1944の鎖spanと厳密一致、mod 3類はε軌道不変で3軌道=3類"
kind: proposition
status: proved
topics: [circle-4, branch-structure, master-equation, pell-equation, reconstruction, integrality, flip-dichotomy, census, trichotomy]
aliases: [unified master-validity criterion, single linear criterion, d2 closed form, pos(2,1) unconditional validity, branch C trichotomy, neither-side impossibility]
relations:
- type: extends
  target: K1946
  note: L1の再構成条件「τ(r+3w)∈ℤ ∧ (r−w−t)偶」を単一線形条件に統一。偶奇条件が可除性を含むこと（(p−q)|q(r+3w) ⟺ (p−q)|(r+3w)、gcd(q,p−q)=1）が証明の核。L4のフリップダイコトミーden(τ)|Bを(p±q)|(r∓3w)に明示化し、110分岐の全表とτアンカー4件（3/1・19/18・−6/47・−6/19）を機械照合
- type: corrects
  target: K1956
  note: 主張4「族k=5 pos像のmaster阻害」を否定（正誤はK1973）。pos(2,1)ではmaster阻害は存在し得ない（系1）。「k=5 pos像のmaster阻害の一般則化」という次課題に否定的・構成的に回答: 判定は常に単一線形条件
- type: related
  target: K1944
  note: 分岐Cの規約「w符号は3|(u+w)に選ぶ」は選択でなくmaster-validity条件そのものだった（系2）。鎖S1/S2/族の3軌道分解=mod 3三分法、span列8,302,11468,435482,16536848 / 14,530,20126,764258,29021678を機械再現
- type: related
  target: K1947
  note: census 668行・110分岐表で668/668検証（一意マッチ・D=0・span再計算・閉形式d2再現）。分岐表M:N列のpos(823021,1537)1桁誤りを検出（K1973）
- type: related
  target: K1957
  note: フリップ全有効19分岐（quartet Q=72対の分岐を多く含む）とPell(10)関連τ（分子27379・1039681等）の対応は次課題。neg(5,4)のフリップ有効36行=族行36はパートナー軌道構造と整合
artifacts:
- path: research/experiments/e2-master-validity-criterion-20261209/scripts/master_validity_criterion.js
  role: verifier
  note: S0-S7（ピン・分岐方程式・一意マッチ・統一判定668/668・pos(2,1)完全分類+独立掃引・K1956正誤コア・分岐C三分法+全掃引・110分岐フリップ表）。9211アサーション・TOTAL BAD 0・2回実行byte-identical・決定論的
- path: research/experiments/e2-master-validity-criterion-20261209/scripts/e2_w_census_span16m.log
  role: input
  note: K1947 census正本と同一bytes（sha256 ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57）
- path: research/experiments/e2-master-validity-criterion-20261209/scripts/branches_110.txt
  role: input
  note: K1947の110分岐表repo正本と同一bytes（sha256 e9935149）
- path: research/experiments/e2-master-validity-criterion-20261209/output/run1.log
  role: log
- path: research/experiments/e2-master-validity-criterion-20261209/output/run2.log
  role: log
- path: research/experiments/e2-master-validity-criterion-20261209/README.md
  role: derivation-record
---

# E2 master-validity統一判定定理（K1974）

## 記号

原始分岐 M:N = p²:q²（gcd(p,q)=1）。分岐方程式（ラベル形）:

- pos(p,q): (9pq+2(p−q)²)w² − pq·r² = −2(p−q)²
- neg(p,q): (9pq−2(p+q)²)w² − pq·r² = 2(p+q)²

（negは簡約(n,d)=((p−q)/g₀,(p+q)/g₀)で a w²−b r²=8d² と同値、g₀=gcd(p−q,p+q)∈{1,2}。pos/negともラベル対称。）

分岐上の点(w,r)に対し K1945 T6 より s = 2(w²+1)|p²−q²|/(pq)、分岐方程式から r²−9w² = ±2(p∓q)²(w²+1)/(pq)。ゆえに t := s/(r−3w) = s(r+3w)/(r²−9w²) は

- pos: t = (r+3w)(p+q)/(p−q)
- neg: t = −(r+3w)(p−q)/(p+q)

（K1946 L1の t = τ(r+3w)、τ = (p+q)/(p−q) [pos] / −(p−q)/(p+q) [neg] 既約分数）。

再構成（K1946 L1）: d1 = (r+w±t)/2、d2 = (r−w±t)/2（両符号が同時に有効か無効か。和2(r−w)は偶）。

## 定理（統一master-validity判定）

分岐上の整数点(w,r)の再構成が整数（4点円 (0,0),(1,d1),(2,d2),(3,r) が整数係数で存在）となるのは、

- **pos(p,q): (p−q) | (r+3w)** のとき、かつそのときに限る
- **neg(p,q): (p+q) | (r+3w)** のとき、かつそのときに限る

rフリップ(w,−r)側は同一定数で **(r−3w)**。K1946 L1の2条件（t∈ℤ ∧ r−w−t偶）はこの1条件に同値（偶奇条件が可除性を含む）。

**証明**（pos、D=p−q>0とする）: t∈ℤ ⟺ D | (r+3w)(p+q) ⟺ D/g₀ | (r+3w)。偶奇: r−w−t = [(r−w)D−(r+3w)(p+q)]/D = −2[qr+w(2p+q)]/D より r−w−t ∈ 2ℤ ⟺ D | qr+w(2p+q)。ここで qr+w(2p+q) = q(r+3w)+2w(p−q) ゆえ D | q(r+3w) ⟺ D | (r+3w)（gcd(q,D)=gcd(q,p)=1）。よって偶奇条件 ⟹ 可除条件であり、2条件の連言は D | (r+3w) に同値。∎（neg同様: S=p+q、r−w−t = 2[pr+w(p−2q)]/S、pr+w(p−2q) = p(r+3w)−2w(p+q) ゆえ S|(r+3w)。）

**閉形式**（再構成の明示式、機械検証668/668）:

- pos: d2 = [pr+w(p+2q)]/(p−q) または −[qr+w(2p+q)]/(p−q)、d1 = w+d2
- neg: d2 = [qr+w(q−2p)]/(p+q) または [pr+w(p−2q)]/(p+q)、d1 = w+d2

## 系1（pos(2,1)完全分類）

P−Q=1 ゆえ **Pell(10) r²−10w²=1 の全整数解が無条件でmaster-valid**（両d2符号・全符号組合せ・rフリップも; フリップもまたPell(10)解）。census（W=33,073,696・R=44,000,000）での実現は、独立|r|≤R全掃引により **ちょうどk=0..5**（k=5: (w,r)=(12484830,39480499)、k=6: w=474,094,764>W）。行数: k=0は4行（w=0）、k≥1は各8行、計44行 = 分岐表#ptsと集合一致。k=6..15はgrid外だが円は存在（D=0機械確認、80円）: **pos(2,1)にmaster阻害は存在しない。census不在は常にgrid除外で説明される**（K1956主張4の否定、K1973）。

## 系2（neg(5,4) = 分岐C三分法）

p+q=9、分岐上 r=3u、w²−10u²=9。判定 9|(r±3w) ⟺ 3|(u±w)。w²≡u² (mod 3)（分岐方程式）より u≡±w (mod 3) で、ちょうど三分:

1. **u≡−w ≢ 0 (mod 3)**: mainのみ有効 = 鎖S1 = (7,2)εⁿ（spans 8, 302, 11468, 435482, 16536848）
2. **u≡w ≢ 0 (mod 3)**: フリップのみ有効 = 鎖S2 = (7,−2)εⁿ（spans 14, 530, 20126, 764258, 29021678）
3. **3|u,w**: 両側有効 = 族軌道 (3,0)εⁿ（行36: n=0は4行、n=1..4は各8行）

**neither-sideは不可能**（紙証明+|w|≤W全掃引58点で機械確認）。mod 3類はε=19+6√10倍で不変（19≡1, 6≡0）なので3軌道=3類。in-grid正準解15（5/5/5）、行76 = 20+20+36 = 分岐表#ptsと集合一致、フリップ有効36行=族行36 = K1946の36/76。K1944の規約「w符号は3|(u+w)に選ぶ」は規約でなく本定理の判定条件そのもの。

## 機械検証（kit e2-master-validity-criterion-20261209）

9211アサーション ALL PASS、2回実行byte-identical。要点: 668行全てが統一判定・閉形式d2・span再計算を満たす（S2/S3）。pos(2,1)の44行とneg(5,4)の76行は構成との集合一致（S4/S6）。110分岐のフリップダイコトミー全表（S7）: 全有効19分岐・全無効89・混合2（neg(5,4) 36/76、pos(37,1) 8/12）。K1946アンカー5件+τアンカー4件一致。

## エピステミック状態

- 定理・系1・系2は紙証明つき全称命題（status: proven）。機械検証は補強（668行の有限検証+grid内完全掃引）。
- 「in-grid実現はちょうどk=0..5 / 正準15点」はgrid内完全列挙に基づく有限主張。
- census完全性（668点がbox内全て）はK1947借用。check.py/build.py未実行（repo checkoutなし・パソコン到達不可・慣例開示）。

## 次の課題

- フリップ全有効19分岐の構造特徴付け（quartet Q=72対の分岐が多い。τ分子がPell(10)のr値 27379・1039681 と一致する分岐がある）。判定条件 C|(r−3w) が分岐の軌道でいつ全成立するか（点の非原始性 47|w,r 等が一因）。
- 一般分岐での「neither-side」点（C∤(r+3w) ∧ C∤(r−3w)）の存在: census行は定義上main有効だが、分岐方程式の解で両側無効のものがあるか（分岐Cでは不可能、一般は未解決）。
- 統一判定の11×11への応用（枝刈り: master-validでない点の早期除外はcensus探索の高速化に直結）。
