---
id: K8457
title: "Theorem T15-EXACT (K8451) の独立交叉検証: 1500z レーンが K8450 の k=15 覗き予報から並行・独立に導出した T15-EXACT 検証キット (89,324チェック・8ゲート ALL PASS・md5 5c6a28b27ad660439efedfea33b30358) と 1445z レーン出版キット (88,532チェック・md5 bc5c32659aa54198a4b5e221260bcc5b) の完全ピン一致 — 出版キットは fetch-back 再実行で byte-exact 再現 (スクリプト sha256 一致・出力 md5 一致)、d₁₅ 例外値5点・k=16 覗き pin 8点・Q15 lead 3·15¹⁵(a−5)・a₀(15)=40・TT-POS-T15 一様基底17・例外 (16,15) s_min=14・w(16)=3 の全共有数学対象が2つの独立導出間で一致。2レーン・2キット・1定理の二重独立導出"
kind: verification
status: verified
topics: [caps-counting-class-theory, cross-divisor-problem, t0-column, independent-verification, taylor-certificate, k8451-xcheck, double-derivation]
relations:
  - verifies K8451
  - related K8450
  - related K8455
scope: |
  K8451 (Theorem T15-EXACT・1445z レーン・commit 7819dbf2) の
  独立交叉検証。1500z レーンは K8450 の k=15 親き予報 (w(15)=3・
  例外3行 a=16,17,18) を受けて、1445z レーンの出版を知らずに
  T15-EXACT を並行導出し、独自の検証キットを生成・全ゲート
  パスさせていた。発見後の交叉検証で (1) 出版キットの fetch-back
  再実行が byte-exact に再現、(2) 2つの独立導出の全共有ピンが
  一致、したことを記録する。
content: |
  **T15-EXACT 独立交叉検証 (1500z レーン・2027-01-01)**:

  1. **出版キット再実行**: research/experiments/
     caps-m4row-t15exact-20270101/scripts/verify_t15exact.py
     (sha256 65cde5d9f8aca4d6112ab7eb99f35578d93fc7318b818b2d861e
     1cc19322da8a・MANIFEST 一致) を取得・ローカル再実行し、
     出力が出版物と byte-exact 一致 (all_pass true・88,532
     チェック・md5 bc5c32659aa54198a4b5e221260bcc5b)。
  2. **独立導出キット**: 1500z レーンのキット
     (research/experiments/caps-m4row-t15exact-xcheck-20270101/) は
     8ゲート ALL PASS・89,324チェック・決定論的 md5
     5c6a28b27ad660439efedfea33b30358・tamper 10/10 fail-closed。
     t14 キットをテンプレートに同じパイプラインで独立生成
     (Q15C 補間導出・C15+Taylor 基底スキャン・EXC1615・G15-POS
     E40 証明書・D15 スライス・B15 係数)。
  3. **全共有ピン一致**: d₁₅(16,1) = −36227164699934208000、
     d₁₅(16,2) = −7721807769630130176000、
     d₁₅(17,1) = −887169141124890624000、
     d₁₅(18,1) = −7477225293617823744000、
     d₁₅(19,1) = 305482708351018598400000 (清浄)、
     k=16 覗き pin 8点 (d₁₆(17,1)..d₁₆(20,2))、Q15 lead
     1313681671142578125(a−5) = 3·15¹⁵(a−5)、a₀(15) = 40 =
     ⌊ln15/ln(15/14)⌋+1 (THRESH-FLIP 第8消費)、TT-POS-T15
     一様 Taylor 基底 17 (t+2 型)、例外 (16,15) の s_min=14
     全正証明書、w(16)=3 (k=16 覗き) — すべて2導出間で一致。

  **帰結**: T15-EXACT は2つのレーンが独立に導出し、互いの
  キットが全ゲートをパス、全共有数学対象が一致した。
  1500z レーンの導出は K8450 の予報のみから行われた
  (1445z 出版の参照なし・発見は自キット完成後)。

  **限界**: 両キットは同一repoエンジン (K8406 Q_poly) を
  基底に使用するため「エンジンからの独立」ではない。
  独立性はキット構築・オブジェクト導出・証明書生成のレベル。
  11×11 空盤は UNKNOWN のまま。verdicts 不消費。
