---
id: K3191
title: "KAP-CHI-EXT: §10-4 残ビット u_a = χ(kap₁^a) の χ レベル調査完了——N-ANCHOR-GEN（任意の y ∈ K* で χ(N(y)) = (−1)^{cls(y)}、ノルム文字因子はすべてクラスパリティと同一でスカラー情報は運ばない）+ C0-KAP（C=0 行で u_a = χ(A)·χ(kapNu)、11/11）+ 拡張負探索（33因子プール、≤4 因子積、u_a/χ(kap₂)/χ(r)/ペア積 u_a·u_{ρa} の全設定で適合なし、最良 38-39/51・31-32/40・24/27）——κ₁ χ値公式は積形に存在しない可能性が強く、RHO-TRANSFER は κ₁ 値公式を要求しない形への再構成が提案される"
kind: proposition
status: proved (N-ANCHOR-GEN は K3190 節分解 + CHI-ETA から即時、C0-KAP は Y₁ = A·Nu の構成から即時) + computed (拡張負探索は有限探索であり非存在証明ではない; GF(2)-線形（積）形に限定) + verified (CLSW-ODD: 既知定理 χ(N(μ²)) = −1 のクラスレベル確認 7/7) + observed (「積形の公式は存在しない可能性が強い」は戦勢判断であり定理ではない)
topics: oddq, cprime, quadratic-character, anchor, involution, chart, invariant, norm-model
aliases: [KAP-CHI-EXT, N-ANCHOR-GEN, C0-KAP, CLSW-ODD]
relations:
  - type: extends
    target: K3190
    note: "K3190 §7 の負探索（18因子≤3）を 33因子≤4 + C≠0 部分行 + ペア積へ拡張し、N-ANCHOR の一般化 N-ANCHOR-GEN（全 y ∈ K*）と C0 行での C0-KAP を追加。K3190 エラッタムで判明した「χ_K は GF(q)* 上自明」の帰結として、ノルム文字因子の情報量が完全に特徴づけられた"
  - type: depends_on
    target: K3190
    note: "節分解 Y = kap·g2^{cls(Y)}、KAP-SCALE、KAP-PROD-R、u_a の定義と1ビット帰着を前提として使用"
  - type: depends_on
    target: K3187
    note: "CHI-ETA（χ(η) = −1）と S2-LAW 系の χ(N(μ²)) = −1（μ² = W は K 非平方、CLSW-ODD の根拠）を前提として使用"
  - type: related
    target: K3181
    note: "RHO-TRANSFER への戦略的提言: ペアレベルの積はすべて proved（C2b、SCALE-C2B）なので、転送が必要とするのがペア積のみなら §10-4 は不要になる。κ₁ 値公式要件の再検討とチャート rank-1 恒等式（1100z §8-4）への集約を提案"
  - type: related
    target: K3187
    note: "残課題 §10-4 の状態を更新: C=0 行は C0-KAP で χ(kapNu) に帰着（11/11）、C≠0 行は 2つの独立した負探索（K3190 18因子≤3、K3191 33因子≤4）で積形公式なし。§10-4 自体は未閉鎖"
artifacts:
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/notes/notes-1308z-kapchi.md
    role: proof
    note: "証明ノート: §1 N-ANCHOR-GEN、§2 C0-KAP、§3 拡張負探索（33因子プールの定義と結果）、§4 戦略的結論、§5 エピステミック区分表、§6 残課題"
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/scripts/probe_kap_ext.py
    role: verifier
    note: "拡張行抽出: K3190 と同じ行に加え非アンカー行要素 Nu/Nv/n の cls/kap/N、フレームデータ（clsW, kapW, NW, eta）を記録。行不変量 A,B,C,s,t,det,tau,clsY,kapS1,kapS2,r は出版済み kap_scale_q5-23.json と 51/51 一致"
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/scripts/search_kap_chi_ext.py
    role: verifier
    note: "33因子プール ≤4 因子積探索（全51行 / C≠0 40行 / 27ペア積）。全設定で適合なし"
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/scripts/check_kapchi_ext.py
    role: verifier
    note: "N-ANCHOR-GEN（Nu, Nv, n, W）、アンカーの N-ANCHOR、C0-KAP、CLSW-ODD の検証。ALL PASS"
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/outputs/kap_ext_q5-23.json
    role: data
    note: "拡張行記録（cls/kap/N of Nu, Nv, n + フレームデータ込み、51行）"
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/outputs/probe_kap_ext.log
    role: log
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/outputs/search_kap_chi_ext.log
    role: log
    note: "拡張負探索の実行ログ（全対象・全設定で NONE）"
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/outputs/check_kapchi_ext.log
    role: log
    note: "検証ログ（ALL PASS）"
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-kapchi-ext-1308z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# KAP-CHI-EXT: §10-4 残ビットの χ レベル調査

## 補題 N-ANCHOR-GEN（proved）

**任意の y ∈ K* に対し χ(N(y)) = (−1)^{cls(y)}**。
証明: 節分解 y = kap(y)·g2^{cls(y)}（K3190）から
N(y) = kap(y)²·η^{cls(y)}、χ(N(y)) = χ(η)^{cls(y)} = (−1)^{cls(y)}
（CHI-ETA）。数値: Nu, Nv, n（51 行）+ W（7 素数フレーム）で 0 失敗。

帰結: どんな不変量プールでも「ノルム文字」χ(N(y)) はクラスパリティ
(−1)^{cls(y)} と同一の因子であり、スカラー kap(y) の情報は
ノルム経由では一切取れない。K3190 の 18 因子プールの
χ(N(Nu)) と (−1)^{cls(Nu)} は同じ因子だった。

## 命題 C0-KAP（proved; 11/11）

C = 0 行では Y₁ = A·Nu（模型構成）ゆえ cls(Y₁) = cls(Nu)、
kap₁ = A·kap(Nu)、**u_a = χ(A)·χ(kap(Nu))**。§10-4 のビットは
C=0 行では Nu のスカラー文字に帰着。C≠0 行では
Y₁ = C·n + 2(A−s)·Nu は合成で同様の分解はない（23/40）。

## 拡張負探索（computed）

33因子プール（元18 + χ(kapNu), χ(kapNv), χ(kapN)，
(−1)^{cls(Nv)}, (−1)^{cls(N)}, (−1)^{cls(W)}，mod-4 ビット 6種，
χ(A−s), χ(A+s), χ(N(n))，フレーム χ(kapW)）、≤4 因子積
（因子対数ビットの GF(2)-線形関数）:
- u_a, χ(kap₂), χ(r): 全51行・C≠0 40行とも適合なし
  （最良 38-39/51、31-32/40）
- ペア積 u_a·u_{ρa}: 27ペアで適合なし（最良 24/27）

最良候補は新スカラー文字（chkapN, chkapNv）を含み強相関だが、
積では精密でない。有限探索であり非存在証明ではない。

## 戦略的結論（observed）

2つの独立した負探索により、κ₁ の χ レベル値公式は χ 不変量の
小さな積の形には存在しない可能性が強い。RHO-TRANSFER (K3181) は
κ₁ 値公式を要求しない形への再構成を検討すべき:
- ペアレベルの積はすべて proved（C2b、SCALE-C2B）。転送に
  必要なのがペア積だけなら §10-4 は不要になる。
- チャート rank-1 恒等式（1100z §8-4）が残る未証明要素で、
  個別スカラーの情報を吸収する可能性。

## エピステミック区分

| 命題 | status |
|---|---|
| N-ANCHOR-GEN（χ(N(y)) = (−1)^{cls(y)}、全 y ∈ K*） | **proved** |
| C0-KAP（C=0 行で u_a = χ(A)·χ(kapNu)） | **proved** |
| CLSW-ODD（cls(W) 奇、7/7） | verified（既知定理のクラスレベル確認） |
| 拡張負探索「≤4因子積で表せない」 | **computed**（GF(2)-線形形に限定、非存在証明ではない） |
| 「積形公式は存在しない可能性が強い」 | observed（戦勢判断） |

## 残課題

1. K3181 RHO-TRANSFER が κ₁ 値公式を本当に必要とするかの確認。
2. チャート rank-1 恒等式（1100z §8-4）。
3. スカラー文字族 χ(kapNu), χ(kapNv), χ(kapN) 自身の公式探索、
   または非積形（一般ブール関数）の探索。
