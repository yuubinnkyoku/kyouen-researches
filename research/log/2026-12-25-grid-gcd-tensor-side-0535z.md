# 2026-12-25 grid-gcd-tensor-side (0535z fastlane)

## セッション概要

K3238（0445z）がopen候補(d)として残しK3239に継承された
「gcd>1でのテンソル積側との対応」を解決した。仮番号 K3240。
同セッションでK3238（出版 ad9fb540・claims CLOSE 674a6e8e）と
K3239（出版 d40ea861・claims CLOSE 212ecb1e）を出版済み。

## 定理（全称・任意k≥2・任意gcd・任意パリティ）

A := ⊗_r F_2[x]/(x^{n_r}+1) = F_2[⊕_r Z_{n_r}]（群代数）・
対角代数準同型 ψ: F_2[x]/(x^N+1) → A, x ↦ ⊗_r x^{N/n_r}
（群要素g̃）・D := ord(g̃) = lcm_r (n_r/gcd(n_r, N/n_r)) について:

1. **im ψ = F_2[⟨g̃⟩]**（部分群代数の埋め込み）・dim im ψ = D。
2. **ker ψ = ideal(x^D+1)**・dim ker ψ = N − D。
3. **ψが代数同型 ⟺ D = N ⟺ 互いに素**
   （D ≤ lcm(n_r) ≤ N・非互いに素ならlcm(n_r) < N）。
4. **互いに素で明示的両側逆写像ω**:
   d_r = ((N/n_r)²)^{-1} mod n_r・M_r = (N/n_r)d_r とすると
   key identity (N/n_r)M_s ≡ δ_{rs} (mod n_r)・
   S := Σ(N/n_r)M_r ≡ 1 (mod N) が成り立ち、
   ω(⊗x_r^{i_r}) = x^{Σi_rM_r mod N} は ψ^{-1}（両側id）。

## 主要な発見

- **テンソル側の双対はgcd>1で消滅する**: 互いに素でのK3230 Lemma B'
  （テンソルコード⊗C_rのcyclic輸送）はψの代数的内容で、
  gcd>1ではker ψ = ideal(x^D+1)（dim N−D > 0）が正確な障害。
  μ側（im μ = ideal((x^N+1)/L)・カーネル加群分類）は
  イデアル恒等式として存続するので、axis-sum ↔ tensor双対の
  壊れ方は非対称: 片側だけが生き残る。
- **素朴CRTはψの逆でない**: ψは素朴CRT relabel a ↦ (a mod n_r)を
  Z_Nの乗法c-捻り（c = g̃のCRT原像）で合成したもの。
  逆写像の係数はd_r = (N/n_r)^{-1}ではなく
  **d_r = ((N/n_r)²)^{-1} mod n_r**。誤った選択は
  ψ∘ωが座標rで(N/n_r)倍に歪む形で黙って失敗する。
- **Dの閉形式**: D = lcm_r (n_r/gcd(n_r, N/n_r))。
  手検証: (2,2)→1・(2,4)→2・(2,6)→3・(3,5)→15=N・
  (12,12)→1・(15,16)→240=N。
- 対角像F_2[⟨g̃⟩]はD < Nのとき真の部分群代数: 非互いに素では
  「対角Z_N」は群⊕Z_{n_r}の全体を見られない。

## 検証

- 45タプル（k=2..4・N≤240・互いに素12+非互いに素33）+8コードケース
  ALL PASS・0.2秒・stdlibのみ・決定的（再実行でJSON byte-identical・
  elapsed欄以外）。
- T2/T5はRREF/nullspaceの独立経路。T4非互いに素はN≤256で
  単項子形逆写像の全列挙（well-defined性からe_r ≡ 0 mod N/n_r）で
  非存在を確認（定理3の有限クロスチェック）。
- T5: 互いに素7ケースでψ^{-1}(T)（独立nullspace経路）が
  dim = ∏dim C_r・全基底がTに写る・x-安定
  （K3230 Lemma B'回帰）。非互いに素1ケースでdim ker ψ > 0。
- 出力: research/experiments/grid-gcd-tensor-side-0535z-20261225/

## 実装lesson（開発中に発見・修正済み・将来のキット向け）

1. 素朴CRTの逆（d'_r = (N/n_r)^{-1}）は黙って失敗する
   （座標が(N/n_r)倍に歪む）。正しい係数((N/n_r)²)^{-1}は
   T4のスポット検査でのみ検出可能。
2. ω∘ψのwraparound項はn_rM_r = N·d_r ≡ 0 (mod N)で消える。
   座標ごとに簡約せず指数を集めてからmod Nを取る。
3. RREFの既存lesson（挿入前に全ピボット列で削減）を再利用。

## エピステミック状態

- 主張1-4は全称証明（kit READMEにLemma 0・Theorem 1-3の完全証明）。
- censusは有限サポート（N≤240タプル・N≤256探索・k≤4）。
- gcd>1での「R内代替代表」の積極的定式化はnot-claimed
  （主張は正確な否定的特徴づけ: 単射輸送の非存在と障害の決定）。
- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。

## 次回

- K番号はK3241以降。
- 候補: (a) gcd>1でのT ∩ F_2[⟨g̃⟩]の構造と
  dim ψ^{-1}(T) = dim(T ∩ F_2[⟨g̃⟩]) + N − Dの幾何的意味。
  (b) D（対角部分群位数）とμ側im μ = ideal((x^N+1)/L)の双対的関係。
  (c) K3239加群分類との組み合わせによるgcd>1版双対の正しい定式化。
  (d) q点版・固定幅への接続（着手前に最新mainで重複確認）。

## ADDENDUM: 出版経路のエンコーディング障害と修復（同セッション 0620z）

### 障害の内容

- github_app.push_files は content を **raw text としてそのまま保存**する
  （base64解釈しない）。ところが0245z・0445z両セッションは
  「contentはbase64で」という誤ったlessonを引継ぎ、base64 textを
  そのまま保存していた（K3234/K3235/K3238/K3239のK item・claim・log・
  kit群30ファイル・他laneの2026-12-22 dform40 log 1件）。
  前セッションのfetch-backが「remote base64を無条件デコードして照合」
  だったため、base64保存とraw保存を区別できず障害を見逃していた。
- 本セッションの初回出版 3d182ebd もpush側パースバグ
  （base64ブロックにファイル名行が混入）で無効base64を保存した。
  fetch-backで検出（remote長がpush文字列長と一致）した。

### 修復

- 修復コミット 64f697e5: remote base64をデコードしてrawで再出版
  （30ファイル・内容変更なし）。0445zの13ファイルはデコード結果が
  セッションstagingとbyte-exactであることを修復前に確認。
- K3240の9ファイルは 60886d92 でraw再出版（内容は3d182ebdの
  意図内容と同一・stagingとbyte-exact）。
- 再検証: 39ファイルすべてrawで取得。22ファイル（0445z 13・0535z 9）は
  ローカルstagingとbyte-exact。17ファイル（0245z 16・dform40 log 1）は
  raw化・ヘッダ・構造確認済み（sha256 manifest照合はcrypto.subtle
  不可のため未実施・デコードパイプラインは0445zでbyte-exact検証済み）。

### 教訓（将来のセッションへ・最重要）

1. **push_filesのcontentはraw text。base64にエンコードしない。**
   get_file_contentsの戻りは「生配列」「{result:{content}}」等
   呼びごとに形が違うので、resource.textを持つentryを走査して
   取り出す（content[1]決め打ちしない）。
2. fetch-back照合は「remote raw text == ローカルraw text」で行う。
   remoteを無条件デコードして照合するとbase64保存を検出できない。
3. 並列fetchは4-5件ずつ。39件同時はrate limitになる。

### エピステミック状態（addendum）

- 修復は純粋なトランスコーディングで数学的内容に変更なし。
  K3238/K3239/K3240の定理・検証結果は全てそのまま有効。
- 11×11 UNKNOWN不変・verdicts不消費。
