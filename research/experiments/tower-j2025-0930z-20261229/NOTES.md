# tower-j2025-0930z-20261229 — 参照行塔の統一構造 j=20..25 窓内検証 + R4 導出

K3757 (統一構造) の未検証ステップ j=20..25 を engine 窓内比較で検証し、
K3754 準多項式 count(j) の新点 6 点 (20..25) を打刻。さらに K3764 R4
(タワー d-law) を統一構造から機械導出 (U3 の K3757 全称予想への帰着) し、
engine 直接検証で s≤38 に拡張した。

## 環境

- engine.py: pinned model 447f639d (sha256 952fcdae…・cm7-tower-0547z kit と byte-exact)
- tower.py: sha256 3d519f6c… (cm7-tower-0547z-20261229 と byte-exact)
- exc_count.py: sha256 b424ea4e… (cm7-exccount-0455z-20261229 と byte-exact)
- 回帰: verify_engine_win.py 19 → cells=76,274 BAD=0 (0547z の j=19 結果を再現)

## 主結果 1: j=20..25 の窓内検証 (verify_j2025.py)

窓: n∈[1,j+3], w∈[−4,2j+14], y∈[0,60]。
(j+3 で全例外行を被覆: FAM/CROW可視/SATB/STEP0 はすべて n≤j+2・
行レベル差異は y≤j+3 に出る。1 パスで engine vs 統一形式 (Layer E)・
generic との差分行発見 (Layer D)・法則行の engine-free 再列挙 (Layer L)・
準多項式・条項別領域計算との照合 (Layer Q) を同時実行。)

| j | cells | BAD | 例外数 | FAM | CROW | SATB | STEP0 | count(j) 予測 |
|---|---|---|---|---|---|---|---|---|
| 20 | 82,547 | 0 | 170 | 110 | 55 | 5 | 0 | 170 ✓ |
| 21 | 89,064 | 0 | 179 | 127 | 40 | 6 | 6 | 179 ✓ |
| 22 | 95,825 | 0 | 211 | 133 | 72 | 6 | 0 | 211 ✓ |
| 23 | 102,830 | 0 | 208 | 150 | 46 | 6 | 6 | 208 ✓ |
| 24 | 110,079 | 0 | 240 | 156 | 78 | 6 | 0 | 240 ✓ |
| 25 | 117,572 | 0 | 247 | 176 | 57 | 7 | 7 | 247 ✓ |

(j=25 実測: cells=117,572・例外 247 = FAM 176 + CROW 57 + SATB 7 + STEP0 7。)

全 j で: **法則集合 == 発見集合 (set equality)**・条項別一致・
STEP0 の j パリティ制御どおり (j=20,22,24 で不出現・21,23,25 で出現)。
SATB=⌊(j+3)/4⌋ 則: j=20..25 で 5,6,6,6,6,7 = ⌊23/4⌋,⌊24/4⌋,⌊24/4⌋,⌊26/4⌋,⌊27/4⌋,⌊28/4⌋ ✓。
**j=22 は SAT 帯が 2j+3=47 に伸びる最初のステップ** (構造ストレス点) —
BAD=0・例外表完全再現で問題なく吸収。

### TAMPER 訂正 (重要・正直な記録)

verify_j2025.py 本体のインラン TAMPER (fam_hi: FAM 上界→2j+4・
crow_lo: CROW 下界→2n) は**両方 vacuous だった**:
- fam_hi: w=2j+4 では FAM 残差 (w≡n+2[j奇] (4)) が n≡0 (4) を、
  k≥0 (s=2j+4+[n奇]−2[..]≥w) が n≡1 (4) を強制し、**すべての j で
  矛盾して行が存在しない** (FAM 上界 2j+3 は残差タイトであることを
  示す micro-lemma)。
- crow_lo: j 偶では 2n+[j奇]=2n で恒等変異。
- (追加で判明) fam_s_drop (FAM s 式の −2[n≡0,3(4)] 項の除去) も
  membership 比較に対しては vacuous: k が n≡0,3(4) で +1 されるだけ
  で k≥0 の反転は起きず行集合は不変。

正しい TAMPER は tamper_check.py で実行: no_step0(j=21, 179→173)・
no_satb(j=20, 170→165)・crow_shift(j=20, 170→120)・fam_lo(j=20,
FAM 下界→2n, 170→175) の **4 変異すべて DETECTED** (法則集合 ==
発見集合が engine 検証済みなので、法則の任意の membership 変化が
比較を破る)。output/tamper_check.txt 参照。

**K3754 準多項式は 10 連続新点 (j=16..25) を通過** (16 点正確一致 → 22 点)。
残る予測: j≥26 (count(26)=?・j≡2(4) 句)。

## 主結果 2: R4 を統一構造から導出 (derive_r4.py・engine-free)

**Layer G**: X=(n,1^{j+1})・B(X)=n+2j+2・σ=(n+j+1) mod 2・行 c は
w=n+2j+2−c。d_unified(n,j) を tower_pred のパターン類型判定で厳密に
計算 (各句の行パターンの最終変化点は y≤max(n+j+1, c) に限定されるため
有限サンプリングで all-σ 判定が厳密。w<0 の行は SAT 交互部が空でない
(B(n)≥3) ため決して all-σ でない)。

**d_unified(n,j) == d_formula(n,J=j+1) = min(2(J−⌊n/2⌋)⁺, 4⌊n/4⌋+1)**
がグリッド n≤60・j≤59 (3,540 セル) で **不一致 0・未解決 0**。

含意: **「統一構造が (n,j) で成立するならば R4 が (n,J=j+1) で成立する」**
(K3764 U3 は K3757 の全称予想に帰着)。これは 2 つの閉形式に対する有限な
機械検証であり、その限りで無条件の計算結果。

**Layer Q/Q2**: 条項別準多項式 (FAM/CROWvis/SATB/STEP0) を exc_count の
値から独立に fit → K3754 の既存閉形式と完全一致 (j=1..200 で
領域計算と EXACT・4 条項の和が count(j) 準多項式と j=1..200 で EXACT)。
(K3754 の閉形式の独立再導出による確認。新規性なし・再確認として記録。)

## 主結果 3: R4 の engine 直接検証を s≤38 へ拡張 (verify_dr4_engine.py)

タワー (n,1^{j+1})・j=20..25 (n≤10)・j=20,21 (n≤16) の 72 個。
d_engine を K3759 証明済み窓 y≤2s+1 で厳密計算 (s≤38・出版済み
センサスの s≤26 を超える)。**72/72 で d_engine == d_formula**
(最初の非 all-σ 行は常に c=d_formula+1)。例: n=16,j=21 は cap の
d=17=4⌊16/4⌋+1 を engine で直接確認。

## エピステミック状態

pinned engine model 447f639d セマンティクス内のみ。j=20..25 は窓内検証
(n≤j+3, −4≤w≤2j+14, y≤60) で例外表の完全再現 (件数・条項別・全行・
法則集合との set equality) まで確認。完全地図の地位には j≤16 の batterie
が必要 (K3757 と同一の限定)。**すべての j で統一構造が成立することは
予想 (未証明)**。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
全行 adoption-pending scratch・WIN/LOSS 判定は chain-owner 専権・
check.py/build.py 未実行 (PC 到達不可・scheduled task)。

## 技術 lesson

- (a) 窓の n 上限は j+3 で十分 (FAM/CROW可視/SATB/STEP0 の全例外行が
  n≤j+2・w≤2j+3 に住むことは句条件から示せる)。y≤60 は行差異の
  出現範囲 y≤j+3 を大きく上回る。
- (b) 1 パスで Layer E/D/L/Q を同時実行すると engine コスト半減。
  発見行の分類と法則列挙は同じ優先順序 (SATB>STEP0>FAM>CROW) を使う。
  句条件の対は互いに排他 (FAM 下界 2n+[j偶] は SATB 行 w=2n−1 を
  排除など) — 衝突ケースなしを句条件の合同計算で確認。
- (c) **背景プロセス起動直後に一時的なファイル視認性の消失が起きる
  環境ノイズあり** (setsid 起動直後の ls/tail が数秒間 ENOENT を返すが
  数秒後に復帰・ファイル自体は無事)。ls 失敗で再書き込みしないこと。
