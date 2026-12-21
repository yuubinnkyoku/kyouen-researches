# T2 境界の鋭さ (q=16) — K1438 kit

- 日時: 2026-11-29
- 位置づけ: K1437 T2 (u=|H∩ℓ∞|, t ≥ q/2+2) の仮定の最適性を構成的定理 T5
  と q=16 境界サンプルで確定。K1435/K1436/K1437 の u 観測の理論的完結。
- 宣言: `research/log/2026-11-29-ag2q-q16-t2-boundary-K1438-declaration.md`
- 完了log: `research/log/2026-11-29-ag2q-q16-t2-boundary-K1438-completion.md`

## ファイル

| ファイル | 内容 |
|---|---|
| `probe_q16_t2boundary.js` | 主体実験 (SEED=73002・Part A: t∈{8,9,10,11}×2000 切断、Part B: T5 構成 100 個) |
| `verify_q16_t2.py` | Python 独立検証器 (多項式乗算 GF(16)・行列式共線・d 方向 secant 不在の独立確認) |
| `PROOF.md` | T5 の証明 |
| `out/probe_q16_t2boundary.json` | 公式 seed 出力 |
| `MANIFEST.md` | sha256 |

## 規約

GF(16)=GF(2)[t]/(t⁴+t+1) (mod 0x13)。アフィン点 id = y·16+x (0..255)。
PG 点: 256+m = 斜率 m の無限遠点、272 = 垂直∞。u = 17 方向中の未決定数。
正則 hyperoval: {(t,t²,1)} ∪ {(0,1,0)} ∪ 核 (1,0,0)。

## 結果

- **T5 [PROVEN-constructive・全称]**: 任意の偶数 q ≥ 4 で t=q/2+1,
  u ≥ 1 > 0 = hinf の cap S ⊆ H が構成できる。T2 の q/2+2 は最適。
- Part A: t=10/11 は違反 0/4000 (T2 全数支持)。t=9: 181/2000・t=8:
  891/2000 (最大 u=4)。境界はちょうど q/2+2。
- Part B: T5 witness 100/100 (u_hist {1:95, 2:5})・d 未決定全数。

## 検証

```
python3 verify_q16_t2.py out/probe_q16_t2boundary.json
# checks=482 / ALL_OK
```

決定性: 2 走 byte-identical (md5 f6e34801cbad909df3bb54823a1dab27)。

## スコープ外

t ≤ q/2+1 での u の最大値の一般式・違反の必要十分条件。
標準 11×11 空盤・19 roots・二石root・第三手・S2・closure class は不消費。
