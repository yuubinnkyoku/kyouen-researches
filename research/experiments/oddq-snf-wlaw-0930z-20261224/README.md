# oddq-snf-wlaw-0930z-20261224

高速レーン 0930z セッション (2026-12-24)。0830z 残課題 (a'') SNF(M'_q)
直接計算・(b) w-法則の正しい一般形、と q=61 抽出。

## 内容

1. **SNF(M'_q) 完全表 (K3178)**: `scripts/snf_table.py` →
   `outputs/snf2_all.json`。q=3..61 全 17 素数。q=59 は
   [1^26, 2, 2, 17900, 17900] (初の 4 整除不変因子) で CR3 ギャップは
   e2 = [1,1,2,2]。SNF 理論枠組み (dim ker B = #偶数不変因子・
   gap = Σ(e_i−1)) は proved。新予想 CR3-K (v2(det C) = k(k+1)、
   e2 = [1,1,..,k,k])。
2. **普遍 w-法則 UW (K3179)**: `scripts/analyze_wlaw.py` →
   `outputs/wlaw_decomp.json` (E レベル・χ(−1) 因子・対角込み・
   q=3..61 で 0 失敗)、`scripts/xlaw.py` → `outputs/xlaw.json`
   (X レベル・−R 平方・q≤19)、`scripts/phi_toolkit.py` →
   `outputs/phi_toolkit.json` (φ-toolkit 5 補題・q=3..31 ALL PASS・
   u_P 非定数性)、`scripts/lambda_probe.py` →
   `outputs/lambda_probe.json` (λ レベル帰着・連鎖整列・
   整列時フリップパリティ・q=5..19)。
3. **q=61 抽出**: `outputs/cprime_data_q61.json`・
   `outputs/cprime_core_q61.json`・`outputs/extract_q61.log`
   (extract_q59.py 61 — 0830z キットの GF4Lite2 3-fix スタックを
   argv q=61 で再利用)。
4. **det F kernel 構造 (追記・K3164)**: `scripts/detf_kernel.py` →
   `outputs/detf_kernel.json`。q≡1 mod 4 の全 8 素数 (5..61) で
   dim ker2 F = 1・核は全 1 ベクトル、v2(det F) = 1 (q≡5 mod 8) /
   2 (q≡1 mod 8) ⟹ SNF(F) の 2-部は [2] / [4]、
   det F の平方自由核は {2,3} のみ (m ∈ {1,3}・3 は q=37,61)。
5. **UW 系バンドル (追記・K3180)**: `scripts/uw_corollaries.py` →
   `outputs/uw_corollaries.json`。UW-X (UW と同値): X[j][P] :=
   E[j][P]·E[ρj][P] は s-同変 (X[j][sP] = χ(−1)X[j][P])。
   q≡3 mod 4 系: G[P][sP] = 0・R[j][ρj] = 0・rprod/cprod の
   χ(2) 法則。q≡1 mod 4 系: RP-FIX・CP-FIX (不動ペア P0・不動行 j0)。
   全て UW ⟹ 系 として proved、17 素数で 0 失敗。

## 実行方法

依存スクリプト (MANIFEST-dependencies.txt) を scripts/ に置いた後:

    python3 scripts/snf_table.py        # outputs/snf2_all.json
    python3 analyze_wlaw.py             # outputs/wlaw_decomp.json
    python3 xlaw.py                     # outputs/xlaw.json
    python3 phi_toolkit.py              # outputs/phi_toolkit.json
    python3 lambda_probe.py             # outputs/lambda_probe.json (q<=19 模型)
    python3 detf_kernel.py              # outputs/detf_kernel.json (追記)
    python3 uw_corollaries.py           # outputs/uw_corollaries.json (追記)
    python3 scripts/extract_q59.py 61   # q=61 抽出 (0830z キット)

snf_table.py・analyze_wlaw.py は抽出データ JSON
(cprime_small/big/q37.json・ext_seq.json・cprime_data_q47/53/59/61.json)
を outputs/ に要求する。xlaw.py は chars_small/big.json、
phi_toolkit.py は cprime_small/big/q37.json、lambda_probe.py は
模型構築 (oddq_norm_model_fast) を要求する。detf_kernel.py は
cprime_full (build_F)・cprime_shadow_kernel (gf2_kernel) と
q≡1 mod 4 の全抽出データ JSON を要求する。uw_corollaries.py は
全 17 素数の抽出データ JSON のみを要求する (依存スクリプトなし)。

## 検証状態

- SNF 表: q≤43 は 0400z snf_core.json (2 実装一致) と全件一致。
- UW: E レベル 0 失敗 (4411+ ケース)。旧 N10 符号は q≡1 mod 4 で
  全敗 (= +1 分岐確認)。S1/S1b/D1 は診断として失敗数を記録
  (負の結果)。λ 再構成 E は模型 E と全点一致 (q≤19)。
- q=61: 抽出ログ・det E/det C/dim ker B/det F は notes §3。
- det F kernel: 8/8 素数で dim ker2 F = 1 (全 1 ベクトル)・
  v2 パターン・{2,3} 核。計算観察 (全称主張ではない) は notes §5。
- UW 系バンドル: UW-X・GRAM-ZERO・RG-ZERO・RP/CP-CHI2・RP/CP-FIX は
  全て「UW ⟹ 系」として proved (§6)。1 ∈ ker2 F は proved (§5.1)。

詳細は notes/notes-0930z.md。
