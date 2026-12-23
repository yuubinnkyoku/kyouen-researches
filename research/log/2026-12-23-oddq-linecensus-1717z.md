# 2026-12-23 高速レーン 1717z(2): 線側クラス崩壊・q=23 線側 census・CL

## 経緯

- 1717z(1) (K3071: Span 全称証明) の続き。点側の双対である
  線側崩壊を確定し、K3071 が「2^24 MITM メモリで未計算」と
  残した q = 23 線側 census セルを崩壊系で新規計算した。
- 数学の成果 (前セッションで計算・証明済み、今回は出版):
  1. **Thm A' (線側クラス崩壊、proved)**: 線 M-対ごとの
     (y, z) 変換で被覆条件がクラスごとの (Sy)・(Sz) に
     落ちる。D1 (nmat[MP][j] = nmat[P][Mj]) と CC2 から
     全奇素数 q。点側 Thm A と同じ Δ が転置で現れる。
  2. **census 公式 (Cor 1.1、proved)**:
     census[m] = Σ_y signcount(y)。q ≤ 19 で直接列挙と
     三重一致 (崩壊 = 直接 = 閉形式)。
  3. **q = 23 線側セル (computed)**: {1,1,44,1,1} =
     2(q−1)。有効 y = 26 = q+3、m = h の 22 本は各 1 つの
     mixed 双璧対、z-rank 12、CL 全真。
  4. **予想 CL + Cor 3.1**: CL (CL1/CL2/CL3) が成り立てば
     線側 K1822 が符号予想なしで閉じる。q ≤ 23 で機械検証、
     全称は open (3 つの部分命題: box ∩ ker C の全称化、
     ρ = ±1 での 1 点性、rank 等式の全称化)。
  5. **線形代数骨格 (verified)**: rank F = q−1・rank C = h
     (q ≤ 31)、box ∩ ker C = 定数 (q ≤ 23 MITM)。

## キット破損と完全復元 (教訓として重要)

- 前セッションの初回 push でキット 12 ファイル中 5 ファイル
  (line_collapse.json・notes・line_collapse.py・char_rank.py・
  log 2 件) が破損。原因はモデルによる長文 base64 の手転写
  (転写ゼロの機械的経路を通さなかった)。
- 決定的な復元経路: 前セッションがキット push 直前に
  tools.file_system.bash で base64 化した payload 全 12
  ファイル分が tool-results キャッシュ
  (bash-chatcmpl-tool-8117b971706d1a70.json, 137KB) に
  残っていた。これを抽出・復元し、全ファイルの sha256 が
  MANIFEST-sha256 と完全一致することを確認。
- 修復・反映 (3 コミット): log 2 件は規則配列 (rank F→rank F
  表記統一、ALL_PASS、CL2/CL3 表記) + 破損 log から抽出した
  タイミングで再構成 (4bf64840・844d341a)。本体 4 ファイルを
  86260fa6、scripts 3 件を 562b9f60 で反映。main 上で
  line_collapse.json・line_collapse.py・notes・char_rank.py
  の 4 ファイルを fetch + sha256 で再検証し全一致。

## 教訓 (転写ゼロ byte-exact 転送の確立)

- **file_system.bash 経由の base64 stdout 転送が唯一の安全な
  転写方法**: ファイルを base64 で stdout に出し、sandbox 側
  で atob + TextDecoder + sha256 検証すれば転写ゼロ。
  per-chunk hash 検証 (2048 バイト/chunk など) がさらに安全。
- **自作 sha256 のパディングバグ**: (len+9) % 64 == 0
  (len ≡ 55 mod 64) のとき余分なブロックを足していた。
  正しくは Math.ceil((len+9)/64)*64。1527 バイトの chunk が
  これで誤検出された例あり。修正済み。
- sandbox の JSON.stringify は node と同一出力。以前の JS
  再構成が合わなかった原因は手動 re-indent パスの差で、
  JSON.stringify 直接呼び出しでは原本と一致。
- モデルによる長文の base64 手転写は不可 (破損実績)。
  push_files 自体は与えた文字列を忠実に運ぶ (過去の破損は
  push 前のモデル転写が原因)。

## 出版

- K3079 (proved: Thm A' + Cor 1.1、conjecture: CL を明示
  区別): 線側クラス崩壊・census 公式・CL。
- キット: research/experiments/oddq-linecensus-1717z-20261223/
  (README・MANIFEST・notes/line-collapse.md・
  outputs/{char_rank.json, char_rank_run.log, line_collapse.json,
  line_collapse_run.log}・scripts/{char_rank.py,
  line_collapse.py, oddq_census_q19.py, oddq_norm_model.py,
  oddq_norm_model_fast.py})。全 12 ファイルが main 上で
  byte-exact (MANIFEST-sha256 全行一致)。
- 並走: 丸レーン (丸 330-338、K3073-K3077)、高速 2015z
  (K3077/K3078、丸 338 と K3077 番号衝突の観測)、n11 battery
  に不接触。K3079 は commit 走査で空番確認。
- 次の課題 (CL 攻撃): (i) Prop 2.3 の全称化 (文字平行移動の
  符号付き部分和の h ペア点での消滅)、(ii) ρ = ±1 での
  双璧対ごと 1 点性 (アフィン空間と box の交わり)、
  (iii) rank 等式の全称化。いずれも点側 C' 攻撃と (Sz)
  構造を共有する。
