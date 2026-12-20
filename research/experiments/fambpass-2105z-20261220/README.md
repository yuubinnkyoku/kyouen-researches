# fambpass — famB 通過型の全称決定 (K2747, session 2105z)

famB = {−f4+g_m}（m 偶数, 6 ≤ m ≤ s+2, s = 2k−2 偶数 ≥ 12）の
窓根を手証明（全偶数 s ≥ 12）+ 独立機械認証で確定した kit。
K2743 (FAMDRIFT) の famB 寿命行・K2719 のメンバー行を全称化する。

## 主張（PROOF.md に手証明）

piecewise box_q0（K2746 規約）:

- ep− box = g(2θ)+g((s+2)θ), ep+ box = 2sin((s+2)θ), θ = (1+ε)π/s。
- **ep− 窓根 ⟺ (s,m) ∈ {(18,8),(20,6),(20,14),(22,6),(24,6)}**
  （k 表示: 10:8, 11:6, 11:14, 12:6, 13:6）。
- **ep+ 窓根 ⟺ (s,m) ∈ {(16,8),(18,6)}**（k 表示: 9:8, 10:6）。
- すべての根は一意。有限 atlas（K2743）・K2719 メンバー行と完全一致。
- s ≥ 26 で ep− に根なし（midband Em(m,s) > 0 が押し上げ）、
  s ≥ 20 で ep+ に根なし。famB は「通過型」: 有限の s でのみ窓根を持ち
  消滅する（famD/famC の永久型と対照的）。

カミソリ: Em(6,24) = −3.2e-3 → Em(6,26) = +4.25e-3、
E0p(6,18) = −5.9e-3 → E0p(6,20) = +1.17e-2。
窓根消滅の境界 s=24/26, 18/20 は閉形式の符号反転として読み取れる。

## ファイル

- `PROOF.md` — 手証明（全偶数 s ≥ 12, K2746 様式・日本語）。
  EDGE-LEMMA、閉形式 E0m/E0p/Em/Ep、対称性 E0(m,s)=E0(s−m,s)、
  ep− 単調性補題 A1–A6、端点補題 E1–E3、ep+ メンバー分類
  （増加帯/mmix/減少帯/高帯）、B1/B2 単調性、B3 凸性（一様定数）、
  B4 mmix 変動、帯最小化 P1/P2/P3、組み立て、2035z 整合、正誤表。
- `famb.js` — float atlas 生成器（K2743 atlas との照合用）。
- `fambcert.js` — 機械認証器。BigInt 区間演算（scale 2^160・方向付き丸め・
  π は atan(1/2)+atan(1/3) 交替級数の剰余つき区間・sin/cos は
  Maclaurin + Lagrange 剰余）。`node fambcert.js certify|roots|enum|all`。
  区間 (A)–(H)+(F2): 端点 s ≤ 1000・sweeps・窓内 64 分割正値・
  根一意性（導関数符号）・enum 交差確認。
- `outputs/fambcert-certify.json` — allOK: true, 149,691 checks, 0 failures。
- `outputs/fambcert-determinism.json` — 2 回実行 byte 一致。
- `outputs/fambcert-roots.json` — 2 分法厳密包含（根 7 本）。
- `outputs/fambcert-enum.json` — float 交叉確認。K2743 寿命表・K2719
  メンバー行と完全一致。2035z の ep+ handoff 3 対
  {(9,6),(9,10),(10,12)} は piecewise box では存在しない（すべて false）。
- `outputs/famb-atlas.json` — float atlas（K2743 表との照合用）。
- `MANIFEST-sha256.txt` — 各ファイルの SHA-256。

## 再現

```
node fambcert.js all      # 4 outputs を書く（~62 秒）
node fambcert.js certify  # allOK: true を確認
```

決定性: 2 回実行で outputs は byte 一致（2026-12-20 セッション内で確認済み）。

## 教訓（実装上の注意）

1. **導関数符号の向き**: ep− の m ∈ {s,s+2} 根条件は
   isNeg(e0) && isPos(em)（増加方向）。初実装は逆に書き、
   Em < 0 のため結果は不変だったが、条件としては誤りだった。
   根条件は「窓端での符号」だけでなく「通過方向」とセットで定義する。
2. **端点閉形式の角度換算**: E0m(s−4,s) の導出で (s−4)c = π/2−4c
   （π/2−2c ではない）。2035z の D_{k−3}(θ_hi) 閉形式
   2(2cos z+1)(cos z−1), z=2c との一致がこの修正を強いた。
   手計算の角度恒等式は独立ソースとの照合で検証する。
3. **メンバー分類の境界**: mmix(18) = 12 であって 10 ではない
   （sin(3c) の符号が s=18 で反転する）。分類境界は数値で検証してから
   証明に落とす。
4. **区間証明の帯分割**: ep+ 窓は「増加帯・mmix・減少帯・高帯」の
   4 分割で、各帯で別々の下界（E0p(6,s), E0p(mmix,s)−L·ε⁺max,
   Ep(s−6,s), P3 の符号）を使う。単一の下界では全域を覆えない。
