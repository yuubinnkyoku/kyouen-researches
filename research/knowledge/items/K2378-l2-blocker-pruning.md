---
id: K2378
title: "level-2 一般化 blocker pair 枝刈り L2PRUNE: K2370のmissed prune残渣114,309ペアの100%をO(1)証明書で閉じる（95.8%はThales円盤内対・全例シェル4以内）・probe list実装でpipeline 19.6%→6.67%（guarded K=16・naive比）・l2/l2p二実装355,136検査完全一致・定理DISK-PAIR/BINDER-IN-DISK/DISK-BINDER-MAX/L2-GUARANTEE/CERT-DISK-ANCHOR。K2370 次課題 (a) 決着"
---

# level-2 一般化 blocker pair 枝刈り (L2PRUNE)

K2370 次課題 (a) の決着。level-1 pruner（K2370）が UNRESOLVED
に落としたペアのうち実際は帯が空の missed prune 残渣
（K2370測定の114,309ペア）に対し、閉形式bbox blockerに代えて
線分近傍の**任意の** D 点対 p±（f(p₊) ≤ f(p₋)）を探す
level-2 fallback を実装・定量化した。理論は K2374/K2375 の
Thales 円盤（A(p) = |p−m|² − d²/4 ≤ 0）構造に根拠を置き、
測定は K2370 と同一の229合成局面（uniform fill 11水準×20 seed
+ 構造化3族・同一LCG定数）で実施した。

## 命題

1. **LEMMA DISK-PAIR（手証明・機械検証）**: D が閉Thales円盤内に
   両 B 側の点 p±（A(p±) ≤ 0・B(p₊) > 0 > B(p₋)）を持てば
   f(p₊) ≤ 0 ≤ f(p₋) で帯は空。cross-mult 証明書
   A(p₊)B(p₋) ≥ A(p₋)B(p₊) は O(1) 検証可能（level-1 と同一
   形式・pruner 非依存）。**円盤内の任意の2点対が証明書**:
   level-1 の閉形式 blocker はその最接近特解だった。
2. **LEMMA BINDER-IN-DISK（手証明・機械検証）**: killer なしで
   帯が空なら両 binder が存在し、少なくとも一方は閉円盤内
   （両方 A > 0 なら f(hi) > 0 > f(lo) で帯は非空になる）。
   **missed prune 残渣の正体は「定義域が Thales 円盤を高々
   1側に刈り取る」現象**（K2374 の格子レベル分類の in-game 版）。
3. **THEOREM L2-GUARANTEE（手証明・全測定ペアで機械検証）**:
   killer 自由 D（level-1 UNRESOLVED はこれを保証: B=0 ∧ A≤0
   ⟺ 線分上格子点、midrow 検査で全数）・帯が空のとき
   (i) 円盤が両 B 側で D と交われば走査はシェル0で閉じる、
   (ii) 円盤が片側のみなら他側 binder が窓内なら
   shell_found ≤ shell(外側binder) で閉じる（DISK-BINDER-MAX:
   円盤側の running extreme はシェル0終了時に真の binder）。
   **閉じ損なった空ペアの外側 binder は必ず窓の外**。
4. **COROLLARY CERT-DISK-ANCHOR**: L2 証明書は必ず最低1点を
   円盤内に含む（円盤外の点は f の符号が悪く running extreme
   を置き換えない）。全114,309証明書で機械検証。
5. **完全閉包（computed・229局面・H=4）**: missed prune
   114,309/114,309（100%）を閉じ、false reject 0・全証明書を
   O(1) 検証・外側 binder のシェル分布は空（残渣は全例
   シェル4以内）。シェル分布: 0: 109,530（95.8%・円盤内対）・
   1: 4,522・2: 216・3: 33・4: 8。**level-1+L2(H=4) の残り
   UNRESOLVED はちょうど本当に非空な12,209ペア**（witness λ
   計算のため本来必要）で、空帯の判定に O(|D|) 走査が不要に。
6. **二実装完全一致（computed）**: 同一走査を D パス実装
   （l2_scan）と probe list 実装（l2p_scan）の2通りで実装し
   126,518ペア全てで closed/cert/shell を照合
   （355,136検査・不一致0）。probe list は r4 = |2u−d|²・
   A = u·(u−d)・B = v·u が変位 d のみの関数であることを用いた
   d クラス単位の事前計算（121符号なしクラスで法則機械検証）。
7. **pipeline 会計（computed・part D）**: コスト単位は
   membership/read/probe 1・A/B 評価1（開示）。level-1のみ
   10,139,519（naive 51,612,288 の19.6%）。**D パス参照実装は
   29,943,700（58.0%）で level-1 より悪化**（D パス ~2|D| が
   節約する brute を上回る・否定的結果として開示）。
   **probe list 実装は K=16 で 3,466,648（6.7%）**・
   曲線 K=4: 12.8%・8: 7.5%・16: 6.7%（最適）・32: 7.0%・
   64: 7.7%・FULL: 8.2%。閉鎖ペアの平均 probe 数 6.74
   （最頻値3〜5）・非空ペアの全リスト走査平均82.7。
   **guarded（|D|−2 ≤ K なら L2P スキップ）で K=16:
   3,441,683（6.67%）**、高fill悪化（fill 109/115）を解消。
   族別（K=16）: checker 46,781 vs level-1 128,499・
   cluster 313,499 vs 306,818・rows 15,087 vs 15,034
   （cluster/rows は非空残渣の全走査がオーバーヘッド）。
8. **baseline 再現（part B）**: 新規 level-1 + 厳密帯実装で
   K2370 の全出版集計を再現（pairs 568,836・unresolved
   126,518・unres_empty 114,309・reject 424,860・tests
   1,021,162・pipeline1 10,139,519・per-fill/per-family
   unres_empty 表・igprune-log.json sha256
   d9fc015f351965f20b973d15d52ffc00e583fb1f6bd714d71a0f28c3bddf0b39
   とbyte一致のローカル再実行で確認）。

## gradeと次課題

- grade: 命題1-4は手証明（符号事実・恒等式・有限实例は機械
  検証・float不使用）。命題5-8はcomputed完全列挙（合成局面族
  は開示済み: K2370 と同一の固定seed 64-bit LCG と3決定的
  構造化順序）。probe list の d のみ依存性は121クラスで機械
  検証。**11×11空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）のため実 df-pn 探索
  局面での測定は未実施（合成局面は interface・証明書形式・
  コストモデルの実効検証であり探索中の枝刈り率そのものでは
  ない）。
- kit: research/experiments/n11-l2-blocker-pruning-0330z-20261215/
  （MANIFEST-sha256付き、scripts/l2_blocker_pruning.py +
  output/l2prune-log.json + run{1,2,3}.{log,err} + README.md）。
  L2PRUNE_OK checks=1694330 failures=0、3回実行 byte-identical
  （log と JSON の sha256 一致・stderr 空）、~16.5s/run。
- 開発中バグ5件を開示・出版前修正（誤PASSなし）:
  ①aggregate の AGG_KEYS 漏れで最初の全体実行が KeyError
  クラッシュ（記録された誤結果なし）・②part A3 の DISK-PAIR
  法則範囲が A ≥ 0 のみをカバー（自己レビューで事前発見・
  そのままなら kit 自身の check が失敗したはず）・③part A4 の
  killer 特徴付けグリッドが負変位で空範囲（カバレッジ静的
  損失・事前発見）・④part A7 の 8×8 盤 occ グリッドが probe
  到達域 x,y ≤ 10 に対し IndexError 潜在（事前修正）・
  ⑤Fraction 平均の default=str 直列化を [num, den] と厳密
  json に置換。
- 番号注記: 開発中は K2376 番号を仮定していたが、出版直前の
  HEAD 再取得で並走 fast lane が K2376（R-TIE）・K2377
  （ZN-RTIE-ALLN）を出版済みと判明し **K2378 に変更**
  （docstring・README のみで、変更後に3回再実行し出力が
  byte-identical であることを確認・JSON/log に K 番号は
  含まれない）。K2370 の教訓（push直前HEAD再取得+items touch
  最近コミットのファイル一覧で番号確認）の再発動。
- 次課題:
  (a) 実 df-pn 探索局面での測定（mount 必須・K2370(b) と
      統合）: 候補ペア stream・ノードごとの枝刈り率・
      s5 verdict cache との相互作用。
  (b) coordinator への統合: guarded K=16 設定・非空残余
      12,209ペアの witness λ 計算との配線（probe list の
      位置での band 端点 O(1) 計算 K2367/K2372/K2373 との
      接続）。【→ K2381 で決着】
  (c) 非空ペアの full walk コスト（平均82.7 probe）の削減:
      早期打ち切り可能条件（円盤片側+外側 binder 窓外判定の
      逆用）または band 計算との融合。【→ K2381 で決着】
