# 一般偶数q Coxeterトーラス不変 census の全称証明 — 1238z 2026-12-23

高速レーン 1238z セッション。前セッション 1212z (K3049) が
q = 4, 8, 16 の完全列挙で決定し「一般偶数 q への拡張」を予想と
して分離していたものを、GF(q²) ノルム模型内で全称証明した。
K item: K3050。

## やったこと

1. **着手判断**: K3049 の scope/evidence を再読し、(a) 予想が
   「同じ構造・個数 C(q/2, ⌊m/2⌋)」として明示済み、(b) K1732
   完成予想の偶数 q ケースがこの予想の系になる、(c) ktpi・
   n11 battery・丸レーンいずれも不接触、を確認。K3049 の
   companion 行列模型 (線形解法で A を構成) をやめて
   GF(q²) ノルム模型 (B = Tr_{K/GF(q)}(x^{q²}y + xy^{q²)}) に
   切り替えると全偶数 q で統一的に扱えることを確認して着手。
2. **模型の設計 (normmodel.py)**: σ = ω^{q²−1}、ラベル =
   N_{E/K}(x) の g₂ 離散対数 mod (q+1)。点軌道 P_i が
   ラベルでちょうど分かれ、⟨1⟩ 鉛筆 (L_∞ = PG(K) + ζ-線
   L_ζ = ⟨1, ζ+v⟩) が直線軌道の代表系になる。κ(c,β) =
   Tr(c⁻¹β)/Tr(c⁻¹) ∈ GF(q) で n_{iζ} = 2[trq2(κ) = 0]。
   実装中のバグ: κ は GF(q) 値なので判定のトレースは
   trq2 (GF(q)→GF(2)) でなければならず、絶対跡
   Tr_{K/GF(2)} を使うと q = 4 で n が合わず即座に発覚・修正。
   **GF(q) 値のトレース判定は段を明示する**。
3. **構造定理の証明 (notes §0-6)**: 自由性 (固有値は
   σ^{kq^j}、GF(q)* に入れば位数が gcd(q−1, q²+1) = 1 に
   强制)、鉛筆代表系 (Tr_{E/GF(q)}(σ^{−k}) = 0 を Frobenius
   共役でグループ化すると σ^k + σ^{−k} ∈ GF(q) ⟹ σ^k ∈ K*
   ⟹ σ^k = 1)、点軌道 = 楕円 2 次曲面 (零点数 q³−q²+q)、
   P_0 = ovoid (β_ζ ∉ GF(q) ⟺ Tr_{K/GF(2)}(α) = 1)、
   κ 恒等式 (κ(c,β)+κ(c⁻¹,β) = Tr_{K/GF(q)}(β)) から
   n_{iζ} + n_{−iζ} = 2、Frobenius F の直線ペア化
   (F(L_ζ) = L_{ζ^q+A}、固定余集合なし)。
4. **決定的な崩壊の発見 (notes §7)**: t_i(ζ) =
   Tr_{K/GF(2)}(z_i β_ζ) を展開すると Tr(z ζ²) = Tr(z^{1/2} ζ)
   (char 2) で ζ² 項が線形に落ち、t_i(ζ) = Tr(w_i ζ) + τ_i
   (w_i = z_i^{1/2} + z_i) のアフィン形式になる。ε_i は
   GF(2)^m 上の文字 × 定数。
5. **衝突補題 (notes §8)**: z_c = z_d ⟺ d/c ∈ GF(q)*、
   z_c + z_d = 1 ⟺ cd ∈ GF(q)*。w_c = w_d ⟺ z_c + z_d ∈ GF(2)
   なので c_i = g₂^i では w_{c_i} = w_{c_j} ⟺ j = ±i。
   これが Gram の対角性の全て。
6. **Gram 定理と census 定理 (notes §9)**: 文字直交性から
   ΣΣ^T = (q/2)I、|det Σ| = (q/2)^{q/4} = 2^{(m−1)2^{m−2}}。
   m-ovoid 条件 Σ d_p ε_{i_p}(r_λ) = 0 が d = 0 を強制し、
   解は V 族のみ・個数 C(q/2, ⌊m/2⌋)。m-cover 側は
   P = Lm 補題で点側に帰着し Σ^T e = 0 から同じ結論。
   K1732 偶数 q ケースが系として定理化。
7. **検証の階層化 (stage1-4)**: stage1 は模型恒等式を
   q = 2..256 で要素検算 (n_direct == n_formula、ペア和、
   κ 恒等式、F 作用、α 独立性)。stage2 は Gram = (q/2)I、
   |det| を Bareiss 厳密 + 3 素数合同で照合 (2^0, 2^1, 2^4,
   2^12, 2^32, 2^80, 2^192 と全一致)、全余集合での文字分解、
   z-補題 (q ≤ 32 全探索、64/128 は seed 固定 4000 対)。
   stage3 は幾何との橋を要素レベルで (q ≤ 8 は点対全列挙で
   直線構築、q = 16 は鉛筆+軌道に全直線等方性検査):
   模型鉛筆線 = 幾何鉛筆線、census 全解を全直線和/全点被覆数
   で検算し K3049 公刊値と完全一致。stage4 は census 表
   q ≤ 128 と K3049 照合。すべて ALL PASS。
8. **α・生成元独立性 (notes §10)**: α の取り替えは
   ζ-余集合の F-同変全単射で吸収 (Σ は列置換を除き不変)、
   生成元の取り替えはラベル置換。stage1 で複数 α による
   行マルチセット一致を q = 2..256 で検証。
9. **出版**: K3050 item (kind: proposition, status: proved)、
   キット evenq-singer-general-1238z-20261223 (scripts 6 本、
   notes に完全証明、outputs に 4 JSON + 実行ログ + MANIFEST)、
   claim、本 log を main に直接 push。
10. **q=256 延長 (出版後の追加検証)**: stage1/2/4 を q = 256
    (GF(2^18) 表実装) まで延長。stage1 模型恒等式 PASS、stage2 は
    Gram = (q/2)I = 128I 厳密・|det Σ| = 2⁴⁴⁸ (Bareiss 厳密値が
    135 桁で (q/2)^{q/4} と一致・3 素数合同も一致)・文字分解・
    z-補題 (seed 固定 4000 対) 全 PASS、stage4 census 表に
    C(128, ⌊m/2⌋) を追加。kit scripts/notes/README/K3050 を
    q ≤ 256 に更新して追加コミットで出版。

## 限界

- census は σ 不変という制約つき。m-ovoid 全体の分類では
  ない (K3050 scope に明記)。
- 幾何学的要素列挙検証は q ≤ 16 まで。q = 32, 64, 128, 256 の
  census 値は定理の帰結であり、模型レベル検証 (stage1/2) は
  q ≤ 256 で実施済み。
- 奇数 q ≥ 11 の K1732 ケースは未解決のまま (別レーン候補)。
- 11×11 レーンへの接続: なし (W(3,q) 幾何)。方法論として
  「軌道 census は必ず要素レベル検算」は K3049 §7 と共通。

## 並走確認

- 出版前に main を再 fetch: 最新 36ccfd0e47 (13:12:08Z) は
  n11 battery (9244 closure / 9303 stake / 8910 xcheck) のみで、
  本項目領域 (even-q / W(3,q) / m-ovoid) への触接なし。
  直前の items commit は 1212z の K3049 (9a69344f14)。
- K3050 の空番を search_code ("K3050" のヒットは 1212z log 内の
  「K3049 の空番確認時に K3050 も total 0 だった」という言及
  のみ) + 実パス不在プローブ
  (research/knowledge/items/K3050-even-q-singer-torus-general.md
  の 404) で確認。
- push は 3 commit に分割 (キット前半 / キット後半 / item+claim+log)、
  push 後に fetch-back で SHA 照合。K3050 の kind を初回 theorem から
  SCHEMA.md 語彙の proposition に訂正 (1 commit)。q=256 延長は
  さらに 2 commit (kit 更新 + K3050/log 更新)。
