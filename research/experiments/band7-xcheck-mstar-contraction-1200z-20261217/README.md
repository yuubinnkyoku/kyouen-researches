# band7-xcheck-mstar-contraction-1200z（2026-12-17 高速レーン 1200z セッション）

並走 1130z（K2579・commit 90107e70・12:25:33Z）と同一課題（1115z 引き継ぎ候補①:
偶数帯軽量7本 + 奇数源 65..83 の minM 走査）に独立着手した自セッションの成果。
出版前の再取得で K2579 の出版を検出したため、0315z・1115z と同一の先例に従い
自セッションを「独立交叉検証 + 独自成果（M\* valley・倍加収縮定理）」に再位置づけした。

## 成果

### 1. K2579 の独立交叉検証（第3・第4実装で 14/14 値完全一致）

- 本セッションの Python 走査（scan_even7.py・出版 scan2 構造の独立拡張・
  26 ターゲット一括: 偶数7 + 奇数源7 + 出版アンカー12）と Node 独立実装
  （xcheck_node.js・半平面全列挙 + カウンティングソート + 窓幅 250k +
  C(m,5) 総当たり ncut5・Python とコード非共有）が K2579 の全 14 minM 値と
  完全一致（firstAdmissible・ncut5min・admissible 類の rho/size/ncut5 全点）。
- アンカー 12/12（21・25・41・46・47・53・63・78・82・92・106・126）も出版値再現。
- **walkedM 三重一致**: 自セッションの Python 4 パートの nM 合計 = Node 3 パート
  合計 = **19,226,085** = K2579 のシーブ真値（レンジ [1, 104291090] の二平方和 M
  個数）。走査完全性の独立確認。
- 検証電池（verify_battery.py・allPass）:
  - W1 勝者類型分類 7 ケース: |g|²=winM・勝利類 ncut5=first・winM 全類中最小
    （勝者が witness M で最適・完全性探針）7/7・(1+i)u=g 恒等式 7/7・
    **像閉包検証**（源類 −u mod L の全 rep の (1+i) 像が勝利類に一致・
    像サイズ一致）7/7。130 の勝者源 = 43995701（非最適・源類 ncut5 196）
    は K2579 と同一結論。
  - W2 loophole 源 71・83 の witness 達成（ncut5min(witness)=first）2/2。
  - W3 brute-force C(m,5) ncut5（新規 14 minM の全 admissible 類 66 個）
    slab 算法と 0 不一致。
  - 変異 4/4 KILL（primitivity 除去・size 5→4・rep swap 除去・span +1→+2）。
  - 決定性: Python 2 回・Node 2 回 byte-identical
    （sha256 70762df7…・9526f695…）。

### 2. M\* valley 確定（K2561 の M\* 表を q0>64 に初拡張・K2579 になし）

3 つの新 loophole（71・83・130）について minM と witness の間の全 M を走査し、
first を達成する最小 M（M\*）を確定した（valley_scan.py・全表現 M 走査・
FIRSTHIT 制限なし）:

| q0 | minM | M\* | 出版 witness | 判定 | FIRSTHIT | v₂ |
|---|---|---|---|---|---|---|
| 71 | 26884225 | **28404025** | 28404025 | witness が最小達成 M | ✓ | 0 |
| 83 | 52145545 | **62538325** | 62538325 | 同上 | ✓ | 0 |
| 130 | 77102386 | **87991402** | 87991402 | 同上 | ✓ | 1 |

- 3 件とも出版 witness が first 達成の大域最小 M（M\* = witness）。
  K2560 の FIRSTHIT 族定理と整合（独立再確認）。
- **valley carrier 希薄性**（out-valley-carriers.json）: 71 と 130 の valley
  （(minM, M\*] の 152 万・1089 万区間）には**中間 carrier ゼロ**
  （admissible 類を持つ M は M\* のみ）。83 の valley は中間 carrier 2 件
  （52237705: 4 類 ncut5=167・61820525: 8 類 ncut5=184）のみ。
  K2561 の loophole valley carrier 希薄性の q0>64 側初の実例。

### 3. 倍加収縮定理（K2579 未解決④の解決・新規全称定理）

**定理（倍加収縮）**: M, L が奇数のとき、M の admissible 類 C（mod L）の
倍加像類 D = (1+i)C（mod 2L）は常に ncut5(D) ≤ ncut5(C) を満たす。

証明: (1) K2563-L2（単一原始像補題・出版済み）により像は分裂せず単一類 D に
落ち、類点集合は S(D) = {((t_x−t_y)/2, (t_x+t_y)/2) : t ∈ S(C)}（全単射）。
(2) S(C) の minSpan5 達成 5 点部分集合（スパン X, Y）の像は D の 5 点部分集合で、
像スパンは span(t_x−t_y)/2 ≤ (X+Y)/2・span(t_x+t_y)/2 ≤ (X+Y)/2。
ゆえに ncut5(D) ≤ (X+Y)/2 + 1 ≤ max(X,Y) + 1 = ncut5(C)。∎

- 機械検証: band7 の 7 組（65→130・69→138・71→142・73→146・77→154・79→158・
  83→166）の源 minM 全 admissible 類 44 個について、coset 分割がすべて
  [m, 0]（単一 coset・分裂ゼロ・K2563-L2 の 44 新規実例）で、
  **像類 ncut5 ≤ 源類 ncut5 が 44/44**（out-coset.json）。
  測定値: 160→131・156→113・147→85・147→88・155→130・126→91・167→110・173→106。
- K2579 の観察「測定した全 12 構成で像の ncut5 は源より小さかった」の
  方向性は（奇数 M では）偶然でなく定理。同項未解決④
  「像の ncut5 が常に源以下になるか」への肯定解答（奇数 M・奇数 L に限る。
  M ≡ 2 mod 4 側は 4|M 補題でチェーンが死ぬため本定理の適用外）。
- **系**: 倍加最小性 minM(2L) = 2·minM(L) が成り立つとき
  ncut5min(minM(2L)) ≤ ncut5min(minM(L))（像が全 admissible 類を保全域として
  全単射だから）。loophole が倍加で消える現象（71→142・83→166）の必要条件側
  の説明素材（達成側は別問題・遺承則は有限観察のまま）。

## own-bug（開示・すべて出版前または本 README 内で修正）

1. Node 実装のパック符号化で負座標の unpack が壊れるバグ（pk % BASE の負剰余）。
   offset エンコードで修正。 smoke test（46・21・25 の 3 分母で Python と一致確認）
   の前に発見。
2. Node 実装の初回ペア列挙が窓ごとに全円盤を走査する O(Whi) バグ
   （アヌルス制限なし・418 窓で O(Whi²/WINDOW)）→ アヌルス制限に修正。
3. verify_battery.py の初回像閉包検証は源類を u mod L と誤指定（正しくは −u mod L:
   (1+i)u = g から像の逆像は −u 类）し、全 7 ケース FAIL → 修正で全 PASS。
   類のサイズ・ncut5 は否定対称性で不変だったため数値結果への影響なし。
4. valley carrier 列挙の初回は M ごとに O(√M) ペア導出で 300 秒超過、
   第2回は全レンジ一括バケットで OOM（kill 137）→ 窓分割に修正して完了。

## エピステミック状態

- minM 14 値・loophole 判定は K2579 と独立な 2 実装での有限完全列挙で一致
  （二重の第三者検証状態）。
- M\*(71)/M\*(83)/M\*(130) は有限完全列挙（valley 全走査）による確定。
  carrier 表は (minM, M\*] の全 M の admissible 類走査に基づく。
- 倍加収縮定理は手証明（K2563-L2 に依存）+ 44 類の機械検証。
  系の必要条件側は全称（倍加最小性を仮定した上で）。
- 遺承則（∃類達成 ⟺ 2L 非 loophole）は有限観察のまま（K2579 と同一）。
- **11×11 空盤は UNKNOWN 不変**・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## 再現

```sh
python3 scripts/scan_even7.py --from 1 --to 20000000 --state out-scan.json
# (4 parts: 1..20M, 20M..30M, 30M..65M, 65M..104291090; resumable)
node scripts/xcheck_node.js 1 15000000 out-xcheck-node.json  # 3 parts
python3 scripts/verify_battery.py        # out-verify.json (allPass)
python3 scripts/valley_scan.py --from 26884226 --to 62538325  # + 130 range
python3 scripts/coset_check.py           # out-coset.json
bash scripts/mut_spot.sh                  # 4 mutations KILL
```
