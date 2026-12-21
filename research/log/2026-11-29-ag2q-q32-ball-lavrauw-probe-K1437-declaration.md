# K1437 宣言: AG(2,32) Ball–Lavrauw原典照合 + q=32 スペクトラムギャップ probe (事前登録)

- 日時: 2026-11-29
- HEAD pin: `5e63ac33e69e9addffc1d83480abc01ca7b8d060` (宣言時点の main)
- 仮番号: K1437 (K1436 完了直後に着手・統合時に衝突すれば再採番)
- 実験dir (kit): `research/experiments/ag2q-q32-ball-lavrauw-probe-20261129/`
- 方式: 自実行・GitHub API 出版のみ・branch/PR なし (publish-then-execute)
- 実行順序の開示: 本セッションは環境リセットで作業ファイルを 2 回失い、
  宣言 push の前に公式 seed (SEED=73001) 実行が完了してしまった。
  K1436 と同じく開発測定値を事前登録表に固定し、出版 kit が byte 再現する
  ことを検証条件とする (fresh run でなく公式 seed run の再現性を 2 走確認済み)。

## 柱 1: Ball–Lavrauw 原典照合 (documentation・計算なし)

Ball & Lavrauw, "Arcs in finite projective spaces" (arXiv:1908.10772v2) の
定理文を HTML 版 (arxiv.org/html/1908.10772v2) から抽出し照合した
(取得日 2026-11-29)。

- **Thm 49**: q 偶数でサイズ ≥ q−√q+3/2 の arc は hyperoval に拡張可能。
- **Thm 50**: q 偶数で hyperoval 非包含の完全 arc はサイズ ≤ q−√q+1。
- **Thm 51** (Voloch): q 偶数非平方でサイズ > q−√(2q)+2 の arc は拡張可能。

K1423 T3 の引用 (全偶数 q・条件なし) は正確と確認。K1436 の
「t≥q−√q+2 包含」観測は Thm 49 の系として定理昇格可能。

## 柱 2: 一般補題 T2/T3/T4 (初等・自行証明 → kit の PROOF.md に掲載)

- **(T2)** S ⊆ hyperoval H (PG(2,q), q 偶数), t ≥ q/2+2 ⟹
  u(S) = |H∩ℓ∞| ∈ {0,2}。K1435/K1436 の u 観測の全称化。
- **(T3)** q=32 では AG(2,32) の完全 cap のサイズは ≤26 または ∈ {32,34}
  (Ball–Lavrauw Thm 49 + Voloch Thm 51 の即系: t≥27 は拡張可能、
  拡張後の完全 cap は H のアフィン部分全体でサイズ 32 or 34)。
  完全 cap スペクトラムの開区間ギャップ 27..31 は **定理**。
- **(T4)** 完全 AG cap で t < q は決して hyperoval 包含されない
  (H\S ⊆ ℓ∞ が size ≤2 を要求)。

## 主張 (実験・事前登録表: SEED=73001, fresh run が byte 再現すべき値)

GF(32)=GF(2)[t]/(t⁵+t²+1) mod 0x25・affine id=y·32+x・PG 1024+m=斜率∞・
1056=垂直∞・u は 33 方向中未決定数。

- **Part A** (hyperoval 切断サンプル t∈{20,24,27,30,33}×50):
  u==|H∩ℓ∞| は全 t で **50/50** (計 250/250)、witness (34点 hyperoval) 構成
  250/250。T2 の t≥18 (=q/2+2) 側は全数一致、t=20 も一致 (T2 の外側の t=20 は
  保証外だが観測では破れず)。
- **Part B** (greedy 完全 cap 20000 restarts):
  size_hist {15:50, 16:3682, 17:11578, 18:4467, 19:201, 20:14, 21:4, 22:1, 34:3}、
  u_hist {0:19523, 1:471, 2:6}、maxSize=34 (hyperoval アフィン部分そのもの) ×3、
  **ギャップ 27..31 違反ゼロ** (T3 の実験的側面・定理と整合)。
- **Part C** (t∈{24,25,26} MCMC・独立 chain・k=2 remove/add・burn 250・100 標本):
  contained **100/100 (各 t)**・stuckMoves 0・u_hist t=24 {0:50,2:50},
  t=25 {0:51,2:49}, t=26 {0:41,2:59}。Voloch 天井 (26) 直下の開放帯でも
  hyperoval-bias は消えない [HEURISTIC]。
- **Part D** (完全 cap 最大化 25 run×3000 iter・無制限):
  per-run best {34×6 (run 0,1,4,8,11,13), 32×2, 21×6, 20×9, 22×1}=
  {34,34,32,21,34,21,20,21,34,21,20,34,21,34,20,22,21,20,21,20,20,20,20,21,32}、
  best=34 (run 0)、bestBelow=22 (run 15)。escape 層 (32/34) と下層 (≤22) の
  二峰性。ギャップ違反ゼロ。
- **Part D2** (capAt=26 制限 40 run×3000): per-run best 19..22
  (hist {19:1, 20:27, 21:9, 22:3})、best=22。Voloch 上界 26 には届かず、
  23..26 の完全 cap はこの局所探索では未発見 (存在は未解決のまま)。

## 開発バグ事前開示

1. 初版 pgArcCheck が非 arc 点の重複を見ていた → 3 点共線検査に修正。
2. 正則 hyperoval の核を (0,0,1) と誤記 → (1,0,0) が正 (t=0 点重複で発覚)。
3. DFS 素朴順序では m=30 拡張に失敗 → randomized-restart DFS+greedy ハイブリッド。
4. greedyArc は t≥24 に到達不能 (max〜21) → hyperoval 切断サンプリングに設計変更。
5. 最大化の remove 操作が 1 secant 線のみ破壊で非 cap を生成 → 全 secant 線から
   1 点ずつ除去に修正 (このバグで一時的に「best=25」の無効値が出た)。
6. 1 コマンド 295s タイムアウトで環境リセット・ファイル消滅 ×2 → partwise 実行設計。

## 検証 (fail-closed)

- Python 独立検証器 `verify_q32.py`: GF(32) を多項式乗算で独自構築 (log 表不使用)、
  共線判定を斉次座標 3×3 行列式で再実装 (JS の line 表に非依存)、u を斜率から
  独立再計算。self-test で失敗能力を確認 (共線 3 点を reject)。
  Part A 250 record・Part B maxSizeRecs・Part C 300 record・Part D/D2 best の
  cap 性・完全性・u・witness arc 性・包含・ギャップ検査 → **4127 checks ALL_OK 必須**。
- 決定性: Part A/B/D2 の 2 走 byte-identical 確認済み (md5 一致)。

## スコープ

[PROVEN] T2/T3/T4・原典照合 + [HEURISTIC] Part B/C/D/D2 標本調査に限定。
AG(2,32) 完全 cap の 23..26 帯の (非)存在は未解決のまま。u=|H∩ℓ∞| の
一般偶数 q 証明は T2 で解決 (t ≥ q/2+2 側)。
標準 11×11 空盤・19 central-reply roots・二石 root {60,27}・第三手 {100,108}・
S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。
