# 2026-12-31 0330z fast lane 完了ログ（継続 2）: mult=22 全数走査の 1e15 延長、36 span 確定

前レーン: research/log/2026-12-31-0500z-fast-lane-mult22-pell-completion.md
（commit fad3409d）。本レーンは同完了ログの「mult=22 の 1e15 延長」
ブロッカー（{4,2,2} walk 72M members、~700 秒）を直接実施した。

## 成果

1. **mult=22 span は 1e15 以下に 36 個**（1e14 以下 4 個から拡大、
   (1e14, 1e15] に 32 個の新規）。すべて {10,1,1} パターン・17^10 進行。
   すべて構的検証 PASS（combos=44、hits=22、selfConj=0）+ 独立検証 PASS
   （積検証 Πp^e = s²+8、全素数 MR 12 底 < 3.317e24 決定的範囲内、
   K8269 閉形式 mult=22/D=44/S=0）。全リストは kit の
   output/mult22_spans_1e15.json。K8276 を更新（主張 (2)(3) を 1e15 に拡張）。
2. **不在証明の 1e15 への拡張**: 8 パターンの網羅走査が 1e15 まで完了
   （s\* 未満の完全不変はそのまま、初出 s\* = 70399707668469 は不変）。

## エンジン v2（mult22_scan.js、1e14 では無操作）

1e15 で発現する 2つの網羅性ギャップを修正:
- **QB14**: {14,2} の q 上限 isqrt(Nmax/17^14) は Smax ≥ 1e15 で
  2.44e6 > qcap17 = 1.86e6（sieveB）を超える。sieveB に QB14 を追加。
  （1e14 では 2.44e5 < 5.88e5 で既にカバー済み、出版済み主張への影響なし。）
- **walk 化**: q > 1e5 の {4,2,2} ループは Smax ≥ 8.4e14 で p=17,
  q ∈ (1e5, 1.0945e5] が M ≤ Smax になり、root check（c, M−c のみ）では
  進行列 s = c + kM を取りこぼす。M ≤ Smax では walk するよう修正。
- **s-cell 分割**: scan(Smax, pmin, pmax, smin, Sbound)。全セルが同一の
  ペア集合を見るよう sieveB/Nmax/p 上限を Sbound（= フル Smax）で計算
  （セル毎の Smax で計算すると SPLIT が縮みペア取りこぼしが起きることを
  1e14 で検出・修正）。
- **raw Set 除去**: 診断用 raw Set が 12M members で OOM（~300MB heap）。
  hits は Map 別管理のため stats/hits に無影響。

検証:
- 1e14 フル走査の完全再現（members46=7236890、steps46=7229736、
  roots46=15365354、hits=4、同一 4 HIT）。
- 1e14 s-cell 分割検証: cell [0,5e13] hits=0 + cell [5e13,1e14] hits=4
  = フル 4 と完全一致。members46 和の +1043 は root-check の既知の良性
  二重計上（パートナー符号クラスの c と M−c が両方 ≤ cell Smax のとき
  二重 collect、hits は Map で dedup、正確性への影響なし）。
- 1e15 本番: 6 セル（各 ~125 秒、members46 ~12.06M/セル、roots46 ~44.3M/セル）、
  hits 7+2+10+7+6+4 = 36、セル間重複なし。

## 実行・検証環境の開示

- 実行環境はユーザー PC に到達不能（scheduled task）。check.py /
  build.py は未実行。生成領域は不編集（items/ と experiments/ と log/
  のみ追記・更新）。K 番号は仮番号運用。
- 素数判定は MR 12 底（< 3.317e24 は決定的、本レーンの全 cofactor は
  範囲内、最大 5.05e15）。
- Number 両精度は s ≤ 2^53 の経路のみ（Smax ≤ 1e15 で保証）。
- verdicts 不消費、11×11 空盤 UNKNOWN 不変。
- 並走注意: repo 反映前に最新 main 再取得（本レーンは fast lane の
  2 commit 9b63a1ae/fad3409d の後に long-term レーンの push があれば
  再確認してから反映）。

## 次回実行への引き継ぎ

- **mult=22 の 1e16 延長**: ~10 倍コスト（members ~720M、~2 時間、
  s-cell 20 分割）。2^53 = 9.007e15 まで Number 両精度が有効、1e16 は
  超えるため BigInt s 経路の拡張が必要（evaluateFull/testD45 の
  Number 依存を解消）。
- **mult=40 初出確定**: {4,1,1,1,1}（D=80）の 1.46e12 以下網羅
  （~6.2e7 walk steps、全段階 rho、推定数時間）。
- **mult=121/364/1093/9841 の初出証明**: {2×j} 系の根 check に
  4/5-tuple 列挙（~4e10）。
- 汎用 search14 続行（残り 37 chunk）と不在ラダーの一般化は前レーン
  引き継ぎのまま。
