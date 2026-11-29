# AG(2,32) Ball–Lavrauw 原典照合 + q=32 スペクトラムギャップ probe (K1437)

- 日時: 2026-11-29
- 位置づけ: K1423 T3 (Ball–Lavrauw Thm 50 引用) の原典照合、K1435/K1436 の
  u 観測の一般化 (T2)、q=32 完全 cap スペクトラムギャップ (T3)、
  完全 cap の hyperoval 包含則 (T4)。T2/T3/T4 は `PROOF.md` で証明。
- 宣言: `research/log/2026-11-29-ag2q-q32-ball-lavrauw-probe-K1437-declaration.md`
- 完了log: `research/log/2026-11-29-ag2q-q32-ball-lavrauw-probe-K1437-completion.md`

## ファイル

| ファイル | 内容 |
|---|---|
| `probe_q32.js` | 主体実験 (SEED=73001 固定・partwise 実行 `node probe_q32.js <out> <A,B,C,D,D2\|all>`) |
| `verify_q32.py` | Python 独立検証器 (多項式乗算 GF(32)・行列式共線判定・self-test 付き) |
| `PROOF.md` | T2/T3/T4 の証明と原典引用 |
| `out/part_A.json` .. `out/part_D2.json` | 各 part の公式 seed 出力 |
| `out/probe_q32.json` | 結合出力 |
| `MANIFEST.md` | sha256 |

## 規約

GF(32)=GF(2)[t]/(t⁵+t²+1) (mod 0x25)。アフィン点 id = y·32+x (0..1023)。
PG 点: 1024+m = 斜率 m の無限遠点、1056 = 垂直∞。u = 33 方向中の未決定数
(K1418/K1423 規約)。正則 hyperoval: 放物線 {(t, t², 1)} ∪ {(0,1,0)} ∪ 核 (1,0,0)、
射影変換で摂動してランダム hyperoval を生成。

## 結果 (公式 seed・検証済み)

- **Part A** (hyperoval 切断 t∈{20,24,27,30,33}×50): u==|H∩ℓ∞| 250/250、
  構成的 witness 250/250。T2 (t≥18) の全数支持。
- **Part B** (greedy 20000): size_hist {15:50,16:3682,17:11578,18:4467,19:201,
  20:14,21:4,22:1,34:3}、u_hist {0:19523,1:471,2:6}。ギャップ 27..31 違反ゼロ。
- **Part C** (t∈{24,25,26} MCMC 独立 chain ×100): contained 100/100 (各 t)、
  stuckMoves 0。u_hist: t=24 {0:50,2:50}, t=25 {0:51,2:49}, t=26 {0:41,2:59}。
- **Part D** (最大化 25×3000 無制限): per-run best 34×6・32×2・下層 ≤22、
  bestBelow=22。二峰性 (escape 層 32/34 vs 下層 ≤22)。
- **Part D2** (capAt=26・40×3000): best=22 (hist {19:1,20:27,21:9,22:3})。
  Voloch 上界 26 には未到達。23..26 帯は未解決。

## 検証

```
python3 verify_q32.py out
# checks=4127 / ALL_OK
```

決定性: Part A/B/D2 の 2 走 md5 一致 (Part C/D は時間制約で 1 走 +
検証器による全 record 再検査)。

## スコープ外

AG(2,32) 完全 cap の 23..26 帯の (非)存在。u の t < q/2+2 側の一般値。
標準 11×11 空盤・19 roots・二石 root・第三手・S2・closure class は不消費。
