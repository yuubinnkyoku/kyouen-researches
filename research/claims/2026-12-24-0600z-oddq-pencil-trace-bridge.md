# Claim: pencil–trace橋(LIN・BRIDGE・χ公式・κ閉形式・退化接線二分法)— 0600z 2026-12-24

Status: CLOSED(K3173 として出版。キット:
research/experiments/oddq-pencil-trace-bridge-0600z-20261224/、
log: research/log/log-2026-12-24-oddq-pencil-trace-bridge-0600z.md)

高速レーン 0500z→0600z 継続セッション。前セッション(0500z)の
残課題(a)「χ(Δ_c)とt値差を結ぶ正規化定数の決定」を完全解決し、
さらにκ_jの閉形式と退化類の接線二分法を得て出版した。

## 主張(K3173、すべて全称証明)

1. **[PROVED] (LIN)**: det(g_{c+h},g_c)·Tr(a/g_{c+h}) = 2·det(a,g_c)
   (全類c、全a∈K)。トレース汎関数とpencil(det)汎関数は類のみの
   定数 2/det(g_{c+h},g_c) で一致(核はどちらも GF(q)*g_c)。
   3行証明: 両辺GF(q)線形、{g_c, g_{c+h}}上で 0=0・2det=2det。
   g2^h のトレース零性が本質。
2. **[PROVED] (BRIDGE)**: 2·N(g_{c+h})·Δ_c = (t_j−t_P(c))·
   det(g_{c+h},g_c)²(全類c、全非対称M-対rep線j、GF(q)等式)。
   LIN ⟹ T_{c+h}=λ_c·P_c ⟹ disc(T_{c+h})=4Δ_c/det²、K3109
   Lemma (D)に代入。Δ_c=0 ⟺ t_j=t_P(c)(K3109接線特徴付けの
   pencil側再証明)。
3. **[PROVED] (CHI)**: χ(Δ_c) = χ(2)·(−1)^{c+h}·χ(t_j−t_P(c))。
   χ_q(N(x))=χ_K(x)、χ_K(g2^k)=(−1)^k による明示化。Δ_cの符号
   パターン= t差の符号パターン×交互類因子。(P4)と合わせて
   χ(det(g_{i₁},g_c)det(g_{i₂},g_c)) = χ(κ_j)χ(2)(−1)^{c+h}
   χ(t_j−t_P(c)) — 0500z §8 リード(a)のpin-down完了。
4. **[PROVED] (K0)**: κ_j = det(n,g_{c₀})²/(det(g_{i₁},g_{c₀})·
   det(g_{i₂},g_{c₀}))(c₀=class(Nu)、c₀∉τ_j)。
   χ(κ_j)=χ(det(g_{i₁},g_{c₀})det(g_{i₂},g_{c₀}))。
5. **[PROVED] (DEG二分法)**: t_j=t_P(class(Nu)) ⟺
   det(n,g_{class(Nu)})=0 ⟺ 退化類が∞点⟨u0⟩で接線(c₀∈τ_j)。
   そうでないとき χ(t_j−t_P(c₀))=χ(2)(−1)^{c₀+h} は類のみの値。
   数値: q≤37で退化接線17行(毎q 1,1,1,3,2,1,2,2,2,2)。

## 検証(独立実装による照合、証明の一部ではない)

verify_bridge.py、q ∈ {5,7,11,13,17,19,23,29,31,37} ALL PASS。
LIN 5108検査・行類検査2554・fails 0。K3109 Lemma (D)もこの正規化
で再検証(DISC)、(P4)のκのc独立性も再検証(KAPPA)。
出力 outputs/verify_bridge.json。

## セッション記録

- 前セッション0500zのkit part 3(verify_struct.py)のpush完了確認、
  fetch-back sha256検証でMANIFEST不整合(旧ドラフトのハッシュ)を
  発見し修正コミット(README/notesはmain上の最終版が正、
  verify_struct.pyの末尾改行復元、MANIFEST再生成)。
- K3171の番号衝突は丸レーン側で解決済み(彼らがK3172に再採番)
  を確認。
- ~05:15Zのサンドボックスリセットで作業ディレクトリ消失
  (n11レーンも同時刻に記録)。依存3本をmainの2350zキットから
  再取得(sha256一致確認)し、検証器を再構築して全q再実行。
  リセット前後で結果は完全一致。
- 次課題: (b) G[Q][P]=Σ_j E[j][Q]E[j][P]の文字和評価
  (√(t_j−t_P(c))のj和、BRIDGEで障害物がt座標に移った)、
  (c) ker B零和3分割(K3163)のt空間構造への接続、
  (d) 双璧線へのBRIDGE拡張の検証(2350z流デッキ正規化)、
  (e) q=41の分割実行による照合。
