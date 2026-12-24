# notes: q=89 fast5 スタック — 1730z fastlane 2026-12-24

## 経緯 (本セッション・時系列)

1. **K3203 出版** (18:20:05Z・c67e8ebd): q=83 再抽出キット。
2. **items 7 件更新** (18:26:42Z・5b001122): q=83 の全予想的中を
   K3162/K3163/K3178/K3198/K3199/K3201/K3202 に反映。
   fetch-back 7/7 byte-exact 検証済み。
3. **q=89 stack4 抽出が OOM** (~18:38Z): anon-rss 1020MB vs
   memcg 1040MB で kill。OOM ログ (extract_q89_oom_stack4.log)
   は後の reset で喪失 (数値は本ノートに記録)。
   原因特定: GF4 表 408MB + line_flat 257MB + point_lines
   pl_flat 257MB + 点構造 ~150MB。
4. **fast5 スタック開発** (転置完全廃止・key2li 復元):
   設計・実装・V1/V1b/V1c/V1d/V2 全検証 ALL OK まで完了。
   同時に snf_local2.py (局所 SNF・検証 5/5) と
   analyze_q89_post.py (一般 k ポスト解析・q=83 データで
   シェイクアウト完了) を開発。
5. **sandbox reset 2 回目** (~18:54Z): fast5 q=89 抽出実行中
   (~896MB) に /home/user/work/q83 全滅。**検証済みツールを
   出版せずに抽出を始めたのが敗因** (教訓の再確認)。
6. **復旧** (本ノート時点): 依存 13 ファイルを repo から
   byte-exact 再取得 (sha256 全照合)・fast5/census_key を
   cp+同一編集で再構築・verify_flat/extract_q89/verify_fast5
   を書き直し・snf_local2 と analyze_q89_post を再実装して
   再検証 (snf 6/6・analyze shakeout q=83/q=59 全再現・
   verify_fast5 ALL OK・依存 16 スクリプト + データ 5 JSON
   の sha256 を出版値と照合)。
7. **本キット出版** (検証済みツールの分割出版・抽出前)。

## fast5 設計メモ (再実装の正本)

- **key2li 線復元補題**: 線上の点はすべて spanning 2-dim
  部分空間のスカラー倍。RREF キー (fast3 CHANGE 1 と同じ
  インライン RREF・2x4 行列の行空間に一意) が線を決定。
  V1b: 全線で key2li[key(最初の 2 点)] == li を exhaustive 検証
  (q=7: 400 線・q=11: 1464 線・q=13: 2380 線)。
- **メモリ見積もり (q=89)**: GF4 表 ~408MB (lite4 シングルトン
  + 26-bit pack 込み) + line_flat ~257MB (array('i') 712,980 線
  × 90 点) + key2li ~95MB (dict・キーは ~52 bit 整数) + 点構造
  ~60MB (array('i') 化で −90MB) + census/nmat 作業域。
  peak ~900MB 見込み (stack4 OOM 時 1020MB から転置 257MB を
  削減し array 匈 90MB を追加)。
- **verify_cmat_flat**: cmat 検証を line_flat 単一パスに再実装
  (点軌道代表点の辞書 cnt を作り、各線の各点が代表点なら
  その線軌道をカウント)。q=89 で L×(q+1) = 64.2M エントリの
  パス (~60-90s)・追加メモリ 0。
- **26-bit pack は q ≤ 89 で有効**: 89^4 − 1 = 62,742,240
  < 2^26 = 67,108,864。q=97 は 97^4−1 = 88,529,280 > 2^26 で
  不可 (Packed26 は q ≤ 89 が最後の適用)。

## snf_local2 設計メモ

- local_snf_vals(M, p, E): Z/p^E 上の Smith 消去。各ステップで
  (1) 残り部分行列の最小 p 付値エントリを pivot に選ぶ
  (付値 ≥ E のエントリは 0 として扱い kill)、(2) pivot 行を
  **列操作**で掃除 (A[0][c] = pivot·k_c は integral・trailing
  block はこの列操作で更新される)、(3) pivot 列を**行操作**で
  掃除 (ステップ 2 の後 pivot 行は [pivot,0,...,0] なので
  trailing block は更新不要)、(4) 付値を記録して trailing block
  に再帰。E = e+1 (e = v_p(det)) で十分 (不変因子の付値は
  すべて ≤ e < E なので Z/p^E 上の局所 SNF と Z_p 上の付値が
  一致)。
- snf_of: det は Bareiss (整数厳密)。各素因数 p^e に
  local_snf_vals(M, p, e+1)。sum(vals) == e を assert。
  素数ごとの付値リストをランクまで 0 パディングして sort し、
  座標ごとに積を取ると不変因子 (整除順で一意)。
- **検証**: q=59 の e2=[1,1,2,2] (指数 2 超の 2-adic 構造) を
  含む既知 5 値 + 合成大指数テスト (指数 6 まで) で ALL OK。

## analyze_q89_post 設計メモ

- **column-equivalence 原子**: pair j の ker 基底列
  (ker[0][j],..,ker[dim-1][j]) で group。q=59/83 で
  atoms_all.json (1550z E3K canonical) と集合として完全一致
  (順序は基底依存なので比較は sorted sets。atoms_all への
  merge は**欠損エントリのみ**・既存エントリは canonical 保存)。
- **機能トリプル**: 実現された列の {f, g, f+g} を列挙 (frozenset
  で dedupe)。k=1 (q=83): 1 トリプル・k=2 (q=59): 2 トリプル
  (各原子 1 トリプルにのみ所属)。per-triple 1S+2M は両者で
  成立。k=3 では 3 トリプル各 1S+2M・各原子 1 所属を予測。
- **サポート構造 (q=59 実測)**: 15 サポート = 6×サイズ 10
  (2 原子) + 9×サイズ 20 (4 原子)。1550z analyze_q71_post.py
  コメントの「k=2 最小サポート = h/2 = 15」は誤り (サイズ 15
  のサポートは存在しない・出版結果への影響なし: q=71 は dim 0
  で未実行)。正しくは最小サポート = 2 原子 = 2h/(3k)·h/... 一般式:
  サポート = 列 c が comb·c = 1 を満たす原子の和集合。
- **q=83 情報再確認**: サポート 3 本 × 28 (2 原子)・原子 3×14・
  s 作用恒等 [0,1,2]・SZ4 r*=1・GF(2) f(S)=f(M)=1・TAU
  g(S)=g(M)=2・Δ=0・mod6 ブロック = 原子 (atoms/block [1,1,1])・
  divisor pass = 真因数集合。すべて本スクリプトで再現。

## 次の一手

1. q=89 抽出 (fast5・~20-25 min・peak ~900MB 予想)。
2. analyze_q89_post.py 89 → k=1 なら 6 番目の k=1 点・k=3 なら
   CR3-K 初テスト (v2=12・gap=6・e2=[1,1,2,2,3,3])・dim 0 なら
   mod-24 反例。いずれも即出版。
3. (軽い) q=73, 79 抽出で U1 有限証明書 q ≤ 89 完成
   (dim 0 予測・E3K 必要条件 3 ∤ h より)。
4. Knowledge 更新: 2 回目の reset と fast5 スタックの記録。
