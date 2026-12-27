# 2026-12-27 PM-EXACT-UNIVERSAL (0745z fast lane)

## 経緯

1. **レジューム**: K3520 (0645z) の次回レジュームは「残るケース (s偶・1ちょうど1個・|X|>=3)
   の sigma(v)≠1 (v>=s+1) の証明。入力: K3515/K3516/K3513/定理F」とされていた。
   最新main (53320fb5, 07:43Z) を確認し K3521 が空きであることを確認後、
   K3520 report §8 の HR/FE/OE/C-PM の正確な記述を精読した。
2. **発見 (本セッションの核心)**: §8.5 (EVEN-EXACT) の証明スケッチ末尾の帰着
   「rho(u)=1 ⟺ sigma(u-1)=1 (mex{1,1⊕x}=1 ⟺ 0∈集合 ⟺ x=1)」が mex の定義上
   成立しないことに気づいた。mex(S)=1 には 0∈S に加えて **1∉S** が必要だが、
   子の値集合 {1, 1⊕sigma(u-1)} は常に 1 を含むため rho(u)=1 は決して起こらない
   (正しくは rho(u)=2 ⟺ sigma(u-1)=1)。つまり s偶の遠方条件 rho(u)≠1 は
   §8.5(1) の時点で自動成立しており、EVEN-EXACT の §8.5(3) は不要、
   そして §8.6 の残るケースは §8.5(1) と同じ引数 (A子=定理OE適用・B子=c_s=1) の
   ones=1 適用で即座に閉じる。
3. **対称性の確認**: この引数は K3520 定理OE (s奇: B子 c_s=0 が 0 を供給し
   rho(u)≠0) の正確な鏡像 (s偶: B子 c_s=1 が 1 を供給し rho(u)≠1) であり、
   C-PM の両パリティ場合分け (s偶は全点一致・s奇は1点例外) がそのまま
   禁止値供給の両パリティを与える。A子・C子・HR・sigma は一切不要。
4. **機械検証**: engine.js/vtoken.js を bridge (sha256 865b2f71/0be18a3d で出版ピンと
   完全一致)。まず探索スクリプトで s=4..12 全 has-1 族 17,104点 bad 0 を確認
   (B子前提・遠方回避・行s=PM・一様式・sigma回避の全部)。この過程で探索スクリプトの
   B手実装バグ (1を1個でなく全て除去) を sha256 一致の出版エンジン側でなく
   自分の呼び出し側で発見・修正 (T4 改ざん電池として恒久化)。
5. **本番キット**: verify.js (P0-P7・T1-T5・fail-closed・決定的) を構築。
   約21.3万点 bad 0・audit.json 2回実行 byte-identical
   (sha256 48e58460b6d4ff189af2d92dbbd709a00da8279c63c94a9192e0700ea53689e1)。
   独立 Python xcheck.py 6,521点 bad 0。
6. **第2ターゲットの探索 (未成立・記録)**: sigma avoid-1 (⟺ rho遠方一様0) の
   帰着先を特定: sigma(v)=1 ⟺ tau(v-1)=1 ∧ 全A子≠1 ∧ B子=2 (A子≠0はFE(s奇)で
   proved・B子∈{1,2}は定理Fでproved)。残るクラス s=6..14 完全で tau(R)=1 は
   R>=s で 0 回 (センサス {0:670, 2:55})。よって sigma avoid-1 ⟺ tau遠方1回避。
   tau は K3515/K3516 band-edge (conjecture) の領域で、BAND-M1 (K3514・conjecture)
   があれば sigma=lad1_1 (proved 2トークン行) に崩壊。無条件証明は次回以降の課題。

## 出版

- K3521 (新規・proved): PM-EXACT-UNIVERSAL 定理PX + ERRATUM + 帰結。
- K3520 (追記): 残るケース閉鎖・ERRATUM (定理OE/FE/C-PM/HR・電池は無影響)。
- K3510 (追記): PM-EXACT-IF-1 全称完結・far-2二分法 min=1 側 proved。
- K3511 (追記): far-2 個数規則 min=1 スライス (K=0) 全称 proved。
- 実験キット: research/experiments/pm-exact-universal-0745z-20261227/ (9ファイル)。
- 本ログ。

## 教訓

1. **mex 崩壊の帰着は「禁止値が子の値集合に含まれるか」の1点で読む**
   (mex≠w ⟺ w∈S を直接使う)。「=w ⟺ …」の同値形に展開すると mex の定義に
   複数の制約 (0∈S・w∉S) があり検査漏れが起きやすい。K3520 の電池は
   帰着ではなく結合 (一様式・遠方回避) を検証していたため誤帰着を検知できなかった。
2. **「残るケース」の分析に入る前に、既に証明済みの部品が条件を直接閉じないか
   再確認する**。本件は K3520 自身の §8.5(1) がすでに完成証明だった。
3. 対称性 (s奇の引数の s偶鏡像) を能動的にチェックすると未解決ケースが
   閉じることがある (OE の B子=0 ↔ PX の B子=1)。
4. 探索スクリプトのバグはキットの改ざん電池 (T4: B子で全1除去) として
   恒久化すると以後の同種バグを機械検知できる。

## 次回レジューム

1. **sigma avoid-1 の全称証明** (⟺ rho遠方一様0 (s偶) / 一様1 (s奇) ⟺ tau (行s-3)
   の遠方1回避): tau 遠方構造の決定が本体。K3516 U1 (generic族の行s-3全R普遍性) を
   証明する路と、BAND-M1 (K3514) を証明して sigma=lad1_1 (proved) に落とす路がある。
   BAND-M1 証明の鍵は mex マスキング (子値は一致しないのに mex が一致する) の
   構造理解 (K3516 U3 の教訓)。
2. **一般族 (min>=2) の far-2 個数規則** K=floor((min+s%2-1)/2) (K3511 予想):
   min=1 が全称 proved になったので、次は 2トークン (K3512 proved) の直上
   min=2 の 1-free band (K3513) から。
3. K番号は K3522 以降 (push直前に最新mainで再確認)。
4. 11×11空盤UNKNOWN不変・verdicts不消費・全row adoption-pending scratch・
   WIN/LOSS adjudicationはchain-owner専権・check.py/build.py未実行 (慣例開示)・
   PC到達不可 (scheduled task)。
