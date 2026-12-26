# claim 2026-12-26 0645z: ethresh (K63-ETHRESH)

- **status**: CLOSED
- **claim**: M = 5^K q（q ≡ 1 mod 4 素数・q ≠ 5）の K3347 要素構造
  において、軌道 O_j の候補点の raw im は ±(Aa−Bb)/±(Ab+Ba)
  （A+Bi = π5^j π5c^(K−j)）で、A+Bi = 5^min(j,K−j)·π5^{±m}
  （m = |K−2j|）と分解される。ゆえに**自由軌道の ε 閾値は常に
  π5^m の係数比**（m ≡ K mod 2、向き (a,b)/(b,a) 両方）、
  **K 偶数の中間軌道 O_{K/2} は常に ε 固定**、**閾値等号は不可能**
  （raw im = 0 ⟺ 5^K q が平方 ⟺ q = 5・一様論法）。
  K3348 の 3/4・K3349 の公開自由形式 12 件・K3397 の 7/24 と
  厳密整合。K=3 は {2/1, 2/11}、K=6 は {3/4, 7/24, 44/117}
  （π5⁶ = −117+44i）を予測。
- **kind**: 全称定理（手証明: 複素数乗法の展開 + π5·π5c = 5 の
  UFD 事実 + K3347 O2 + ノルムの素因数分解。K ≤ 16 全ケースの
  記号恒等確認 1,216 ケースが完全証明の核）。
- **verification**: verify モード 7 checks ALL PASS（記号恒等
  1,216 ケース・5^K q 非平方 211 素数 × 16 K・公開閾値 5 件・
  K3349 自由形式 12 件の厳密一致・K=4 grounding 6 実例・π5⁶ 予測）。
- **artifacts**: research/experiments/ethresh-0645z-20261226/（README・
  scripts/ethresh.py・outputs/ethresh-verify.json・MANIFEST-sha256）、
  K3403 item、log。
- **scope**: M = 5^K q（q ≡ 1 mod 4 素数・q ≠ 5）の K3347 要素構造
  に従う軌道候補の raw im に関する全称定理。shape 領域境界
  （3/4・7/24・a=7b 等）の π5^m パターンは観察としてのみ言及
  （未証明）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
  check.py/build.py 未実施（repo checkout なし・慣例開示）。
- **session**: 0645z fastlane 2026-12-26 compaction 継続
  （K3397/K3396 出版に続く第6成果）。項目番号は K3397 → K3403 に改番（2026-12-26 0815z・rshape との番号衝突解消・後着改番規約）。
