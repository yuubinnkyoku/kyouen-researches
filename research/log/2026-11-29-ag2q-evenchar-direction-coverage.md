# 完了log — ag2q 偶数標数 方向被覆 (高速レーン)

Date: 2026-11-29. 実験dir: `research/experiments/ag2q-evenchar-direction-coverage-20261129/`
宣言 `6ad260fc` (HEAD pin `c0180efd`) → kit `412c81a1` (21 file) → amendment `a6289e25` (fresh_run.sh zig発見の可搬化+MANIFEST更新 `51fa64fc`) → 本完了log + K1418。

## 実行内容

K1414 レジューム②「GF(2^e) 方向被覆制限の構造化」を、K1416 ②の q=128 観察 (小完全capがsecant方向を31〜127/129しか被覆しない) を受けた形で実行。AG(2,2^e) (e=2..7) の完全capの決定方向数 D の構造を、全数調査・貪欲サンプリング・定理証明の3層で確定。

## 主要成果 (詳細は実験dir README.md / PROOF.md・K1418)

1. **放物線定理 [PROVEN]**: P={(t,t²)} は全ての偶数 q≥4 でサイズqの完全capであり D=q−1 (欠落は水平・垂直のちょうど2方向・AGL像で任意指定可)。初等的証明つき、e=2..7 計算機二重検証。
2. **補題1 [PROVEN]**: 未決定方向 ⟹ k≤q (ゆえに k>q の完全capは全方向被覆)、方向あたりsecant ≤⌊k/2⌋ ⟹ D≥k−1、全方向には C(k,2)≥q+1。
3. **[EXHAUSTIVE]** AG(2,4)/AG(2,8) 全cap列挙 (較正 K1408/K1300 と完全一致: 1792+空=1793 / 9,136,800+空=9,136,801、極大 {4:120,6:48} / {6:959616,8:20160,10:12544})。完全cap上のDは q=4,8 でkの関数 (q4: 3,5; q8: 9,7,9 @ k=6,8,10)。**k_all(4)=k_all(8)=6 厳密**。
4. **k_all(16)=9 [EXACT]** (K1410 min complete cap 9 厳密 + 全方向完全9-cap witness)。q=32 [10,14]・q=64 [13,24]・q=128 [18,38] (各witness二重検証; q128 は K1416 の38-cap観察の独立裏付け)。
5. **[HEURISTIC]** 終端スペクトラ: k=q 終端は一様 D=q−1 (q16 1575/1575, q32 2/2)。q=128 終端 k=39..42 は1方向欠け得る。greedy2 (方向優先) は q64 で全終端全方向化するがサイズを縮めない。

## 検証

- fetch-back: kit 22 file が git blob sha1 で 22/22 byte 一致 (宣言・README・PROOF・MANIFEST・scripts 3・out 16)。
- 独立Python検証 `scripts/verify_independent.py`: (a) q=4 全サブセット 2^16 全数 → per-k 完全cap数・全方向数・D_min/max・k_all がC全数調査と完全一致、(b) 全witness arc+complete+全方向 PASS、(c) 放物線 e=2..7 arc+complete+D=q−1+欠落{水平,垂直} PASS。ALL PASS (exit 0)。
- 出版後 fresh run: `rm out/*` → `sh scripts/fresh_run.sh` → 全15出力が出版pinと byte-exact 一致 (FRESH-RUN-OK)。

## 開示・amendment

- **fresh_run.sh 初版のzigパスデフォルトが誤り** (`../../zig-...` は scripts/ 起動時に誤パス)。amendment `a6289e25` で可搬化 (ZIG env > PATH > kit周辺候補) し、amendment後のfresh再生成で全出力 byte-exact 再現を確認済み。宣言の事前登録sha `acc1e4d6` はこのamendmentで `143e7ef9` に置換 (出力・数値への影響なし)。
- SA実験は1プロトタイプで280sタイムアウト→環境リセット (SAは k≪q で uncovered が数千に及びエネルギー面が平坦で本手法として弱いと判断) したため**本セッションでは実施せず、成果には含めない**。最終scriptsは enum/greedy/greedy2/parabola/verify のみ。
- greedy の `min_terminal_k_all_dirs` フィールドに「最初に全方向終端が出たrestart順」のバグがあった (最小kではない)。修正済み (`kall = min{k: termAll[k]>0}`)。全greedy出力は修正版で再生成したものである ( MANIFEST pin は修正版)。
- 文献チェック未実施: 放物線完全capは古典的に知られていた可能性がある。本repoの主張は初等的証明 (PROOF.md) とrepo内構造 (K1413 D2/K1416 観察との接続) に置く。
- K番号: 並走レーン (宣言 `6d8497ab`) が K1417 を取り得るため明け渡し、**K1418** を使用 (items直近commit `5a461c6e`=K1416更新までで K1417/K1418 は空きを確認済み)。

## レジューム (着手前に必ず最新main再取得・hourly並走注意)

(a) 高速レーン次候補: ①**q17/q19 レーン (6d8497ab) との接続**: 放物線定理は奇数qでは成り立たない (slope=t1+t2 が0になりうる) ので、偶数固有の現象として記録済み。②**k_all(q) の q=32 厳密化** (10..14 の絞り込み: SA/greedy2ではなく「k近傍の完全cap列挙」か ecc 的枝刈りが必要)。③**サイズqの完全capが常に D=q−1 か** (PROOF.md §6.1) の証明尝试 — 放物線の解析 (u²+u の像=trace-zero) が一般の完全q-capに拡張できるか。④q+2 全方向完全capの構成的存在 (q=8,16 で観測) の一般証明。⑤greedy終端分布の理論 (k=q, q+2 の一様性)。
(b) 作業tree `/home/user/work/kfast20/` は環境リセットで消滅し得る — kitは main `a6289e25`・MANIFEST-sha256.txt から再取得、fresh_run.sh で約20秒再生成。
(c) **標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・全closure class は全時点UNKNOWN・verdict不消費 (本成果も有限幾何bookkeepingのみ)。**
