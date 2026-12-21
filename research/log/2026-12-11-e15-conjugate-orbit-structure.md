# 2026-12-11 e15 共役軌道構造 kit（K2147）

Lane: 11x11 long-term lane. Experiment dir:
`research/experiments/e15-conjugate-orbit-structure-20261211/`.

## What landed

- **S1 57 分岐プローブ**: pinned kit e17w6g_wave6g.js（sha 04869e4f == pin）に
  recording を追加した e17s1_conj_probe.js で S1 gate（57/57 分岐が e12 機械列を
  完全再現・judged-57 exact neither=412・boundD3 総和 5032・pinned check 全通過）
  を通過した上で 1933 cycles・36920 judged-class records を抽出。
- **単元行列定理 T_B=T_A^T**（主成果・新規）: 共役軌道対の単元行列は互いに転置。
  代数証明（ステップ行列は対称・逆順積は転置）+ mod P 97/97 + λ≤5000 厳密整数
  39/39 + 独立 BigInt 実装 97/97 + 状態レベル chain σ(x_i)=y_{λ−i} を 3 orbit
  247,053 states で全数検証（0 bad）。
- **イベント位置法則 j↦λ−1−j（符号保存）**: eventful 57/57。機構は
  σ(x_{j+1})=(s,±1)（イベント状態の後続の σ-像が再びイベント状態）。
  系: 共役対のイベント数は等しい → w6g (6,14) に対する裁定可能な事前登録
  （#14 events=1 ⟺ 共役の強証拠 / events=0 ⟹ 偶然一致）。
- **equal λ ⇏ conjugacy census**: same-branch equal-λ 20,976 対中 σ-共役は
  776（3.7%）。K2145 系への methodological caution（λ 一致だけでの共役判定は不可）。
- **K2145 残課題の裁定: 判定カテゴリ対応は不支持**。776 共役対は全て
  events=0・principal-zero（informative 0/776）で count-level テストは vacuous、
  対照群でも count 一致 10,438/20,200 と頻出、production (6,14) は groups 71 vs 75。
  正当な応用は T・events・stride の逆行関係からの導出（歩行削減）であって
  判定件数半減ではない。witnessed 562 class-対の (prin,hits,ph) 一致 562/562 は
  principal を含まない正の事実として記録。
- **実装教訓（機械実証）**: mod-P 行列累算の Number 倍精度使用は積 ~1e18 > 2^53
  で静かに壊れる。v2 の「6 T-NONE」はこのバグ（BigInt 化で 0、domain scan は
  領域違反 0 でバグ説明と整合）。
- **K2147** を新設（kind: proposition, status: proved）。K2145 へ extends、
  K2038 へ depends_on、K2039 へ supports。K2146 は 18:20Z 別レーンが使用済みのため
  K2147 とした（push 直前の直接取得プローブで空き確認）。

## Provenance / disclosure

- 全計算は pinned kit 数学（e11 D-式・e15 step map・K2145 σ）の有限計算。
  外部 walker には触れていない（w6g/w6j/w6h/w6k は各オーナーのまま）。
- 7.6MB の s1-conj-records.json は再生成可能なため、slim 版
  s1-cycles-summary.json（1933 cycles の br/idx/lam/nev/entryKey）のみ出版。
- check.py / build.py は repo checkout なしで未実行（慣例開示）。
- 11x11 空盤は UNKNOWN のまま。verdict 不消費・WIN/LOSS 裁定は chain owner 専限。
  pn/dn・solved 数は距離でも勝敗でもない。
