# W(3,7) の 3-ovoid に対する確率的局所探索（2026-12-04）

Q9.1（W(3,7) は 3-ovoid をもつか）を、厳密解法ではなく **tabu 探索 / シミュレーテッド
アニーリング**で攻めた実験。**Q9.1 は決定していない。** 得られたのは「欠損 14 という
きわめて特定の局所最適に、100% の再スタートが吸い込まれる」という観測であって、
非存在の証明ではない。

## 0. Verdict (English)

Same code, four control instances with known witnesses: it reaches defect 0 at (7,2)
(20/48 restarts), (7,4) (44/48), (5,3) (48/48), (3,2) (48/48), and every witness is
re-verified exactly (all 400 lines carry exactly m points). On the target instance
(q,m) = (7,3) it never went below **defect 14**: 200/200 independent restarts of the
headline campaign plus 128 restarts of eight variants (K1643 "heavy" penalty at three
weights, violated-line objective, two kick strengths, a 4-ovoid-minus-50 warm start, and
two 300k-iteration deep runs) all stopped at exactly 14, always with the load histogram
`{2: 7, 3: 386, 4: 7}` and the same anatomy (§7). **Failure to find is not a proof of
non-existence**, and §8 documents that this search does fail on instances where no
witness is reachable by it, so the negative result is weak evidence.

## 1. 幾何（このディレクトリで一から構成、他実験の import なし）

`geometry.py`: 点 = PG(3,7) の射影点（先頭非零成分を 1 に正規化した 4-tuple）、形式
`⟨x,y⟩ = x0y1 − x1y0 + x2y3 − x3y2 (mod 7)`、等方 line = 直交する独立 2 点の張る直線。
`geometry.sanity(q)` が以下を assert する（q = 3, 5, 7 で実行、2 秒）。

| 検査 | 結果 |
|---|---|
| 点 | **400** = (q²+1)(q+1) |
| totally isotropic line | **400** |
| 1 line あたりの点 / 1 点を通る等方 line | **8 / 8** |
| 入射数 | **3200** |
| 共線ペア（各ペアが唯一の line 上）/ 非共線ペア | **11,200 / 68,600** |
| line 上の全ペアが直交、直交ペアは必ず同一 line 上 | 全数検査で反例 0 |
| line が極大 totally isotropic（L^⊥ = L、40 本抽出） | yes |
| 根基補題（x^⊥∖{x} が x を通る 8 本で分割） | yes、|x^⊥| = 57 |
| **第 2 の独立構成**（2 次元部分空間の全列挙） | **2850** = [4 choose 2]₇ line、1 点あたり **57**、うち等方 8 |

**brief の数値の訂正**: 「1 点を通る全 line は 50」は誤り。正しくは q²+q+1 = **57**。
50 = q²+1 は x^⊥/⟨x⟩ の点数（1-ovoid のサイズ）であって、点を通る PG line の本数ではない。
本実験は 57 を 400 点すべてで確認した（`geometry.pg_census_check(7)`）。

## 2. 目的関数と恒等式

S を 150 部分集合、k_L = |S ∩ L|、`defect(S) = Σ_L (k_L − 3)²`。各点は 8 本の line 上に
あり、各共線ペアは唯一つの line 上にあるので

```
Σ_L k_L = (q+1)|S|,   Σ_L C(k_L,2) = e(S)（S 内の共線ペア数）
defect(S) = 2e(S) + (q+1)|S|(1−2m) + m²·#lines
          = 2e(S) − m(m−1)·#lines              （|S| = m(q²+1) のとき）
```

(q,m)=(7,3) では **defect = 2e − 2400**、defect 0 ⟺ e = 1200 ⟺ 全 line がちょうど 3 点 ⟺
3-ovoid。defect は常に偶数。恒等式は (7,2), (7,3), (7,4), (5,3), (3,2) × 各 5 個の
ランダム集合で数値確認（`output/controls.json` の `identity`）し、以後の実行でも
defect が奇数になったら assert で落ちるようにしてある。

## 3. 探索アルゴリズム（`search.py`）

* 近傍 = swap（S から 1 点除き、外から 1 点加える）。cardinality は常に一定。
* 差分は厳密に O(1)。s_z = z を通る 8 本の負荷の和として
  **Δ(x,y) = 2(q+1) + 2(s_y − s_x) − 2[x∼y]**（共線のときだけ共有 line の分を引く）。
  ランダム 2000 ペアで、swap 後の総当り再計算と完全一致することを確認済み。
* 主項 2(s_y − s_x) がランク 1 なので最良手は「s_x 最大の x」と「s_y 最小の y」でほぼ決まる。
  毎反復、S 側の s 上位 **topk=48** 点 × 外側の s 下位 48 点の 2304 ペアを**厳密評価**して
  最良手を選ぶ（全 37,500 ペアの厳密評価とほぼ同じ挙動を 1/16 のコストで）。
  報告する目的関数値は常に負荷ベクトルから再計算するので、この候補制限が証人を
  偽造することはない（`_worker` が全 line を数え直して assert する）。
* tabu: 直前に動かした点を tenure ∈ [8,20] の間使えない。整数目的なので同点が多く、
  0.5 の一様 jitter で同点内をランダム化する。
* 変種: `kick`（反復 tabu。stall 後に最良解へ戻して数回ランダム swap）、
  `obj="heavy"`（K1643 局所ペナルティ）、`obj="viol"`（違反 line 数）、
  `mode="anneal"`（純 Python Metropolis、1 step ≈ 1.5 µs、$10^6$ step で数秒）。
* 再スタートはすべて独立（seed 0..R−1）、16 プロセス並列。乱数は seed 固定で再現可能。

## 4. 本番 (q,m) = (7,3)、サイズ 150

`python search.py --restarts 200 --iters 100000 --stall 25000`（3.6 分、16 コア）

| 指標 | 値 |
|---|---|
| 独立再スタート数 | **200** |
| **到達した最小 defect** | **14**（200/200 が 14） |
| **最小の違反 line 数** | **14**（200/200 が 14） |
| **defect 0 に到達したか** | **いいえ（0/200）** |
| 最良解の負荷ヒストグラム | **{2: 7, 3: 386, 4: 7}** |
| 最良解の e(S)（共線ペア数） | **1207**（3-ovoid なら 1200、差はちょうど 7） |
| 相異なる最良解 | **200 / 200**（すべて別集合） |
| 最良解到達までの反復数 | 最小 105 / 中央値 2,705 / 最大 16,123 |
| tabu 反復の総数 | **5,765,159** |
| 評価した swap 差分（上限） | **13,282,926,336 ≈ 1.33×10¹⁰** |
| 実時間 | 213 秒 |

**欠損の分布**: 200 回すべて 14。defect は偶数なので、0, 2, 4, 6, 8, 10, 12 は一度も
現れていない。最良解の違反 line は 2 が 7 本、4 が 7 本（`output/best.json` に座標つきで
全明細あり）。

## 5. 対照実験（同じコード、証人が存在する場合）

`python controls.py`（1.5 分）。各 witness は探索とは独立に、**全 400 line の交点数を
数え直して**検証する。

| (q,m) | サイズ | 既知の証人 | 再スタート | defect 0 到達 | 相異なる証人 | 厳密検証 |
|---|---|---|---|---|---|---|
| (7,2) | 100 | BLP Cor 5.2（4 分割） | 48 | **20 / 48** | 20 | 全 PASS |
| (7,4) | 200 | 2-ovoid 2 個の合併 | 48 | **44 / 48** | 44 | 全 PASS |
| (5,3) | 78 | Cossidente–Penttila hemisystem | 48 | **48 / 48** | 48 | 全 PASS |
| (3,2) | 20 | 432 個存在 | 48 | **48 / 48** | 48 | 全 PASS |

* (7,2) が最も難しい（200k 反復必要、中央値 14、0 到達 20/48）。(7,4) は 60k で 44/48、
  (5,3) と (3,2) は 20k / 5k で 48/48。この難易度差は探索の欠陥ではなく landscape の差。
* 見つけた 2-ovoid 2 個の合併が 4-ovoid になること、4-ovoid の補集合が 4-ovoid に
  なることも独立に確認（`controls.json` の `structural`）。20 個の 2-ovoid のうち
  互いに素な組は現れず、4 分割の再構成は成功していない（§8）。

## 6. 変種（(7,3) に同じ攻撃、計 128 再スタート）

`python variants.py`（3.3 分）

| 変種 | 最小 defect | 分布 |
|---|---|---|
| heavy λ=0.1 / 0.25 / 1.0（K1643 局所ペナルティ） | 14 | 各 16/16 が 14 |
| viol 目的（違反 line 数） | 14 | 16/16 が 14 |
| kick=8 / kick=24（反復 tabu） | 14 | 各 16/16 が 14 |
| 4-ovoid から 50 点除いた暖機開始（初期 defect 256–336） | 14 | 16/16 が 14 |
| 深掘り 300k 反復（通常目的 / heavy） | 14 | 各 16/16 が 14 |

**K1643 の局所条件は負荷の関数に潰れる**（証明＋数値確認）。x ∈ S の 8 本の line が
それぞれ m−1 個の S 点を運ぶという条件を、ずれの二乗で罰して x について足すと

```
Λ(S) = Σ_{x∈S} Σ_{L∋x} (k_L − m)² = Σ_L k_L (k_L − m)²
```

つまり「K1643 局所構造を罰する」目的は `f(k) = (k−m)²(1 + λk)` という**負荷ヒストグラムの
再重み付け**にすぎず、負荷ベクトル以上の情報を持たない。実際 λ を 0.1 から 1.0 まで
変えても結果は 14 のままで、探索は良くも悪くもならない（20 個のランダム集合で
Λ の 2 つの表式が一致することを確認）。

## 7. defect 14 の解剖（観察であって定理ではない）

`python structure.py`（`output/structure.json`）。200 個の最良解すべてが同じ形:

* 負荷 2 の line が 7 本、負荷 4 の line が 7 本、残り 386 本はちょうど 3。
* 7 本の過剰 line は 1 点 x で交わり、7 本の不足 line は 1 点 y で交わる（200/200）。
* x と y は共線で、共有 line xy の負荷はちょうど 3、すなわち xy は「満たされた」line（200/200）。
* x, y がともに S の外: **186/200**。残り 14 では x か y が S に入る。
* |S ∩ x^⊥| は x ∉ S なら 31、x ∈ S なら 24（3-ovoid ならどちらも 24）。
  |S ∩ y^⊥| は y ∉ S なら 17、y ∈ S なら 10（3-ovoid なら 17）。
* 200 回は 200 個の相異なる集合、158 個の異なる x、162 個の異なる y を与える。
  局所最適は 1 点ではなく「族」である。

「1 つの過剰な接平面を、満たされた 1 本の line で 1 つの不足な接平面に貼り合わせた」形に
なっており、これが抜け出せない理由に見える。ただしこれは観察であり、defect ≥ 14 の
証明でも 3-ovoid 非存在の証明でもない。

## 8. 何が示されて、何が示されていないか

**示されたこと**

1. このコードは証人が存在する 4 つの場合（(7,2), (7,4), (5,3), (3,2)）で defect 0 に到達し、
   得た witness は厳密検証（全 line の交点数）を通る。「探索が壊れているから 0 が出ない」
   という説明は (7,3) については成り立たない。
2. (7,3) では **328 回の独立再スタート**（本番 200 + 変種 128）、**1.3×10¹⁰ 規模の
   swap 差分評価**でも defect 14 を下回らなかった。0 は一度も出ていない。
3. K1643 の局所ペナルティは負荷ヒストグラムの再重み付けに等しい（証明＋数値確認）。
   したがって「局所構造を直接罰する」路線は、負荷ベースの探索と同じ情報しか使わない。

**示されていないこと**

1. **W(3,7) に 3-ovoid が存在しないこと。** 見つからなかっただけである。
2. defect ≥ 14 という下界。単なる観測値で、証明ではない。
3. 「十分長く探せば見つかる／見つからない」のどちらでもない。局所探索の失敗は存在の
   証拠にならない。実際 `partition.py`（補助実験）では、4-ovoid を 2 つの 2-ovoid に
   分割するという制約の強いインスタンスで、段階 3 の 8 再スタートがすべて defect 52 で
   止まり（さらに 4 設定 × 8 回の追加試行でも最小 46）、4 分割の再構成は 2/4 段階で
   失敗した。同じコードが制約なしの (7,2) では 0 に到達するので、
   **「制約が強いと局所探索は平然と失敗する」ことの実例**である。したがって (7,3) の
   失敗は非存在の証拠としては弱い。

## 9. 再現

```sh
python geometry.py       # 幾何の sanity（2 秒）
python search.py         # 本番 (7,3) 200 再スタート（3.6 分）-> output/best.json
python controls.py       # 対照実験（1.5 分）              -> output/controls.json
python variants.py       # 変種 8 本（3.3 分）             -> output/variants.json
python partition.py      # 補助（BLP 分割の再構成、部分的）  -> output/partition.json
python structure.py      # defect 14 の解剖（20 秒）        -> output/structure.json
python run_all.py        # 上記をまとめて実行（9.7 分）      -> output/summary.json
```

依存は numpy のみ（Python 3.12 で動作確認）。`run_all.py --quick` は 1 分のスモークテスト。
各スクリプトは単体で 4 分以内。乱数は seed 固定なので、並列数によらず結果は再現する。

## 10. ファイル

| パス | 役割 |
|---|---|
| `geometry.py` | W(3,q) の構成（点・等方 line・形式）、sanity、PG line census |
| `search.py` | tabu / annealing 本体、`Problem`、`campaign`、CLI |
| `controls.py` | 対照実験ランナー（(7,2), (7,4), (5,3), (3,2)）＋ witness の厳密検証 |
| `variants.py` | heavy（K1643）/ viol / kick / 暖機 / 深掘り |
| `partition.py` | 補助: BLP 4 分割を制約付き探索で再構成する試み（2/4 段階で停止） |
| `structure.py` | defect 14 の解剖 |
| `run_all.py` | 全ステップ実行と `output/summary.json` の生成 |
| `output/best.json` | 本番の全統計・最良集合（座標つき）・違反 line の明細 |
| `output/controls.json` | 対照実験の全記録（witness の座標つき） |
| `output/variants.json` | 変種の全記録 |
| `output/partition.json` | 補助実験の記録 |
| `output/structure.json` | defect 14 の解剖（200 個分の行データ） |
| `output/summary.json` | 上記の要約（`run_all.py` が生成） |

## 11. 位置づけ

Q9.1 は **未決のまま**。本実験が示したのは「素朴だがかなり強い局所探索では、W(3,7) の
3-ovoid には決して近づけない（毎回 defect 14 の族に吸い込まれる）」ということだけで、
非存在の証明ではない。MILP/SAT が時間切れで UNKNOWN に終わったのとは別の失敗モード
（きれいな局所最適への 100% 収束）を記録したことに意味がある: 仮に 3-ovoid が存在する
なら、それは欠損 14 の族から swap 数回では届かない場所にある。
