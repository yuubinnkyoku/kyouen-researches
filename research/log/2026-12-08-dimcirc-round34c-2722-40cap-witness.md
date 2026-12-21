# dimcirc round34c (2026-12-08): K_circ(2,7,22) ≥ 40 — 40点 witness・セル {40,41}

高速レーン round34 の第 3 成果（K1893 出版後に継続実施）。対象は
b=7 列の未着手セル m=22。成果は 3 項目: 40点 witness 1本（三重検査
PASS）・witness の B(2,7,22) 極大性（k=1 完全 addable scan）・
T=41 SA 8M iteration 陰性（ヒューリスティック）。K item は K1894。

## 経緯

1. **カタログ生成**。cat_2_7_22.json を box_catalog.js で生成
   （308点・478,263 quads）。box_catalog.js は (2,7,10)/(2,7,19)
   既刊値で較正済み。
2. **T=41 SA 2 run 陰性**。seed 12345/777 各 2M、best = 4/2。
3. **T=40 SA 発見**。seed 777・iter 512,974（wall 約 34 秒）で
   40点 witness を発見。直後の三重検査・極大性 scan まで完了。
4. **サンドボックスリセット発生**。T=41 seed 31337 の実行中に
   リモート実行環境がリセットされ、ローカル作業ディレクトリ
   （カタログ・witness・スクリプト）が消失。publish 済みの
   K1892/K1893 関係は無影響。
5. **ツールチェーン再取得**。スクリプト 8本を GitHub から
   get_file_contents で取得し直し（result.content[1].resource.text
   経路・blob sha1 全本で GitHub と一致。anneal_2bm_any2.js は
   42fb1073 で published 値と一致）。quad_geometry.js・
   box_catalog.js・witness_check.py は dimensional-circle-kyouen-20261206
   の scripts/ から、他は dimcirc-b7-round10-20261207 の scripts/ から。
6. **witness 再構成と全検査やり直し**。witness は SA stdout の id 列
   から再構成。cat_2_7_22.json を再生成（同一: 308点・478,263 quads）し、
   catalog-free Fraction C(40,4)=91,390 組 0 違反・catalog 交差
   contained=0・構造 プロファイル (12,2,0,0)・Sum2 38 distinct・
   max 41 = 2m−3・極大性 addable=0 をすべてやり直して同一結果。
7. **T=41 追加 2 run 陰性**。seed 31337（best=5）・seed 121212
   （best=3）。計 4 run 8M iteration すべて不発。T=41 の必要条件
   プロファイルは (13,1,0) の 1 つのみ（Sum2 40/41・14 行中 13 行
   3 点詰め）— b=7 列で初の単一プロファイル k=0 セル。
8. **派生 witness**。transpose_2bm.js で (2,22,7) ≥ 40（K1858・
   実際は等号）。crossb_embed.js で (2,8,22)/(2,9,22)/(2,10,22)
   ≥ 40（K1857）。すべて catalog-free 検査 safe。

## 検証の開示事項

- wcheck27.py はレポートに stale な "round27" ラベルを出力するが
  （wcheck_2722_40.json 参照）、既刊と同型の既知の問題で、検査内容
  自体には影響しない（参照カタログは cat_2_7_22.json）。
- witness の provenance: 発見はリセット前、検査はリセット後の
   再構成に対する全やり直し（sa_negative_2722.json の
   provenance_note に明記）。
- check.py/build.py は未実行（sandbox に repo checkout がない・
  本レーンの慣例どおり K item と log で開示）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- worklist README への集約は AGENTS.md の「巨大共有 Markdown へ
  集約しない」方針により見送り。

## 出版

- K item: research/knowledge/items/K1894-2bm-2722-40cap-witness.md
- 実験出力 8ファイル: research/experiments/dimcirc-b7-round10-20261207/output/worklist/
- 単一コミットで main に直接反映（branch/PR なし・AGENTS.md 方針）。
  push 直前に list_commits で最新 main を再取得し、K1894 の並走競合を
  確認（19:09Z 時点で K1893 correction が最新・K1894 未使用を確認）。
