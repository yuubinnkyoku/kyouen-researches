---
id: K3234
title: "2因子gridのパリティ制約なしgcd境界の全称定理: 全m,n≥3任意パリティでgrid(E_m,E_n)がcyclic同値⟺gcd(m,n)=1。K3233がopenとして残した「偶数を含む一般分類」を解決。Aut完全決定: m,n≥5・m≠nはS_m×S_n、m=n≥5は(S_m×S_m)⋊C_2、m=3,n≥5はS_3×S_n、(3,3)は72(K3233)、{3,4}は2304(全列挙)、m=4,n≥5はV4フリップ族付きで|Aut|=6·n!·4^n(n奇数)/6·n!·2^{2n−2}(n偶数)（(ρ,λ_j,κ)パラメトライズは4対1）、(4,4)はgrid(4,4)=RM(1,4)・Aut=AGL(4,2)。新規サブ結果: (1) V4フリップ族の発見と完全決定（4が唯一「2-部分集合の補集合が2-部分集合」になるサイズ: 列ごとのV4元による行混合+大域行置換がAutに入る。n偶数では3つの非自明元の列数がmod 2合同というパリティ制約、n奇数では制約なし（(1_4,1_n+F)シフトが吸収）。m∈{3,5,6}では非自明な列混合は絶対に入らない）。(2) m,n両偶数でdim G=m+n−3（全m+n−2個のスライス生成元の和が0になる関係が1本）。(3) Hの重量4語に3+1語は存在しない（任意パリティ）。(4) K3233ログの(6,8),(4,12)列挙不能見積もりの修正: x^48+1=(x+1)^16(x²+x+1)^16のため次元の合うcyclic符号は6/7個しかなく、重量分布ルートで即座に閉じる"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, gcd-boundary, 2-factor, automorphism, v4-flip, rm-code, weight-distribution, pair-count, reconstruction, monodromy
aliases: [parity-free grid gcd boundary, V4-flip family, grid(4,4)=RM(1,4), factor-4 column mixing, all-parity 2-factor classification]
relations:
  - type: resolves-open
    target: K3233
    note: "K3233がopenとして残した偶数を含む一般分類（m,n任意パリティのcyclic⟺gcd=1）を全称証明で解決。(6,8),(4,12)の『~5M/~18M符号で列挙不能』という見積もりも修正（x^48+1の約数構造により候補は6/7符号のみ・重量分布ルートで即閉鎖・S8で機械確認済み）"
  - type: extends
    target: K3233
    note: "K3233の奇数2因子ルート（双対・mod-J・ペア計数・復元）を任意パリティに拡張。双対は『各行和が共通パリティ・各列和が共通パリティ』に、dimは両偶数でm+n−3に変化するが全補題がそのまま通る"
  - type: related
    target: K3236
    note: "k因子定理（奇数・多重度≤2）のk=2特殊化のパリティ制限を除去。V4フリップ族はk=2固有の現象（他の軸サイズでは列混合は不許可・S10d）"
  - type: related
    target: K3235
    note: "同一セッション（0245z）のk=3全多重度定理。こちらはk=2全パリティ・向こうはk=3奇数全多重度で、gcd境界の両側面を閉じた"
  - type: related
    target: claim-2026-12-25-0245z-oddq-grid-gcd-allparity
    note: "claim OPEN時の予告番号どおりK3234として着地。claim本文のAut記述はm=4系のV4フリップ族を欠いていた（(4,4)のみ例外と書いていた）ため、最終定理はkit READMEの完全決定に置き換えた"
  - type: related
    target: K3297
    note: "2026-12-25 1825z task 5 で発見・照合: 並走 thread A（E_m×E_n 記法・K3221-K3225 + K3253-K3276）が本項目の (T) と Aut 表の各行を独立に再導出していた（K3254 (4,4)/(3,6)・K3255 正方・K3258 m 奇・K3273 (4,n) V4 族 = 本項目 Lemma 5(a)・K3274 両偶・K3276 (T)）。E_m×E_n = grid(E_m,E_n) は同一符号（K3297 R1 で語集合一致を機械確認）。数値は完全一致（(3,4) 2304・(4,5) 737,280・(4,6) 4,423,680・(5,5) 28,800・(3,3) 72）。"
artifacts:
  - path: research/experiments/grid-gcd-allparity-0245z-20261225/README.md
    role: proof
    note: "定理(T)の完全証明: Lemma 1（双対・全パリティ・dim帳簿）、Lemma 2（重量4語分類・3+1語なし）、Lemma 3（ペア計数4式）、Lemma 4（行/列の定義可能性）、Lemma 5（V4フリップ族の完全決定・スライス像議論とS10a分類）、Lemma 6（Aut組み立て・(4,4)=RM(1,4)同定）、Lemma 7（N-cycle二分法・CRT構成・monodromy議論・AGL(4,2)位数16なし）+ Assembly"
  - path: research/experiments/grid-gcd-allparity-0245z-20261225/scripts/grid_gcd_allparity_verify.py
    role: verifier
    note: "S1-S11全チェック（stdlibのみ・決定的・~170秒・exit 0）: S1構造（両偶数dim含む36+ペア）、S2重量4語全列挙（3≤m≤n≤8・N≤64・3+1語なし）、S3ペア計数（3≤m≤n≤12+大型）、S4 Aut membership+(3,3)=72全列挙、S5転置census m=3..6+σ²共役、S6純積census+軌道数公式、S7 (4,4)=RM(1,4)（語集合一致・wt-dist{0:1,8:30,16:1}・Hのwt-4語140）、S8重量分布ルート23ペア（J・自己直交フィルタ付き全候補cyclic符号・生存者0）、S9 CRT構成制御、S10 V4族（分類・(3,4)全列挙82944→2304・(4,5)(4,6)(4,7) membership・(4,5)(4,6)全数census・m∈{3,5,6}混合除外）、S11商群補題（S_4/V4=S_3・4-cycle↦transposition・monodromy一致）"
  - path: research/experiments/grid-gcd-allparity-0245z-20261225/outputs/grid_gcd_allparity_verify.json
    role: data
    note: "チェック別記録・決定的（再実行でbyte-identical・elapsed_secのみ変動）"
  - path: research/experiments/grid-gcd-allparity-0245z-20261225/outputs/run.log
    role: data
    note: "クリーン実行のstdout（RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-gcd-allparity-0245z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-gcd-allparity-0245z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README Lemma 1-7 + Assembly（初等・K3233/K3236の既出版補題のみ引用）。機械検証: S1-S11 ALL PASS・決定的・~170秒。独立ルート: S8重量分布（23ペア・Aut定理不使用）・S7 (4,4)語集合一致。V4族は(4,5)(4,6)で全数census・パラメトライズ4対1も機械確認（24576組→6144写像）"
open_questions: "[2026-12-25 1825z task 5 補記: 並走 thread A（E_m×E_n 記法）が本項目の (T) と Aut 表の各行を独立に再導出していたことを K3297 で照合（語集合同一・数値完全一致）。k≥3 側の open はそのまま有効。] k≥3での偶数因子を含む一般分類（k=3はK3235が奇数全多重度で解決済み・偶数n_rを含むk=3とk≥4全多重度は未着手）。V4フリップ族のk≥3類似物（factor 4がk≥3の軸に現れる場合のPer-axis混合）は未調査"
---
