# e41fortyfirst-xcheck-0050z-20261223 — e41 キット（2110z・K2853/K2854）の cross-host xcheck と記録ギャップ解消

高速レーン 2026-12-23 0050z セッション。2つの目的を1キットで実行した:

1. **cross-host xcheck**: e41fortyfirst-2110z-20261222（2110z セッション出版・
   下流の K2850/K2851/K2852 と e42 キット stake（2250z）がすべてこのキットの
   定数を消費する e41 閉形式キット）を、出版 host とは別の host/session から
   fresh-cold で再現した。
2. **記録ギャップの解消**: 2110z セッションは kit 出版のみで K item・log・claim
   を残していなかった（2220z セッションの指摘した記録ギャップ）。本セッション
   が kit 公刊物と本 xcheck から代理出版した（K2853 = e41 閉形式・K2854 = Λ₄₁
   機械値。キット README の仮番号 K2982/K2983 は AGENTS.md 仮番号規約により
   それぞれ K2853/K2854 に再採番。main の K2982..K2984 は丸レーンの項目）。

## 主張

- **X0（fetch pin audit）21/21 PASS**: e41 キットの全 21 ピンファイルを main
  から取得し sha256 を MANIFEST-sha256.txt と照合、全件 byte-exact。特に
  dform-e40-final.txt（927,713 B・pin 399c495a… = K2847 pin）・共有回帰ターゲット
  prec130-e40-values.txt（3d8ffcfc… = e40 キット pin）・
  out-gen-lambdas40-run1.txt（91c51b3a… = lambda40 キット pin）を含む。
- **X1（fresh-cold 再実行）5/5 スクリプト × 2 run 全 byte-exact PASS**:
  e41fortyfirst.py・dbg_a41.py・gen_prec130_e41.py・gen_lambdas41.py・
  dbg_col2714.py を本 host（python 3.12.14・2110z とは別セッション）で
  それぞれ2回実行し、全出力が e41 キット公刊 outputs/ と byte-exact
  （run1/run2 同一 sha256・決定性も本 host で再現）:

  | スクリプト | 出力 sha256（r1 = r2 = 公刊） |
  |---|---|
  | e41fortyfirst.py | 4603aa0ed1612f5c071997e435367a9955a300f5ce7f33ed83535d617a547272 |
  | dbg_a41.py | 5e8a13fd5182bb79b492bf82f2c1bad45dbecb9812912c5fc910c8a4265fc6ab |
  | gen_prec130_e41.py | 456d5516e832a10bdfcc9ea3f6e956f2453e6f06c14c4c683fc82c13cf736592 |
  | gen_lambdas41.py | 3104bbcff42e025f6ddaa531435ecacd4e9c1454b290b7611caf50bb3d4c6324 |
  | dbg_col2714.py | 0f75ee72d4b2abab7ea03f064f5e98f03f0783013af234c312dd8a4b66d2fd45 |

  実行時間は本体 ~4 秒/run・gen_lambdas41 ~4 秒/run・他は軽量。
  fresh run 内部でキットの全壁が再執行され、すべて初回 PASS:
  384 公刊定数回帰・n=40 D-form トークン完全一致（dform-e40-final.txt）・
  route (b) ΣC_p = G′e_n（n=39/40/41 で 1.90e−51/5.00e−51/2.50e−50）・
  2 経路 letter 一致・p(41) = 44583（420 グループの独立分割数 DP 照合）・
  K2848 第一ゲート 20/20（prec62 + gen_prec130 で全 prec130）・
  Λ₄₀ 数値閉環（公刊 prec130 と 132 文字一致）・L3..L39 回帰 21 点・
  dbg_col2714 の 4 ルート adjudication・dbg_a41 float64 checker
  （order-40 回帰込み）。
- 主要値の fresh-cold 再現（run 出力から）:
  **e41 = −564416036114.92445803018746003549197509496599282854524**（55 桁）・
  C₄₀ = +70608813570.169373（K2791 n=40 閉環・Cfit4 と |diff| 257.62）・
  drift40 = −0.002142（×0.94 則 30 回目 ON）・ratio e41/e40 = −2.165477・
  **Λ₄₁ = 167005066919.564816029569…20979179**（prec130）・
  EB⁽²¹ˢᵗ⁾(c₀) = 953205.2109546098987802046944436112766934945170180
  （e42 キット定量予言セットの先頭・第 11 検証点）。

## 限界と開示

- 本 xcheck は**公刊コードの cross-host 再現**であり独立再実装ではない。
  Λ₄₁ 経路のアルゴリズム独立検証（合成経路）は K2852 が出版済み。
  Λ₄₀ の独立検証は K2849（合成経路）+ 本キット（数値閉環・ラダー直接）で
  2 経路。e41fortyfirst.py 自体は K2844 独立再実装の NMAX=41 拡張で、
  build_e41.py による生成経路の再実行（e40 チェーン入力の再取得を含む）は
  本 xcheck の対象外（kit の in-run 壁「e40fortieth.py 公刊 blob 5c99ef94…
  照合」は X0 で byte-exact 確認済み）。
- kit fetch は get_file_contents 経由（1.1 MB 級でも byte-exact・sha256 照合
  で確認）。fetch したファイルは本キットには再同梱しない（repo に同一
  blob が存在する・sha256 pin が同一）。本キットには fresh run の出力のみ
  同梱する。
- kissat 不使用（対象が純 Python 任意精度計算のため）。repo checkout なし・
  check.py/build.py 未実行（慣例開示）・11×11 空盤は UNKNOWN・verdicts 不消費。

## 再現

```sh
sh verify_e41_xcheck.sh /path/to/e41fortyfirst-2110z-20261222
```

X0（kit 21 pin の sha256 監査）→ X1（5 スクリプト × 2 run を本キットの
outputs/run-*-r{1,2}.txt と cmp）の順に全 PASS で `XCHECK-E41-KIT: ALL PASS`。

## ファイル

- `verify_e41_xcheck.sh` — X0+X1 再現スクリプト
- `outputs/run-e41-r{1,2}.txt` — 本体 fresh-cold 出力（公刊 out-e41-run1/2.txt と byte-exact）
- `outputs/run-dbg_a41-r{1,2}.txt` — float64 checker（公刊 out-dbg-a41-run1/2.txt と byte-exact）
- `outputs/run-gen_prec130_e41-r{1,2}.txt` — prec130 63 行生成（公刊 out-gen-prec130-e41-run1/2.txt と byte-exact）
- `outputs/run-gen_lambdas41-r{1,2}.txt` — Λ₄₀ 閉環 + Λ₄₁（公刊 out-gen-lambdas41-run1/2.txt と byte-exact）
- `outputs/run-dbg_col2714-r{1,2}.txt` — 4 ルート adjudication（公刊 out-dbg-col2714.txt と byte-exact）
- `MANIFEST-sha256.txt` — 本キットのピン（自己エントリなし）

## 出版

- K2853（e41 閉形式・e41fortyfirst）・K2854（Λ₄₁ 機械値）の代理出版。
- log: research/log/2026-12-23-e41-xcheck-0050z.md
- claim: research/claims/2026-12-23-0050z-e41-xcheck-claim.md
