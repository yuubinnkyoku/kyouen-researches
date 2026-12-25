# claim 2026-12-25 1300z: regcyc-class

- **status: CLOSED**
- session: 2026-12-25 1300z fastlane
- kit: research/experiments/regcyc-class-1300z-20261225/
- K item: K3260-regcyc-class

## claim

K3259 の open「単一共役類性の群論的特徴づけ（等号 #full = |G|/N を
満たす推移的群のクラス）」と「c の冪の個数 φ(N) と |G|/N の関係の
一般論」を解決する定理パッケージ REG-CYC-CLASS を出版する。

主要な結果:

1. **THM-COUNT（全称・初等群論）**: 正則巡回部分群の集合
   R(G) = {⟨h⟩ : h full N-cycle} 上の G-軌道 O ごとに、full N-cycle の
   G-共役類は剰余類群 U(N)/im μ_{C_O}（μ: N_G(⟨h⟩) → U(N) は乗数
   準同型）と全単射し、各類のサイズはちょうど |G|/N。よって
   **#full(G) = (|G|/N)·Σ_O φ(N)/|im μ_{C_O}|**・倍率 = 類数
   （K3259 下界 #full ≥ |G|/N の精密化・#full は常に |G|/N の正整数倍）。
2. **THM-EQUAL-CHAR（全称）**: **#full = |G|/N ⟺ (i) G が R 上推移的
   ＋ (ii) 乗数写像 μ: N_G(⟨c⟩) → U(N) が全射**。
3. **欠陥モードの分解**: 等号の破れは乗数欠陥（C_N 正則・D_5・D_8）と
   多軌道欠陥（**Hol(C_8)**: 2 つの正規正則巡回部分群で ratio 2・
   **A_9**: 2 軌道×3360 で ratio 2）の独立な 2 モードに分解。
   **Hol(C_9) は複合**（第 2 軌道の im μ は位数 3・ratio 3 = 1+2）。
   Hol(C_8)/Hol(C_9) は **c の冪でない full cycle を含む初の等号破れ例**
   （K3259 の反例 C_6/C_8 は c の冪のみ）。
4. **COR-ALTN（全称）**: N 奇 ≥3 の A_N の full N-cycle はちょうど
   2 類（#full = 2|A_N|/N）。機械が発見したトレードオフ:
   E_N ⊊ U(N) なら単一軌道×2 類（N=5,7・E_p = QR(p)・Zolotarev）・
   **E_N = U(N) なら 2 軌道×1 類（N=9・全乗数が偶置換で
   Hol(C_9) ≤ A_9・|N_{A_9}(⟨c⟩)| = 54）**。両ルートとも計 2 類で
   古典的な分裂規準（C_{S_N}(h) = ⟨h⟩ ≤ A_N ⟹ 2 分裂）と一致。
5. **COR-GRID**: grid 群 S_m×S_n（gcd=1）は (i)+(ii) を満たし
   #full = (m−1)!(n−1)!・単一類（K3253 GRID-CYC の構造的再導出）。
6. **COR-POW**: c^a が full ⟺ gcd(a,N)=1・c^a ~_G c ⟺ a ∈ im μ
   （K3259 open の解決）。
7. **APP-LEAK**: (3,4) leak Aut（2304）の単一類・192 = 2304/12 を
   (i) R = 48 部分群単一軌道 + (ii) im μ = U(12) の 2 検査だけで構造認証
   （K3259 の共役閉包直接計算と独立なルート）。

検証: 単一ファイル検証器（stdlib のみ・決定的・約 17 秒・別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）が
**8 checks ALL PASS**:
- 22 群で THM-COUNT を直接類列挙と完全照合（軌道ごと類数・合計・
  各類サイズ = |G|/N・EQUAL-CHAR 同値・ratio = 類数・#full = |R|·φ(N)）。
  A_9 は 181440 元の全列挙。
- 40+ 件の紙計算値・欠陥モード分解（乗数 5 群・多軌道 2 群・複合 1 群）。
- E_N 計算・E_p = QR(p) (p=5,7)・E_9 = U(9)・A_N 2 類トレードオフ。
- COR-POW（7 群・全単位数で c^a ~ c ⟺ a ∈ im μ）。
- stab 2304 健全性 + (i)+(ii) ⟹ 単一類 192。
- grid 4 群で (i)+(ii) ⟹ #full = (m−1)!(n−1)!。
- K3259 回帰（C_6 2>1・C_8 4>1・D_6 2=2 単一類・grid(3,5) 48・
  stab(3,4) 192 単一類・下界全群・ratio=類数全群）。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- (5,4) の単一類は引き続き K3259 の導出（本 claim は (3,4) の直接
  構造認証のみ・過大主張しない）。
- K番号 K3260 は出版時点の最新 main で空き確認
  （items/claim/experiment/log の4パスとも取得 404）。

## CLOSE

- 出版コミット: 2af143c3（7ファイル・1コミット・main）。
- fetch-back 照合: 7/7 byte-exact（remote 取得内容 == local 生テキスト・
  git blob SHA-1 全一致: README e9a54af7・verify.py 0b07cb1d・
  verify.json 60610bd6・verify.log ea3f75c2・K item df0054ec・
  claim c718260a・log eb823f2e）。
- 検証: ALL PASS・8 checks・決定的（別 cwd 再実行で log byte-identical・
  JSON は meta.elapsed_sec 以外 byte-identical）・stdlibのみ・約17秒。
- K番号 K3260 は出版時点の最新 main で空き確認
  （items/claim/experiment/log の4パスとも取得 404）・出版後の
  list_commits で K3260 の奪合なし（直前は n11 レーンのみ）。
- 並走 n11 長期レーン（10583 battery）とのパス・K番号衝突なし。
