---
id: K3508
title: "fit正本とボディの完全一致 cand_y == bodyFor(y) (y=23..28)・6 fit項目のobserved→proved昇格（P1/P1b JSテキスト恒等・P6 Python↔JS AST恒等・10,060,946点 bad 0・改ざん電池8種検知）"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "fit-body promotion, cand_y == bodyFor(y) for y=23..28"
  - "complete functional identity between the published two-token fit正本 cand23.py (Python) / cand24..28.js (JavaScript) and the K3507 descr body bodyFor(y): y=24..28 by whitespace-normalized byte identity of the inT/inP rule blocks (20/20 pairs incl. B-child cross-copies) + helper identity (qOdd/odd/bk) + wrapper identity (P1b, the canonical 4-line wrapper); y=23 by cross-language normalized-AST structural identity (verify_cand23py_identity.js: qOdd/bk/inT/inP/wrapper ALL IDENTICAL, semantics-preserving transforms only, ONE guarded equivalence (d+3Y)//2 == (d+3Y)/2 fired exactly 2x under the textual %4 guard, 3 tamper self-tests detected); corroborated by 10,060,946 machine points bad 0 (P2 dense/merge/deep sweeps y=23..28 + P3 raw-engine end-to-end incl. the first live-engine y=23 merge-row box z=48..90 with 107,039 merge-row points) and a Python grid cross-check (verify_cand23py_grid.py: cand23.py 225,210 pts, cand20/cand22 proved-lineage legs 219,504+223,308 pts as dump-pipeline controls); fail-closed tamper battery P4 (5 tampers, 4 detected + 1 parity-shield inertness documented); combined with K3502 (H = bodyFor(y) for all y>=1, proved) this promotes K1258, K3487-fit, K3488, K3489, K3491, K3493 from observed to proved"
relations:
- type: depends_on
  target: K3502
  note: 全y>=1の2トークン閉形式H(R;(x,y);z)=bodyFor(y)(z,x,R)（proved・2026-12-27）。本項の恒等命題と合わせて初めてcand_y=Hが全称で出る
- type: depends_on
  target: K3507
  note: bodyFor/makeOdd/makeEven正本（descrFam=bodyFor全称・U1..U6監査196,569,239点 bad 0）。本項の比較対象かつ検証器のスライス源
- type: proves
  target: K1258
  note: y=23 fit正本cand23.py ≡ bodyFor(23)（P6 AST恒等+P5/P3/P2照合）→ K3502と併せ全称確定
- type: proves
  target: K3487
  note: y=24 fit正本cand24.js ≡ bodyFor(24)（P1/P1bテキスト恒等+P2/P3照合）→ 全称確定
- type: proves
  target: K3488
  note: y=25 fit正本cand25.js ≡ bodyFor(25) → 全称確定
- type: proves
  target: K3489
  note: y=26 fit正本cand26.js ≡ bodyFor(26) → 全称確定
- type: proves
  target: K3491
  note: y=27 fit正本cand27.js ≡ bodyFor(27) → 全称確定
- type: proves
  target: K3493
  note: y=28 fit正本cand28.js ≡ bodyFor(28) → 全称確定
- type: related
  target: K0832
  note: merge行の単一トークン閉形式。両実装のmerge枝は同一公式（P1/P6で機械照合）なので本項の恒等には新規依存しないが、系としてmerge命題も全称化
artifacts:
- path: research/experiments/vertical-fiber-fit-body-promotion-20261227/verify_fit_body_promotion.js
  role: verifier
  note: 主検証器（P1テキスト恒等20対+ヘルパー・P1b wrapper恒等・P2 dense/merge/deep掃引10,060,946点・P3生エンジンend-to-end・P4 fail-closed改ざん電池5種・P5 Python交差検査用dump生成・期待値固定厳密gate・node v22で全PASS）
- path: research/experiments/vertical-fiber-fit-body-promotion-20261227/verify_cand23py_identity.js
  role: verifier
  note: Python↔JS正規化AST恒等検証器（cand23.py vs makeOdd(23)・言語部分集合パーサ・意味保存変換のみ・ガード付きpin除算等価は発火2回厳密gate・改ざん3種検知・PASS）
- path: research/experiments/vertical-fiber-fit-body-promotion-20261227/verify_cand23py_grid.py
  role: verifier
  note: Python交差検査（cand23.py/cand20.py/cand22.pyをP5 dumpと同一gridで照合・y=20/22はdumpパイプラインの対照・y=23は225,210点 bad 0・PASS）
- path: research/experiments/vertical-fiber-fit-body-promotion-20261227/report.md
  role: proof
  note: 正本記録（命題・非循環性・P1..P6電池・パリティ遮蔽小補題・昇格の論理・スコープ注記）
- path: research/experiments/vertical-fiber-fit-body-promotion-20261227/output/audit.json
  role: data
  note: 主検証器の実測値正本（期待値固定・全bad 0・改ざん電池結果含む）
- path: research/experiments/vertical-fiber-fit-body-promotion-20261227/output/identity-cand23py.json
  role: data
  note: AST恒等検証器の結果正本（5対IDENTICAL・pin rule 2回・tamper 3種）
- path: research/log/2026-12-27-fit-body-promotion.md
  role: log
  note: 実行記録（選定・T3/zmax教訓・パリティ遮蔽の切分け・出版記録）
scope: >-
  2トークン残余ゲームH(R;(x,y);z)のy=23..28族について、出版fit正本（cand23.py・
  cand24.js..cand28.js）とK3507ボディbodyFor(y)が全入力で完全に同一の関数である
  という命題（proved・コードレベル恒等証明）。y=24..28は同一言語内の正規化テキスト
  恒等（inT/inPブロック20対・ヘルパー・wrapperまで全て）で全入力恒等が成立し、
  y=23は言語をまたぐ正規化AST構造恒等（意味保存変換のみ・ガード付き等価1種は
  発火回数2を厳密gate・改ざん自己試験3種検知）で成立する。補強として有限機械照合
  10,060,946点 bad 0（dense/merge/deep掃引+生エンジンend-to-end・y=23 merge行の
  生エンジンbox外証拠107,039点を含む）とPython交差検査（225,210点・対照219,504+
  223,308点）を付す。K3502（H=bodyFor(y)全称・proved）との推移によりcand_y=Hが
  y=23..28で全称確定し、K1258・K3487・K3488・K3489・K3491・K3493をobserved→proved
  昇格する。系として各族のmerge命題（x<=z-y-1→single_token）とtail命題
  （R>=x+z+y+1→(x+y) mod 2）も全称化される。標準11×11の空盤・二石rootは
  範囲外かつUNKNOWNのまま。3トークン以上・固定幅・q点版も範囲外。
evidence: >-
  電池 (node v22.23.5・決定的・期待値固定): (1) P1: cand24..28のinT_y/inP_yブロック
  （B子交差コピー8対を含む20対）はY→リテラル置換・空白正規化後にK3507検証器の
  makeOdd/makeEven内部ブロックとバイト一致・ヘルパー(qOdd/odd/bk)全ファイル一致。
  (2) P1b: cand_y wrapperはinT/inP改名後に正準4行wrapperとバイト一致（blocks+helpers+
  wrapperで全コード経路が恒等・恒等は全入力で完全）。(3) P2: cand_y vs bodyFor(y)の
  掃引 bad 0（dense z=0..80・x=y..y+60・R<=x+z+120 が1,057,374..1,082,079点/族・
  merge z=90..160・x=y..y+30が537,044..548,049点/族・2,201 merge行/族・deep sparse
  z∈{300,700,1500}が11,196..11,240点/族・計10,060,946点）。(4) P3: 生エンジン
  （K3507 verbatim・ZS=zmax+2でx==y合流のmemo aliasing回避）end-to-end・y=23 box1
  z=0..36（183,483点）とbox2 merge z=48..90（131,150点・うちmerge行107,039点・
  出版box外の新merge行生エンジン証拠）でengine vs cand23・engine vs bodyFor(23)
  両方bad 0・y=24..28小box（61,845..64,449点）両方bad 0。(5) P4: fail-closed
  改ざん電池（probe z<=60・x=y..y+40・負dのpin行はz>=y+|d|でしか到達不能なため
  zmax=60が必要）：T1 beyond pin検知760・T2 tail閾値検知380・T3 pin下限検知6
  （d=2-Y=-23行・初到達z=48）・T5 band下端検知799・T4 bandInt境界はbad 0=
  パリティ遮蔽（奇数YではbandInt照合サイトが全てx偶→境界点off=x+Yが偶条件を
  通過しない・probe gapではないことを切分け）。(6) P6: cand23.py vs makeOdd(23)
  の正規化AST恒等（qOdd/bk/inT/inP/wrapper全IDENTICAL・else平坦化はthen枝の
  return完備性を機械検証してから適用・ガード付き等価(d+3Y)//2≡(d+3Y)/2は
  %4ガード隣接を検証し発火2回・改ざん3種検知）。(7) Python交差検査: P5 dump
  （bodyFor値・y=20/22/23各146,483+73,021/149,221+74,087/150,590+74,620点）に
  対しcand20.py/cand22.py（proved系統・dumpパイプライン対照）・cand23.pyが全点
  一致。非循環性: K3502/K3507は生エンジンに対して証明済みでcand_yを一切参照せず、
  fit正本はbodyForより先に独立fittingで生成済み。check.py/build.py未実行（慣例開示）。
---

# fit正本とボディの完全一致 (cand_y == bodyFor(y), y=23..28)

## 命題（proved・コードレベル恒等）

2トークン族の出版fit正本cand23.py（Python・K1258）・cand24.js..cand28.js（JavaScript・
K3487/K3488/K3489/K3491/K3493）は、K3507の descr body bodyFor(y) と全入力で同一の関数である。

- y=24..28: inT_y/inP_yブロック（B子交差コピー含む20対）・ヘルパー・wrapperの全てが
  正規化テキスト恒等。同一言語内のバイト恒等なので恒等は全入力で自動的に完全。
- y=23: 言語をまたぐため正規化AST構造恒等で証明。変換は意味保存のみ（===→==・
  odd(E)→E%2==1・Math.floor(A/B)→A//B・連鎖比較→連言・三項演算子・&&/||平坦化・
  else平坦化はthen枝return完備機械検証後のみ・識別子改名8件）。唯一の等価規則
  (d+3Y)//2 ≡ (d+3Y)/2 は両ソースで%4ガードに隣接（被除数偶）し、発火回数2を厳密gate。

## 昇格の論理（非循環）

K3502（H = bodyFor(y)、全y>=1、proved）と本項の恒等の推移で cand_y = H がy=23..28で
全称確定する。K3502/K3507の証明は生エンジンに対するものでcand_yを一切参照せず、
fit正本はbodyForの存在より先に独立fittingで生成されているため循環はない。

## 補強電池（有限・独立実装）

P2掃引10,060,946点・P3生エンジンend-to-end（y=23 merge行box外107,039点を含む）・
P4 fail-closed改ざん電池（活性4種検知・T4パリティ遮蔽は慣性として文書化）・
Python交差検査225,210点+対照442,812点。すべて bad 0・期待値固定。

## 小補題（観察・T4切分け）

奇数YのbandInt上限 x+Y-1 → x+Y の変更はgrid上不活性: bandInt照合サイトはx偶の行のみで、
境界点off=x+Yは奇数Yで奇パリティになり偶条件(off%2==0)を通過しない。probe gapではなく
パリティ遮蔽（実装はどちらの境界でも同値）。

## スコープ外

11×11空盤・二石rootはUNKNOWN不変。verdicts不消費。adoption-pending scratch。
3トークン以上・固定幅・q点版は範囲外。check.py/build.py未実行（慣例開示）。
