# 2026-12-15 長期レーン 0330z: level-2 blocker 枝刈り (K2378)

## レジューム地点

- 前回長期レーン 0238z（K2370 IGPRUNE）の次課題 (a): missed prune
  残渣 114,309 unresolved-empty ペアに対する線分近傍の一般化
  blocker pair 探索 fallback の実装と定量化。これを本セッションで
  決着した。
- 開始時 HEAD: 1079d758（K2375・03:19:35Z）。AGENTS.md・
  research/knowledge/README.md・K2370 item・IGPRUNE kit を確認。
  並走 fast lane（s0）は K2369-K2375 を出版済みで活発、
  放物線レーンも push 毎に進行。

## 実施内容

1. **IGPRUNE kit の第三者再実行**: 出版スクリプトを byte-exact
   取得しローカルで再実行。run log sha256
   7513fb5c4283dd46c96d2612033c57adc9d4eb183a219aa995571049b97f87a9・
   igprune-log.json sha256
   d9fc015f351965f20b973d15d52ffc00e583fb1f6bd714d71a0f28c3bddf0b39
   が出版値と一致し、unres_empty = 114,309 を確認（part B の
   pin の根拠）。
2. **理論の定式化（手証明）**: K2374/K2375 の Thales 円盤構造から
   LEMMA DISK-PAIR（円盤内両側点対は常に証明書）・
   LEMMA BINDER-IN-DISK（空帯は最低1 binder が円盤内）・
   LEMMA DISK-BINDER-MAX（円盤側 binder は円盤内極値点）・
   THEOREM L2-GUARANTEE（両側→シェル0閉鎖・片側+窓内外側
   binder→閉鎖・閉じ損ない⟺外側 binder が窓外）・
   COROLLARY CERT-DISK-ANCHOR（証明書は必ず円盤点を含む）。
   missed prune 残渣の幾何学的正体が「定義域が Thales 円盤を
   高々1側に刈り取る」現象に確定した。
3. **kit 実装（n11-l2-blocker-pruning-0330z-20261215）**:
   同一走査の2実装。l2_scan（D パス・参照実装）と l2p_scan
   （probe list・パイプライン実装）。probe list は r4/A/B が
   変位 d のみの関数であることを利用した d クラス単位の
   事前計算（121符号なしクラスで r4/A/B 公式・順序・完全性を
   機械検証）。part A は理論の全機械検証（8×8 ランダム24局面
   20,492ペア・H=2 で補題と guarantee を直接検証）、part B は
   K2370 全集計の pin、part C は229局面126,518 UNRESOLVED ペア
   の測定、part D は pipeline 会計。

## 結果（L2PRUNE_OK checks=1694330 failures=0・3回 byte-identical・~16.5s/run）

- **missed prune 114,309/114,309（100%）を閉鎖**・false reject 0・
  全証明書 O(1) 検証・外側 binder シェル分布は空（全例シェル4
  以内）。シェル分布 0: 109,530（95.8%）・1: 4,522・2: 216・
  3: 33・4: 8。level-1+L2(H=4) 後の UNRESOLVED はちょうど
  本当に非空な 12,209 ペアのみ。
- **l2/l2p 二実装が 126,518 ペア全てで closed/cert/shell 完全
  一致**（355,136 検査・不一致0）。
- pipeline: level-1 のみ 19.6% of naive。D パス参照実装は
  58.0% で**悪化**（否定的結果として開示・D パス ~2|D| が
  brute 節約を上回る）。**probe list は K=16 で 6.7%**
  （3,466,648）・guarded（|D|−2 ≤ K でスキップ）で **6.67%**
  （3,441,683）= level-1 の 2.9 分の1・naive の 15分の1。
  閉鎖ペア平均 6.74 probe（最頻値 3-5）。
- baseline pin: K2370 の全出版集計（overall・per-fill・
  per-family・pipeline1）を新規実装で完全再現。

## 開発中のバグ（開示・出版前修正・誤PASSなし）

①AGG_KEYS 漏れで初回全体実行が KeyError クラッシュ（誤結果
なし）②part A3 法則範囲 A ≥ 0 のみ（自己レビューで事前発見）。
③part A4 負変位で空範囲（同）④part A7 occ グリッド 8×8 vs
probe 到達域（事前修正）⑤Fraction の default=str を廃止。

## 番号衝突（K2370 教訓の再発）

開発中 K2376 を仮定していたが、出版直前の HEAD 再取得で並走
fast lane が K2376（R-TIE・844ffdaa4 03:25:30Z）と K2377
（ZN-RTIE-ALLN・30d6b66f8 03:32:58Z）を出版済みと判明。
**K2378 に変更**（docstring・README のみ・JSON/log に K 番号
なし）。変更後に3回再実行し出力 byte-identical を確認。

## エピステミック状態

**標準11×11空盤は UNKNOWN（不変）**。verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例開示）・
パソコン到達不可（scheduled task）のため実 df-pn 探索局面での
測定（K2370(b)）は次回 mount 有効セッションへ持ち越し。合成
局面族での測定は interface・証明書形式・コストモデルの実効
検証であり探索中の枝刈り率そのものではない。

## 次回レジューム

1. K2378(a)/(b): 実 df-pn 探索局面での測定と coordinator 統合
   （mount 必須・guarded K=16・s5 verdict cache との相互作用）。
2. K2378(c): 非空ペアの full walk コスト削減（平均82.7 probe）。
3. K2370(c)（K2368(a)(c) 残り）は不変。
4. b31 kit orphan-reclaim 判断・X5-lite next-6 再導出は mount
   有効セッションまで持ち越し。
5. 並走活発（fast lane・放物線レーン・push 直前 HEAD 再取得・
   K番号は items touch 最近コミットのファイル一覧で確認）。
6. 11×11 空盤は UNKNOWN 維持。
