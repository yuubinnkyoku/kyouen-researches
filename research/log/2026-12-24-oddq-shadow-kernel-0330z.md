# 2026-12-24 高速レーン 0330z(0300z 続続): Theorem SR で K3114 の影例外を完全説明

## 経緯

- 0300z セッションの出版後、HB(Lemma K3136)の全称証明を発見し
  computed → proved に昇格して出版(c4e53165、K3136・キット
  notes/README/MANIFEST/claim/log 更新、リモートと byte-exact 照合)。
- 続いて残課題 (a)「G の成分の冪剰特徴和としての表現」に着手:
  HB の系として E の全成分が明示的 GF(q)* 元の平方剰余記号に
  なることに着目し、抽出器(cprime_chars.py)を作成。
  q ∈ {5,...,19} 全点で V5 ALL PASS。
- 抽出データで構造を調査: T_row = T_pair(行・ペアの t 不変量が
  同一集合)、τ は t を保存、正規化後の Toeplitz/Hankel/乗法構造は
  全 q で否定(group-determinant 因子分解の単純路線を閉じた)。
- 並行して det E の 2 進付値を精査したところ、v₂(det E) が
  h−1 を厳密に超えるのが q=11,17 のみであること、そしてそれが
  K3114 の影例外の発生素数と正確に一致することに気づいた。
  augmented difference GF(2) 行列 B を定義して調べると、
  ker B の非零ベクトルのサポートが K3114 の例外 6 個と完全一致。
  影系の方程式を E の言葉で書き直すと全行が同一の方程式に
  帰着することが示され、**Theorem SR(影可解 ⟺ 1_S ∈ ker B)**
  として全称証明できた。SNF 補題(v₂ ≥ h−1+dim ker B)も
  Smith 標準形で初等証明。

## 出版

- K3138(Theorem SR + Lemma SNF、proved + computed): 影⟺カーネル
  恒等定理。K3114 例外 6 個の完全説明。影解析の GF(2) ランク
  1 回化。
- K3139(V5、proved な HB の系 + computed): E 成分の明示的 GF(q) 元
  と X 行列データ(q ≤ 19 全文)、構造観察(τ の t 保存、
  Toeplitz 系否定)。
- キット追記: scripts/cprime_shadow_kernel.py・cprime_chars.py、
  outputs 5 件(shadow_kernel_small/23/q37、chars_small/big)、
  notes §8(SR+SNF)・§9(V5)・§10(再現)、README 項目 6-7。
- claim 2026-12-24-0330z-oddq-shadow-kernel.md。

## マイルストーン

**K3114 の影例外は「謎の 6 個」ではなく E の mod-2 カーネル構造**:
q=11,17 で dim ker₂ B(E) = 2(他の q ≤ 37 では 0)、影可解 S は
カーネル非零ベクトルのサポート(各 2²−1 = 3 個)と完全一致。
影解析が新しい q で GF(2) ランク計算 1 回で閉じるようになった。

## 教訓・備考

- det の付値異常(v₂ > h−1)は「影例外の素数」との相関から
  侵入するのが正解だった。個別の S の列挙(52,068 個)より
  行列全体の不変量(ランク・付値)先。
- 影系は素朴に見ると行ごとに異なる方程式に見えるが、
  ロックで簡約すると全行が同一の方程式になる(Σũ = m ⊕ a_j·1_S)。
  「可解性 = RHS の行独立性」という退化構造が SR の本体。
- run_typescript の file_system.read_file 経由で push_files に
  content を渡す方式は今回も有効(git blob SHA-1 で remote と
  byte-exact 照合)。
- 並走 n11 レーンが高頻度で push しているが、push_files の
  競合は最新 main 確認 + リトライで解消できる(前回実績)。
- バックグラウンドプロセス(nohup)は bash 呼び出しをまたいで
  生き残らない。q=41 の模型構築(~400 秒)は 300 秒の
  コマンド上限を超えるため、次回は分割実行か実行環境の
  持ち越しで対応する必要がある。

## 次回候補

1. dim ker B(E_q) の次元公式: なぜ 11,17 でのみ 2 か。
   X 行列(K3139)との関係で説明できる可能性。
2. G の成分 = Σ_j χ_q(X[j][Q]X[j][P]) の Jacobi 和同定。
   X データは出版済み(q ≤ 19)。
3. q=41,43: 構築を分割実行して E_q を作り、K2 ランク + det 計算で
   (U1) の有限証明書を延長(影解析はランク計算で即閉じ)。
4. 11×11 接続: 影解析のランク 1 回化は長期レーンの z-系部分問題
   にもそのまま使える(E_q 相当の行列があれば)。
