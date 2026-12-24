# oddq-cprime-core-0400z-20261224

0400z 高速レーン (2026-12-24): C' 行列 E_q の 0/1 コア還元 (Lemma CR)、
ker B と零和 3 分割の正確な関係 (バグ修正・完全列挙・正準分割)、
q=41,43,47,53 への証明書拡大。

注意: 本キットは 04:58Z のサンドボックスリセット後に、main push 済みの
K3162–K3164・log と 0300z キットの依存ファイルから再構築した
(経緯は log の主成果 4 を参照)。スクリプトは再構築版だが、
検証ロジックは同じ定式化に基づく。

## 成果の要約

1. **Lemma CR (proved, 初等)**: 任意の ±1 行列 E (次数 h) に対し
   det E = ±2^(h-1)·det(C)。C は E を第1行・第1列 +1 に正規化して
   得られる次数 h-1 の 0/1 行列 (コア)。
   proved な帰結: odd(det E) = ±odd(det C)、
   dim ker2 B(E) ≤ v2(det C) (Lemma SNF K3138 と組み合わせ)。
   等号 dim ker B = v2(det C) は q ≤ 41 で計算確認 (全称主張ではない)。
   全 q<=37 で厳密検証 (outputs/core_all.json)。
   U1 ⟺ det C_q != 0。

2. **det C_q の値 (computed)**: q=3..43 で
   1, 1, 1, -4, -3, 4, -9, 49, -125, 9409(=97^2), 326041(=571^2),
   322580(=2^2·5·127^2), -1121481(=-(3·353)^2)。
   0/1 行列として極端に小さい (q=37 で Hadamard 型上界より 13 桁小)。

3. **SNF(C_q) 構造 (computed、2 種の独立 SNF 実装で一致)**:
   SNF(C_q) = [1^(n-2), γ, δ] (n = h-1) で最後の 2 因数以外は全て 1。
   γ = δ (奇数部平方) は q=5,7,11,17,19,23,31,37,43
   (q=43 は [1^19, 1059, 1059])、例外は q=13 ([1^5, 3])、
   q=29 ([1^12, 5, 25])、q=41 ([1^18, 254, 1270] 非ペア)。
   γ = δ のとき coker(C_q) ≅ (Z/γ)²。outputs/snf_core.json。

4. **MC 基準線と maxdet アーティファクト (05:4xZ 精緻化)**:
   小サイズのランダム ±1 でも「奇数部平方」は高頻度
   (n=6: 110/117, n=8: 126/143, n=10: 132/177、非特異サンプル分母)。
   ただしこの高率は maxdet アーティファクト: m=n-1 が小さいと
   |det C| ≤ maxdet(m) で奇数部がほぼ 1 に限定される。
   m=4 完全列挙 (exact): 非特異 22560/65536、det 分布 {±1: 10020,
   ±2: 1200, ±3: 60}、P(奇数部平方|非特異) = 22440/22560 = 0.994681、
   det odd 総数 20160 = prod(2^4-2^(i-1)) で F_2 非特異公式を検証。
   → 小サイズ基準線は E_q サイズに外挿できない。
   **サイズ相当基準線 (mc_sizematched.json、05:5xZ)**: m1 は
   n=6..22 で 94.0, 88.1, 74.6, 56.4, 36.1, 21.4, 12.8, 8.1,
   2.7, 2.7% と単調減衰。ランダム奇数部の中央値は n=20..22 で
   2^9..2^10 (最大 2^16 未満) で「平方確率 ≈0」は誤り (数 % 台)。
   q=31 (21.4%), q=37 (≈10%), q=43 (2.7%) の平方ヒットはサイズ相当
   でも濃度が高く、q=43 の 1059^2 ≈ 2^20.1 はランダム 300 サンプルの
   奇数部最大を超える。E_q に確実に特殊なのは 2 進側: dim ker B = 0 が
   q≤43 の 13 素数中 10 (基準線は P(det C 奇数) = prod(1-2^-i)
   ≈ 0.289 と厳密)。outputs/blocks_all.json (分母バグ修正済み、
   valid_nonsingular フィールド)。

5. **零和 3 分割 ⟷ ker B (computed, バグ修正済み・完全列挙)**:
   q=11,17 では ker B の基底サポートが T の一意な零和 3 分割の
   2 ブロック和に一致。q=23 (3 分割 20 個), q=29 (146 個) は分割が
   存在しても ker B = 0 (非十分性)。(0330z 旧記録の 7/53 は旧 A5
   列挙バグの誤り、2 種の独立アルゴリズムで 20/146 に確定。)mod 4 行和判定 (proved, B の構成から直接):
   v ∈ ker B ⟺ |supp v| 偶数 かつ supp 上の全行和が mod 4 で合同。
   **q=41: 零和 3 分割は 39824 個 (exact)、うち 2 ブロック和が ker に
   入るのは 120 個、3 つの 2 ブロック和すべてが ker に入る (full-lift)
   は正準分割 (ker から定まる) ただ 1 個。**
   outputs/zerosum_partitions.json。

6. **q=41,43 証明書拡大 (computed、47/53 は環境制約で未抽出)**:
   outputs/ext_seq.json。**q=41 完了**: det E = 2^22·5·127²、
   det F ≠ 0、**dim ker B = 2 (q=41 は q=17 以来の影例外素数)**。
   v2 等式 22 = 20+2 ✓、det C = 322580 = 2²·5·127²、
   v2(det C) = 2 = dim ker B (K3162 帰結の検証 ✓)。
   **q=43 完了**: det E = 2^21·1059²、det C = -1059² (奇数部が再び
   平方)、dim ker B = 0 (3∤h 予想どおり)、v2 等式 21 = 21+0 ✓。
   q=47,53 は extract 時に memcg OOM (RSS≈1.03GB) で抽出不能。
   次回実行にはストリーミング抽出器かメモリ上限引き上げが必要。

7. **閉形式探索の負の結果 (リセット前のセッション記録から)**:
   charpoly(E_q) は偶でない (±λ 仮説否定)。X[j][P] = f(t_row, t_pair) は
   well-defined だが f は Möbius でも候補不変量を通る因子分解でもなく、
   χ(f) は差形式・Carlitz 形式でもない (q=7,11 全探索)。
   C+C^T はフルランク、整数 skew Ω で C^TΩ=ΩC は存在せず。

## ファイル

- scripts/cprime_core.py: コア還元の検証・解析 (CR1–CR4 + 奇素数 corank)
- scripts/cprime_snf_core.py: SNF(C_q) (整数・Fraction の 2 実装突合せ)
- scripts/cprime_blocks.py: ker_from_3part 照合 + MC 基準線
- scripts/q_zerosum_partitions.py: 零和 3 分割の完全列挙・ker lift 分類
  (k=0,1,3)・正準分割・サポート分割数 (q=5..41)
- scripts/cprime_extend.py: q>=41 拡張ドライバ (逐次 1 レーン、
  既存 q の skip 機能つき。メモリ上限のため並走禁止)
- 依存 (0300z キットから変更なし): cprime_data.py, cprime_gram.py,
  cprime_full.py, cprime_reduce.py, cprime_shadow_kernel.py,
  cprime_chars.py, cprime_e4.py
- 依存 (他キットから): oddq_norm_model.py, oddq_norm_model_fast.py,
  oddq_census_q19.py (cprime_data の import 先)
- outputs/core_all.json: コア還元の全検証データ (q<=43)
- outputs/snf_core.json: SNF(C_q) (q<=43、2 実装突合せ)
- outputs/blocks_all.json: ker_from_3part + MC 基準線 (分母バグ修正済み)
- outputs/mc_sizematched.json: サイズ相当 MC 基準線 (n=6..22 の m1 減衰
  カーブ、奇数部ビット長統計)
- outputs/zerosum_partitions.json: 零和 3 分割の完全列挙 (q=5..41)
- outputs/ext_seq.json: q=41,43 (完了)。47,53 は memcg OOM で抽出不能
- notes/notes-0400z.md: 数学的詳細 (リセット後の再構築版)

## 再現

    python3 scripts/cprime_core.py outputs/reg_core.json \
        outputs/cprime_small.json outputs/cprime_big.json outputs/cprime_q37.json
    python3 scripts/cprime_snf_core.py outputs/reg_snf.json \
        outputs/cprime_small.json outputs/cprime_big.json outputs/cprime_q37.json
    python3 scripts/cprime_blocks.py outputs/reg_blocks.json \
        outputs/cprime_small.json outputs/cprime_big.json outputs/cprime_q37.json
    python3 scripts/q_zerosum_partitions.py outputs/reg_parts.json \
        outputs/ext_seq.json outputs/cprime_small.json outputs/cprime_big.json
    python3 scripts/cprime_extend.py outputs/reg_ext.json 41 43 47 53

(q=41..53 の extract は 1 プロセスずつ。並走・重い計算との並行は
メモリ上限 (memcg) で OOM kill される。詳細は log の教訓。)

## 主張の区別

- proved: Lemma CR、mod 4 判定、dim ker B ≤ v2(det C)、
  (既存) Theorem SR / Lemma SNF。
- computed (有限完全): det C 値、SNF(C_q)、ker B 次元、零和 3 分割の
  完全列挙・正準性 (q=41)、q<=43 証明書、m=4 完全列挙基準線
  (0/1 4x4 65536 個、±1 3x3/4x3 特異率)。
- 環境制約: q=47,53 の extract は memcg OOM で不可能 (本サンドボックス)。
  「抽出不能」は数学的結論ではなく実行環境の制約。
- heuristic/baseline: MC 基準線 (ランダム ±1 との比較)。
- 未解決: det C_q の一般公式、dim ker B の一般則 (等号の全称化を含む)、
  U1/U2 の全称証明、正準分割の零和性の一般証明。
