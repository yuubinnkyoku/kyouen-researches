---
id: K1790
title: 平面 K_2D(7,16)=21=3a・m_stab(7)=16=2a+2 の確定。飽和則予想 m_stab(a)=2a+1 の第2反例（a=7）。(7,15)=20・(7,14) の 3a 非存在（有限完全列挙）。pack_enum2 の2バグ（L0分割がメタデータ専用・resume 保留候補スキップ）の発見・修正・較正
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, saturation-verification, decision-procedure, exhaustive-enumeration, incremental-pruning, simulated-annealing-witness]
aliases: [k2d 7x16, k2d 7x15 = 20, m_stab(7)=16, saturation law second exception a=7, pack_enum2 v2.1 split fix, pack_enum2 v2.2 resume fix]
relations:
- type: extends
  target: K1784
  note: 同じ pack_enum2 決定手続き（incremental catalog pruning・L0 分割・checkpoint/resume）を a=7 に適用し、K1784 が残した m_stab(7) 未決着を決着させた。K1784 の「既知の反例は a=5 のみ」は本項目で a=7 に更新される（飽和則予想そのものの修正）。K1784 の (6,13)/(6,12) 結果は単発 fresh 実行のため2バグの影響を受けない
- type: extends
  target: K1783
  note: a=5 の反例 m_stab(5)=12=2a+2 に続き、奇数 a≥5 では 2a+2 になるという修正予想のデータ点
- type: depends_on
  target: K1758
  note: 2D 予算定理 K_2D(a,m) ≤ min(3a,3m,m+min(2a−3,2m,⌊(2a−3+m)/2⌋),a+min(2m−3,2a,⌊(2m−3+a)/2⌋)) と行間対和補題・鉛直列/行キャップの必要条件を使用。(7,14)(7,15)(7,16) とも予算 = 3a = 21
- type: depends_on
  target: K1759
  note: 3軸対和非交補題の c=1 平面インスタンス（C1・C2）
- type: related
  target: K1785
  note: 任意方向 Sum2 補題（C1/C2 の一般化）。枝刈りは catalog と同一点で発火するため計算上冗長
artifacts:
- path: research/experiments/planar-k2d-saturation-a7-20261207/scripts/pack_enum2.js
  role: verifier
  note: K1784 の pack_enum2 の修正版 v2.1/v2.2。v2.1 は L0 分割を l0full.slice(L0LO,L0HI) で実際に制限（旧版はメタデータ専用で分割 worker が各々全空間を重複探索）、v2.2 は resume の保留候補スキップを idxArr[x]=ck.nextIdx−1; nodes− で再処理（旧版は保存瞬間の保留候補の部分木を黙って喪失する可能性）
- path: research/experiments/planar-k2d-saturation-a7-20261207/scripts/pack_enum2_py.py
  role: verifier
  note: 独立 Python 再実装（コード非共有・候補順序まで一致）。(6,12) 分割 [0,55) の完走で JS と nodes/dead 完全一致（69,398,835 / 69,083,386）。(7,15) は prefix 4 点を count_to_position で EXACT 再現
- path: research/experiments/planar-k2d-saturation-a7-20261207/scripts/count_to_position.js
  role: verifier
  note: checkpoint 保存点と正確に同じ位置で nodes/dead を再現する位置指定計数器。較正2点（JS ckpt・py ckpt 各1点）EXACT
- path: research/experiments/planar-k2d-saturation-a7-20261207/scripts/hunt20_sa.js
  role: tool
  note: 21点 witness 発見に使った SA ハンター（列/行キャップ≤3 硬制約・スコア=完成禁止組数・score 0 で安全 witness）。ヒューリスティックであり、失敗は何も証明しない。発見 witness は catalog-free Fraction 検査で昇格
- path: research/experiments/planar-k2d-saturation-a7-20261207/scripts/test_pending.js
  role: verifier
  note: 旧 resume で喪失しかねない保留候補を prefix 再生で検査するツール。旧 w0 の2回の死亡時保留候補（120・83）はいずれも dead-end で部分木喪失なし
- path: research/experiments/planar-k2d-saturation-a7-20261207/scripts/gen_catalog.js
  role: tool
  note: catalog 生成・検証器（det[[x²+y²,x,y,1]]=0・--verify で健全性+完全性）。7×14 (46,390)・7×15 (56,294)・7×16 (67,590) を生成
- path: research/experiments/planar-k2d-saturation-a7-20261207/scripts/verify_catalog_fraction.py
  role: verifier
  note: Fraction 外心による catalog 両方向検査（D1 健全性・D2 完全性）。7×14・7×15 PASS
- path: research/experiments/planar-k2d-saturation-a7-20261207/scripts/verify_witness.py
  role: verifier
  note: catalog-free Fraction 3D 幾何による witness 独立検査（全 C(k,4) 組・外心明示）
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/wit_7x16_k21_s2.json
  role: data
  note: (7,16) 21点 witness [0,1,4,8,18,26,29,38,47,49,52,60,69,72,80,90,93,103,105,107,111]（id=x+7y・各列ちょうど3点・行≤3）。SA seed 2 が 296.8s・2,657,487 moves で発見
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/wit_7x16_k21_verify.json
  role: data
  note: 同 witness の catalog-free Fraction 検査。C(21,4)=5985 組 0違反・safe:true → K_2D(7,16) ≥ 21
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/pack_7x15_s90.json
  role: data
  note: (7,15) L0 split [90,137) found:false・4,958,647,832 nodes・1,187.0s（v2.1/v2.2）
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/pack_7x15_s137.json
  role: data
  note: (7,15) split [137,184) found:false・3,621,495,652 nodes・1,089.1s
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/pack_7x15_s184.json
  role: data
  note: (7,15) split [184,231) found:false・2,384,363,847 nodes・777.8s
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/pack_7x15_f0.json
  role: data
  note: (7,15) split [0,45) found:false・9,032,886,635 nodes・1,526.7s（v2.1/v2.2 fresh・2026-12-07 第2セッション）。[0,90) を旧コードに依存しない固定コードで覆い、全 [0,231) を v2.1/v2.2 で完走
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/pack_7x15_f45.json
  role: data
  note: (7,15) split [45,90) found:false・5,141,782,600 nodes・1,112.4s（同上）
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/pack_7x14_a.json
  role: data
  note: (7,14) split [0,91) found:false・2,771,608,567 nodes・787.7s（v2.1/v2.2）
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/pack_7x14_b.json
  role: data
  note: (7,14) split [91,182) found:false・1,324,410,087 nodes・416.5s。2分割の nodes 和 = 4,096,018,654 が旧 v2 単発実行（K1784 セッション・found:false）と桁まで一致
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/wit_7x15_k20_s2.json
  role: data
  note: (7,15) 20点 witness [1,6,9,10,19,20,23,27,40,42,43,52,61,64,73,81,93,95,98,102]（SA seed 2・254.0s・1,233,591 moves）。Fraction 検査 C(20,4)=4845 組 0違反 → K_2D(7,15) ≥ 20・主張2と合わせて =20
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/wit_7x15_k19_s12.json
  role: data
  note: (7,15) 19点 witness [5,6,10,12,14,15,26,28,31,52,57,69,72,79,88,93,95,99,102]（SA seed 12・53.7s）。Fraction 検査 C(19,4)=3876 組 0違反 → K_2D(7,15) ≥ 19（=20 決定後は別系統の補助 witness）
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/ck_7x15_w0_final.json
  role: data
  note: 旧 v2 全空間 worker w0 の最終 checkpoint（stack[0]=122・nodes 17,076,322,304・dead 17,038,791,920）。[0,122) を旧コードで完走した交叉検証側の証拠（dead は resume 2回の保留候補再計上抜きで −2、test_pending 検査済み・開示）
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/calv2_full.json
  role: data
  note: v2.1/v2.2 較正: (6,12) フル実行 nodes 106,147,030・dead 105,664,544 が K1784 出版値と完全一致
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/calv2_sAr.json
  role: data
  note: v2.2 較正: 旧 resume は dead が 1 だけ欠ける（69,083,385 vs fresh 69,083,386）。v2.2（calv2_sAr2）で完全一致
- path: research/experiments/planar-k2d-saturation-a7-20261207/output/catverify_7x15.json
  role: data
  note: 7×15 catalog（56,294 組・sha256 6ed698f4…）の Fraction 両方向検査 PASS。catalog ファイル自体は非出版（sha256 pin）
scope: >-
  平面格子 {0..a−1}×{0..m−1}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズ K_2D(a,m) の a=7 決定: (7,16)=21=3a（witness+予算上界）、
  (7,15)≤20・(7,14)≤20（3a 安全集合の有限完全列挙・非存在）、飽和長
  m_stab(7)=16=2a+2 の確定、飽和則予想 m_stab(a)=2a+1 の第2反例と修正予想
  （偶数 a は 2a+1・奇数 a≥5 は 2a+2）、K_2D(7,15)=20 の決定、
  および pack_enum2 の2バグ（L0 分割メタデータ専用・resume 保留候補スキップ）
  の発見・修正・較正と K1784 結果への無影響確認。
---

## 主張

1. **K_2D(7,16) = 21 = 3a**（新厳密値）。witness:
   `[0, 1, 4, 8, 18, 26, 29, 38, 47, 49, 52, 60, 69, 72, 80, 90, 93, 103, 105, 107, 111]`
   （点 id = x + 7y。各鉛直列ちょうど3点・各行≤3点）。catalog-free Fraction
   3D 検査（C(21,4)=5985 組）で 0 違反。上界は K1758 の 2D 予算定理:
   min(3a, 3m, m+min(2a−3,2m,⌊(2a−3+m)/2⌋), a+min(2m−3,2a,⌊(2m−3+a)/2⌋))
   = min(21, 48, 27, 21) = 21。
2. **K_2D(7,15) ≤ 20**（21点安全集合は存在しない、有限完全列挙）。
   y 反射標準形の level-0 空間 [0,231) を修正済み v2.1/v2.2 コードで
   [0,45)+[45,90)+[90,137)+[137,184)+[184,231) の5分割で完走し全て found:false。
   旧 v2 コードの全空間 worker（[0,122)・17,076,322,304 nodes・found:false）が
   独立交叉検証側を成す。
3. **K_2D(7,14) ≤ 20**（同様）。旧 v2 単発実行 4,096,018,654 nodes found:false を
   v2.1/v2.2 の L0 2分割 [0,91)+[91,182) で再実行し、nodes 和が桁まで一致。
4. **m_stab(7) = 16 = 2a+2**（主張1+2+埋め込み単調性: m≤15 は K_2D(7,m) ≤
   K_2D(7,15) ≤ 20 < 21）。よって **飽和則予想 m_stab(a)=2a+1（K1758）は
   a=7 でも反例**であり、既知の反例は a=5（m_stab(5)=12、K1783）と a=7。
   飽和列: m_stab(2)=5, (3)=7, (4)=9, (5)=12, (6)=13, **(7)=16**。
5. **K_2D(7,15) = 20**（新厳密値）: 20点 witness
   `[1, 6, 9, 10, 19, 20, 23, 27, 40, 42, 43, 52, 61, 64, 73, 81, 93, 95, 98, 102]`
   （SA seed 2・254.0s・1,233,591 moves・Fraction 検査 C(20,4)=4845 組 0違反）で
   ≥20、主張2の有限完全列挙で ≤20。19点 witness
   `[5, 6, 10, 12, 14, 15, 26, 28, 31, 52, 57, 69, 72, 79, 88, 93, 95, 99, 102]`
   （C(19,4)=3876 組 0違反）も別系統として同梱。
6. **修正飽和則予想**: m_stab(a) = 2a+1（a 偶数および a=3）・2a+2（奇数 a≥5）。
   予測: m_stab(8)=17・m_stab(9)=20（未検証）。
7. **pack_enum2 の2バグ**（v2.1/v2.2 で修正・較正済み）:
   (a) 旧 v2 の L0LO/L0HI 分割は checkpoint 記録専用で level-0 候補リストを
   制限しなかった（分割 worker が各々全空間を重複探索。結果の健全性は無影響・
   計算資源の損失のみ）。(b) 旧 resume は保存瞬間の保留候補をスキップし、
   成功するはずだった候補の部分木を黙って喪失する可能性があった（陰性主張に
   致命的になり得る）。**K1784 の (6,13)/(6,12) は resume なしの単発 fresh 実行
   のため両バグの影響を受けない**。旧 w0 の2回の resume は test_pending.js で
   保留候補（120・83）がいずれも dead-end と検査済み（部分木喪失なし・dead 計数
   のみ −2 として開示）。

## 根拠

21点候補の必要条件は K1784 と同じ: 各鉛直列ちょうど3点（4共線禁止による列
キャップ≤3 と鳩の巣: 7列×21点）・C1（列 y ペア和の列間非交）・C2（行 x ペア和の
行間非交）・行帽≤3。pack_enum2（v2.1/v2.2）は列 x=0..6 の順に行トリプルを
反復 DFS し、完全 catalog（禁止4点組=共円 or 共線、det[[x²+y²,x,y,1]]=0 で
生成・Fraction 法で両方向検証）をトリプル適用時点で強制する。完全割付は自動的に
catalog-clean であり、発見 ⟺ witness、尽くし ⟺ 3a 安全集合なし、の決定手続き。

- (7,15): 5分割 [0,45)+[45,90)+[90,137)+[137,184)+[184,231) の合計 25,138,576,566 nodes（すべて found:false・固定コード）。
  旧コード w0 が [0,122) を 17,076,322,304 nodes で別途走査し found:false。
- (7,14): 2分割 [0,91)+[91,182) の nodes 和 4,096,018,654 が旧 v2 単発実行と
  桁まで一致（バグ修正リファクタを跨ぐ再現）。
- (7,15)=20: 主張2の完全列挙（≤20）と 20点 witness（≥20）の一致で =20。SA
  ハンターは k=20 を seed 1（300s・best_score 1・不発）→ seed 2（254.0s・
  best_score 0・発見）で解に到達。
- (7,16): 予算上界 21 と witness 21 の一致で =21。SA ハンター
  （hunt20_sa.js・スコア=完成禁止組数）が seed 2 で score 0 に到達し、
  witness は catalog-free Fraction 検査で安全確認後に下界として採用。
  SA 自体はヒューリスティックだが、**下界は witness の独立幾何検査のみで厳密**。

## 検証

- **較正バッテリ（v2.1/v2.2）**: (6,12) フル実行が K1784 出版値と完全一致
  （nodes 106,147,030・dead 105,664,544）。分割 [0,55)+[55,110) の nodes/dead
  和がフル実行と完全一致。旧 resume の dead −1 を再現し（calv2_sAr）、
  v2.2 で完全一致（calv2_sAr2）。Python が分割 [0,55) を完走し JS と完全一致
  （calv2_sAp/sAp2・69,398,835 / 69,083,386）。
- **count_to_position 較正**: JS ckpt・py ckpt 各1点で nodes/dead EXACT。
  (7,15) の py budget-run prefix 4 点（88,145,920 / 31,588,352 / 63,111,168 /
  88,473,600 nodes 地点）で EXACT 再現（ctp_target_*）。
- **catalog**: 7×14 (46,390 組)・7×15 (56,294 組) は Fraction 両方向検査 PASS。
  7×16 (67,590 組) は det 法 --verify（健全性+完全性）PASS・Fraction 両方向検査も PASS。catalog ファイルは
  非出版・sha256 pin（7×14 f7f22cea…・7×15 6ed698f4…・7×16 548cc6f7…）で
  同梱 gen_catalog.js から byte-identical 再生成可。
- **witness 独立検査**: (7,16) 21点・(7,15) 19点・(7,15) 18点のすべてが
  catalog-free Fraction 3D 検査（外心明示・C(k,4) 全組）で safe。
- **旧コード交叉検証**: (7,15) は旧 v2 w0 [0,122) found:false、(7,14) は
  nodes 桁一致、で旧実装と新実装が同一結論。

## エピステミック状態

K_2D(7,16)=21 は witness（catalog-free 幾何検査）+ 証明済み予算上界の一致で
厳密。(7,15)・(7,14) の 3a 非存在は有限完全列挙による厳密値で、その健全性は
(a) 必要条件の全称補題（K1758/K1759）・(b) catalog の両方向検証・(c) 較正
バッテリ・(d) py prefix 4 点一致・(e) 旧/新実装の node 桁一致で支えられる。
(7,15) の Python 全領域完走（~25.1B nodes）は未実施・将来課題（py checkpoint
残置）。m_stab(7)=16 は主張1+2+単調性の直接帰結。修正飽和則予想は有限データ
（a=2..7）に基づく予想。K_2D(7,15)=20 は 20点 witness と主張2の完全列挙の一致で厳密。標準 11×11 空盤・19 roots・二石 root {60,27}・第三手
{100,108}・全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py
未実行（sandbox に repo 全体なし・慣例開示）。


## 更新（2026-12-07: K1791 による）

- 主張3 の K_2D(7,14) ≤ 20 は **K_2D(7,14) = 20** に確定（K1791・k=20 witness
  [0,2,3,12,17,19,22,29,31,41,50,58,63,74,81,83,86,88,89,97] の Fraction 検査
  C(20,4)=4845 組 0違反）。
- (7,14)=20 は線形域 K=m+5 の外側: m=14 では値が (7,15) と同じ 20 に停滞
  （K_2D(7,14)=K_2D(7,15)=20）。a=7 の線形域の下端は m=15。主張1・2・4・5・6・7 は不変。
