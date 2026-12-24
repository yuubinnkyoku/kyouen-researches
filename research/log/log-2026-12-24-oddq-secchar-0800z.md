# log: oddq SEC-CHAR secant half-bit閉形式(K3176) — 0800z fastlane (2026-12-24)

前セッション（0630z、K3175 DECK-FACTOR）の継続。0630z残課題の最優先
「secant側√Δ_c障害物の除去」を解決し、SEC-CHAR/TANSEC/PLUECK/VIETA/CHI-SQ
バンドルをK3176として出版した。

## 1. 開始時の確認

- 最新main: 337e9bdbc1（07:41Z・前回0630zセッションの成果K3175を含む）。
  並走する長期レーン（n11バッテリ）のコミットは続いているが、
  oddq系との衝突なし。
- 0630zセッションから引き継いだ未検証資産: secant側y値への
  DECK-FACTOR型因数分解探索（PLUECK/TANSEC/SEC-CHARの予備導出と
  verify_secchar.py初版・未実行）。

## 2. セッションの流れ

1. verify_secchar.py 初版を実行 → q=5 は全PASSするが q=7,11,13 で
   vieta/sec-char系が失敗。デバッグの結果、**モデルスクリプトの
   kdet = (xy^q−x^q y)/(g2−g2^q) がチャートdetの負**であることが原因と
   判明（導出はチャート規約で行っていた）。q ≡ 1 (mod 4) では
   χ(−1) = +1 のため q=5 では符号の取り違えが検出できない。
2. 検証器をチャートdetに修正（deckchkでA,B,Cのsplit公式実装と照合）、
   Vietaをs=1パラメータ化の代数y値に対して検査するよう修正
   （モデル点はcanon正規化で点ごとにμ²スケールされるため値レベルの
   Vietaはモデルy値には成り立たない。χレベルは不変）。
3. 退化類c₀の検査も修正: 第2根のy値に1/β²が抜けていた点を修正し、
   モデルy値との比較をχレベルに変更。
4. 全ケースでALL PASS（q=5,7,11,13,17,19）。EXTRA検査をC=0行にも拡張
   して再実行、やはりALL PASS。
5. 証明の整理: 0500z S2で場合分けが必要だった部分を、反不変直線
   {t·h₀} の議論による統一補題CHI-SQで置き換え、場合分けなしの
   統合証明に。HB（両secant点のhalf-bit一致）が証明の副産物として
   証明済みに昇格（それまで数値事実のみ）。退化類では
   y₁ = −C/β（1行証明）・y₂ = −s²/(Cβ)（PLUECKのα=0特殊から
   C(γ²C+β²B) = β²s²）という厳密値も確定。
6. 出版: K3176 item + claim + log + キット
   （research/experiments/oddq-secchar-0800z-20261224/）。

## 3. 主結果（K3176）

- **SEC-CHAR**: δ_{j,c} = χ(−1)·χ(det(Z₁,g_c)) = χ(−1)·χ(det(Z₂,g_c))
  （Z_{1,2} = W∓2sNu、W = Cn+2ANu、チャートdet）。√Δ_c不要・
  必要な√は行のs = √(A²+BC)のみ。退化類・C=0行を含む全secant類で成立。
- **PLUECK**: Aβ+Cγ = Bα（2次元Plücker恒等式）。
- **TANSEC**: det(Z₁,z)det(Z₂,z) = C²Δ_z（∀z ∈ K²、類ベクトルに限らない）。
  C=0行は det(Nu,z)det(λ²Nu−4Nv,z) = Δ_z。
- **VIETA**: y₁+y₂ = −(Cβ+2Aα)/α²、y₁y₂ = s²/α²（s=1パラメータ化）。
  0500z S2の符号規約確定。
- **CHI-SQ**: χ((√D₁∓√D₂)²) = χ(D₁) = χ(D₂)
  （χ(D₁)=χ(D₂)、D₁≠D₂ のもと）。
- **系HB**（証明済みに昇格）・**系EXTRA**・**系TANG**・**系退化類**・
  **系C0**。
- **route note**（未証明・次回リード）: δ = χ(−1)χ(λ₁)·χ(det(g_{c₁},g_c))
  とE[j][P]行因子χ(λ₁(j))のG = E^T Eでのキャンセル。

## 4. 検証

verify_secchar.py（独立実装）: q ∈ {5,7,11,13,17,19}、全asym rep線39本
（C=0行9本）×全類。PLUECK 582・TANSEC 458・TANSEC-DEG 124・
SEC-CHAR 169・SEC-CHAR-deg 30・SEC-CHAR-C0 53・VIETA 169・EXTRA 252・
HB 252・TANG 78・deckchk 39、すべて fails 0。検証は証明の一部ではない。

## 5. 残課題（次回へ）

- (a) E[j][P] = χ(−1)χ(λ₁(j))·χ(det(g_{i₁(j)},g_{c_P(j)}))·u_P^{[sel]}
  分解の検証（U1ルート・Gのclass-geometric文字和化）。
- (b) κ_j := Δ_c/(det(g_{c₁},g_c)det(g_{c₂},g_c))（c非依存）の閉形式化
  （K3174 PNのΔ_c閉形式との合成・λ₁λ₂ = C²κ_j）。
- (c) q=59 (h=30, 3|h) 抽出（dim ker B の3|hテスト6例目。
  gf4_lite.pyのlog/alog構築のarray('i')直接化・line_setのtuple化で
  メモリ削減後に extract_lowmem.py 59 をバックグラウンド起動）。
- (d) ker B零和3分割のt空間構造。
