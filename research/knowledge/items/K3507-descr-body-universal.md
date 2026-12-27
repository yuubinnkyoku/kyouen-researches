---
id: K3507
title: 記述子=ボディ全称 (descrFam(f)=bodyFor(f)、全f>=1・全行 d=-f..f+1) とK3502の完成
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "descr-body universal (2026-12-27): for EVERY f>=1 and EVERY row d in [-f, f+1] (diagonal d=-f, ladder -f+1<=d<=f, band d=f+1), all z>=0 with x=z+d>=1, all R>=0: descrFam(f, par(z), d, R-z, x) = bodyFor(f)(z,x,R). Hand proof by row-class x zp x par(f) branch comparison (T-set: T-ladder/pin/band; P-set: bk/extension k-th table, bandInt/tail with the parity chain x=z+f+1 auto-satisfying the body tail parity condition; pin-range lemma: the makeEven d-restrictions coincide with descrFam's op-range under the mod-4 congruence). Native machine audit 196,569,239 comparison points bad 0 (dense f=1..60, sparse f=1..100, raw-engine end-to-end f=2..10 both vs descrFam and vs bodyFor, pin-range f=1..200, sampled f up to 10000, descriptor-identity re-anchor y=2..16). f=1 rows re-prove K3505 A1 independently; f>=2 is the new content and closes K3502's last gap. Corollary U2 assembles the full induction (strong induction on s=x+y+z with R-induction; base y=1 by K3505 A2, step by K3503 thms 1-8 + conversions K3504/K3505/K3506/K3507 + definitional merge descriptor P_S) to give H(R;(x,y);z)=bodyFor(y)(z,x,R) for ALL y>=1, x>=y, z>=0, R>=0 - K3502 promoted from conjecture to theorem"
relations:
  - type: depends_on
    target: K3490
    note: ボディ定義 (makeOdd/makeEven/bodyFor) の正本
  - type: depends_on
    target: K3503
    note: descrFam定義・fit鎖恒等式 (定理1..8)・merge記述子P_S・D_y/E_yとdescrFamの一致
  - type: depends_on
    target: K3504
    note: 族0橋 (系U2の組立で使用)
  - type: depends_on
    target: K3505
    note: 族1橋・基底y=1 (系U2の組立で使用。定理Uはf=1行を独立に再証明)
  - type: depends_on
    target: K3506
    note: beyond行の全称 descrBeyondGen=body (系U2の組立で使用)
  - type: depends_on
    target: K0832
    note: 単一トークン閉形式 (基底y=1経由で組立に使用)
  - type: proves
    target: K3502
    note: 系U2によりK3502 (全y>=1 2トークン閉形式) を予想から定理へ昇格
artifacts:
  - path: research/experiments/vertical-fiber-descr-body-universal-20261227/report.md
    role: proof
    note: 手証明全文 (定理U・系U2の組立) の正本
  - path: research/experiments/vertical-fiber-descr-body-universal-20261227/verify_descr_body_universal.js
    role: verifier
    note: node検証器 (U1..U6、期待値固定、repo正本verbatimスライス、ネイティブ実行済みPASS)
  - path: research/experiments/vertical-fiber-descr-body-universal-20261227/output/audit.json
    role: data
    note: ネイティブ実行の実測値正本 (196,569,239照合点 bad 0)
  - path: research/log/2026-12-27-descr-body-universal.md
    role: log
    note: 発見・実行・出版の記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族における統一行記述子descrFamとYパラメトリック
  ボディbodyForの一致の全称証明。量化は全f>=1・全行d∈[-f,f+1] (対角・ラダー・band)・
  全z>=0 (x=z+d>=1)・全R>=0。beyond行 (d>=f+2) はK3506、族0の2行はK3504、merge行は
  定義的P_Sで既に閉じており、本項目が最後の変換ギャップ (f>=2・d∈[-f,f+1]) を閉じる。
  系U2は全y>=1・全x>=y・全z>=0・全R>=0でH(R;(x,y);z)=bodyFor(y)(z,x,R)を組み立てる
  (K3502の完成)。標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  手証明 (全称): (1) R=0は両側0 (R'=0補題)。値2集合: T-ladder=ボディladder (パリティ換算)、
  pinは合同 (d≡f/f+2 mod 4) と範囲 (op∈[f+1,2f] ⟺ d∈[-f+2,f]) が (F3)(F4) で両ボディ
  と一致 (makeEvenのd制限はf偶では合同条件により実効的に同じ範囲になる)、対角行の
  capはpar(f+zp)で両ボディの対角枝と一致、band行のT帯は同一式。(2) 値1集合: 対角行は
  zp=1のみで kD/thD が両ボディの対角P枝と一致 (f奇: (f-1)/2, f / f偶: f/2, f+1)、
  ラダー行は (zp, par(f), par(d), m mod 4) のk/th表で全8変体が一致 (拡張フラグと
  ボディのd偶奇枝選択が対応、floor((m±1)/4) の合同式の一致を確認)、band行は
  bk(off,f)∪bandInt∪tailで、tailのx偶奇条件はパリティ連鎖 x=z+f+1 (zp=0) で自動充足、
  makeEven band の上限 x+f は x+f奇 により実効的に x+f-1。機械監査 (ネイティブ node
  v22.23.5、決定性、手証明と独立の実装・repo正本verbatim): U1密掃引 f=1..60 全行
  5,054,420点、U2疎広域 f=1..100 全行 33,601,530点、U3生エンジンend-to-end f=2..10
  全行 (x>=f) 103,323点 (descrFam・bodyForの両方と照合)、U4 pin範囲補題 f=1..200
  両zp 400ケース、U5大f標本 f∈{100,200,500,1000,2000,5000,10000} 157,640,721点、
  U6記述子恒等式再錠 y=2..16 169,245点、すべて bad 0 (計196,569,239照合点)。
---

# 記述子=ボディ全称とK3502の完成 (proved)

## 主張

**定理U.** すべての f>=1、d∈[-f, f+1]、z>=0 (x=z+d>=1)、R>=0 において
descrFam(f, par(z), d, R-z, x) = bodyFor(f)(z, x, R)。

**系U2 (K3502).** すべての y>=1, x>=y, z>=0, R>=0 において
H(R;(x,y);z) = bodyFor(y)(z, x, R)。

## 証明の骨子

- 定理U: 行種別 (対角・ラダー・band) × zp × f偶奇の場合分けで、descrFamの
  値2集合 (T-ladder・pin・対角cap・band帯) とボディinT、値1集合 (bk・拡張k/th・
  bandInt・tail) とボディinPをそれぞれ照合。pinの範囲補題 (F4) とband行の
  パリティ連鎖 (F5) が非自明な観察。正本は
  [実験報告](../../experiments/vertical-fiber-descr-body-universal-20261227/report.md)。
- 系U2: s=x+y+z強帰納 + R帰納。子はすべてs-1に落ち、子のボディ値=子の記述子値
  (定理U・K3506・定義的P_S・K3504/K3505) をK3503定理1..8の記述子レベル恒等式に
  接続し、親のdescrFamを定理UでbodyForに戻す。基底y=1はK3505系A2。

## 意義

- K3502 (全y>=1 2トークン閉形式) の最後の未証明変換 (f>=2のdescrFam=body) を
  閉じ、予想を定理に昇格させた。2トークン残余ゲーム族が全y>=1で閉形式解決。
- 従来の有限確認 (ラダー f<=40・band f<=15) をf=10000標本まで拡張し、
  生エンジンとのend-to-end照合 (f=2..10) も追加した。
- descrFamの行規則が両ボディの行規則の「統一記法」であることが全称で確定し、
  K3503の記述子レベル証明全体が実ボディ値の証明に昇格した。

## 限界

- 系U2の量化は残余ゲーム族H(R;(x,y);z)に限る。標準11×11の空盤・二石rootの
  値は本結果からは従わずUNKNOWNのまま。verdicts不消費・adoption-pending。
- y<=20の全称機体 (K1249) とボディの記号一致は別課題 (本結果によりy>=1で
  ボディ=真理が出たので、有限照合課題に格下げ)。
- generated/とREADME.mdの再生成・check.py/build.pyは未実行 (慣例開示)。
