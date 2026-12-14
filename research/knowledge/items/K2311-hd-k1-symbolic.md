---
id: K2311
title: "Theorem HD-k1（HD形状k=1ラインの全称到達可能性）: HD(a,1)(m)={-(a+1)}∪{1}∪[3,4m-1]∪{4m+1}（m=a+2）が全てのa≥0でcensus到達可能——K2310 part Fの予想を記号証明で閉鎖。出版文法(0,1)[a=0]/(0,0),(0,1)^(a-1),(0,2)[a≥1]をアフィン端点上でbyte-exactのsym_applyアルゴリズムそのままに実行し、全中間状態がS(t)=((-t,-t),(1,m-t-1),(m-t+1,4m))（アフィン）であることを全称証明（衝突条件の不成立・ブロック妥当性・全比較が整数ボックスa≥1/{a≥2,1≤t≤a-1}上で確定、確定不能なら即abort）、各ステップinc≥4（単調文法、全a）、総inc=2a²+14a+18=inc_HD(a,1,m)=2m²+6m-2（K2307閉形式のk=1への逐語拡張、多項式環+Faulhaberノルム恒等式で恒等証明）、よってr=incがk=1ライン全点で成立（Theorem VIS適用、11番目の証明済み族ライン）、cap-20m可視メンバーはちょうどa=0..5の6状態が閉形式二次不等式2m²-14m-2≤0（m=2..7で成立・m=8で不成立・m≥8で単調増加q(m+1)-q(m)=4m-12>0）により全称化"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, hd-k1-line, census-reachability, monotone-grammar, symbolic-proof, affine-state-grammar, theorem-vis-application, closed-form-visibility]
aliases: [theorem-hd-k1, hd-k1-symbolic, universal-a-reachability, eleventh-family-line]
relations:
  - type: extends
    target: K2310
    note: "K2310 part Fが宣言した次ステップ「k=1ラインの全称a到達可能性は予想（K2307流記号証明が宣言された次ステップ）」を閉鎖: 文法の全中間状態が(a,t)アフィンであることを利用し、出版sym_applyをアフィン端点上でそのまま実行する記号証明を構成。P2: (0,0)ステップがW(m)からS(1)=((-1,-1),(1,m-2),(m,4m))を全a≥1で生成（衝突なし・ブロック妥当・inc=2m≥4）。P3: 中間(0,1)ステップがボックス{a≥2, 1≤t≤a-1}上でS(t)→S(t+1)（S(t)=((-t,-t),(1,m-t-1),(m-t+1,4m))、inc=2m≥4はt独立）、tに関する帰納で全a≥1のS(a)=((-a,-a),(1,1),(3,4m))に到達（a=1は中間ステップ0）。P4: 最終(0,2)ステップがst_HD1(a,m)を全a≥1で生成（inc=10m-2≥4）。全比較はアフィン符号解析（固定aでt端点はt=1とt=a-1、a≥L上のアフィン関数はLでの値と首項係数で確定）で確定し、確定不能な比較があれば即abort（証明の隙間なし）。よって文法は全a≥0で妥当かつ単調（P7、a=0は単発ステップinc=18）で、HD(a,1)(a+2)はcap≥incで常に経路が入場可能=**census到達可能（全称）**。これによりTheorem VISの(iii)がk=1ラインにも適用でき、r=incが全a全capで成立、**k=1ラインは11番目の証明済み族ライン**となり、可視領域は閉形式2m²+6m-2≤cmに。cap-20mでは可視メンバーがちょうどa=0..5の6状態であることが[1,110]有限検証から**閉形式二次不等式による全称主張**に昇格（C2: 2m²-14m-2≤0はm=2..7で成立、m=8で不成立、q(m+1)-q(m)=4m-12>0でm≥8は単調増加）。"
  - type: extends
    target: K2307
    note: "K2307の記号証明手法（アフィン状態に沿った文法の全称検証）をk=1ラインに適用。K2307のinc閉形式m²+8m+(a+1)²+(k-2)²−4がk=1（m²+8m+(a+1)²−3=2m²+6m-2）に**逐語拡張**されることが多項式環の恒等式として全称証明され（P5）、Faulhaberノルム恒等式（P6）もincレベルで記号的に確認。出版HDドメイン境界k≥2がHD形状の**到達可能性境界ではない**ことが確定（K2310 part FのFINDINGの全称化）。"
  - type: verifies
    target: K2296
    note: "k=1ラインの全点でr=incが成立（Theorem VISの枠組みの適用: r≥incは最終prefix引数、r≤incは本証明の単調文法）——U4のr=incクラスの新しい全称インスタンス（[1,110]の26,954状態の機械検証を超える、パラメータ無限族での全称インスタンス）。"
  - type: related
    target: K2309
    note: "並走のLD-sセッション（同0446z帯）がLD-s文法の全称記号証明でK2309をprovedに昇格させたのと対称的な位置関係: 両方とも「文法が証明されればTheorem VISが適用できる」ケースの閉鎖。これにより族可視性の枠組みはLD-s（s≥0）とHD k=1ラインの両方を被覆。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-hd-k1-symbolic-0446z-20261214/scripts/hd_k1_symbolic.py
    role: verifier
    note: "Theorem HD-k1記号証明キット（P2-P7記号、P8/P9/P12具体的、2,692チェック、2回実行byte-identical、1秒未満）。P2-P4: 出版sym_applyのアフィン端点上での逐語ミラー（衝突条件のnever-zero証明、ブロック妥当性、sort/mergeの全比較確定、確定不能ならProofFailで即abort）。P5/P6: 総inc==inc_HD(a,1,m)==2m²+6m-2==Faulhaberノルム差の多項式環恒等式。P9: a∈[1,40]で全860中間状態がS(t)|(a,t)と一致（最終状態だけでなく全中間状態、出版byte-exact sym_apply）。P12: 窓外シャープネス、a=6,7,8（inc=174/214/258>20m）でcap=incでcensusに含まれcap=inc-1で含まれない（r=incの具体的確認）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-hd-k1-symbolic-0446z-20261214/scripts/q20_extract.py
    role: verifier
    note: "出版pin（sha256 de8329e2...、K2306 XRキットMANIFESTとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-hd-k1-symbolic-0446z-20261214/output/hd-k1-symbolic-log.json
    role: log
    note: "全パートの機械ログ（記号ステップ結果のアフィン形式、P5/P6多項式、P9/P12計数、notes）。2回実行byte-identical。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-hd-k1-symbolic-0446z-20261214/README.md
    role: manifest
    note: "キットREADME（定理陈述・手法・系C1-C3・再現手順・認識状態）。MANIFEST-sha256同梱。"
