---
id: K3235
title: "k=3因子gridの全多重度gcd境界の全称定理: 奇数n_1,n_2,n_3≥3・任意多重度でgrid_3(E_{n_1}×E_{n_2}×E_{n_3})がcyclic同値⟺n_1,n_2,n_3がpairwise coprime。K3236がopenとして残した『多重度>2のk=3』を解決。Aut完全決定: (Π_r S_{n_r})⋊(サイズ類ごとの対称群S_{多重度})。新規サブ結果: (1) 重量4語の完全分類: 2×2×2ボックス内のアフィンF_2平面（各ボックス14個=箱平面6+対角8）で、対角語は合計8·Π_r C(n_r,2)個。(2) ペア計数の完全決定: δ=1はΠ_{s≠r}(n_s−1)個（偶数）、δ=2は2n_t−1個（奇数）、δ=3は3個（奇数）。（3) 軸復元の正しい不変量: 線L,L'が同軸⟺非交差かつ共通交差線数≠1（同軸は0個かn_r≥3個、異軸はちょうど1個）であり、非交差グラフの連結成分そのものではない（この修正によりK3236の復元補題が正しくなる）。(4) N-cycle除外の正確なべき恒等式: σ²=(ρ₂ρ₁,ρ₁ρ₂,ρ₃²)、σ³=(ρ₂ρ₃ρ₁,ρ₃ρ₁ρ₂,ρ₁ρ₂ρ₃)と軌道サイズ上界（max orbit<N、max orbit<N/gcd(3,N)）による純積・転置・3-cycle排除。census: (3,3,3)1296/(3,3,5)8640/(5,5,3)172800/(3,3,7)362880で単一N-cycle 0件"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, gcd-boundary, 3-factor, automorphism, weight-distribution, pair-count, reconstruction, orbit-identity
aliases: [k=3 all-multiplicity gcd boundary, grid3 pairwise coprime, 2x2x2 affine planes, axis-recovery invariant, sigma power identities]
relations:
  - type: resolves-open
    target: K3236
    note: "K3236がopenとして残した2つのopen（多重度>2のk=3分類、および復元補題の多重度拡張）を解決。K3236のrelation noteが予言したとおり『K3235=k=3定理』として着地"
  - type: depends_on
    target: K3236
    note: "K3236のLemma 1（2×2×2ボックス語の構造）とLemma 4（ペア計数のδ=1/δ=2/δ=3骨格）を引用・拡張。δ=2の2n_t−1はK3236の計数と一致、δ=3の3は多重度拡張で新たに確定"
  - type: extends
    target: K3233
    note: "2因子のK3233ルートを3因子全多重度へ。ペア計数・復元・N-cycle二分法の骨格はK3233/K3236と同一だが、軸復元の不変量は『非交差成分』から『非交差かつ共通交差線数≠1』へ修正が必要だった"
  - type: related
    target: K3234
    note: "同一セッション（0245z）のk=2全パリティ定理。gcd境界のk=2側（パリティ制限解除）とk=3側（多重度制限解除）を同時に閉じた"
  - type: related
    target: claim-2026-12-25-0245z-oddq-grid-gcd-allparity
    note: "claim OPEN時の予告番号どおりK3235として着地。claim本文のペア計数経路は正しかったが、共役議論は『σ²~(α,α,β)の軌道型一致』から正確なべき恒等式+軌道サイズ上界へ修正された"
artifacts:
  - path: research/experiments/grid3-gcd-k3-0245z-20261225/README.md
    role: proof
    note: "定理の完全証明: T1構造（dim帳簿）、T2重量4語分類（2×2×2ボックス内アフィン平面・対角語8·ΠC(n_r,2)）、T3ペア計数（δ=1/2/3の3式）、T4軸復元（非交差かつ共通交差線数≠1）、T5 Aut組み立て、T6 N-cycle除外（べき恒等式+軌道上界）、T7 CRT構成制御、T8 Assembly"
  - path: research/experiments/grid3-gcd-k3-0245z-20261225/scripts/grid3_gcd_k3_verify.py
    role: verifier
    note: "T1-T8全チェック（stdlibのみ・決定的・~20秒・exit 0）: 構造・重量4語全列挙（多重度≤2の3≤n_r≤7・N≤72・対角語数一致）・ペア計数（3式×全パターン）・軸復元（brute対照で不変量修正を確認）・Aut membership・census（(3,3,3)1296/(3,3,5)8640/(5,5,3)172800/(3,3,7)362880・単一N-cycle 0件）・べき恒等式の機械検証・CRT制御"
  - path: research/experiments/grid3-gcd-k3-0245z-20261225/outputs/grid3_gcd_k3_verify.json
    role: data
    note: "チェック別記録・決定的（再実行でbyte-identical・elapsed_secのみ変動）"
  - path: research/experiments/grid3-gcd-k3-0245z-20261225/outputs/run.log
    role: data
    note: "クリーン実行のstdout（RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid3-gcd-k3-0245z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid3-gcd-k3-0245z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README T1-T8 + Assembly（初等・K3233/K3236の既出版補題のみ引用）。機械検証: T1-T8 ALL PASS・決定的・~20秒。独立ルート: 軸復元の不変量はbrute対照で訂正検証済み（旧『非交差成分』主張はbruteが反例提示）、べき恒等式は恒等式として機械検証"
open_questions: "偶数n_rを含むk=3、k≥4の全多重度、および多重度>2での偶数因子一般分類は未着手（K3234がk=2全パリティ・本項がk=3奇数全多重度を閉じた残りの象限）"
---
