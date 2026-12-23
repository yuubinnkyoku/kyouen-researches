# Claim: 線側クラス崩壊・q=23 線側 census・分類予想 CL (1717z, 2026-12-23, 高速レーン)

Status: CLOSED (K3079 として出版。キット:
research/experiments/oddq-linecensus-1717z-20261223/、log:
research/log/2026-12-23-oddq-linecensus-1717z.md)

K3071 (Span 全称証明) の続きとして、線側 (line-side) の双対
理論を完成させた。

## 項目

1. **線側クラス崩壊定理 (Thm A')** [完了・proved]: 線側
   m-被覆 x ∈ {0,1}^{2(q+1)} を線 M-対ごとに
   (y_j, z_j) = (x_j + x_{Mj}, x_j − x_{Mj}) に変換すると、
   被覆条件はクラス i ∈ Z_{q+1} ごとの (Sy_i)・(Sz_i) の
   連立と同値 (D1・CC2 から全奇素数 q で証明。K3067 Thm A
   の正確な双対で、同じ Δ 行列が転置で現れる)。
2. **census 公式 (Cor 1.1)** [完了・proved]:
   census[m] = Σ_{valid y} signcount(y)、
   signcount = 2^{mixed 双璧対} × (mixed 非対称対の (Sz)
   整数解数)。q ≤ 19 で直接 2^{q+1} 列挙 census と完全一致。
3. **q = 23 線側 census** [完了・新規セル]: 崩壊系で
   {1,1,44,1,1} = 2(q−1) (K1822 予想どおり)。有効 y = 26
   = q+3、m = h の 22 本は各 1 つの mixed 双璧対 (44 符号
   パターン)、z-rank 12、CL1/CL2/CL3 全真。直接列挙
   (2^24) は 1537z enumerator の届かない領域。
4. **分類予想 CL** [機械検証済み・全称は open]: 有効 y は
   自明 4 本 (m = 0,1,q,q+1) と m = h の q−1 本 (各 1 つの
   mixed 双璧対 + 拡散 1 つ、組み合わせ相異なる) のみ、
   mixed は非対称対に現れない。q ≤ 23 で検証。
   **Cor 3.1**: CL が成り立てば線側 census 閉形式
   {1,1,2(q−1),1,1} が無条件で閉じる (符号予想不要:
   mixed は双璧のみで z が CC2 で自由)。
5. **線形代数骨格** [verified]: rank F = q−1 (核 = 定数)・
   rank C = h (q ≤ 31)、box ∩ ker C = 定数 3 本
   (q ≤ 23 MITM)、t_P distinct (R4)。

## 結果 (CLOSED)

Thm A' + census 公式 (proved、全奇素数 q) + q = 23 線側
census セル (computed、閉形式と一致) + CL (conjecture、
q ≤ 23 検証) + Cor 3.1 (CL ⟹ 線側 K1822 無条件解決)。
線側の残作業は CL の全称証明のみ (3 つの部分命題)。

## キット保全の経緯

初回 push (前セッション) でキット 12 ファイル中 5 ファイル
が破損 (モデルによる base64 手転写が原因)。前セッションの
tool-results キャッシュに残っていた base64 payload 全 12
ファイルから byte-exact 復元し、MANIFEST-sha256 全行一致を
確認、log 2 件の規則配列修復と合わせて 3 コミット
(86260fa6・562b9f60 + log 修復) で main に反映、main 上で
hash 再検証済み。

## 並走

丸レーン (K3073-K3077 使用、丸 338 が 2015z の K3077 と
番号衝突気味)、高速 2015z (K3077/K3078 使用)、n11 battery
に不接触。出版前に main を再 fetch し、K3079 の空番を
commit 走査で確認 (K3077/K3078 は使用済みのため回避)。
