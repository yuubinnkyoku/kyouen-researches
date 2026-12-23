# Claim: 点側クラス崩壊定理と q=19 census 相互検証 (1537z, 2026-12-23, 高速レーン)

Status: CLOSED (K3065/K3066 として出版完了。キット:
research/experiments/oddq19-pointside-1537z-20261223/、log:
research/log/2026-12-23-oddq-pointside-1537z.md)

1400z セッション (K3051-K3053) のレジューム「census 完全性は
q ≤ 17 の有限列挙」「q = 19 は MITM メモリ制限で Python 不可」
に着手した。

## 項目

1. **q = 19 完全 census** [完了]: 8 bit/エントリの big-int パッキング
   と GF4._pow の log 表パッチで MITM を Python のまま q = 19 に
   拡張。両側全 m で K1822 閉形式と完全一致 (点側 C(10, m/2)、
   線側 {0,1,10,19,20} 個数 {1,1,36,1,1})。構造 B1-B5・線側予想 C
   (36 解・18 シグネチャ・forced rest 一意)・CC0-CC3 も ALL PASS。
2. **点側クラス崩壊定理 (Thm A)** [完了・全奇数 q 証明]:
   x をクラスごとの (y, z) に分解すると census 系が
   (a) y-体系 (拡散 2 行 + profile 類方程式 q 行)、
   (b) z-体系 (非対称 M-対代表のみ、双璧は Δ≡0 で消滅)、
   (c) 結合条件 に崩壊。CC1・Cor 6.5・CC2 のみで証明。
3. **y-体系解構造 (Thm B)** [完了 (証明済み部分)]:
   補題 1·y = 2m (二重計数)、t 族 ⊆ 解 (2-ovoid 定理の profile
   形式から)、還元「解 ⊆ t 族 ⟺ r⁻_j = r_j − 1 が A を張る」、
   Gram 対角 4(q−1) (ケース分析+接線全単射) と非対角奇数性。
   張り性 (Span) と z-kill (予想 C') は q ≤ 19 検証で open。
4. **相互検証** [完了]: 崩壊系による独立再導出 (クラスレベル
   {0,1,2} MITM + 符号計数) が直接 MITM と q = 3,5,7,11,13,17,19
   の全 m で完全一致。T1-T6 (核 = t 部分空間、Gram rank = h、
   z-rank = h、valid y = 3^h) も ALL PASS。

## 結果 (CLOSED)

q = 19 census (computed) + 点側崩壊定理 (proved) + 2 予想
((Span)、C'、q ≤ 19 検証) で、点側 census 完全性が
「(Span) + C' ⟹ 全奇数 q の閉形式」まで還元された。

## 並走

n11 battery レーン (10502/10583)、丸レーン (丸 313/314/315、
K3062-K3064 使用済みを出版直前の commit 一覧で確認)、
ktpi・e41 レーンに不接触。出版前に main を再 fetch し
(tip 900e1adaab)、K3065/K3066 の空番を commit メッセージの
K30xx 言及スキャン (K3054-K3064 が丸レーン使用済み) と
search_code で確認。
