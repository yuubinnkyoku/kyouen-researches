# oddq-newfam-isomorphism-0030z の thirdparty xcheck (0050z fastlane, 2026-12-25)

0030z セッションが出版した
`oddq-newfam-isomorphism-0030z-20261225` (claim: q=593/809/881/929 の
構成的同型・K3226) のうち、**手法を変えた独立再検証** (thirdparty
xcheck)。対象は構造が最も深い 2 件:

- **q=929 (主張 3)**: 0030z は個別化-精密化で grid(E_3, C) を構成。
  本 xcheck は (i) 重量 30 語 (31 個) に対する atom シグネチャで
  31 列を復元し E_3 ⊠ R_K の 4096 語一致、(ii) 重量 10 語の対交差
  パターン (f(g) = |D∩(D+g)|) からブロックシフト標識 ψ を復元し
  点写像 φ を点別に解いて φ(R_K) = R_class (1024 語一致)、
  (iii) CRT 合成で 93 ラベル全体の語ごと一致、を独立に再現。
- **q=593 (主張 4)**: 0030z は幾何アフィン作用の解析と明示同型。
  本 xcheck は**クラス側の対称化 triple 不変量テーブルでアンカー
  した軌道探索** (33-cycle を Aut(K_atom(593)) 内で直接復元) し、
  relabel 後 4096 語が class {C0,C1,C3} と語ごと一致することを
  再現 (v0=0 で 0.3s)。パイプラインの健全性確認として 929 の
  既知ラベリング (iso929_full.json) でも軌道復位 + 全語検証 PASS。

両者とも入力 K_atom は 0030z 成果とは独立に、出版済み
light_cprime.py (2240z kit) から再抽出したものを使用
(katom_newfam_extract.py・抽出 W は 0030z 出版値と一致)。

## 結果

- iso929_full.py: E_3⊠R 一致 4096/4096・φ(R_K)=R_class 1024/1024・
  93 ラベル語ごと一致 4096/4096 (行置換 6 通りすべて成立は
  E_3 ⊠ R の行対称性から)。exit 0。
- orbit_anchor.py (sanity): 929 の 93-cycle 復元 + 全語検証 True。
- orbit593.py: 593 の 33-cycle 復元 + 全語検証 True。exit 0。

→ 0030z 主張 3・4 (K3226) の**独立検証 (verifies)**。

## ファイル

- `scripts/katom_newfam_extract.py` — K_atom 再抽出 (要 light_cprime.py。
  2240z kit `oddq-census-ext-501-1000-2240z-20261224/scripts/` から
  同一 sha256 のものを想定)。
- `scripts/iso929_full.py` — 929 チェーン (自己完結)。
- `scripts/orbit_anchor.py` — 対称化 triple 不変量 + アンカー付き
  軌道探索の実装と 929 sanity。`scripts/orbit593.py` は本ファイルの
  関数定義部を exec するため同じディレクトリに置いて実行。
- `outputs/katom_newfam.json` — 再抽出 K_atom データ (593/809/881/929)。
- `outputs/iso929_full.json` — 93 ラベル (label93)・φ・ψ・行置換。
- `outputs/iso593_orbit.json` — 593 の 33-cycle (orbit)。
- `outputs/xcheck.log` — 統合実行ログ (すべて exit 0)。

## 再現

```sh
cd scripts
python3 iso929_full.py                 # ~30s
python3 orbit_anchor.py                 # ~10s (929 sanity)
python3 orbit593.py                     # ~10s (593)
# 抽出からやり直す場合 (light_cprime.py が必要):
python3 katom_newfam_extract.py
```

標準ライブラリのみ。GF(2^L) は原始多項式
(x^4+x+1, x^5+x^2+1, x^10+x^3+1) で実装。

## アドデンダム (0050z 第2ハーフ): 809・881 の xcheck

`scripts/orbit809_881.py` (関数定義は `orbit_anchor.py` を exec・同一
ディレクトリで実行)。K3226 主張 1・2 の独立再検証で、**K3226 主張
1-4 全 4 ファミリーの thirdparty xcheck が完了**:

- pipeline sanity: 593 既知ラベリング (iso593_orbit.json の v0=0) で
  アンカー付き軌道再探索 + 全語検証 PASS (0.3s)。
- **q=809 (主張 1)**: クラス cyclic [15,6,6] 定義集合 {C0,C1,C7}
  (GF(16)・x^4+x+1) と W 一致 ({0:1,6:25,8:30,10:3,12:5}) → v0=0 で
  15-cycle 軌道 [0,2,4,6,8,10,12,11,9,7,5,3,1,13,14] 発見 →
  64 語 word-by-word 一致 (0.0s)。
- **q=881 (主張 2)**: クラス cyclic [21,8] 定義集合 {0,1,5}
  (E_3×E_7 grid・K3222 の S = units(21)∪{0} に相当・GF(64)・
  x^6+x+1) と W 一致 ({0:1,6:21,8:21,10:105,12:98,14:3,18:7}) →
  v0=0 で 21-cycle 軌道発見 → 256 語一致 (0.2s)。
- 決定的 (再実行で orbit809_881.json は byte-exact 同一)。

再現: `python3 orbit809_881.py` (ALL PASS・exit 0)。
