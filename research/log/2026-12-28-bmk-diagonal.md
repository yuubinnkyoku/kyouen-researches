# 2026-12-28 — 定理 BMK ((m,1^k) B 対角線スパイク則) の証明と出版

## やったこと

高速レーン・近境界対角線プログラムの第 3 段。K3657 (MW, bound−2 対角線
d−z = s−4, s−3) → K3659 (MW3, bound−3 対角線 d−z = s−5) に続き、
(m,1^k) 族の B 対角線 d−z = k−1 を完全に決定した。

**定理 BMK**: m ≥ 2, k ≥ 1, z ≥ 0, X = (m,1^k), d = z+k−1
(R = m+2k+z−1, σ = (m+k) mod 2) 上で

- z < m−2k: H = 1⊕σ (prefix)
- z = m−2k: H = 2 (スパイク)
- z > m−2k: H = σ (suffix)

スパイク位置 z = m−2k のサンドイッチ。k=0 スライス (X=(m)) は ST の
対角線系 g と一致 (則は k ≥ 0 で一様)。

## 発見の経緯

1. k=1 (d−z=0) の B(m) 則 (スパイク z=m−2) は MW1/MW3/bound−4 の
   (3,1)/(4,1)/(5,1) スパイクで既に観測済みだった。
2. k=2 (d−z=1) を走査: (4,1,1)@z=0 → 2、(5,1,1)@z=1 → 2、
   (6,1,1)@z=2 → 2 — スパイク z = m−4。m ≤ 3 はスパイクなし全 σ。
3. k=3 (d−z=2): スパイク z = m−6。一般則 z = m−2k と予想。
4. 手証明: 三重辞書式帰納 (m,k,z)。A 子 → BMK(m−1,k,z) または AO
   (m=2)、B 子 → BMK(m,k−1,z+1) または ST (k=1)、C 子 →
   BMK(m,k,z−1)。鍵は σ(m−1,k) = σ(m,k−1) = 1⊕σ(m,k) のパリティ
   噛み合わせ。全ケース (prefix/spike/suffix × z=0 エッジ × m=2/k=1
   基底) を手で組み立て確認。
5. verify_bmk.py で機械検証: TOTAL BAD = 0, ALL PASS
   (L0 AO 2,744 + L0b ST 3,528 + BMK statement 1,352 + BMK KERNEL 594
   オプションレベル + X1 k=0 観測 + X2 既出版セル一致)。

## 教訓

- X2 交叉チェックで R を 1 つ取り違えた (H(8,...) とすべきところ
  H(9,...))。有限セルの取り違えミスは今回で 3 回目。engine 直接計算で
  子セルの値を先に確定してから verifier の期待値に入れるのが有効
  (KERNEL が自動照合するので本体は 1 発 ALL PASS だった)。
- engine pin 表記の混乱を解消: キット間の「pin 447f639d」は git blob
  sha1、ファイル sha256 は 952fcdae (1042 bytes, trailing newline なし)。
  同一 blob の 2 つのハッシュ表記。

## 出版

- kit: research/experiments/bmk-diagonal-1607z-20261228/
  (PROOF-BMK.md, verify_bmk.py, engine.py, output/output_verify_bmk.txt,
  MANIFEST-sha256)
- knowledge item: K3661 (K3660 は並走レーンの antiov-closure が使用済み)
- 依存: K3641 (AO), K3643 (ST)。既存の TW/GM/GU/DST に依存しない
  独立証明系。

## 次の候補

- bound−4 対角線 (d−z = s−6) の定理化: センサス済み。BMK 出版により
  (m,1)/(m,1,1) 例外は吸収済み。残る例外族は (3,2,1^k) と
  (2,2,2,1^k) (E3, GM M=2 スパイク w*=3 と一致) と no-1s 例外
  (2,2,2)/(5)/(4,2)。
- (m,2,1^k) 族の同型対角線 (d−z = ?) — BMK の帰納構造が
  (m,a,1^k) に一般化できるか。
