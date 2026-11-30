# 2026-11-30 K1475 — Segre 型 d=6 単項曲線 M_6 の全 quadric 国勢調査 (高速レーン)

## 経緯と選定

K1474 出版 (commit 0dad8069 時点) の残務「d=6 (Segre 型) の q=64/128
国勢」を最も安く閉じる着手として、K1469 の d=6 conic 校正 (q=8/32) を
土台に d=6 用のケース分解・λ-補題・Frobenius カノニック化を設計した。
K1475 は search_code で不在を確認してから使用。開始時 HEAD は
2334f47d、push 直前に 8bd1f336 を再取得して最新 main に反映した。

## やったこと

1. k(F,M_6)=#roots(a x^12+b x^7+c x^6+e x^2+f x+g0)+[a=0]+[e=0] と
   ケース分解 A-E (計数の総和は q^5+q^4+q^3+q^2+q+1 で毎回 assert)。
2. λ-補題: sigma_l=(l^6 X, l Y, Z) で case A は b 剰余類
   ((q-1)/gcd(5,q-1) 倍)、case B は c 剰余類、case C は c -> c l^-1
   が全単射で q-1 倍、case D は係数全単射で重みなし。
3. Frobenius カノニック化の適用条件を特定: スライス固定係数が
   すべて {0,1} のときのみ軌道がスライス内に閉じ、重み付き計数が
   正しい。q=16 case A の b=omega^1..4、q=16/64 case B の c=omega^j
   (j>=1) はフルループで処理 (開発中に無条件適用バグを発見・修正)。
   cell 単位の Frobenius 対称性は不成立で canonical-cell-read は破棄。
4. grid census (case A: (c,g0) grid に根候補 x が q セルの線をマーク)
   と tally census (case B/C/D/E: g0 カウンタ)。抽出閾値は
   thr=5-kf / 4-inf_flag (k>=6 が不可能な下限)。
5. q=8/16/32/64 は full (全 quadric) 国勢、q=128 は family (軌道重み
   付き完全列挙)。full<->family の per-k・per-type (k>=6) 完全一致を
   全 q で assert。q=128 の family 総数は幾何和と一致。
6. K1469 較正: q=8 conic k>=6 {9:1}、q=32 {6:16368, 7:1023, 8:930}
   を完全再現。
7. 独立検証 verify_k1475: 第二原始多項式・転置 grid (g0,c)・単一
   パス hist・(f 外側, e 内側) と逆順 x・射影点数えによる分類独立
   ルート (conic q+1 点・退化 2q+1 点または 1 点・polar rank 0)。
   V1..V5 全 PASS。probe・verify とも 2 走 byte 同一 (FRESH_RUN_OK)。
8. arc テスト: M_6 のアフィン共線 3 点組を q=8..128 で完全列挙。
   奇数 h は 0 個 (arc)、偶数 h は 35 (q=16) / 1281 (q=64) 個。
9. 国勢の退化 quadric パターンを arc 補題で説明: 奇数 h では
   line pair k<=4・double line k<=2 で k>=6 退化は不可能。
   偶数 h でのみ高 k 退化 (q=64 で k=12 の line pair 1008 個、
   6 点で M_6 を切る直線に由来する二重直線 63 本) が現れる。

## 結果 (詳細は K1475 item と PROOF.md)

- q=8: 唯一の k>=6 は conic XY+Z^2 (k=9) で M_6 と点集合が一致。
- q=16: k>=6 {6:809, 7:361, 8:93, 9:15, 11:3}、k>=7 は全 line pair、
  max k=11。q=32: k>=6 {6:16368, 7:1023, 8:930} 全 conic (K1469 一致)。
- q=64: max k=12 (line pair 1008 個)。k=6 typed 417186/113673/63。
- q=128: k>=6 は全 conic {6:17513300, 7:2429637, 8:376047, 9:27940,
  10:4445}、退化 0 個、max k=10、k>=8 は 408,432 個で Frobenius
  軌道はすべて size 7。
- XOR-closure (d=4 定理 F) は d=6 の 54 例すべてで不成立。
- τ-ミラーは gcd(6,q-1)=1 の q=8/32/128 で検証 (d'=6/26/106)、
  q=16/64 は対象外と開示。

## 開発中バグ (PROOF.md に開示)

1. Frobenius filter の非 {0,1} スライスへの無条件適用 (無効、修正)。
2. canonical-cell-read 最適化 (cell 平行は (e,f) を動かすので無効、破棄)。
3. ミラー key のタプル順序 ((e,b,f,a,c,g0) が正しい)。
4. 軌道座標抽出の flattened 形式前提 (IndexError、修正)。
5. (verify 側) 点数えの aX^2 を aX と書くバグ (サンプル分類で捕捉)。
6. case E の x+g0 は常に 1 根で k=3 (spurious [g0==0] 項を削除)。

## 制限・残務 (次の候補)

- 奇数 h 全般の arc 主張は CONJECTURE (h=3,5,7 の EXACT のみ)。
  D=t1^6(t2+t3)+t2^6(t3+t1)+t3^6(t1+t2) の対称函数解析が本命。
- q=64 の sporadic 構造 (945=15*63, 1008=16*63, 二重直線 63=2^6-1)
  の群論的説明、k=9..12 の構造分類は open。
- q=256 の grid (2^28 cell) は現手法では重い。要 工夫。
- d=4 定理 F の XOR-closure が d=6 で壊れる理由の理論化。
- 11×11 関連: 本レーンの成果に 11×11 の状況変化なし
  (19 roots・二石 root {60,27}・第三手 {100,108}・S2・全 closure class
  は全時点 UNKNOWN・verdict 不消費)。arc 補題・退化不可能境界は
  11×11 root 証明レーンで「line pair 型の偽勝利配置」の排除に
  転用可能な可能性がある (整数格子との翻訳は未検討)。
