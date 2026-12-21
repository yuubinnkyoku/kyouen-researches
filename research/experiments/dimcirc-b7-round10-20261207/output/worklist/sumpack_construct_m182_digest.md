# sumpack_construct m=182 digest (2026-12-08 round18)

`sumpack_construct_m182.jsonl`（全 16,652 セルの構成記録・1.5MB）の集計。
完全なセル毎記録はサイズのため repo に入れていない。
`node scripts/sumpack_construct.js output/worklist/sumpack_r3bases.json 182`
で決定論的に全件再生成できる（基底 sumpack_r3bases.json と構成エンジンを同梱）。

- 総セル数: 16,652（1 ≤ b ≤ m ≤ 182）・verify OK 16,652 / 16,652（全件・JS エンジン内蔵検証）
- 構成方法 (`how`) 内訳:
  - L1-R1-explicit: 362（regime 1 m ≤ b+1 の明示構成）
  - L3-base-3b-1: 60・L3-base-3b: 60・L3-base-3b+1: 60（regime 2 の最小 b 基底 m ∈ {3b−1,3b,3b+1}）
  - L4-breduce-A: 10,621・L4-breduce-BtoA: 119（regime 2 の b 帰納伝播）
  - L2-R3-embed: 5,370（regime 3 (b,3b+2) 基底への単調埋め込み）
- profile 内訳: R1 362・A 10,800・B 120・R3 5,370
- 独立検証: `sumpack_construct_verify.py`（Python 再実装・移動補題を Lemma 文から再導出・
  JS とコード非共有）も同一の 16,652 セル + 基底 60 個を再構成・再検証して ALL PASS。
