# 2026-12-27 1030z: WINDOW-LADDER + BAND-M1 CLOSED FORM (K3529)

高速レーン。前回 0945z セッション (K3523 FAR-FORM INDUCTION) の直後。
0945z セッションが残した課題のうち「K3514 BAND-M1 全称証明」を決着し、
さらに窓ラダー定理 W2/W3/W4・Theorem S・Theorem T を積み上げた。

## 発見経緯

1. **出発点の気づき**: K3523 の完成後、Theorem J (行 s-1/s-2/s-3 の遠方構造)
   と K3519 Theorem U (普遍窓) を並べると、非全1 has-1 族の rho 行・sigma 行は
   「窓 (R<=z) + 窓端 (R=z+1) + vii (rho(s+1)) + J の遠方則」ですべての R が
   埋まり、閉形式が即決できることに気づいた。唯一の隙間は sigma(s) (s奇) で、
   これは Theorem S として新規に証明した (W2 + U窓端 + PM-EXACT/PM-NEAR +
   補題 vii の組み立て、帰納なし)。
2. **窓ラダー**: Theorem S の組み立て中に H(z+2;X;z) (窓+2) が
   A子=U窓端1・B子=U窓内値・C子=1⊕自分(z-1) の z 帰納で閉じることに気づき、
   W2 → W3 → W4 と窓幅を広げた。W4 で初めてクラス分裂 (generic 2形 vs
   逸脱 1) が現れ、逸脱類がちょうど「A子が全1族に落ちる」族 (ones=1 と
   (2,1^k)) であることを特定した。この分裂が K3516 の generic/other 分解と
   同一構造であることを確認し、3オプション分解の generic 全称証明に接続した。
3. **Theorem T**: tau 行端点 tau(s-1)/tau(s)。A子=Theorem B sigma行・
   B子=Theorem B rho行 (R=和のとき 1)・C子=W3(s-4) の組み立て。
   ones=1 の B子は単一トークン境界値 v(a,a-1,a)=1 (K0832)、(2,1^k) の A子は
   CF(s,s-3,s-1) (K3509) で埋まった。tau 行の感度が R=s+1 から始まることは
   K3516 START RULE の領域と正確に整合。

## バグと教訓 (fail-closed が機能した例)

- **probe バグ 1**: 早期 probe の Z 構成で X.slice(1) を使ったが、X は降順
  ソートされているため「最小トークン」ではなく「最大トークン」を除去して
  いた。B手は「1 を除去」なので、slice(1) は X が (a,1,...) のときしか
  正しくない。明示的な 1 除去に修正。
- **probe バグ 2**: スポット検証の族リストに 1-free 族を混入させ、
  has-1 限定の定理を 1-free 族に対して検証して bad が出た。fail-closed 設計
  (bad があれば非ゼロ終了) が即座に検出。族リストを has-1 非全1に絞って
  修正。定理の側は正しく、テストの側の混入だった。
- 両バグとも「検証器が定理を信頼せず、定理がテストを信頼しない」両方向の
  fail-closed が機能した例として記録する。

## 再採番

本セッション開始時に仮称 K3524 を使用予定だったが、main 上で K3524 が
既に使用済み (K3524-a23-all-16807-tuples-drat-machine-verified-proofs-round27)。
AGENTS.md の再採番規約に従い **K3529** に採番した (K3525〜K3528 も使用済み、
K3529 は push 直前の再確認で空き)。kit・log・item・addendum はすべて K3529 で
統一。

## 成果と接続

- **K3514 BAND-M1**: 行 s-1/s-2 崩壊が全称 proved (従来 s<=18 完全機械確認)。
  addendum で status は conjectured のまま (Z0 分類が予想のため)、alias 末尾に
  ADDENDUM を追記。
- **K3511**: 未導出だった rhō の明示形を解決。addendum 追記。
- **K3512**: has-1 行 s-1 観測の全称化。addendum 追記。
- **K3516**: generic 3オプション分解の全称証明。addendum 追記。

## 検証

- verify.js: 167,147 点 bad 0 (X0 2エンジン交叉 / C0 v・CF交叉 / B1..B9 /
  TAMPER 8種全検知 / 決定性 byte-identical、sha256 fb3f3beb...)。
- xcheck.py (独立 Python 生再帰): 7,073 点 bad 0 (s<=9 完全 + s=10..12 スポット)。
- engine.js・vtoken.js・cf.js は公開ピンと sha256 一致。

## 残課題 (次回候補)

1. K3516 START RULE 全称化 (C子 = 行 s-4 の構造が本体。W4 のクラス分裂が
   その予兆である可能性: 行 s-4 は窓+4 と band の交差領域)。
2. K3511 far-2 個数規則 min>=2 スライス (ZSTAR-2M 依存)。
3. 窓幅 5 以上 (H(z+5;X;z)) のラダー: C子が W4 を参照するためクラス分裂が
   さらに細かくなるかは未調査。
4. 1-free 族の band (K3513) との統一: W2 の 1-free 値 0 が band 下端を説明。

## 慣例開示

- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・adoption-pending・WIN/LOSS
  adjudication は chain-owner 専権・check.py/build.py 未実行
  (knowledge item・log・experiment の追加のみで generated 領域に触れない)。
- scheduled task 実行 (PC 到達不可)。repo には github_app connector 経由。
- push 直前に最新 main を再取得し、K3529 未使用・
  research/experiments/window-ladder-bandm1-1030z-20261227/ パスの空きを確認。
