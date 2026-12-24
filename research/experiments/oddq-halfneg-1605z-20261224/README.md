# oddq-halfneg-1605z-20261224: HALF-NEG の反駁と ξ=1 分岐の閉包（K3198）

1550z（K3197）が残した証明負担「HALF-NEG: χ(c*/2) = −1」への攻撃で、
HALF-NEG が全称主張として**反駁**され（q=29 で χ(c*/2) = +1、
q ≤ 250 で 18/50 失敗）、代わりに:

- **K-STRUCT（proved）**: c* = η^{k+1}（η = g2^{q+1}, k = (dlog_{g2}(τ²)−d)/(q+1)）、
  χ(c*/2) = (−1)^{k+1}χ(2)、HALF-NEG ⟺ (−1)^k = χ(2)。c* ∈ GF(q)* の1行証明つき。
- **XI1-IDENT（proved）**: ξ=1 対で g(P) = −χ(c*/2)·X(P)
  （PAIR-EQ + XIMATCH + C_q の合成。χ(c*/2) の値は不要）。
- **COMP-CF-UNIV**: sec 列 S = (−1)^{[crossed]}·(−χ(c*/2))^{ξ(P)}·g(P)
  （ξ=1 因子 proved、ξ=0 因子 ⟺ U-CF）。
- **TCFIX**: 接線列も同一因子 (−χ(c*/2))^{ξ(P)} で修復
  （K3196 TAN-CF は χ(c*/2) = −1 のときのみ成立）。

## 内容

- `scripts/halfneg_light.py` — O(q⁴) 表なしの軽量正確複製（f・gen・τ・g2・Klog
  をモデルと同一の選択で再現）。q ≤ 23 で出版済み模型と完全一致。
- `scripts/probe_halfneg_scan.py` — q ≤ 250 走査 → `outputs/halfneg_scan.json`。
- `scripts/verify_halfneg.py` — フル幾何による決定的確認（q=29, 31, 37）。
  証明済みセット（R1 COMP-RANK 等）は全通過、G1/CC/B1/TC は ξ=1 限定で失敗、
  CCFIX/B1FIX/TCFIX/U0 は 0 失敗 → `outputs/halfneg_full.json`。
- `scripts/probe_tcfail.py` — TC 失敗行のパターン特定（ξ(P)=1 の接線対のみ）。
- `notes/notes-1605z-halfneg.md` — 証明（K-STRUCT, XI1-IDENT）・反駁・
  実験表・エピステミック区分・残負担更新。

## 再現

```
python3 scripts/probe_halfneg_scan.py 250        # ~8s
python3 scripts/verify_halfneg.py 29 31 37       # ~5 min (q=37 が主)
python3 scripts/probe_tcfail.py 29               # ~50s
```

いずれも決定論的。outputs/ の JSON と byte-identical になる。

## 依存

`scripts/` 内の vendored 5 ファイル（anchor_full.py, oddq_norm_model.py,
oddq_norm_model_fast.py, oddq_census_q19.py, probe_t3proof.py）は
1550z キット（research/experiments/oddq-comp-rank-1550z-20261224/）の
同名ファイルと sha256 一致（MANIFEST-dependencies.txt 参照）。
