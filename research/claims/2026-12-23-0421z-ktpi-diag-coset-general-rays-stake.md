# Claim: ktpi 対角 coset 法則の一般レイ拡張 (stake) — 0421z 2026-12-23

Status: CLOSED (complete; results published in claim 2026-12-23-0421z-ktpi-diag-coset-general-rays.md, K2859, experiment ktpi-diag-coset-general-rays-0421z-20261223)

高速レーン 0250z セッション次回レジューム項目 (3)（K2857・K2858 の未着手残項目）:
対角クラスタ窓法則 (K2857 補題 D0〜D3) の (22,7) 系以外のレイへの拡張。
κ の導出は k mod 8 依存 — k 偶の一般レイに拡張できるか。

- 対象: 一般レイ (k, t)（k 偶）での coset 構造・span-1 窓・W 公式。
  K2857 の証明は D0〜D3 とも k=22j に依存せず、κ = 3(k mod 8)/8 mod 1
  の一般化のみが未整備。これを一般 even-k で整理し、
  (16,5)（r_k=0 固定）・(38,12)（j mod 4 で r_k ∈ {6,4,2,0} を一周）・
  (710,226)（355/113 収束レイ・band-1 縁の新予測 j≤8 FAIL-cand）の
  3 family で厳密スイープ検証する。奇数 k は coset 2-class 分裂の
  境界確認（負の制御）のみ。
- 道具: 公刊 diag_sweep_dual.py mode "true" の意味論を (k,t) 一般化した
  新規スイープ（公刊キットは不改変）。候補窓意味論・verdict 規準は
  公刊 true-center スイープと同一。
- 期待: (a) coset 相対位置 {u, 1−3u, 5u, 1−7u} と cyclic gaps
  (s*, 1−3s*, s*, s*) の family 非依存性、(b) span-1 窓の全 family 存在、
  (c) W 公式 relW ~1e-15、(d) break bracket が √2/8 を含む
  （b_n = √2/8 の family 非依存性）、(e) (710,226) の band-1 縁
  s ≈ √2/8 での FAIL→NOFAIL 切り替え。
- 出版: チャンクごとに即時出版（実験 dir + K item + log + claim close）。

並走: e42 キット (2250z stake)・n11 battery・丸レーン・ktpi lean cert
extension (0450z stake) に触れない。

## 結果 (CLOSED 時点)

(a)〜(d) はすべて成立・検証済み。(e) は (710,226) の slope ≈ 3.0e-5 により
break 帯が j ≈ 5900 以降で検証不適と判明（負 s 側バンド1確認に代替）。
奇数k負制御は当初予測を修正: span-1 は任意 4-coset 和集合で自明、
基底は 2s* 離れた2対、奇数k n=0 は全範囲 NOFAIL（パリティ二分法）。
詳細は CLOSED claim と K2859 参照。
