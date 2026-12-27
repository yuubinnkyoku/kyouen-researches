---
id: K3516
title: "EDGE-START: has-1族band端 (行s-3) の開始位置決定則の完全決定 (generic: start=s+1+(s%2) 常に最大ブロック / other: start=s+1+m-((m+s)%2), m=非1最小トークン・s=6..16完全650族)・3オプション分解 H=mex{lad1_1,lad1_0,1^C}・普遍性法則 U1..U4 (行s-3全R普遍・行s-4偶数引数普遍・行s-5奇数引数非普遍・other行s-3は(s,m)決定)・K3515子簡約B子ERRATUM (B子=lad1_0行s-2でありlad1_1ではない)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "EDGE-START RULE (2026-12-27 0445z; CONJECTURE with complete machine verification s=6..14 (343 fams) + s=15,16 complete (307 fams), all n>=3 has-1 non-all-ones; closes the START problem left open by K3515): partition the class into GENERIC (ones>=2 and (some token>=3 or >=2 non-1 tokens); 505 of 650 fams) and OTHER (ones=1, or (2,1^k); 145 fams). GENERIC: row z=s-3 deviations vs (s-1,1) are EXACTLY [s+1+(s%2), s+3, ..., 2s-3] - the K3515 lower bound is ALWAYS attained (maximal block, size (s-2-(s%2))/2). OTHER: with m = min non-1 token, deviations are EXACTLY [s+1+m-((m+s) mod 2), ..., 2s-3]. (2,1^k) is the m=2 case and COINCIDES with the generic block at odd s (m=2 offset = (s%2)); at even s it starts 2 later. End 2s-3, contiguity, values (s%2)/2 unchanged from K3515. ALL family-dependence of the start reduces to (class, m). THREE-OPTION DECOMPOSITION (generic; C2 6,289 pts bad 0): H(R;X;s-3) = mex{ lad1_1(s-3,s-2,R-1) [every A-child, C4 10,621 pts bad 0, range extended from K3515 C3's s<=12 to s<=14], lad1_0(s-2,s-2,R-1) [the B-child, C3 6,289 pts bad 0], 1^H(R-1;X;s-4) [C-child] }; body side H(R;(s-1,1);s-3) = mex{ same lad1_1, v(s-1,s-2,R-1), 1^H(R-1;(s-1,1);s-4) } (C2b bad 0). ERRATUM vs K3515 report §2 (machine-corrected here): the B-child option is the sum-(s-1) family X-1 at row s-2 (the B move raises z), which by BAND-M1 collapses to the body (s-2,1) at ITS band row z=s-2, i.e. the PROVED d=0 ladder row lad1_0 - NOT lad1_1 as K3515 stated; K3515's published C3 statement (the B-family at row s-3 equals lad1_1) is true but is not the B-child option value; the EDGE-M1 structure conclusions of K3515 are unaffected (they were verified directly against the engine). UNIVERSALITY LAWS (machine): U1 (C5, 4,891 pts bad 0): the FULL row s-3 (all R) is identical across all GENERIC X of sum s (reference: the one-big-token family (S2,1^ones)); K3515's C5 refutation of the one-big-token collapse was driven entirely by the OTHER classes. U2 (C6, 2,735 pts bad 0): row s-4 at EVEN arguments is identical across generic X; at odd arguments it is family-sensitive (748 counterpoints) - since the block test at odd R evaluates the C-child at even arguments, U2 explains the block universality. U3 (C6b, data): row s-5 at odd arguments is NOT universal (8 counterpoints, first (3,1^4)@7 vs (5,1,1)@7 at R=7) - U2 is NOT provable by a naive one-step descent; the C-child contribution must be masked by the mex (open). U4 (C8, 2,383 pts bad 0): the FULL row s-3 of OTHER families depends only on (s, m): same-(s,m) families have identical rows. Machine: C0 crosses + C1..C8 + TAMPER 5/5 detected (T1 overgeneralized generic start, T2 overgeneralized m-formula, T3 wrong end 2s-5, T4 row s-4 full-universality claim, T5 missing C-child XOR), two verifiers ALL-PASS, deterministic byte-identical outputs"
relations:
- type: related
  target: K3529
  note: 3オプション分解のA子=lad1_1形・B子=lad1_0形がgeneric類で全称proved (Theorem Bを和s-1の子族のsigma/rho行に適用)。START RULEのC子 (行s-4) 構造は未解決のまま
- type: extends
  target: K3515
  note: 開始位置決定則 (K3515の未解決課題) を完全に閉じる: generic最大化 + other m公式。K3515 C5の (S2,1^ones) 反証はother類由来で、genericクラスでは行s-3全体が崩壊 (U1)
- type: corrects
  target: K3515
  note: K3515 report §2のB子記述 (B子=lad1_1) をERRATUM訂正: B子オプションは lad1_0(s-2,s-2,R-1) (BAND-M1の行s-2適用・d=0行)。K3515のC3機関声明自体は真だがB子オプション値ではない。EDGE-M1構造結論は無影響
- type: depends_on
  target: K3502
  note: body_1ラダー行 lad1_0 (d=0) / lad1_1 (d=1) (proved)。3オプション分解のA子・B子の値
- type: depends_on
  target: K3514
  note: BAND-M1 (行[s-2,s]崩壊) を和s-1クラスの行s-3 (A子) と行s-2 (B子) に適用
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v (proved)。body側B子の値
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。行比較のR<=s+z+n-2完全性規約の根拠
- type: related
  target: K3513
  note: other類 (ones=1) の開始はB子が1-free族になることで決まる: 1-free band端構造 (K3513 log次課題1本体) への接続点
- type: related
  target: K3511
  note: U2 (行s-4偶数引数普遍性) は素朴降下では証明できない (U3): C子のmexマスク分析が降下プログラムの新たな下位課題
artifacts:
- path: research/experiments/edge-start-rule-0445z-20261227/verify.js
  role: verifier
  note: 主検証器 (C0..C8+TAMPER 5種・fail-closed・決定的)。ALL-PASS
- path: research/experiments/edge-start-rule-0445z-20261227/edge-spot-s15-16.js
  role: verifier
  note: s=15,16完全スポット (307族・START RULE全成立)
- path: research/experiments/edge-start-rule-0445z-20261227/report.md
  role: proof
  note: 正本記録 (START RULE・3オプション分解・ERRATUM・普遍性法則・限界)
- path: research/experiments/edge-start-rule-0445z-20261227/output/audit.json
  role: data
  note: 主検証器実測値正本 (ALL-PASS・byte-identical)
- path: research/experiments/edge-start-rule-0445z-20261227/output/edge-spot-s15-16.json
  role: data
  note: スポット実測値正本
- path: research/experiments/edge-start-rule-0445z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (公開キットとsha256一致 865b2f71...)
- path: research/experiments/edge-start-rule-0445z-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式vの転写 (公開キットとsha256一致 0be18a3d...)
- path: research/experiments/edge-start-rule-0445z-20261227/cf.js
  role: verifier
  note: K3509全1族CF (公開キットとsha256一致 cc006de0...)
- path: research/experiments/edge-start-rule-0445z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/log/2026-12-27-edge-start-rule.md
  role: log
  note: 実行記録 (K3515 fetch-back完了後の開始則探索・B子バグの発見経緯・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)のhas-1非全1族band端 (行s-3) の開始位置決定則の
  完全決定。(1) START RULE: generic族 (ones≥2 かつ token≥3 or 非1トークン
  ≥2個) は常に開始=s+1+(s%2) (最大ブロック)、other族 (ones=1 または
  (2,1^k)) は開始=s+1+m-((m+s)%2) (m=非1最小トークン)。s=6..16完全
  (650族)。(2) 3オプション分解: H(R;X;s-3)=mex{lad1_1, lad1_0, 1^C}
  (generic・機関bad 0)。(3) K3515子簡約B子のERRATUM: B子=lad1_0 (行s-2)
  でありlad1_1ではない。(4) 普遍性法則: U1 行s-3全R普遍 (generic)、
  U2 行s-4偶数引数普遍、U3 行s-5奇数引数非普遍 (8反例点・データ)、
  U4 other族の行s-3は(s,m)決定。標準11×11の空盤・二石rootは範囲外
  かつUNKNOWNのまま。
evidence: >-
  電池 (node・決定的・fail-closed・2検証器とも2回実行で出力byte-identical):
  C0: 交叉 (v・CF・lad1_0 x=2..40・lad1_1 x=3..40 vs 機関) bad 0。
  C1: genericブロック最大化 s=6..14完全247族 (逸脱=[s+1+(s%2)..2s-3]
  が247/247)。C2: 3オプション分解 6,289点 bad 0。C2b: body側分解
  bad 0。C3: B子=lad1_0 6,289点 bad 0。C4: A子=lad1_1 10,621点 bad 0
  (s=6..14)。C5: 行s-3全R普遍 (vs 1-big-token) 4,891点 bad 0。
  C6: 行s-4偶数引数普遍 2,735点 bad 0 (奇数引数748反例点)。
  C6b: 行s-5奇数引数非普遍 8反例点 (データ)。C7: other開始m公式
  s=6..14完全96族 96/96。C8: other行s-3の(s,m)決定 2,383点 bad 0。
  TAMPER 5/5検知 (T1..T5)。spot: s=15 (133族: generic 99+other 34)・
  s=16 (174族: generic 133+other 41) 完全・START RULE全成立。
