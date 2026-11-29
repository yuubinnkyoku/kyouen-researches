# ag2q-evenchar-u1-complete-caps-20261129

AG(2,16)/AG(2,32) に u=1 の完全 cap が存在することの構成的証明
(K1424 予想C1 の反例) + greedy 統計 + 新予想C1' (u≤2)。

- PROOF.md: 主張・極大性⟺完全性の証明・帰結・統計・制限
- scripts/greedy_u.py: ランダムgreedy極大cap生成とu-hist (impl G)
- scripts/extract_witness.py: witness抽出 (seed決定的)
- scripts/verify_witness_u1.py: 独立検証 (全ペアsecant列挙・別構造)
- out/out_greedy_u.json: greedy統計 (q16 20000 restarts, q32 4000)
- out/witnesses_u1.json: witness 3件 (q16 size10 ×2, q32 size16)
- out/verify_witness_u1.json: 独立検証結果 (3/3 PASS)

宣言log: research/log/2026-11-29-ag2q-evenchar-u1-complete-caps-declaration.md
知識項目 (仮): research/knowledge/items/K1425-ag2q-evenchar-u1-complete-caps.md
