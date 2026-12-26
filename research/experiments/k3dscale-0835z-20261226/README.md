# k3dscale: DZ-SPLIT + D-SCALING + INERT-LOW + ENDPOINT-LOW（K3412）

日時: 2026-12-26 0835z（fastlane 0745z 第6成果）
対象: q0=4・k=3 クラスの D/z 構造の厳密化と、端点側低 D の完全スキャン。

## 1. DZ-SPLIT〔証明済み・初等・全称〕

p = argmax(bb)（bb = x+y）・q = argmin(aa)（aa = x−y）として

```
Dx' = max(X, T) − (x_p − x_q)    ≥ 0（常に）
Dy' = max(X, T) − (y_p + y_q)
D   = Dx' + Dy'                  （代数恒等式）
z   = Dy' − Dx'                  （代数恒等式）
```

帰結:
- **D ≡ z (mod 2)** が常に成立（pi = qi の場合も）。
- pi ≠ qi ⟹ y_p + y_q ≤ T ⟹ Dy' ≥ 0 ⟹ **|z| ≤ D**・
  Dx' = (D−z)/2 ≥ 0・Dy' = (D+z)/2 ≥ 0。
- pi = qi ⟹ z = −2y_p・D = 2(max(X,T) − y_p)・Dx = X（kernel 側）。
- K3320 の D = −z は Dy' = 0 のケース。
- 端点側（Dx ≤ 0）は x_p − x_q = X > 0 ⟹ pi ≠ qi 強制 ⟹ |z| ≤ D。
- 端点恒等式: Dx = 0 ⟹ **D = Dy + |X − T|**。

機械検証（476,368 k=3 クラス）: parity 違反 0・
**|z| > D ⟺ pi = qi（16,908 = 16,908・XOR 不一致 0）**・
端点側 253,564 クラスで |z| > D 違反 0。

## 2. D-SCALING〔証明済み・全称〕

M = c²·M′（c = M の不活性平方部分・奇数・M′ = split 部分）とする。
M の rep はすべて c ×（M′ の rep）（平方和の標準理論）。
q0 = 4（一般に gcd(c, q0) = 1）で:

- クラス対応: M 側 kx ⟷ M′ 側 kx′ ≡ c⁻¹·kx (mod 4) が全単射で
  **k 保存**。
- 点対応: (x, y) = (c·x′ + δ, c·y′)・δ = (w0x − c·w0x′)/4 ∈ ℤ
  （w0x ≡ c·w0x′ (mod 4) は kx′ ≡ c⁻¹kx から従う）。
- ゆえに X・T・Dx・Dy はすべて c 倍: **D = c·D′・Dx = c·Dx′**。

機械検証（dscale.js）: c ∈ {3,5,7,9,11,13,15,21,25} × 8 M′ 型 ×
両 w0x = 144 クラス対チェック **ALL PASS**（うち k=3 の D-scaling
チェック 126・norm 検査・点対応・k 保存・X/T スケールすべて 0 失敗）。
例: M′ = 425（D′=4）→ M = 9·425 = 3825・D = 12 = 3·4
（pts (−14,6),(4,15),(10,12)）・M′ = 6929（D′=11）→ M = 62361・
D = 33 = 3·11・M′ = 15625（p⁶・D′=26）→ M = 140625・D = 78。
k=0 エッジ（M′ = 3125）も k 保存確認。

## 3. INERT-LOW〔証明済み・系〕

**q0=4・k=3・D ≤ 11 ⟹ c = 1（all-split）**。
証明: c ≥ 3 ⟹ D = c·D′ ≥ 3·4 = 12（EQ-LOW: K3395 合成定理・
偶 q0 帯 k=3 で D′ ≥ 4）。∎

これにより all-split スキャン（K3411 の 476,368 クラス）の
D ≤ 11 スペクトラムは **c > 1 を含む全体の q0=4 スペクトラム**と
一致する（スキャンの c>1 の隙間が閉じた）。

## 4. CRED-ALLSPLIT〔証明済み・帰着〕

予想 KERNEL-Q4-D11（kernel 側 D ≥ 11）と DX-4MOD8（Dx ≢ 4 mod 8）は
**all-split（c=1）の場合に帰着**できる:
- KERNEL-Q4-D11: D ≤ 11 ⟹ c = 1（INERT-LOW）。
- DX-4MOD8: Dx ≡ 4 (mod 8) ⟺ c·Dx′ ≡ 4 ⟺ Dx′ ≡ 4·c⁻¹ ≡ 4 (mod 8)
  （c 奇数 ⟹ 4c⁻¹ ≡ 4 mod 8）。

## 5. ENDPOINT-LOW〔有限計算〕

endplow.js（K3411 の d6sharp.js と同一 machinery・端点側 Dx ≤ 0に
限定）: 253,564 端点クラスの D ≤ 12 全記録。

| D | 類数 | 形 (z,Dx,Dy) | M（all-split） |
|---|---|---|---|
| 4 | 256 | (2,0,3) | 425 = 17·5² のみ |
| 5 | **0** | — | — |
| 6 | **0** | — | — |
| 7 | 256 | (7,0,6) | 1025 = 41·5² |
| 8 | **0** | — | — |
| 9 | **0** | — | — |
| 10 | 512 | (4,0,7) / (8,0,9) | 1825 = 73·5²・6425 = 257·5² |
| 11 | 256 | (11,0,7) | 2425 = 97·5² |
| 12 | 256 | (10,0,11) | 10025 = 401·5² |

- **端点側 D ≤ 12 は全類が q = 5**（M = 25p・p ≡ 1 mod 8:
  p ∈ {17, 41, 73, 97, 257, 401}・pq²/p²q 両構造で各 128）。
- 端点スペクトラムは {4, 7, 10, 11, 12, 13, ...} で
  **D ∈ {5, 6, 8, 9} は端点側で 0 件**。
- D=4 witness: M=425・w0x=1・pts [(−3,4),(−1,5),(5,2)]（K3326 census
  violator・B2 端点形と同一・各点 (4x−1)²+(4y)² = 425）。
- D=12 は c=3 でも実現（M = 9·425 = 3825・D = 12 = 3·4・D-SCALING と
  整合）。

## 提唱する予想（未証明）

1. **ENDPOINT-UNIQUE-D4**: q0=4 で D=4 ⟺ M=425 の B2 端点形
   （(2,0,3)・2 幾何クラス）。kernel 側 D=4 は証明済み不可能
   （K3405）・c>1 は INERT-LOW で排除・残る all-split 大域一意性。
2. **ENDPOINT-GAP-589**: 端点側 D ∈ {5,6,8,9} は不実現。
3. **ENDPOINT-LOW-Q5**: 端点側 D ≤ 12 ⟹ q = 5（M = 25p・p ≡ 1 mod 8）。

## 検証体制

- scripts/dscale.js: D-SCALING 検証（144 チェック ALL PASS・決定的）。
- scripts/endplow.js: 端点低 D スキャナ（low 配列は D 値ごと最大 8 件
  まで格納・lowByD/lowByPQ/lowByForm は完全集計・決定的）。
- 決定性: 両スクリプトとも別 cwd 再実行で byte-identical（cmp）。
- DZ-SPLIT の全系機械検証: 476,368 クラスで parity 0 違反・
  |z|>D ⟺ pi=qi 完全一致・端点側 0 違反。
- formReps/classPointsFromReps/analyze は K3395 キット k3gap8.js と
  同一ロジック。

## エピステミック状態

DZ-SPLIT・D-SCALING・INERT-LOW・CRED-ALLSPLIT は手証明（初等）+
機械検証。ENDPOINT-LOW は有限計算（p ≤ 400・B = 24・all-split の
範囲内）。3 予想は全称主張しない。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・
慣例開示）。

## 次課題

1. ENDPOINT-LOW-Q5 の構造証明（端点低 D が q=5 を強制する機構:
   D = Dy + |X−T| と族 q = t²+4 の t=1 ケース）。
2. KERNEL-Q4-D11 の Dx ≥ 6 側（all-split に帰着済み）。
3. DX-4MOD8 の all-split 証明（Dx=12 ⟹ A-gap 48 ⟹ c|48 ⟹ c=1 は
   INERT-LOW と整合・FORM-REDUCTION 後の方程式解析）。
