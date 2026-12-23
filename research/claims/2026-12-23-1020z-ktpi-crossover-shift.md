# Claim: 交差シフト法則の独立導出・K3046との同値監査・Theorem F/U — 1020z 2026-12-23

Status: CLOSED (complete; proof note, two verifiers, outputs and docs
published to the K item; the planned standalone publication of the shift
laws was converted into an independent-derivation cross-check after the
parallel 1015z session published K3046 mid-flight)

K item: K3048（K3047は1115z stakeセッションのコミット8af1c87aが「K3047 planned」と予約済みのため回避しK3048を採番。直近コミット40件とknowledge READMEでK3048未使用を確認）。
依存データは既刊（K3045キットtscan slim 7ファイル・K3044キット
hi-rays-slim.jsonl、sha256照合済み）。K3046の実装原文
（diag_hi_verify.py）を取得して同値監査に使用。本claimは既刊を
消費せず、独立導出の相互検証と新規補題を出版する。

## 主張

1. **[PROVED] 同値補題**: 1020z単一band形式
   β_m=(k mod 8)/8−n/4−(1,−3,5,−7)_m·s*/4 と K3046パリティフリー
   形式 dev_m=|frac_bar(A_m−(2m+1)u+1/2)|（A_m=frac((2m+1)w/4)、
   w=((k mod 8)/2−n) mod 4、u=s*/4）は項別に mod 1 で合同。
   A_m≡w/4（m偶）・≡−w/4（m奇）。
2. **[COMPUTED] 幾何arbiter監査**: 477レコード（w偶384・w奇93）で
   両形式ともraw scan幾何μと一致（max dev 5.33e-13/9.67e-14、
   0失敗）。16016点グリッドで両閉形式の不一致0。よって非還元
   単一band形式はw奇数でも正当であり、K3046 erratumのw偶数限定は
   κ′=k/2系の還元草案変形にのみ適用される。
3. **[PROVED] Theorem W**: s_x=c_k+d1φ+d2φ²+O(φ³)、
   d1=√2μ_k/σ′_k（K3046のd_iμと128ケースで0差）、
   d2=[√2(2μ′d1−2μ²−1/6)+σ_k(σ_k²/3+c_k²)]/(2σ′_k)
   （K3046のδ₂と代数的同一、max rel 1.16e-15）。
   b_0行は公刊K3039 c(κ)/C₂(κ,n)表と16/16直接一致 @1.78e-15。
4. **[PROVED] Theorem F**: 族窓W=2sin(σφ)cos(cφ)はφ²-clean
   （O(φ)項なし）。72チェック 1.67e-8。
5. **[PROVED] Theorem U**: sign(d1)=sign(σ′)が常に成立し、族の
   argmin領域は名目定数を√2μ_kφ/|σ′_k|だけ超えて拡張。
6. **[COMPUTED] 分類**: 312近傍レコード（k≤8520）位相ガード分類は
   2次で0ミス（leading 8→1次4→2次0、漸近300件: 6→2→0）。
   K3044観測5シフトは1次で解決、c_1@t=31の2件（2/7近傍）は
   2次で解決。PN: 128ケースRichardson抽出 d1 2.8e-8・d2 2.7e-5
   （正規化3.6e-6）。
7. **[PROVED] 定理A′（単一band形式）**: P1: 477/477 @1.17e-15
   （hiレンジ含む）。P0: 幾何μ 477/477 @5.0e-10。
8. **[NOTED] argmin语义**: 勝者写像の勝者=argmin(W_shadow,W_diag)。
   max-W比較は別問いで勝者写像ではない。

## 検証

- outputs/crossover-shift-verification.txt: P0 477/477・P1 477/477
  @1.17e-15・P2 72チェック・P3/P4 312近傍（2次0ミス）・P5 18 tight
  bracket・P6 16/16 @1.78e-15・PN 128/128。
- outputs/form-equivalence-audit.txt: 監査A（w偶奇クロス集計、両形式
  0失敗）・B（16016点、不一致0）・C（w奇数93件の実在確認）・
  D（d1 0差・d2 1.16e-15）。

## 競合・調整

- 並走1015zセッションが K3046（定理A′パリティフリー・シフト
  1〜5次法則・633レコード検証）を出版済み。本claimの1次・2次法則は
  K3046と同一（監査Dで証明）であり、重複出版ではなく独立導出による
  相互検証として位置づける。O(φ³)以上はK3046に譲る。
- K3044/K3045の限界行を最小diffで更新（hiレンジ理論とO(φ)シフトは
  K3046+K3048で解決済みと明記）。

## 消費・不変

- 11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch
  不変・n11 battery・丸レーンに触れない。
