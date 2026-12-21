---
id: K2580
title: "K2579（偶数帯軽量7本+奇数源65..83 minM）の独立交叉検証（第3・第4実装で14/14値完全一致・walkedM 19,226,085 三重一致・アンカー12/12・変異4/4 KILL）+ M*(71)=28404025・M*(83)=62538325・M*(130)=87991402 のvalley確定（出版witnessがfirst達成の大域最小M・FIRSTHIT・valley中間carrier 0/2/0 件・K2561 M*表のq0>64初拡張）+ 倍加収縮定理（M,L奇数 ⟹ 像類のncut5 ≤ 源類のncut5・K2563-L2の系として手証明・44/44機械検証・K2579未解決④「像のncut5が常に源以下か」の肯定解答）"
kind: proposition
status: proved
topics:
- first-appearance
- loophole
- doubling
- minM
- class-invariant
- number-theory
aliases:
- independent cross-validation of K2579's 14 minM determinations from a fully independent session (started before the parallel 1130z publication was visible): Python walk (26 targets in one walk: 7 even + 7 odd sources + 12 published anchors) and a Node implementation with deliberately different construction (half-plane pair enumeration + negation/swap closure, two-pass counting sort, window 250000, brute-force C(m,5) ncut5) agree with K2579 value-exactly on all 14 firstAdmissible + ncut5min + per-class (rho, size, ncut5); anchors 12/12; walkedM totals from 4 Python parts, 3 Node parts, and K2579's sieve all equal 19,226,085 (the count of sums-of-two-squares M in [1,104291090]) — walk-completeness confirmed three ways
- M* valley determinations for the three new loopholes (NOT in K2579): M*(71)=28404025, M*(83)=62538325, M*(130)=87991402 — in each case the published witness IS the globally minimal first-achieving M (valley fully walked, no FIRSTHIT restriction used, independently re-confirming K2560's FIRSTHIT theorem: all three are 2^s*m with s in {0,1} and m odd with all prime factors 1 mod 4); first M* table entries beyond q0=64 since K2561
- valley carrier sparsity beyond q0=64: 71's valley (26884225, 28404025] and 130's valley (77102386, 87991402] contain ZERO intermediate carriers (M with any admissible class); 83's valley has exactly 2 (52237705 with 4 classes ncut5=167; 61820525 with 8 classes ncut5=184) — the 167-barrier persists from minM(83) until the witness breaks through to 166
- doubling contraction theorem (NEW, answers K2579 open question 4 affirmatively for odd M): for M, L odd and any admissible class C of M mod L, the image class D=(1+i)C mod 2L satisfies ncut5(D) <= ncut5(C). Proof: K2563-L2 (single primitive image, no split) gives S(D) = {((t_x-t_y)/2,(t_x+t_y)/2) : t in S(C)} bijectively; the minSpan5-achieving 5-subset of S(C) with spans X,Y maps to a 5-subset of S(D) with both spans <= (X+Y)/2, so ncut5(D) <= (X+Y)/2+1 <= max(X,Y)+1 = ncut5(C). Machine-verified on all 44 admissible classes of the 7 band sources' minM (coset split [m,0] everywhere — 44 new instances of K2563-L2; image <= source 44/44; measured 160->131, 156->113, 147->85, 147->88, 155->130, 126->91, 167->110, 173->106)
- corollary: when doubling minimality minM(2L)=2*minM(L) holds, ncut5min(minM(2L)) <= ncut5min(minM(L)) (the image map is a bijection on ALL classes, so the min over image classes is <= the min over source classes); necessary-condition-side explanation material for loophole-vanishing under doubling (71->142, 83->166), while the achievement side (inheritance rule) remains a finite observation
- winner-type classification independently confirmed with image-closure verification: for all 7 even targets, (1+i)u = g exactly (u = ((gx+gy)/2,(gy-gx)/2)), the winning class is the image of the source class of -u mod L (sign: the preimage of the winning class is -u, not u), image size matches, and the winner is optimal among ALL classes of winM (min ncut5 == first, 7/7); 130's winner source is the non-optimal M=43995701 class (ncut5 196) — same conclusion as K2579
relations:
- type: extends
  target: K2579
  note: 同一課題（1115z引き継ぎ候補①）への独立着手・出版後の再取得で同項を検出し、先例（0315z・1115z）に従い独立交叉検証として完走。14 minM 値・loophole 判定・勝者類型（130 の非最適源 M 43995701・83→166 の第3類像）がすべて一致。同項の未解決④（像の ncut5 ≤ 源の一般則）を倍加収縮定理で肯定解答
- type: extends
  target: K2561
  note: M* 表（q0 ≤ 64）を 71・83・130 に初拡張（3 件とも出版 witness が大域最小達成 M）。loophole valley の carrier 希薄性の q0>64 側初の実例（中間 carrier 0/2/0）
- type: depends_on
  target: K2563
  note: 倍加収縮定理の証明は同項 L2（単一原始像・分裂なし）を前提にスパン不等式を接続。自セッションの parity 導出は L2 の独立再導出でもあり、44 類で追加機械実例
- type: related
  target: K2560
  note: M* 3 件がすべて FIRSTHIT 族（2^s·m・s∈{0,1}・素因数 1mod4）で、FIRSTHIT 制限なしの全 M 走査から独立に再確認
- type: related
  target: K2577
  note: 勝者類型分類の枠組み（minM 像・M* 像・第3類像・像なし）を像閉包検証つきで独立実装。130 は「非 loophole 源 → 2L 新 loophole・第3類像」の組み合わせとして K2579 と同一結論
artifacts:
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/README.md
  role: proof
  note: 手法・交叉検証表・M* valley・倍加収縮定理の証明と機械検証・own-bug 4 件開示・エピステミック状態
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/scripts/scan_even7.py
  role: verifier
  note: 26 ターゲット一括 minM 走査（再開可能・出版 scan2 構造の独立拡張）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/scripts/xcheck_node.js
  role: verifier
  note: Node 独立実装（半平面全列挙・カウンティングソート・窓幅 250k・C(m,5) 総当たり ncut5）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/scripts/verify_battery.py
  role: verifier
  note: 検証電池 W1-W4（勝者類型・像閉包・witness 達成・brute-force ncut5・v2 監査）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/scripts/valley_scan.py
  role: verifier
  note: M* valley 走査（71・83・130・再開可能・FIRSTHIT 制限なし）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/scripts/coset_check.py
  role: verifier
  note: 倍加収縮定理の機械検証（44 類・coset 分割・像 ncut5 ≤ 源 ncut5）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/scripts/mut_spot.sh
  role: verifier
  note: 変異 4 種（sed 単行差分）・4/4 KILL
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-scan.json
  role: data
  note: 本番走査結果（26 ターゲット・admissible 類構造つき）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-xcheck-node.json
  role: data
  note: Node 照合結果（26/26 一致・walkedM 19,226,085）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-verify.json
  role: data
  note: 検証電池出力（allPass）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-valley.json
  role: data
  note: M* valley 結果（3 ターゲット・witnessIsMinimal 3/3・FIRSTHIT 3/3）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-valley-carriers.json
  role: data
  note: valley 中間 carrier 表（71: 0 件・83: 2 件・130: 0 件）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-coset.json
  role: data
  note: 倍加収縮機械検証（44 類・coset [m,0]・image ≤ source 44/44）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-mut-A.json
  role: data
  note: 変異 A（primitivity 除去）出力・KILL
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-mut-B.json
  role: data
  note: 変異 B（size 5→4）出力・KILL
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-mut-C.json
  role: data
  note: 変異 C（rep swap 除去）出力・KILL
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/out-mut-D.json
  role: data
  note: 変異 D（span +1→+2）出力・KILL
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/outputs/determinism.md
  role: data
  note: 決定性記録（Python 2 回・Node 2 回 byte-identical・sha256 つき）
- path: research/experiments/band7-xcheck-mstar-contraction-1200z-20261217/MANIFEST-sha256
  role: manifest
  note: 全ファイル SHA-256
scope: 交叉検証部分は K2579 の 14 値に対する独立 2 実装の値一致（有限完全列挙の二重確認）。M* 3 値は valley 全走査による有限完全列挙で確定（FIRSTHIT 制限なし・取りこぼしなし: witness が admissible で上端を保証）。倍加収縮定理は手証明（K2563-L2 に依存）+ 44 類機械検証（全称主張・奇数 M/L に限る）。系は倍加最小性を仮定した上での全称。遺承則は有限観察（K2579 と同一・本項では進展なし）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: independent_parallel_session_cross_validation_value_exact_14_14_dual_new_implementations_python_walk_plus_node_halfplane_countingsort_bruteforce_ncut5_anchors_12_12_walkedM_triple_agreement_19226085_mstar_valley_fully_walked_3_3_witness_minimal_firsthit_independently_reconfirmed_carrier_sparsity_0_2_0_doubling_contraction_theorem_hand_proof_from_K2563_L2_plus_span_inequality_44_44_machine_verification_winner_image_closure_with_sign_fix_minus_u_preimage_mutations_4_4_kill_determinism_byte_identical_2x2_own_bugs_4_disclosed
---

# K2579 交叉検証 + M\* valley + 倍加収縮定理（1200z）

## 主結果

1. **K2579 の独立交叉検証**: 並走 1130z と同一課題に独立着手（自セッションの
   走査設計・実装は完了後に同項出版を検出）。Python（26 ターゲット一括走査）と
   Node（半平面列挙・カウンティングソート・C(m,5) 総当たり）の 2 新実装が
   K2579 の 14 minM 値・ncut5min・類構造まで完全一致。walkedM は Python 4 パート
   合計・Node 3 パート合計・K2579 シーブの 3 方向で 19,226,085。
2. **M\* valley 確定**: M\*(71)=28404025・M\*(83)=62538325・M\*(130)=87991402。
   いずれも出版 witness が first 達成の大域最小 M（valley 全走査）。
   valley の中間 carrier は 71: 0 件・83: 2 件・130: 0 件。
3. **倍加収縮定理（K2579 未解決④の解決）**: M, L 奇数の admissible 類 C の
   倍加像類 D は常に ncut5(D) ≤ ncut5(C)。証明は K2563-L2（単一原始像）+
   スパン不等式（像スパン ≤ (X+Y)/2 ≤ max(X,Y)）。44/44 機械検証。

## 検証

検証電池 allPass（W1 勝者類型+像閉包 7/7・W2 witness 達成 2/2・
W3 brute-force ncut5 66 類 0 不一致）・変異 4/4 KILL・決定性 2x2
byte-identical・アンカー 12/12。own-bug 4 件開示
（Node パック符号化・アヌルス制限抜け・像逆像の符号誤り・carrier 列挙の
2 回の性能障害）。

## エピステミック状態

有限完全列挙（交叉検証・M\* valley）・手証明つき機械検証（倍加収縮）・
有限観察（遺承則）を区別する。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可
（scheduled task）。
