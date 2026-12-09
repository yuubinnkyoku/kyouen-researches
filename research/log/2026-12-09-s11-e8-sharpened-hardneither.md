# 2026-12-09 s11高速レーン: 補題J（blocked側cap）・系F″・命題G″・系Iとe8センサス（all-hard 21→40）

第23セッション。K1998/K1999（e7センサス・命題G）の直後。
出発点は「系Fの仮説が過強では」という疑いで、そこから2段階の精密化が
連鎖的に生まれ、最終的に **all-hard分岐が21から40へ倍増**した。

## 成果

1. **系F′（両側基準）**: K1994系F（全決定単位hard）は十分条件に過ぎず、
   σ=+1側とσ=−1側にそれぞれhardな決定単位が1個あればhard-neither類。
   これだけで hard-neither 16,646 → 26,422。
2. **補題J（blocked側cap）＝本セッションの核心**: 補題A/Bの被覆深さ
   ℓ^{2k−j} と 6w = s⁺−s⁻・2r = s⁺+s⁻ を組み合わせると、奇単位は
   決定されていればblocked側が決して ℓ^k に達しない（達したら
   ℓ^k | w, r から j ≥ k で矛盾）。よって **K1994系Eのsoft分類2件
   （ℓ≡1 mod 4・j=0、t=2・j=0）は実現点では起こり得ず常にhard**
   （K1994に正誤セクションを追加）。2単位のsoft性は j=t−1 ちょうど。
3. **系F″（両側cap基準）**: hard-neither 39,390/44,254 MIXED（89%）。
   soft残り4,864類は「soft側の決定単位が2単位 j=t−1 ただ1個」のみ。
4. **命題G″**: C奇数 ⟹ 全MIXED類hard-neither（≡3 mod 4条件は不要、
   命題Gの一般化）。**all-hard 40分岐・新規19**（neg(101,52),
   neg(10996,7877), neg(128644,98093), neg(1338397,1020548),
   neg(142297,72164), neg(17305348,12046613), neg(2137,1220),
   neg(24373,12356), neg(257,148), neg(46804,28013), neg(54793,38132),
   neg(67076,46693), neg(697,356), neg(8465,8356), pos(2957,10),
   pos(46705,24578), pos(554,109), pos(8753,850), pos(9962,6997)）。
   e4閾値PASS分岐3つの構造的説明、neg(17305348,12046613) の4,788類
   完全還元を含む。奇C分岐40/40 all-hard・違反0（機械検証）。
5. **系I（PURE類validity律）**: PURE0 ⟹ both。hard単位ありのPURE+1 ⟹
   **ちょうどflip**（flip側は全単位被覆・main側はhard単位がブロック）、
   PURE−1 ⟹ ちょうどmain。MIXED類はboth点を実現しない（2つの決定単位の
   少なくとも一方は奇単位=cap-hard）。cap-open（唯一の決定単位が
   soft 2単位）だけ原理的にmain可で、692+692類（実現9+9類）は
   窓内ではすべてboth。精密クロス表2,600点・定理保証セル違反0。
6. **pos(89,17) は不変**: hardF″=24（2単位 t=3, j=2 の12 soft類残存）、
   実現hard-neither 2類、2 ≤ #neither軌道 ≤ 36。
7. **F″直接検査**: F″-hard類に落ちる実現点56点すべてneither・違反0。
   軌道walk観察（escape flag・v_ℓ(w²+1) の172/172軌道一定性）は
   そのまま記録。奇単位のescape flagは補題Jで常にfalseと昇格。

## K番号

- **K2012**（proposition/proved）: 補題J・系F′/F″・命題G″・系I +
  K1994系Eへの正誤。
- **K2013**（computation/computed）: e8キット台帳。
- **K1994**（既存item更新）: 系E soft分類2件の正誤セクション追加。

## キット

`research/experiments/e8-sharpened-hardneither-20261209/`:
e8_sharpened_hardneither.js（e7の検証済みコンポーネントをverbatim再利用、
S0-S7でe7.logと機械照合、S8/S8bで3基準センサス、S9で精密系I、
S10で命題G）、run1/run2 各 e8.log（TOTAL_BAD=0・byte-identical・
log sha256 3b695da5…）、README.md、MANIFEST-sha256.txt。
実行約6秒・決定論的。

## 実装メモ（再現性）

- GitHub get_file_contents の正しい抽出法: result.content 配列の
  [1].resource.text を join（notice行を混ぜない）。書き出し後 sha256 で照合。
- e7.logのS9行パースは正規表現グループ番号（canonicalKnown=m[15]）、
  all-hardリストはカンマが括弧内にもあるため matchAll で (pos|neg)\(\d+,\d+\)
  を抽出（split(',') は不可）。
- realizedMixed は e7 では「実現されたMIXED**類**数」（点数でない）。
- pushパイプラインが末尾改行を落とす既知問題（d3ed0e155）:
  今回は全ファイル末尾改行つきでpushしfetch-back検証で確認。

## 決定・方針

- 命題G″により長期レーンの完全還元目標は21→40分岐に拡大。
  次候補:
  (a) F″-soft 4,864類の構造（2単位 j=t−1 側）の実現可能性の一般判定
      （soft 2単位側が実現された場合のvalidityは flip|main|neither で
      both不可能、系I(iv)）。t=1・t=2・t=3の2単位族から。
  (b) 40 all-hard分岐のMIXED類実現判定（3³·ℓ型族が19新規分岐にも
      含まれるかの確認から）。
  (c) cap-open PURE類（692+692）のboth性の理論化
      （v₂(blocked)=tちょうどの普遍性、有限観察からの昇格）。
- K1994系Eの正誤はK1994 item本文にセクション追加（K1956 precedentに準拠）。
  系Eに依存した過去の計数（e5/e6/e7のhard/soft内訳）は保守側であり
  無効化されないが、今後の計数はcap基準（K2012）を用いる。

## エピステミック状態

- 補題J・系F″・命題G″・系I(i)(ii)(iv) は紙証明つき全称（K2012が正本）。
- 95分岐への適用・計数は有限計算（K2013）。cap-open純both性は有限観察。
- all-hard分岐は還元であり大域neither自由の証明ではない。
- 11×11空盤はUNKNOWN（消費しない）。verdicts不消費。
  check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・
  scheduled task実行）。
