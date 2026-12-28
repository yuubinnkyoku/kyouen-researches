---
id: K3592
title: "OFF0-D10 REDUCTION closure: B子は公開 OFF0-D8 法則 (off0d8claim) で被覆され、残る engine 依存は C子 (deficit-1 D10 点) のみ; D9-SLICE の k=1 C子アンカーも OFF0-D10 法則で claim-only 化; K3590 法則の独立再現 (別抽出パスで s=1..30 全 28,628 族 点別一致・両実装 engine bad=0) [V3: off0d10 = mex{off0d9claim(s-1,Y) A子, off0d8claim(s-1,X∖1) B子, 1^H(s-1,X,s-11) C子} が s=1..24 全 7,337 ステップで claim・engine 両方と 0不一致; V4: d9claim = mex{d8claim(s-1,Y,k), d7claim(s-1,X∖1,k), 1^(k>=2? engine d10点 : off0d10claim(s,X))} が s=1..14 k=1..16 全 8,112 ステップ 0不一致; mu3R r0 スパインの tight-R 定式化 (R=[6]/[5,4]/[4,4,4], sum(R)=3|R|+3) は K3590 mod-6 定式化と同値]"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "OFF0-D10 REDUCTION CLOSURE (2026-12-28 0200z fast lane): kappa=1 residual game H(R;X;z). (1) K3590 の REDUCTION は B子 (OFF0-D8 点 H(s-1,X∖1,s-9)) を engine のまま残したが、公開済み off0d8claim (claims_d7.js, K3579 以前のキット) が B子を正確に被覆する: V3 電池 s=1..24 全 7,337 ステップで off0d10(s,X) = mex{off0d9claim(s-1,Y) (A子, K3588), off0d8claim(s-1,Z) (B子, Z=X∖1), 1^H(s-1,X,s-11) (C子, s>=11, deficit-1 D10 点, engine)} の再構成が off0d10claim とも engine H(s,X,s-10) とも 0 不一致 (mismatches_claim=0, mismatches_engine=0)。よって OFF0-D10 の還元で engine 依存が残るのは C子のみ (deficit-1 D10 点の法則化 = 完全 claim-only 還元の最終ピース、K3590 未解決3 と同一)。off0d8claim は B子座標で s=1..24 にわたり engine と完全一致することもこの電池で同時に確認。(2) D9-SLICE アンカー: K3588 の d9claim を {d8claim, d7claim} + engine D10 スライス点 (k>=2) + off0d10claim (k=1 の C子) から再構成 (V4) し s=1..14 k=1..16 全 8,112 ステップで d9claim・engine 両方と 0 不一致 — K3588 V4 では k=1 も engine だった点が claim-only 化。(3) 独立再現: K3590 (0100z, 残差一括反復 v1 bad=1,318→v5 0) とは別セッション・別コードパス (クラス別分析) で抽出した claims_d10.js が K3590 v5 と s=1..30 全 28,628 族で点別完全一致・両実装とも engine bad=0。mu3R r0 スパインは本実装では tight-R 構造 (R=[6]/[5,4]/[4,4,4] — sum(R)=3|R|+3, 部分は全て >=4 を満たす唯一形 → 2sp) として抽出され、K3590 の mod-6 則 (s≡3 (mod 6) → 2) と機械的に同値 (3 族形で s 奇 ⟺ 2sp=2 ⟺ s≡3 (mod 6))。VERIFICATION: check_off0d10.js s=1..30 (28,628族) + s=31..34 (37,644族) = 66,272 族 engine bad=0 (K3590 は s=37 までプローブ済み; 本キット s=31..34 は独立実装による追試); verify_d10.js 電池 107,221 チェック ALL PASS (X0 H/Hraw 1,932; V0a census 7,337; V0x OOS 21,291+15,191+10,143+12,310; V2 D10-REDUCTION engine子値 8,112; V3 7,337; V4 8,112; V5 TAMPER 7種全検出 det=545/3/31/2/5/1/1); 独立 Python xcheck (生再帰 H + 法則の独立ポート) 22,349 チェック 0 bad (E1 census 7,337, E2 OOS s=25..27 7,404, E3 還元恒等式 271, E4 Py/JS claim 等価 7,337)。STATUS: 全称定理ではなく機械検証済み予想 (エンベロープ s<=30 検証 + s<=37 プローブ)。NEXT: deficit-1 D10 点 H(s-1,X,s-11) の族化・法則化 → V3 完全 claim-only 化; D10-SLICE (k>=1) 法則 (k>=2 の V4 engine 依存を置換)。"
---

# OFF0-D10 REDUCTION closure + 独立再現

K3590 (OFF0-D10 法則, 0100z) の並走追試セッション (0200z) の成果。

1. REDUCTION の B子は公開 OFF0-D8 法則で被覆済み (V3)。残る engine
   依存は C子 (deficit-1 D10 点) のみ。
2. D9-SLICE 法則の k=1 C子アンカーが OFF0-D10 法則で claim-only 化 (V4)。
3. K3590 法則の独立再現: 別抽出パスで点別一致、両実装 engine bad=0。

## キット

`research/experiments/off0-d10-reduction-0200z-20261228/`
(claims_d10.js 独立実装・verify_d10.js・xcheck_d10.py・output 証拠・
MANIFEST-sha256。engine pin 865b2f71)。

11x11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・check.py/build.py
未実行・PC 到達不可 (scheduled task)。
