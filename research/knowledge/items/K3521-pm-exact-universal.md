---
id: K3521
title: "PM-EXACT-UNIVERSAL: PM-EXACT-IF-1 全称証明の完成 (残るケース s偶・1ちょうど1個・|X|>=3 をB子対称引数で閉鎖)・K3520 §8.5(2)/§8.6 帰着の ERRATUM (mex{1,1⊕x} は決して1を取らない)・min=1 far-2個数規則 (K=0) の全称証明・has-1族の z>=s 行の完全決定"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "PM-EXACT-UNIVERSAL (2026-12-27 0745z, PROVED universal by assembly of published pieces): for EVERY multiset X with 1 in X and |X|>=2, s=sum(X), the pre-merge row z=s equals PM(s,.) EVERYWHERE. Proof: near [0,M(s)] by K3519 PM-NEAR (proved); far by K3520 Theorem FE (proved), which reduces to rho-avoidance (s odd: rho(u)!=0 for u>=s; s even: rho(u)!=1 for u>=s+1); the avoidance is automatic because the B-child of rho(u) (remove a 1; exists unconditionally since 1 in X) is the merge value c_s(u-1)=v(s-1,s,u-1) (MERGE-GENERAL K3519 Cor 3 / K0832 for |X\\\\{1}|=1), which by C-PM equals EXACTLY the forbidden value in the far: s odd -> c_s(u-1)=0 for u-1>=s-1 (exception point u-1=s included), s even -> c_s(u-1)=1 for u-1>=s (no exception exists). This is the exact mirror of K3520 Theorem OE's proof (which used B-child=0 for odd s); the A-children, the C-child, Lemma HR and sigma are NOT needed. CLOSES the last open class of PM-EXACT-IF-1 (s even, exactly one 1, |X|>=3) that K3520 left open. ERRATUM (K3520 report 8.5(1) last line / 8.5(2) / 8.6): the reduction 'rho(u)=1 <=> sigma(u-1)=1 (mex{1,1 XOR x}=1 <=> x=1)' is WRONG - mex(S)=1 requires 0 in S AND 1 not in S, but 1 is always in the child set {1, 1 XOR sigma(u-1)}, so rho(u)=1 NEVER happens (correct: rho(u)=2 <=> sigma(u-1)=1, else 0). The far condition was therefore already established by K3520's own 8.5(1) (A-child=1 via OE on the sum-(s-1) pre-merge row, B-child=c_s=1), EVEN-EXACT's step (3) sigma analysis was unnecessary (harmless), and the remaining case closes by the same 8.5(1) argument applied verbatim to ones=1 families (X_{x-1} is has-1 for any x>=2). K3520's theorems OE/FE/C-PM/HR and all its machine batteries (U13 far-avoidance 0 violations, U14 uniform formula) are UNAFFECTED and were always consistent with this conclusion; only the reduction prose was flawed (batteries verified the conjuncts, not the reduction). CONSEQUENCES: (1) PM-EXACT-IF-1 is COMPLETELY proved (odd sums: K3520 OE; even sums: this item; two-token: K3512, subsumed); (2) the far-2 count rule K=floor((min+s%2-1)/2)) min=1 slice (K=0, no far-2s) is proved UNIVERSALLY (K3511's m=1 special example); (3) has-1 fibers are now FULLY determined for all z>=s: row s = PM(s,.), rows z>=s+1 = v(s,z,.) (MERGE-GENERAL), rows z<=s-1 have the universal [0,z+1] window (K3519) with family-dependent far (band structure, open); (4) K3514's conditional PM-EXACT reduction (premised on the BAND-M1 row-(s-1) collapse conjecture) is superseded by this unconditional proof. OBSERVATION (unproved, data): sigma(v)!=1 for v>=s (s even) is equivalent to rho(u)=0 uniformly for u>=s+1 (via the uniform formula), verified 15,087 pts 0 violations s even 4..18 complete; it reduces exactly to tau=(row s-3) avoiding 1 in the far (tau(R)=1 occurs 0 times for R>=s, census {0:670,2:55}, s=6..14 remaining class complete) and lies in the K3515/K3516 band-edge territory (BAND-M1 K3514 would collapse sigma to the proved two-token row lad1_1). Machine: ~213k pts bad 0 (P0a 7,281 / P0b 3,224 / P0c C-PM 6,726 incl. 29 exception points / P1 B-child premise 44,800+25,268 / P2 mex fact / P3 row s = PM complete 44,800 over ALL has-1 s=3..18 + s=19,20 spots / P4 far avoidance 25,268 / P5 uniform formula 14,390 / P6 observation 15,087 / P7 remaining-class end-to-end chain 5,920 over 159 families), tamper T1-T5 all detected (5,869 / 19 / 10,197 / 3,366 / 3,367 violations, fail-closed), independent Python cross 6,521 pts bad 0, deterministic byte-identical audit"
relations:
- type: depends_on
  target: K3519
  note: 系2 (PM-NEAR 全称・近傍条件) と系3 (MERGE-GENERAL 全称・B子の値 c_s の根拠) を使用。定理Uは経由しない (B子引数はA子/C子に依存しない)
- type: depends_on
  target: K3520
  note: 定理FE (遠方回避条件への還元・proved) と補題C-PM (c_s–PM恒等式・s偶は全点一致・s奇は1点例外・proved) を使用。定理OE (s奇) は本項目のs奇ケースそのもの
- type: depends_on
  target: K3511
  note: 定理R (ROW-RECURSION・前提merge at s-1はK3519系3で無条件化済み) を定理FEの軸として使用
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v (proved)。B子の値 c_s=v(s-1,s,·) の正体 (|X\\{1}|=1の場合は直接)
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。P3/P4走査の完全性 (R<=2s+n-2・tailはs%2=PM遠方値)
- type: proves
  target: K3510
  note: K3510内予想PM-EXACT-IF-1が全称で完結 (s奇はK3520 OE・s偶は本項目・2トークンK3512は包含)。far-2二分法のmin=1側 (far-2なし) も全称provedに
- type: related
  target: K3511
  note: far-2個数規則K=floor((min+s%2-1)/2)のmin=1スライス (K=0) が全称proved。min>=2スライスは引き続き予想
- type: related
  target: K3512
  note: 2トークン族のPM-EXACT-IF-1 (無条件proved) は本項目の|X|=2特殊例として包含
- type: corrects
  target: K3520
  note: K3520 report §8.5(1)末尾・§8.5(2)・§8.6の帰着「rho(u)=1 ⟺ sigma(u-1)=1」はmex計算の検査漏り (1∉Sが必要だが1∈Sが常に成立) で誤り。遠方条件は自動・残るケースは閉鎖。定理OE/FE/C-PM/HRと全電池は無影響
- type: related
  target: K3514
  note: K3514の条件付きPM-EXACT帰着 (BAND-M1行s-1崩壊+MERGE-GENERALを条件とする) は本項目の無条件証明で不要になった。BAND-M1自体は予想のまま (次課題sigma=lad1_1の鍵)
- type: related
  target: K3515
  note: 観測 (sigma avoid-1 ⟺ tau遠方1回避) のtau=行s-3はK3515のband-edge構造の領域。本項目はPM-EXACTにはtauを経由しないが次課題の接続点
- type: related
  target: K3516
  note: 同上 (band-edge START規則・3オプション分解がtau遠方構造の正体)。U1-type普遍性との統合がsigma avoid-1全称証明の路
artifacts:
- path: research/experiments/pm-exact-universal-0745z-20261227/report.md
  role: proof
  note: 正本記録 (定理PX組立証明・補題B・ERRATUM分析・電池・観測・限界)
- path: research/experiments/pm-exact-universal-0745z-20261227/verify.js
  role: verifier
  note: 主検証器 (P0-P7・T1-T5・fail-closed・決定的)。約21.3万点 bad 0
- path: research/experiments/pm-exact-universal-0745z-20261227/xcheck.py
  role: verifier
  note: 独立Python実装 (別コード経路)。6,521点 bad 0
- path: research/experiments/pm-exact-universal-0745z-20261227/output/audit.json
  role: data
  note: verify.js実測値正本 (ALL-PASS・2回実行byte-identical・sha256 48e58460...)
- path: research/experiments/pm-exact-universal-0745z-20261227/output/xcheck.txt
  role: data
  note: Python交差検証正本 (6,521点 bad 0)
- path: research/experiments/pm-exact-universal-0745z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (出版キットとsha256一致 865b2f71...)
- path: research/experiments/pm-exact-universal-0745z-20261227/vtoken.js
  role: verifier
  note: K0832閉形式vの転写 (出版キットとsha256一致 0be18a3d...)
- path: research/experiments/pm-exact-universal-0745z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルsha256正本
- path: research/log/2026-12-27-pm-exact-universal.md
  role: log
  note: 実行記録 (発見経緯・ERRATUM発見プロセス・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)のhas-1族 (1∈X, |X|>=2) のpre-merge行 (行s) の完全決定:
  (1) 定理PX (PM-EXACT-UNIVERSAL・全称・手証明): すべてのhas-1 Xで行s=PM(s,·)が
  全域成立。近傍はK3519 PM-NEAR・遠方はK3520定理FEの回避条件に帰着し、
  B子 (=merge値c_s) が遠方でちょうど禁止値 (s奇:0・s偶:1) を取るため回避条件が
  自動成立 (補題B・C-PM)。A子・C子・HR・sigma不要。(2) K3520 §8.5(2)/§8.6の
  帰着ERRATUM (mex{1,1⊕x}は決して1を取らない・遠方条件は自動)。(3) 帰結:
  PM-EXACT-IF-1全称完結・min=1 far-2個数規則 (K=0) 全称proved・has-1族のz>=s行の
  完全決定 (行s=PM・z>=s+1=v(s,z,·))。(4) 機械検証 (約21.3万点+独立Python
  0.65万点・改ざんT1-T5・決定的)。(5) 観測 (未証明): sigma avoid-1 ⟺ rho遠方一様0
  ⟺ tau (行s-3) 遠方1回避 (band-edge領域・次課題)。標準11×11の空盤・二石rootは
  範囲外かつUNKNOWNのまま。
evidence: >-
  手証明: 定理PX (近傍=K3519系2 PM-NEAR・遠方=K3520定理FEの回避条件+
  補題B「B子=c_sが遠方で禁止値と一致 (C-PM両パリティ・s奇は例外点込み)」で
  mexが禁止値を回避・A子/C子に依存しない)。s奇ケースはK3520定理OEと同一引数。
  電池 (node・決定的・fail-closed・2回実行byte-identical): P0a H vs Hraw 7,281点。
  P0b vtoken cross 3,224点。P0c C-PM恒等式 s=2..60 6,726点 (例外点29点検査込み)。
  P1 B子前提: has-1全1,230族 (s=3..18完全+s=19,20スポット) のB子行完全一致
  H(t;X\\{1};s)=c_s(t) 44,800点 + 遠方禁止値供給 25,268点 bad 0。
  P2 mex事実 (ERRATUM核)。P3 定理PX結論: 行s=PM完全 44,800点 bad 0
  (全has-1 s=3..18+s=19,20スポット・U10/U11/U12を証明済み定理の検証として包含)。
  P4 遠方回避直接検証 25,268点。P5 一様式 (s偶) 14,390点。P6 観測
  sigma(v)≠1 (v>=s) 15,087点違反0 + センサス (rho遠方{0:14,390}・sigma{0:15,078,2:9})。
  P7 残るクラス (159族) の前提+結論の点対鎖 5,920点 bad 0。TAMPL T1-T5
  (遠方条件偶奇入替5,869違反・C-PM無例外主張19・PM境界誤り10,197・B子全1除去
  3,366・一様式tau入替3,367) 全検知。独立Python実装: 6,521点 bad 0
  (A1残るクラス行s=PM・A2 B子=c_s遠方・A3遠方回避・A4 C-PM)。
  決定性: audit.json 2回実行byte-identical
  (sha256 48e58460b6d4ff189af2d92dbbd709a00da8279c63c94a9192e0700ea53689e1)。
  check.py/build.py 未実行 (慣例開示)。
---

# PM-EXACT-UNIVERSAL: PM-EXACT-IF-1 全称証明の完成 (K3521)

## 命題 (全称・手証明・proved)

**定理PX.** 1 ∈ X・|X| >= 2 なるすべてのマルチセット X (s=sum(X)) について
行 z=s は PM(s,·) と全域で一致する。

**補題B (B子の遠方値).** rho(u)=H(u;X;s-1) の B子は H(u-1; X\\{1}; s) = c_s(u-1)
(merge 行・MERGE-GENERAL/K0832・z非依存) であり、
s 奇 (u>=s): c_s(u-1)=0 (例外点 u-1=s 込み)・s 偶 (u>=s+1): c_s(u-1)=1 (C-PM)。

## 証明の構造

近傍域 [0,M(s)] は K3519 系2 (PM-NEAR 全称)。遠方域は K3520 定理FE (proved) により
rho の回避条件 (s奇: rho(u)≠0, u>=s / s偶: rho(u)≠1, u>=s+1) に帰着する。
B手は 1∈X で常に存在し、その値 c_s(u-1) は遠方でちょうど禁止値に一致する
(補題B・C-PM)。ゆえに禁止値は常に子の値集合に含まれ、mex は禁止値を回避する。
A子・C子・補題HR・sigma は一切不要。s 奇の場合は K3520 定理OE の証明と同一引数
(B子=0が0を供給)、s 偶の場合がその鏡像 (B子=1が1を供給)。

## ERRATUM (K3520 §8.5(2)/§8.6)

「rho(u)=1 ⟺ sigma(u-1)=1 (mex{1,1⊕x}=1 ⟺ x=1)」は誤り: mex(S)=1 には
0∈S かつ **1∉S** が必要だが 1∈S が常に成立するため rho(u)=1 は不可能
(正しくは rho(u)=2 ⟺ sigma(u-1)=1・他は0)。よって K3520 §8.5(1) の時点で
遠方条件は自動成立しており、EVEN-EXACT の §8.5(3) は不要・残るケース (§8.6) は
§8.5(1) と同じ引数の ones=1 適用で閉じる。定理OE/FE/C-PM/HR と全機械電池
(U13/U14 は最初から本結論と整合) は無影響。

## 帰結

1. **PM-EXACT-IF-1 全称完結** (s奇: K3520 OE・s偶: 本項目・2トークン: K3512包含)。
2. **min=1 far-2 個数規則 (K=0) 全称 proved** (K3511 の m=1 スライス)。
3. **has-1 族の z>=s 行の完全決定**: 行 s = PM(s,·)・z>=s+1 は v(s,z,·)
   (MERGE-GENERAL)。z<=s-1 は普遍窓 [0,z+1] (K3519) の外は族依存 (band構造・未解決)。
4. K3514 の条件付き PM-EXACT 帰着は無条件証明で不要に。

## 観測 (未証明・次課題)

sigma(v)≠1 (v>=s, s偶) ⟺ rho(u)=0 一様 (u>=s+1) ⟺ tau=(行s-3) の遠方 1 回避。
15,087点違反0 (s偶4..18完全)・tau(R)=1 は R>=s で 0 回 (s=6..14 残るクラス完全)。
band-edge (K3515/K3516)・BAND-M1 (K3514) との統合が次の接続点
(BAND-M1 が成立すれば sigma=lad1_1 (proved 2トークン行) に崩壊)。

## 検証

約21.3万点 (node) + 0.65万点 (独立Python) bad 0・改ざん T1-T5 全検知・
決定的 byte-identical。正本は [実験report](../../experiments/pm-exact-universal-0745z-20261227/report.md)
と audit.json / xcheck.txt。

## 限界

- sigma avoid-1・rho 遠方一様性は観測のみ (band構造との統合が次課題)。
- 一般族 (min>=2) の far-2 個数規則・PM-COLLAPSE は範囲外。
- 標準11×11の空盤・二石rootは本結果から従わずUNKNOWNのまま。
  verdicts不消費・adoption-pending。
- check.py/build.py 未実行 (慣例開示)。
