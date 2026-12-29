# cm7-sixpile-0116z-20261229 — 6パイル族 (n,1,1,1,1,1) の完全閉形式マップ (K3739 kit)

## 概要

対角座標 w=R−z における 6 パイル族 J_w(n,y)=H(y+w,(n,1,1,1,1,1),y) の完全閉形式マップ
(jmap.py `J_pred`) を飽和有限ケース検証 + R 強帰納で証明した (pinned engine 447f639d
セマンティクス内の全称命題)。K3738 (5パイル I) の j=4 版であり、ライン族参照行塔
(n,1^{j+1}) の j=4 ステップ。同一セッションで K3737 (j=2)・K3738 (j=3) に続き 3 件目。

## 再帰構造 (automaton)

X=(n,1,1,1,1,1) の engine の子はちょうど 3 種:
- 石除去 (n≥2): (n−1,1,1,1,1,1) @ (R−1, z) → J_{w−1}(n−1, y)
- 1パイル除去: (n,1,1,1,1) @ (R−1, z+1) → I_{w−2}(n, y+1)   [I は K3738 定理Iで既知]
- z手 (y≥1): 1 ^ H(R−1, X, z−1) → 1 ^ J_w(n, y−1)

automaton 恒等式 J_w(n,y) = mex({J_{w−1}(n−1,y)} ∪ {I_{w−2}(n,y+1)} ∪ {1^J_w(n,y−1)})
を engine に対して 29,469 セル検証 (BAD=0)。

## 完全マップ (jmap.py の正本実装を参照)

[n even]=1−n mod 2, B(n)=n+5+[n even], R=y+w として:

- 例外 10 点: (1,3): C(0) / (1,5): Ones(4,0) / (1,9): Ones(2,0) /
  (2,4): C(1) / (2,6): Zeros(3,1) / (2,10): SAT(12) /
  (3,5): SAT(B(3)) / (3,7): Ones(2,0) / (3,9): C(0) / (3,11): SAT(12)
- (A) w≤0 または w∈{2,3,4,6,7,8,10,11}: J = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
- (B) w=1: n奇 → 1 (y≤n+4), 2 (y=n+5), 0 (y≥n+6)   [Ones(n+5)] / n偶 → 1
- (C) w=5: n奇 → 1 (y≤n), 2 (y=n+1), 0 (y≥n+2)     [Ones(n+1)] / n偶 → 1
- (D) w=9: n奇 → 1 (y≤n−4), 2 (y=n−3), 0 (y≥n−2)   [Ones(n−3)] / n偶 → 1
- (E) n奇:
      偶数w, 12≤w≤n+5:   1 (y≤n−7) / 2 (y=n−6) / 0 (y≥n−5)   [Ones(n−6)]
      w=n+7:              1 (y≤n−9) / 2 (y=n−8) / 0 (y≥n−7)   [Ones(n−8)]
      w=n+9:              1 (y≤n−11) / 2 (y=n−10) / 0 (y≥n−9) [Ones(n−10)]
      その他:             0
- (F) n偶:
      奇数w, 13≤w≤n+5:    0 (y≤n−7) / 2 (y=n−6) / 1 (y≥n−5)   [Zeros(n−6)]
      w=n+7:              0 (y≤n−9) / 2 (y=n−8) / 1 (y≥n−7)   [Zeros(n−8)]
      w=n+9:              0 (y≤n−11) / 2 (y=n−10) / 1 (y≥n−9) [Zeros(n−10)]
      その他:             1

負の k の Ones/Zeros・空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、小 n の
定数ケースと整合する。例外 10 点は F:3・G:6・I:13・J:10 の並びで、I の 13 から減少
(階段×帯衝突の構造が j=4 で部分的に「帯の内側」に吸収されたため)。

## 塔 j=1..4 の構造則 (観察・メタ予想)

- B_j(n) = n+j+1+[n≡j(2)] (F: n+2+[n奇]・G: n+3+[n偶]・I: n+4+[n奇]・J: n+5+[n偶])
- 安定値 = [n≡j(2)]、安定化 w≥n+2j+2 (j=1..4 で確認: n+4, n+6, n+8, n+10)
- 階段: w≡n+1 (2) で Zeros(k, stable) / Ones(k, stable)、ステップは
  プラトー (k=n−2j+2) → w=n+2j−1 (k=n−2j) → … 2 ずつ減衰、最終段 w=n+2j−1
- SAT 帯 {2,3,4} ∪ ({6..2j+3} \ {1 mod 4 の特殊 w})、特殊 w∈{1,5,9,...} (≤2j+3)
- 全 j での統一定理は未証明 (次課題)。j=1..4 の 4 点でパターンが安定。

## 証明手法 (K3734/K3735/K3737/K3738 と同じ「飽和有限ケース検証」)

恒等式 J_pred(親) = mex(J_pred(石子) ∪ I_pred(1パイル子) ∪ 1^J_pred(z子)) を
子も閉形式で全点検証 (I_pred は K3738 正本・imap.py)。
シグネチャ (親 J パス・石子 J パス・1パイル子 I パス・z子 J パス + (n,w,y) パリティ)
で恒等式の真偽が決まる。拡大窓 4 段階 (最大 −8≤w≤38, y≤60, 62,282 点) で
シグネチャ 336 が n≤18 窓以降飽和、全窓 BAD=0。拡大窓 n≤26 (96,902 点) でも
336 不変・BAD=0。基底 R=0 → J_pred=0。
→ R 強帰納で J_pred = H が全 (R,n,z≥0) で成立。

## 検証結果 (output/)

- verify_jmap.txt: 直接アンカー 62,282 セル (n≤22, −8≤w≤38, y≤60) BAD=0
- verify_jidentity.txt: 恒等式 4 窓計 109,018 点 BAD=0・シグネチャ 336 飽和
- verify_jextra.txt: (1) ランダムスポット 3,000 点 BAD=0
  (2) automaton 再検証 29,469 セル BAD=0 (3) 拡大窓 96,902 点 BAD=0・飽和 (336)

## エピステミック定型

本キットは pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題であり、機械検証証明である。証明の正当性は
jmap.py の決定木の列挙の完全性とシグネチャ設計・シグネチャ飽和に依存する。
「塔 j=1..4 の構造則」セクションは有限観察からのメタ予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。

## ファイル

- engine.py — pinned engine (blob 447f639d 確認済み)
- closedforms.py, fmap.py, gmap.py, imap.py — K3734/K3735/K3737/K3738 正本 (参照・子計算)
- jmap.py — J_pred 正本 + 決定パス版 J_path
- verify_jmap.py / verify_jidentity.py / verify_jextra.py — 検証 3 種
- output/*.txt — 実行結果
- MANIFEST-sha256 — 全ファイルの SHA-256
