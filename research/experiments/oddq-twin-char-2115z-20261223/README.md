# oddq-twin-char-2115z-20261223 — 双璧 t 値の2次特徴付け(K3099)と CL 成分の独立再検証

奇素数 q ノルム模型(W(3,q))の高速レーン 2115z 成果キット。

## 主結果

1. **補題 MU(μ=ζ^d・ファイバー=軌道)**: K3071 のパートナー定数は
   μ = ζ^d = m̄²/m²(d = Klog(τ²) mod (q+1))。トレース写像
   v ↦ Tr(m²v) のノルム 1 トーラス上のファイバーは quadric ペア
   軌道 {j, d−j} そのもの(非退化円錐とアフィン直線の交点 ≤2)。
   帰結: t_P = Tr(m²ζ^{i(P)})/2 の閉形式と t_P の相異なる性(R4)
   の別証明(K3071 の s+μ/s 単射性と独立な経路)。
2. **補題 TWIN(双璧の2次特徴付け)**: N = N(m²) = m²·(m²)^q ∈ GF(q)
   は非平方元(R4 + 計数から証明)であり、
   **双璧 t 値 = {t : χ_q(t²−N) = +1}**(個数 (q−1)/2)、
   **非対称値 = {χ_q(t²−N) = −1}**(個数 h=(q+1)/2)。
   K3071 Thm 4.1 が GF(q)∖{t_P} として暗黙にしか与えなかった
   分割の明示化。
3. **CL 成分の独立再検証(並走 2100z の確認)**: 本セッションは
   線側分類定理 CL も独立に導出したが、並走 2100z が先に出版
   (20:53:49Z、K3079 proved 化)していたため、CL 本体は再出版
   していない。キットの P5-P11 は 2100z の CL 成分(ρ 一定性・
   明示解のクラス行系直接検証・collapse 列挙一致・census・
   CL3 mod-2)の独立第2実装による再検証として q≤23(+ライトで
   29/37)で完全一致を確認したもの。

詳細な証明: `notes/twin-quadratic.md`。K 項目: K3099 (双璧2次特徴付け)。

## 再現コマンド

```sh
cd scripts
python3 verify_cl_theorem.py 3 5 7 11 13 17 19        # P1-P11 フル(約1.5分)
python3 verify_cl_theorem.py 23                        # フル(q=23、約3分)
SKIP_COLLAPSE=1 python3 verify_cl_theorem.py 29 37    # ライト(P1-P7,P11)
```

- `verify_cl_theorem.py`: P1(ζ^d=m̄²/m²) P2(トレース軌道対称性)
  P3(ファイバー=軌道・t_P distinct・トレース閉形式)
  P4(N∈GF(q)・非平方・T=χ−1 側・双璧=χ+1 側)が K3099 本体。
  P5(χ_torus(ζ^i)=(−1)^i) P6(ρ 一定・両配置で逆符号)
  P7(明示解 y=1−ρχ(t−t*) が元のクラス行系 (Sy_i) を全双璧×全配置
  で満たす) P8(collapse 列挙解=自明+明示解、q≤23) P9(census
  ={1,1,2(q−1),1,1}) P10(CL3 mod-2) P11(補間恒等式 f(t)=S(t)
  mod q・ノルム恒等式 ||Fw||²=q||w||²−σ²・合成 w=εχ(t*−·) の
  S(t*)=ε(q−1)) が CL 独立再検証。
- SKIP_COLLAPSE=1 は 3^q collapse 列挙(P8/P9/P10)を省く
  ライトモード(P1-P7・P11 のみ、None 出力)。
- 依存(同梱): `oddq_norm_model.py`(GF(q⁴)・幾何)
  `oddq_norm_model_fast.py` `oddq_census_q19.py`(structure())
  `line_collapse.py`(1717z キットと同一ファイル)。

## 成果物

- `outputs/verify_cl_full.json`: q∈{3,5,7,11,13,17,19} の P1-P11
  フル結果(ALL PASS)
- `outputs/verify_cl_full_run.log`: 上の実行ログ
- `outputs/verify_cl_q23.log`: q=23 フル(ALL PASS、157.5秒)
- `outputs/verify_cl_light.json` / `verify_cl_light_run.log`:
  q∈{29,37} ライト(P1-P7・P11、ALL PASS)
- `notes/twin-quadratic.md`: 証明本文(英語)

## 結果の位置づけ

- 補題 MU/TWIN: 全奇素数 q の全称証明(初等・有限計算に依存しない)。
  機械検証は確認(証明の代替ではない)。
- CL(再検証のみ): 定理本体は 2100z 出版(K3079)。
  本キットは独立実装による一致確認。
- 関連: C' DFS の q≤31 拡大は同セッションの別キット
  oddq-zkill-2015z-20261223(K3078 更新)に出版。
