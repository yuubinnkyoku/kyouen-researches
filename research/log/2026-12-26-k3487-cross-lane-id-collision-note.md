# K3487 クロスレーンID衝突の記録と再採番提案（未実行・次回実行に委ねる）

## 何が起きたか

2026-12-26 に、2つの独立した作業がほぼ同時に同じ K 番号 K3487 で main に反映された:

1. **long-lane（2145z）**: 21:30:34Z・コミット 04df16a
   - `research/knowledge/items/K3487-two-token-tail-regime-corollary.md`
   - 2トークン tail 則 R>=x+y+z+1 ⟹ H=(x+y) mod 2 を K0832 レジーム補題の |X|=2
     特化として**証明**した項目（kind: theorem・status: proved・定理照合55,848点）。
   - 同梱: verify_tail_corollary.js・report.md・audit.json・claim・log。
2. **fastlane**: 21:30:57Z・コミット 719bd19（23秒後）
   - `research/knowledge/items/K3487-two-token-y24-parametric-closed-form-fit.md`
   - y=24 parametric closed-form fit（status: observed・engine 85,560点 bad 0）。

両方の item ファイルが main 上に現存する（重複ファイルではなく、別命題の同一番号衝突）。

## AGENTS.md の規約と帰結

- 「統合時に main 上の番号と衝突する新規項目を再採番し、その項目を参照する新規
  relation や Markdown 参照も更新する」「main に既に存在する K 番号は変更しない」。
- long-lane の K3487 が先に main に存在したため、**正典 K3487 = tail 則（証明済み）**。
  fastlane の y=24 fit が衝突する新規項目側で、再採番対象。
- fastlane はその後 K3488（y=25 fit）・K3489（y=26 fit）・K3490（一般y予想）・
  K3491（y=27 fit）を連番で出版しており、K3490 の relations は
  「K3487 = y=24 fit」として参照している（他に K3488/K3489/K3491 の各 report・log にも
  参照の可能性）。高速レーンは数分間隔で push を続けているため、本ノート執筆時点では
  参照影響範囲の完全な確定はしていない。

## 提案（次回のネイティブ実行可能なレーンで実施）

1. fastlane 側 `K3487-two-token-y24-parametric-closed-form-fit.md` を次の空き番号に
   再採番（ファイル名・id フィールド・エイリアス内の自己参照）。
   **注意**: 高速レーンが本ノート執筆時点までに K3488..K3493 および K3500 までを
   消費済み（数分間隔で連番出版が続いている）。再採番は実行時に最新 main で
   空き番号を必ず取り直すこと（本ノートには固定番号を書かない）。
2. K3488/K3489/K3490/K3491 の各 item の relations、および各実験 report.md・log 内の
   「K3487」参照を y=24 fit 指すものだけ新番号に更新（long-lane の tail 則 K3487 を
   指す参照はそのまま）。
3. `uv run --locked python tools/knowledge/build.py` で generated を再生成し、
   `tools/knowledge/check.py`・unittest・`git diff --exit-code -- README.md
   research/knowledge/generated` を実行（AGENTS.md 統合前の確認）。

## なぜ今回実行しないか

- 本セッションは lightweight 実行環境でネイティブ Python/Node が使えず、
  generated 再生成（build.py）が実行できない。item を再採番だけして generated を
  更新しない状態は AGENTS.md の統合手順違反になる。
- fastlane が数分間隔で稼働中であり、K3488..K3491 とその配下の参照を横断して
  書き換えるのは同時書き込み競合のリスクが高い。repo 方針（競合時は無理せず記録して
  次回に回す）に従う。
- なお、本衝突は両レーンの採番時刻差23秒の純粋な競合であり、どちらの成果の内容にも
  問題はない。fastlane の過去の是正実績（facbf2e・K3485/K3486 supersede 修正）と同じ
  統合時是正作業として、どちらのレーンが実施してもよい。

## 影響

- 正典 K3487（tail 則・証明済み）とその検証器・実験は影響を受けない。
- y=23 preflight（同日出版）の tail 帰結参照は正典 K3487 を指しており影響なし。
- 11×11 空盤は UNKNOWN 不変。
