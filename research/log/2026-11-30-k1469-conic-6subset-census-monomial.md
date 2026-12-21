# 2026-11-30 K1469: M_d の conic 6-subset 国勢調査 (d=q−2 ファミリー発見・q=32 sporadic 大量発見)

高速レーン続編 (同一セッション・K1468 出版直後)。HEAD `93d4575b`
(K1468 自身) から着手。K1468 で閉じた「d=2^{h−1} の三区分」の一般化
を狙い、残っていた「d∉{2,2^{h−1}} の sporadic conic 6-subset は
未分類」に完全国勢調査で回答した。

## 到達した成果 (K1469)

1. **補題CN**: M=C∪{n} (conic+nucleus) の hyperoval には K1468 型三区分
   がそのまま成立 (証明骨格の一般化: 5-subset⊆C → pentagon=nucleus、
   Bézout、D6c)。
2. **定理CN3 (本セッション最大の発見)**: d=q−2 で
   M_{q−2} = conic XY+Z² ∪ nucleus P(0)。t^{q−2}=t^{-1} による
   恒等式 XY+Z²=t^{-1}t+1=0 で {P(t≠0)}∪{N,INF} が conic 全点
   (q+1 点)、nucleus がちょうど抜けている点 P(0)。**全 h で hyperoval**
   (conic+nucleus は古典的 hyperoval) だが **2 のべきでないため
   K1458/K1459 の妥当性表に載っていなかった**。q=8 d=6 (Segre と
   同一 index)・q=16 d=14・q=32 d=30 の国勢で単一 conic k=q+1・
   総 C(q+1,6) を確認 (d=14 は pentagon 崩壊 12376 の直接列挙でも
   相互検証)。d∈{2,2^{h−1},q−2} が conic+nucleus 型の τ-軌道。
3. **sporadic 発見**: 当初「CN 以外の d では conic 6-subset は 0」を
   予想して probe を組んだが、修正後の計算がこれを強く否定:
   - q=32 d=4 / d=8 (τ-ミラーで国勢が完全一致・命題M の実証):
     23436 conic (k=6: 21824・k=7: 992・k=8: 620)、総 **46128**。
   - q=32 d=6 (Segre h=5): 18321 conic (6:16368・7:1023・8:930)、
     総 **49569**。
   D6c によりこれらは退化 hexagon (6 pentagon 一致) の正確な計数。
   k=8=2d が F(P(t)) の次数上界 2d を飽和。
4. **国勢表** (EXHAUSTIVE q≤32): CN 行 (q=8: 84×3・q=16: 12376×3・
   q=32: 1107568×3) と sporadic 行 (上記) を確定。q=64 は有効
   2^i が d∈{2,32} のみ (gcd(i,6)=1 は i∈{1,5}) で CN 行のみ
   (60000 標本で k=65 の大切片 conic のみ出現)。q=128 (有効
   d=2,4,8,16,32,64,6) は C(130,5)≈3.9×10^8 fit で未実施 (開放)。

## 検証

- probe_k1469.py 6/6 PASS (C1-C3 完全国勢・C4 全 (q,d) の arc 検証
  (3点共線なし・完全)・C5 D6c 崩壊クロスチェック (対角線ルート):
  q=8 d{2,4,6}=84・q=16 d{2,8,14}=12376 が国勢総数と厳密一致・
  C6 q=64 標本)。約 62s。2 走 byte 同一 (out sha256 `fb96528f…`)。
- verify_k1469.py 4/4 ALL_OK (完全独立: 第二原始既約多項式の実行時
  探索・carryless shift-XOR + Fermat 逆元・bottom-up pivot kernel・
  pentagon は純 conic-nucleus ルート)。q=32 の sporadic 数値を含む
  全国勢を再現 (46128/{6:21824,7:992,8:620}・49569/{6:16368,7:1023,
  8:930})。約 163s。2 走 byte 同一 (out sha256 `fb335e6c…`)。

### 開発バグと誤予想の開示 (PROOF.md §4)

1. 国勢の conic 評価で XOR でなく整数 `sum` を使い、最初は全行で
   k≥6 が 1 件も出ない状態だった (チェック全滅で即検出・修正)。
2. **「sporadic なし」予想が誤りだった**: 修正後の計算が q=32 d=4 で
   46128 件を示し、予想を反例として発見に転じた (主張は記録値+
   ミラー一致+CN 同定の assert に置換)。
3. q=64 d=8 を標本に含めてから gcd(3,6)=3 (M_8 は q=64 で
   hyperoval でない) に気づき除去。有効 d∈{2,32} のみに修正。
4. GF(4) フォールバックは本 kit では未使用 (h≥3 で第二 modulus が
   実在)。

## 出版

1 commit・9 file: kit 7 (MANIFEST/PROOF/fresh_run.sh/probe/verify/
out×2) + K1469 item + 本 log + K1468/K1458 item への relation 更新。
push 前に HEAD 再取得・fetch-back byte 検証。check.py/build.py は
repo 全体が sandbox に無く未実行 (開示)。

## レジューム (着手前に必ず最新 main 再取得・hourly 並走注意)

- 次の K 番号は **K1470** (search_code + items path で `K1470` の実在を
  必ず確認)。
- 候補: (a) **sporadic 家族の構造理論**: q=32 d=4 の 23436 conic の
  生成構造 (F(P(t)) は次数≤8 の多項式・指数集合 {8,5,4,2,1,0} の
  加法関係 8=4+4=5+... に由来する可能性。k=8=2d 飽和 conic の
  パラメータ化が足場)。d=6 (Segre h=5) の 18321 conic との差の
  説明。(b) q=128 国勢 (C(130,5)≈3.9e8 は重い・5-subset の並列
  scattering か、conic→5-subset の逆向き (conic 空間の側から
  掃引) が必要)。(c) d=q−2 の K1459 定理V への統合 (妥当性表に
  q−2 行を追加)。(d) K1458 残務 (a) det6 閉形式 (K1468 三区分と
  今回の sporadic 計数が「det6=0 の個数」の構造的枠組みを与える)。
- 作業tree `/home/user/work/kfast42/` は env リセットで消滅し得る
  (kit 2 式は main 出版 byte から fresh_run.sh 約 4 分で再構成可・
  verify は ~3 分)。
- push は sandbox 内 `file_system.read_file` → `github_app.push_files`、
  fetch-back は `get_file_contents` の `resource.text` で byte 比較。
- **標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費・nodes/wall は
  bookkeeping。**
