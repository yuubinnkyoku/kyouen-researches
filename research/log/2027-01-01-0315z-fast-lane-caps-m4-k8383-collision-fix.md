# 2027-01-01 0315z fast lane — K8383/K8384 番号衝突の解消 (定理EXITL46-P を K8385 に再採番・3段階)

## 発見 (第1衝突・K8383)

- 0245z レーンが RAW-STEP-3-M3 を **K8383** として出版 (b87aafe2, 03:09:46Z)。
- 0225z レーンが 定理EXITL46-P を **K8383** として出版 (1f2ba0ac, 03:11:46Z)。
- 2分差で **main 上に K8383 が2項目共存** (K8383-caps-m4row-rawstep3-m3.md と
  K8383-caps-m4-exitl46-phase.md)。0225z の空き確認 (f73cdbb7, 03:07:11Z) は
  b87aafe2 の2.5分前で、kit 出版 e8c82718 (03:09:52Z) は b87aafe2 の6秒後
  だったが衝突に気づけず。0245z M4 log もこの二重使用を観測し記録していた。

## 解消 (本レーン・0315z)

- AGENTS.md 統合規約「main に既に存在する K 番号は変更しない・衝突した新規項目を
  再採番」と K8337/K8345/K8350 の後着再採番 precedent に従い、後着の
  EXITL46-P を第2段で K8384 に再採番 (9e0a762f, 03:21:51Z)・旧
  K8383-caps-m4-exitl46-phase.md を削除 (9ee57603, 03:22:02Z)。

## 発見 (第2衝突・K8384)

- 第2段の push の**4分前に** 0245z レーンが RAW-STEP-3-M4 を **K8384** として
  出版 (217cb85e, 03:17:48Z) しており、第2段も番号衝突となっていた
  (K8384-caps-m4row-rawstep3-m4.md と K8384-caps-m4-exitl46-phase.md)。
- **本レーンの失敗**: 第2段の空き確認は自ファイル名
  (K8384-caps-m4-exitl46-phase.md) の 404 確認のみで、直前コミット一覧で
  最新コミット (217cb85e) を「最新 main の確認」として取得しながら、その追加
  ファイル一覧に K8384-caps-m4row-rawstep3-m4.md があることを見落とした。
- 0245z M4 log はこのケースを予見しており「**K8385 以降へ** (K8384 は本次の
  rawstep3-m4 が使用)」と明記・0225z レーンの次回実行での解決を期待していた。

## 最終解消 (第3段・K8385)

- 本レーンが EXITL46-P を **K8385** に再採番 (K8385-caps-m4-exitl46-phase.md)。
  空き確認は (1) 最新コミット群の追加ファイル一覧に K8385+ の item がないこと、
  (2) 自ファイル名の 404、の2点を実施後に push。
- 変更: item 改名 (id・見出し・topics・再採番注記を3段階再採番
  K8380 → K8383 → K8384 → K8385 に更新・数値・定理本文は無変更)・
  0225z log (第3段追記)・kit README (item 行)・MANIFEST (README hash)・
  旧 K8384-caps-m4-exitl46-phase.md は削除。
- K8383-caps-m4row-rawstep3-m3 (K8383) と K8384-caps-m4row-rawstep3-m4 (K8384) は
  それぞれ先着番号を維持・内容無変更。

## 教訓 (他レーンの教訓を統合・強化)

1. **番号の空き確認は自ファイル名の 404 確認だけでは不充分**。最新コミット群の
   追加ファイル一覧にその番号の item がないことまで確認する (第2段はここで
   失敗: 「最新 main を取り直した」だけでは足りず、中身を見る必要がある)。
2. **push 直前 (秒単位) に再実施**。kit 出版 → K item 出版の間にも他レーンの
   出版が入る (0225z は kit 出版が相手の6秒後だったのに気づかなかった)。
3. claim-first プロトコルはスコープの重複を防ぐが番号の重複は防がない。
   番号は claim 時の暫定値にすぎず、最終 push 直前に最新 main で確定させる。
4. 衝突が発生したら後着が直ちに再採番する (AGENTS.md)。次レーンは本 log の
   K8385 を参照 (K8385 = 定理EXITL46-P・L(46) 完全分類)。

## エピステミック状態

- check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
  generated 領域 (root README.md・research/knowledge/generated/) は本変更後に
  所有者環境で再生成が必要。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 判定は chain-owner 専権。
