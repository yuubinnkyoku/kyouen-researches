# epm-val2-general-0830z-20261220: GEN-EPM-COND (偶数 s の 7 形式族 ep− 窓内分類、手証明 T1–T7)

## 内容

K2685 (QG・ep− 窓定義) の設定のもと、7 形式族 {+f_{s+1}, +2f_s, +f_s+g_s, +2, +g_{s+1}, +g4+f_{s−2}, +2g_s} の box (g₂+g_{s+2}) に対する窓内挙動を、偶数 s について**手証明で全称決定**した (T1–T7、系)。T2 により K2706 (GEN-2GS) の ep− 側の半分を解決。T5 は純手証明 (点別恒等式 h₅ = 2sinφ(f_{s+1}+f₁))。T6 は s によらず 4 段階 (s=4 always-below / s=6 左端点根 / s∈{8,10,12} conditional / s≥14 never) に完全決定し、パターン破綻 (転換点 u* ∈ (π/58, π/50)) を全称化。系として偶数 s ≥ 14 では conditional はちょうど 4 本 {+f_{s+1}, +2f_s, +f_s+g_s, +2}。

- `proof.md` — 証明全文。端点閉形式 → 単調性補題 → 端点符号 (8 個の厳密分数、157/50 < π < 22/7) → 定理。
- `exactbounds.js` — proof.md §3–§4 の 8 個の厳密分数を BigInt 分数で検証。`outputs/exactbounds.json`。
- `genfs1.js` — 偶数 s ∈ [2,16] の完全分類 (Sturm、BigInt 多項式、代数的端点処理) + conditional の 10¹⁵ bracket + 値 2 族列挙。`outputs/genfs1.json`。
- `proofcheck.js` — Part A: s ≤ 400 dense 数値裏付け (全符号・単調性パターン)。Part B: 初期導出の tighter な十分条件 B1–B9 の ℚ 厳密検証。`outputs/proofcheck.json`。

## 検証状態 (2026-12-20)

- genfs1.js: **allOK = true** (全 EXPECT チェック: 分類・bracket・値 2 族、s = 2,4,…,16)。決定性確認済み (2 回実行で generatedAt/elapsedMs 以外 byte 一致)。
- proofcheck.js: **allOK = true** (Part A s ≤ 400 + Part B B1–B9)。
- exactbounds.js: **allOK = true** (8 チェック)。
- check.py / build.py は repo checkout なしのため未実施 (慣例開示)。

## Provenance (サンドボックスリセットと独立再実装)

2026-12-20 ~0830Z に実行サンドボックスがリセットされ、初回実装 (genfs1.js・proofcheck.js・proof.md・outputs) が消失した。ただし検証済み実行結果 (全分類・bracket・allOK・決定性 2 回) は会話ログに verbatim 保存されていた。対応:

1. proofcheck.js は文面から完全復元し、Part B の有理数値が記録値と完全一致することで復元を検証 (B1=1851/41209, B2=−16660547/171500000, B3=3/10000, B4=11351/49686, B5=3151/3969, B6=6802/64827, B7=1951/64827, B8=−33356669/19845000, B9 マージン全部正)。
2. genfs1.js は**独立にゼロから再実装**し、記録値を EXPECT 定数として埋め込んだ上で「再実装が記録を正確に再現する」ことを検証した (独立再実装検証)。全 conditional bracket が記録値と正確に一致 (例: s=14 +f14+1 = 9003430101766881/…882)。再実装過程で 2 件のバグを発見・修正: (a) premIt 反復数追跡、(b) t₂ の孤立化に Im((1+it)^{2s+1}) を使うと根の族が cot((2j+1)π/(2(2s+1))) になり t₂ = cot(π/(2s+1)) を孤立化しない (正しくは **Re** 側、2s+1 ≡ 1 mod 4)。EXPECT 側の転写ミス 1 件 (+2f4+2g8 を +2f4+2f8 と誤記、手計算で +2g8 が正と確認) も修正。
3. proof.md は消失のため本文書として**再構築**した。端点閉形式・単調性・T5 恒等式はこの再構築時に独立に再導出し、proofcheck.js Part A が s ≤ 400 で dense 裏付け、Part B が初期導出の十分条件を独立に検証する。再構築版の端点符号証明は初期版より単純な集約 (§4) を用い、その 8 個の厳密分数を exactbounds.js が検証する。h6 の t₂ 側集約は落としていた剰余項 (u⁴, u⁵, u⁶) を含めて修正済み。

## K 番号・関連

- K2711 (本成果)。extends: K2706 (T2 で GEN-2GS ep− 半分を解決)、depends_on: K2685, K2701、related: K2704 (t₀ 縮退・値 2 族), K2693/K2698/K2703/K2707 (s=8/10/12 既存機械結果と整合)。
