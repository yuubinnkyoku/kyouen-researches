id: K2323
title: "検証（MASTER族対角線到達の全称記号証明）: K2320のMASTER族 F(p,w,E,π)=(0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1),(1,2)^(E-3),[(2,2),(2,3)^(E-3)]^π が定義域 E≥4, p≥E-2, w≥1, π≥0 の全域で対角線 m*=w(p+2)+(E-1)(π+1) 上で3ブロック状態 [-(p+1),w-p-2]∪[w+2-E,t]∪[t+E,4m]（t=π+w-E+2）に到達することの記号証明を機械検証（K2320をcomputed→provedへ昇格、57チェック、2回実行byte-identical）。方法: 7変数多項式環（slots 0=m,1=p,2=w,3=E,4=π,5=ρ,6=b、正確なFraction係数）上で q20_extract.sym_apply を鏡像。seed/cycle/final相はDX補題（S0, Smid, C11, C12mid, C12end）を再利用（final相は b≤E-3≤p-1 なので C12end には到達しない）、新規補題 MF12zero（π=0、最終(1,2)でブロック3={w+1}が消滅）とペアフェーズ4補題 MP22/MP23mid/MP23end/MP23last（最終ペア ρ=π は対角線上で singleton {t+1} が消滅）。計10補題+20 seams が全て多項式恒等式として検証（pre状態の妥当性、衝突回避 x≠y, x≠y+2、apply像の一致、各ステップ inc≥4 を含む）。対角線仮説から全ループ範囲の全ステップdomainが G1〜G8 の14 corner-substitution nonneg checks で放電。inc閉形式 m²+G3(w-p-2)-G3(-p-2)+G3(t)-G3(w-E+1)-G3(t+E-1)（G3(a)=a(a+1)(2a+1)/6）は対角線上で per-step 総和と多項式恒等式、E=4スライスはK2318のpublished DX inc形式と一致。T7: 広グリッド8712点+大規模14点（m最大15999）で replay==状態==inc閉形式==norm差、0失敗。T8: census biconditional（m≤110、23220メンバー、visible=79）0失敗。T9: E=4でDXと文法・対角線・状態が完全一致（252点）。備考: 並走1100zセッションが別内容で同じK2323番号を使用（AGENTS.md「統合時に再採番」対象、本項目はK2320の証明記録として残置）。"
kind: verification
status: verified
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, census-reachability, grammar-family, diagonal-family, symbolic-proof, master-family]
aliases: [master-universal-proof, master-diagonal-reachability-proof, mp22-mp23-lemmas]
relations:
  - type: proves
    target: K2320
    note: "K2320のMASTER対角線到達主張（当時 status: computed）の全称記号証明。K2320は本検証により status: proved に昇格（同じ命題の状態更新は同じK項目で行う、SCHEMA.md）。K2320の有限証拠（広グリッド8712、census biconditional 23220メンバー）は本証明のT7/T8で再確認・包含。"
  - type: extends
    target: K2318
    note: "seed/cycle補題（S0, Smid, C11, C12mid, C12end）と証明技法（MP多項式鏡像 + m_bound+plan方式のdomain + corner-substitution oracle）はK2318のDX/Ds全称証明から流用。E=4スライスはDXと文法・対角線・状態・inc形式が完全一致（T6/T9、252点）。E=4では MP23mid は空、MP23end=DX/P23mid、MP23last=DX/P23last。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/scripts/l3_master_proof.py
    role: verifier
    note: "全称記号証明スクリプト（57チェック、2回実行byte-identical、sha256 010ff585...）。T1-T4: 10補題+20 seams。T5: G1-G8 大域含意14 checks。T6: inc恒等式+E=4 DX一致+対角線inc≥4。T7: replay 8712+14点（m最大15999）。T8: census biconditional 23220メンバー。T9: DX同一性252点。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/output/masterproof-log.json
    role: log
    note: "機械ログ（全チェックの計数・失敗数・E別メンバー数、MASTERPROOF_OK checks=57）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/output/run1.log
    role: log
    note: "実行ログ1回目（run2.logとbyte-identical、sha256 878e4b9e...）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/output/run2.log
    role: log
    note: "実行ログ2回目。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/README.md
    role: manifest
    note: "キットREADME（定理の記述・証明構造T1-T9・方法ノート・認識論的スコープ）。MANIFEST-sha256同梱。"
