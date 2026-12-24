---
id: K3179
title: "普遍 w-法則 UW (奇数 q ノルム模型・E レベル q=3..61 の全 17 素数・X レベル q≤19 で計算、全称は予想): w_{ρ(j)}(P) = χ(−1)·w_j(P)、ただし w_j(P) = E[j][P]·E[j][s(P)]、ρ は行対合 (τ_{ρ(j)} = s(τ_j))、s はペア対合 (s(P) = pair(P+h))。N10 の「q≡1 mod 4 で失敗」は χ(−1)=+1 分岐であり、N10 は UW の q≡3 mod 4 影だった。E レベルで全 (j,P) (接線対角成分込み) 0 失敗 (q≤59 で 4411 ケース)。X レベル (q≤19) では比 R に対し −R が GF(q) 平方 (0 失敗)。UW ⟹ N9 (q≡3 での per-pair h/2 一様性) は証明済み帰結。φ-toolkit (CHART-FORM/DET-SHIFT/DET-CROSS/CHI-ETA/PHI-PROD) は全称 proved・数値検証 q=3..31 ALL PASS。λ レベル帰着 (q≤19・E を λ-ビット+u_P から再構成して UW を 0 失敗で再現): UW は (i) 連鎖整列 (整列ビットが P と s(P) で常に一致)、(ii) 整列時フリップパリティ (整列時 (−1)^{Σ4 lbit} = χ(−1)・u 因子なし)、(iii) 非整列時 u 補償、の 3 つに分解される"
kind: proposition
status: computed (E/X/λ レベル) + proved (toolkit・N9 帰結) + conjectured (UW 全称)
topics: oddq, cprime, z-kill, quadratic-character, involution
aliases: [UW, universal w-law, N10 sharpening, linked alignment, aligned-flip parity]
relations:
  - type: sharpens
    target: K3177
    note: "N10 (w_{ρ(j)}=−w_j iff q≡3 mod 4) の「q≡1 mod 4 失敗」は UW の +1 分岐。NEG バンドルの ρ/s 対合の上に積レベルの普遍法則がある"
  - type: derived_from
    target: K3139
    note: "E[j][P] = χ_q(X[j][P]) (proved) により UW は X レベルでは −R 平方として現れる"
  - type: derived_from
    target: K3136
    note: "HB の半ビット冪剰形式 (proved) により UW は λ-ビット恒等式に帰着し、連鎖整列・整列時フリップパリティの分解が見える"
  - type: related
    target: K3163
    note: "UW ⟹ N9 (ker 構造の s 適合性の t 側入力) の証明済み帰結"
artifacts:
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/analyze_wlaw.py
    role: verifier
    note: "E レベル UW 検証 (χ(−1) 因子・対角込み) + S1/S1b/D1 分解診断、q=3..61"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/wlaw_decomp.json
    role: data
    note: "全 17 素数の UW 失敗数・旧符号失敗数・S1/D1 失敗数・対角ケース分類"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/xlaw.py
    role: verifier
    note: "X レベル UW (−R 平方) 検証、q=5..19"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/xlaw.json
    role: data
    note: "X レベル検証結果と P1/P2 entrywise 法則の否定"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/phi_toolkit.py
    role: verifier
    note: "φ-toolkit 数値検証 (CHART-FORM/DET-SHIFT/DET-CROSS/CHI-ETA/PHI-PROD・q=3..31 各200サンプル ALL PASS) + u_P 非定数性"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/lambda_probe.py
    role: verifier
    note: "λ レベル帰着: E を λ-ビット+u_P から再構成して UW を再現 (q=5..19 全件 0 失敗)・連鎖整列・整列時フリップパリティの同時表"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/lambda_probe.json
    role: data
    note: "λ レベルデータ (joint_table: a,b,s4,ufac 同時分布・ラベル和ヒストグラム)"
date: 2026-12-24
---

# 普遍 w-法則 UW

## 主張

1. **UW (conjectured、全奇素数 q)**:
   **w_{ρ(j)}(P) = χ(−1)·w_j(P)**、w_j(P) = E[j][P]·E[j][s(P)]。
   ρ = 行対合 (τ_{ρ(j)} = s(τ_j)、K3177 NEG-row)、
   s = ペア対合 (s(P) = pair(P+h)、K3177 NEG-pair)。
   接線対角成分 (P = P_tau(j) または sP = P_tau(ρj) のケース) を含む。
2. **E レベル検証 (computed)**: q=3..61 の全 17 素数、全 h² (j,P) 対
   (q≤59 で 4411 ケース) で **0 失敗**。旧 N10 符号 (−wj) は q≡1 mod 4
   で全ケース失敗 (= χ(−1)=+1 分岐の確認)。
3. **X レベル検証 (computed、q=5..19)**: E[j][P] = χ(X[j][P]) (K3139)
   の X について、R = X[ρj][P]X[ρj][sP]/(X[j][P]X[j][sP]) に対し
   **−R が GF(q) の平方** (0 失敗)。entrywise 法則 P1/P2 は偽
   (積レベルのみ成立)。
4. **UW ⟹ N9 (proved 帰結)**: q≡3 mod 4 では ρ 不動行なし (RHO-FIX)。
   j について和を取ると Σ_j w_j(P) = Σ_{ρ軌道} (w_j + w_{ρj}) =
   (1+χ(−1))·(...) = 0。ゆえに各ペアで一致数 = 否定数 = h/2
   (K3177 N9 の per-pair 一様性)。q≡1 mod 4 では不動行の寄与
   w_{j0}(P) が残り一様性は偽。
5. **φ-toolkit (proved、全称)**: g2 = K* 生成元、ζ = g2^{q−1}、
   η = g2^{q+1}、g_a = g2^a に対して
   - CHART-FORM: det(g_a,g_b) = g2^{a+b}(ζ^a−ζ^b)/(g2−g2^q) [GF(q) 値]
   - DET-SHIFT: det(g_{a+h},g_{b+h}) = −η·det(g_a,g_b)
   - DET-CROSS: det(g_{a+h},g_b) = −det(g_a,g_{b+h})
   - CHI-ETA: η は GF(q)* の生成元ゆえ χ(η) = −1
   - PHI-PROD: φ(a+h,b)·φ(a,b+h) = χ(−1) (φ = χ(det))
   数値検証: q=3..31 各 200 サンプル ALL PASS (phi_toolkit.json)。
6. **λ レベル帰着 (computed、q=5..19)**: HB (K3136) により各半ビットは
   ラベル比較 dl = (−1)^[λ(j,P) ≠ c_P(j)] (λ ∈ {c, c+(q+1)})、
   E[j][P] = (−1)^{lbit(j,P)}·u_P^{[P≠P_τ(j)]·[c_P(j)=i2_P]}。
   λ-ビット+u_P から E を再構成すると UW は全 (j,P) で 0 失敗で再現
   (帰着の検証)。同時表 (joint_table) が示す構造:
   - **連鎖整列 (computed law)**: クラス整列ビット
     a = [c_P(ρj) = c_P(j)] は b = [c_{sP}(ρj) = c_{sP}(j)] と全ケースで
     一致 (6 素数・0 例外)。S1 の「約半分失敗」は P と s(P) が
     同時に反転する形で起こる。
   - **整列時フリップパリティ (computed law)**: a=b=1 のとき
     u 因子は現れず、lbit(ρj,P)+lbit(ρj,sP)+lbit(j,P)+lbit(j,sP)
     ≡ [q≡3 mod 4] (mod 2)。K* レベルでは λ 積の比の Klog 類が
     (q+1)·[q≡3 mod 4]。
   - **非整列時 u 補償 (= そのレジームでの UW)**: a=b=0 のとき
     u_P·u_{sP} = (−1)^{s4}·χ(−1)。

## 意義

- N10 は「q≡1 mod 4 で失敗する法則」ではなく、普遍法則の片分岐だった。
  E 行列の行対合 ρ とペア対合 s の積レベルでの厳密な符号法則として、
  影例外素数 (q=11,17,41,59) と非例外を区別せず全素数で成り立つ
  (計算範囲では)。
- N9 (ker 構造の s 適合性に使われた一様性) が UW の系として証明の
  見通しを持った。s(ker2 B(E)) = ker2 B(E) の証明ルート (K3177 残課題)
  の最有力候補は UW 全称証明。
- 証明の負担が 2 つの独立な幾何命題 (連鎖整列・整列時フリップパリティ)
  と非整列レジームの UW 自身に分解された。整列時フリップパリティは
  K3177 NEG 機構 (半周期シフト c↦c+h) の λ ラベル版とみなせる。

## 根拠

- E レベル: analyze_wlaw.py (抽出データのみから E を再構成・χ(−1) 因子
  付きで全 (j,P) を検証)。データは 0400z/0630z/0830z/0930z キットの
  cprime_data JSON (byte-exact 検証済み)。
- X レベル: xlaw.py (chars_small/big.json の X 行列)。
- toolkit: phi_toolkit.py (GF(q²) を明示構築して 5 補題を検証)。
- λ レベル: lambda_probe.py (oddq_norm_model_fast で q≤19 の模型から
  ラベルを直接読み出し)。

## 限界・今後

- UW 全称証明は未完。残り: (i) 連鎖整列の幾何証明、(ii) 整列時
  フリップパリティの幾何証明 (λ ラベルの半周期シフト挙動)、
  (iii) 非整列レジーム (u 補償) の証明。チャート純粋部分のみの計算では
  比 R = η (常に非平方) となり、q≡1 mod 4 で UW と食い違うため、
  ノルム因子 (xsec の N(割線点)) と xu の寄与の評価が本質。
- 負の結果 (再探索防止): S1 選択整列 sel_{ρj}(P)=sel_j(P) は偽
  (q≥7 で約半分失敗・ただし P と s(P) で同時反転)、S1b も偽、
  D1 dl-積法則 (−1 因子) は偽 (u_P が補償)、u_P は q≥7 で非定数
  (±1 両方)、P1/P2 entrywise X 法則は偽、ラベル和 λ(j,P)+λ(ρj,P) の
  単一値法則なし (sumLR ヒストグラムは分散)。
