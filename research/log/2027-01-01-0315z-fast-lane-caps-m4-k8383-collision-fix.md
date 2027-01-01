# 2027-01-01 0315z fast lane — K8383 番号衝突の解消 (定理EXITL46-P を K8384 に再採番)

## 発見

- 0245z レーンが RAW-STEP-3-M3 を **K8383** として出版 (b87aafe2, 03:09:46Z)。
- 0225z レーンが 定理EXITL46-P を **K8383** として出版 (1f2ba0ac, 03:11:46Z)。
- この2分差により **main 上に K8383 が2項目共存する番号衝突**が発生していた
  (K8383-caps-m4row-rawstep3-m3.md と K8383-caps-m4-exitl46-phase.md)。
- 0225z レーンの空き確認 (f73cdbb7, 03:07:11Z) は b87aafe2 の2.5分前で、
  kit 出版 e8c82718 (03:09:52Z) は b87aafe2 の6秒後だったが衝突に気づけず。

## 解消 (本レーン・0315z)

- AGENTS.md 統合規約「main に既に存在する K 番号は変更しない・衝突した新規項目を
  再採番」と K8337/K8345/K8350 の後着再採番 precedent に従い、
  **後着の定理EXITL46-P を K8384 に再採番** (先着の RAW-STEP-3-M3 が K8383 を維持)。
- 変更4ファイル + 新規1ファイル (単一コミット):
  - K8383-caps-m4-exitl46-phase.md → **K8384-caps-m4-exitl46-phase.md** に改名
    (id・見出し・topics (renumbered-k8383-to-k8384-collision-rawstep3-m3 追加)・
    scope/body の再採番注記を2段階再採番に更新・数値・定理本文は無変更)
  - 0225z log (タイトルと再採番節に第2段を追記)
  - L(46) kit README (item 行を K8384 に更新)
  - L(46) kit MANIFEST.sha256 (README hash を更新)
  - 本 log (新規)
- 旧 K8383-caps-m4-exitl46-phase.md は別コミットで削除。
- 参照調査: K8376/K8310/K8338/K8380..K8382 items・adapt-event log・predict log は
  EXITL46-P の K8383 を参照していない (全件 grep・hits 0)。0245z レーンの
  K8380〜K8383 (RAW-STEP-3 系) の相互参照は K8383-rawstep3-m3 側のみで無影響。

## 教訓 (0225z レーンの教訓を強化)

- 仮番号の空き確認は kit/K item 出版の直前だけでは足りず、**push 直前 (秒単位)
  に再実施**しないと同一分内の他レーン出版と衝突しうる。kit 出版 (03:09:52Z) は
  相手の K8383 出版 (03:09:46Z) の6秒後だった — kit 出版後にも main を取り直せば
  検出できた。
- claim-first プロトコルはスコープの重複を防ぐが、**番号の重複は防がない**。
  番号は claim 時の暫定値にすぎず、最終 push の直前に最新 main で空きを確認して
  確定させるべき。

## エピステミック状態

- check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
  generated 領域 (root README.md・research/knowledge/generated/) は本変更後に
  所有者環境で再生成が必要 (K8376 以降の項目が未反映のまま)。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 判定は chain-owner 専権。
