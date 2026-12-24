---
id: K3164
title: det E・det F 証明書の q<=61 拡大と ker B 次元データ・det F kernel 構造 (q=41,43,47,53,59,61 達成・q=59はdim ker B=4の影例外4例目・CR3等式はq=59で最初の反例・q=61は3∤hでdim ker B=0・U1/U2証明書をq<=61に拡大・dim ker2 F=1で核は全1ベクトル・SNF(F)の2部は[2]/[4]・det F平方自由核は{2,3}のみ)
kind: computation
status: computed
topics: oddq, cprime, z-kill, determinant, certificate
aliases: [oddq certificate q59, det E q41-59]
relations:
  - type: extends
    target: K3134
    note: "det(E) != 0 の有限証明書を q<=37 から q<=59 へ拡大"
  - type: extends
    target: K3135
    note: "det(F) != 0 (q=1 mod 4) を q=41,53 で追加 (U2 の有限証明書を q<=53 に拡大。q=59 は 3 mod 4 で F 不適用)"
  - type: related
    target: K3138
    note: "dim ker2 B(E_q) の再発テスト (q=43,47,53 は 3∤h/3|h に関わらず 0、q=59 は 3|h で dim 4・影例外4例目)"
  - type: depends_on
    target: K3162
    note: "dim ker B = v2(det C) の検証データとしても使用 (q=59 で最初の反例: dim 4 ≠ v2(det C)=6)"
  - type: related
    target: K3175
    note: "q=47/53 の抽出は 0630z キット (GF4Lite低メモリfield・extract_lowmem.py) による。0400z の memcg OOM 障害を解消"
  - type: related
    target: K3177
    note: "q=59 の抽出は 0830z キット (GF4Lite2・tuple化line_set・pt2lines参照共有の3点低メモリスタック・extract_q59.py) による。dim ker B=4 の構造解析は K3163・K3177"
  - type: related
    target: K3178
    note: "q=61 の抽出は 0930z キット (extract_q59.py 61・同一スタック) による。dim ker B=0・v2(det C)=0 で E3K/CR3-K の k=0 予測を確認。SNF(M'_61) = [1^29, 4153, 20765]"
artifacts:
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/cprime_extend.py
    role: verifier
    note: "拡張ドライバ: extract -> det E -> v2 -> B(E) -> ker -> det F (q=1 mod 4)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/ext_seq.json
    role: data
    note: "q=41,43 の全データ (E, T, sec, det, ker)"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/cprime_core_q47.json
    role: data
    note: "q=47 の全データ (0630z・GF4Lite): det E = 2^23·1649², dim ker B = 0, corank, 抽出時間 414s・peak RSS 536MB"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/cprime_core_q53.json
    role: data
    note: "q=53 の全データ (0630z・GF4Lite): det E = −2^26·7·17²·1297², dim ker B = 0, corank, 抽出時間 734s・peak RSS 817MB"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/detF_q53.json
    role: data
    note: "q=53 の det F = 5866165579982498 ≠ 0 (保存データから cprime_full.build_F で計算・U2 を q=53 に拡大)"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/extract_lowmem.py
    role: verifier
    note: "低メモリ抽出ドライバ (GF4Lite・0400zパイプラインを変更なしで実行)"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/detF_from_data.py
    role: verifier
    note: "保存済み抽出データから det F をオフライン計算 (抽出の再実行不要)"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/outputs/cprime_core_q59.json
    role: data
    note: "q=59 の全データ (0830z・GF4Lite2 3点低メモリスタック): det E = 2^35·5^4·179², det C = 35800², dim ker B = 4 (影例外4例目), CR3 = False, 抽出時間 1359s・peak RSS 811MB"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/outputs/cprime_data_q59.json
    role: data
    note: "q=59 の抽出データ (0400z 形式・pairs/rows/sec 完全)"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/scripts/extract_q59.py
    role: verifier
    note: "q=59 抽出ドライバ (GF4Lite2 + tuple化line_set + pt2lines参照共有をインストール後 0400z パイプラインを変更なしで実行)"
  - path: research/experiments/oddq-neginv-q59-0830z-20261224/scripts/check_q59prep.py
    role: verifier
    note: "低メモリスタックの等価性検証 (C1 テーブル q=5,7,11,13・C3 geometry q=7,11・C4 structure q=7,11,13・C2 全パイプラインJSON一致 q=11,13,19) ALL PASS"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/cprime_core_q61.json
    role: data
    note: "q=61 の全データ (0930z・extract_q59.py 61): det E = −92596321994670080, det C = 86237045 = 5·4153², dim ker B = 0, CR3 = True, 抽出時間 2120s・peak RSS 919MB"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/cprime_data_q61.json
    role: data
    note: "q=61 の抽出データ (0400z 形式・pairs/rows/sec 完全)"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/extract_q61.log
    role: log
    note: "q=61 抽出ログ (2120s・peak 919MB・census相はGIL飢餓で[mon]停止するがCPU進行は正常)"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/detf_kernel.py
    role: verifier
    note: "det F kernel 構造 (追記): q≡1 mod 4 全 8 素数の det F・v2・平方自由核・dim ker2 F・全 1 ベクトル核を保存抽出データから計算"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/detf_kernel.json
    role: data
    note: "det F kernel 表 (8 素数): dim ker2 F = 1・ker2_F_is_all_ones = true 8/8、v2(det F) = 1 (q≡5 mod 8) / 2 (q≡1 mod 8)、odd kernel ∈ {1,3}"
date: 2026-12-24
---

# 証明書の拡大 (computed)

## 主張 (有限範囲)

q ∈ {41, 43, 47, 53, 59, 61} (と既存の q ≤ 37) について達成:
- det(E_q) ≠ 0 (U1 の有限証明書を q ≤ 61 に拡大)。
- q ≡ 1 mod 4 の q=41, 53, 61: det(F_q) ≠ 0 (U2 の有限証明書を
  q ≤ 61 に拡大)。
- v2(det E_q) = (h−1) + v2(det C_q) (CR2・det E = ±2^(h−1) det C、41..59 で確認)。
- dim ker2 B(E_q) の値と ker サポート (影例外の有無)。
  q=43 (h=22) は 3 ∤ h で ker B = 0 (予想どおり)。
  **q=47 (h=24) と q=53 (h=27) は 3 | h だが ker B = 0**
  (3|h 不十分性の 4・5 例目)。
  **q=59 (h=30) は 3 | h で dim ker B = 4 — 影例外 4 例目**
  (最初の dim-4 例。23/29/47/53 の 3|h dim-0 連続は q=59 で終了)。

## 結果 (実測、ext_seq.json・cprime_core_q47/53/59.json)

| q | h | det E (v2) | dim ker2 B | det F | 影例外 |
|---|---|---|---|---|---|
| 41 | 21 | 338249646080 = 2^22·5·127² (v2=22) | **2** | −271368064900 ≠ 0 | **はい (3例目)** |
| 43 | 22 | 2351916122112 = 2^21·1059² (v2=21) | **0** | — (q≡3 mod 4) | いいえ |
| 47 | 24 | 22810311262208 = 2^23·1649² (v2=23) | **0** | — (q≡3 mod 4) | いいえ (**3\|h なのに**) |
| 53 | 27 | −228378766106165248 = −2^26·7·17²·1297² (v2=26) | **0** | 5866165579982498 ≠ 0 | いいえ (**3\|h なのに**) |
| 59 | 30 | 688075235655680000 = 2^35·5^4·179² (v2=35) | **4** | — (q≡3 mod 4) | **はい (4例目・dim 4)** |
| 61 | 31 | −92596321994670080 = −2^30·5·4153² (v2=30) | **0** | 667776158564215686 ≠ 0 | いいえ (3∤h) |

- q=41: v2(det E)=22=(h−1)+dim ker B=20+2 ✓ (Lemma SNF 等式)。
  det C = det E / 2^20 = 2²·5·127² = 322580、v2(det C)=2=dim ker B ✓
  (K3162 の帰結の q=41 での最初の検証)。
- **q=41 は q=17 以来の影例外素数** (ker B ≠ 0)。零和 3 分割構造は
  再現するが一意性は崩壊 (詳細は K3163)。
- q=43: v2(det E)=21=(h−1)+dim ker B=21+0 ✓。det C = −1059² = −(3·353)²
  で奇数部が再び平方 (K3162 の SNF γ=δ と整合、[1^19, 1059, 1059])。
  3 ∤ h で ker B = 0 は K3163 の「3|h 必要条件」予想と整合。
- **q=47 (0630z・GF4Lite)**: v2(det E)=23=(h−1)+dim ker B=23+0 ✓。
  det C = det E / 2^23 = 1649² = 17²·97² (奇数部平方の継続・97 は
  det C_29 = 97² の再出現)。dim ker B = 0 = v2(det C) ✓ (CR3 を q=47 に
  拡大)。**3 | h (h=24) にもかかわらず影例外でない** — 3|h は
  不十分 (4 例目: 23, 29, 47)。影例外は q ≤ 47 で {11, 17, 41} のまま。
- q=47 の抽出は 0400z には memcg OOM (RSS≈1.03GB) で不可能だったが、
  0630z キットの GF4Lite 低メモリ field (gf4_lite.py・テーブルを
  array('i') 化して約8分の1) + extract_lowmem.py (0400z パイプラインを
  変更なしで実行) で 414s・peak RSS 536MB に解消。
- **q=53 (0630z・GF4Lite)**: v2(det E)=26=(h−1)+dim ker B=26+0 ✓。
  det C = det E / 2^26 = 3403108807 = 7·17²·1297² = 7·22049²
  (奇数部は非完全平方・q=29/41 型の「単一小素数因子 × 平方」形)。
  dim ker B = 0 = v2(det C) ✓ (CR3 を q=53 に拡大)。
  **3 | h (h=27) にもかかわらず影例外でない** (5 例目: 23, 29, 47, 53)。
  det F = 5866165579982498 ≠ 0 (q≡1 mod 4・保存抽出データから
  cprime_full.build_F で計算、detF_from_data.py) で U2 を q=53 に拡大。
  抽出は 734s・peak RSS 817MB。
- **q=59 (0830z・GF4Lite2 3点低メモリスタック)**: v2(det E)=35=
  (h−1)+v2(det C)=29+6 ✓ (CR2)。**dim ker B = 4 ≠ v2(det C) = 6 —
  CR3 等式 (dim ker B = v2(det C)) の E_q 族での最初の反例**
  (q ≤ 53 の 15 素数では成立していた)。Lemma SNF の不等式
  v2(det E) ≥ (h−1)+dim ker B = 33 は 35 ≥ 33 で厳密不等号になり
  なお整合 (K3162)。
  det C = det E / 2^29 = 1281640000 = 2^6·5^4·179² = **35800²
  (完全平方・偶数部 2^6 も平方)**。奇数部 5^4·179² = 4475² は
  平方奇数部パターン (q=19,31,37,43,47) の継続。
  corank mod 5 = 2, mod 179 = 2 (γ=δ=4475 型・q=47 と同型)。
  **3 | h (h=30) で影例外 (dim 4)** — 影例外は q ≤ 59 で
  {11, 17, 41, 59}。ker の構造 (6 原子分割・E_3⊕E_3・s 適合) は K3163。
  抽出は 1359s・peak RSS 811MB (memcg 1.09GB に対し余裕 ~280MB。
  0630z スタックのままでは q=59 はスケール的に ~1.5GB で不可能。
  3 点修正: GF4Lite2 の log/alog array('i') 直接構築 (~440MB削減)・
  line_set tuple化 (~118MB削減)・pt2lines 参照共有 (~112MB削減)。
  等価性は check_q59prep.py で全確認)。
- **q=61 (0930z・同一 GF4Lite2 スタック・extract_q59.py 61)**:
  v2(det E)=30=(h−1)+v2(det C)=30+0 ✓ (CR2)。
  det C = det E / 2^30 = 86237045 = 5·4153² (非平方・q=29/41/53 と
  同じ「単一小素数×平方」形)。dim ker B = 0 = v2(det C) ✓
  (CR3 を q=61 に拡大)。**3 ∤ h (h=31) で影例外でない** — E3K
  (K3163) と CR3-K (K3178) の k=0 予測を両方確認。
  det F = 667776158564215686 ≠ 0 (q≡1 mod 4・保存抽出データから
  cprime_full.build_F で計算) で **U2 を q=61 に拡大**。
  SNF(M'_61) = [1^29, 4153, 20765] (K3178)。
  抽出は 2120s・peak RSS 919MB (q=59 の 1359s/811MB の 1.56×/1.13×。
  q=71 はメモリ超過の見込み — K3178 notes §4)。
- 次の 3|h テストは q=71 (h=36)。E3K 予想 (K3163) は k=0 を予測
  (CR3-K も v2(det C)=0 を予測)。ただし現スタックでは
  メモリ超過のためストリーミング/チャンク化が必要。

## det F kernel 構造 (追記・computed、detf_kernel.py)

q ≡ 1 mod 4 の全 8 素数 q = 5, 13, 17, 29, 37, 41, 53, 61 (保存抽出
データ) について、F = 接線対角を零化した E の算術構造:

- **1 ∈ ker2 F_q は PROVED (全称・q ≡ 1 mod 4)**: dl・tang_D は ±1
  (抽出パイプライン cprime_data.py が `assert abs(dl) == 1` を持つ。
  17 素数の全 5114 sec エントリ・全行で検証済み)。よって E は ±1 行列
  で E mod 2 = J (全 1 行列)。F の次数は h = (q+1)/2 (q≡1 mod 4 で
  奇数)、各行はちょうど 1 個の零 (列 τ_j) と h−1 個の ±1 エントリを
  持つので、各行和 ≡ h−1 ≡ 0 (mod 2)。∎
  帰結: E·1 ≡ h·1 (mod 2) より q≡1 mod 4 (h 奇) では各行和が奇数で
  1 ∉ ker2 E (dim ker B = 0 の素数と trivially 整合)。q≡3 mod 4
  (h 偶) では常に 1 ∈ ker2 E で、core 還元 (Lemma CR・K3162) が
  この自明ベクトルを除去する。
- **corank(F mod 2) = 1 (ちょうど 1)**: q≡5 mod 8 の 6 素数では
  v2(det F) = 1 (計算) から証明される (偶数不変因子が 2 個以上なら
  v2 ≥ 2)。q=17, 41 は直接計算で corank = 1 ([2,2] でなく [4])。
  残る全称予想: すべての q≡1 mod 4 で corank(F mod 2) = 1。
- **負の結果 (再探索防止)**: E mod 2 = J なので E エントリに関する
  mod-2 主張は全て自明。特に「ペア対称性」E[j][s(P)] ≡ E[j][P]
  (mod 2) は全 (j,P)・全 q (1 と 3 mod 4 両方) で成立するが
  (0 失敗 / 5224 ケースで確認済み) 情報を持たない。
- **v2(det F_q) = 1 (q ≡ 5 mod 8) / 2 (q ≡ 1 mod 8)** (8/8)。
  dim ker2 F = 1 と合わせると SNF(F_q) の 2-部はちょうど 1 個の
  偶数不変因子で、その 2-付値は 1 resp. 2、すなわち **[2] / [4]**。
  予想 (q≡1 mod 8 側は q=17,41 の 2 データ点): 偶数不変因子は
  χ(2) = −1 なら 2、χ(2) = +1 なら 4 (v2(det F_q) = 1 + [χ(2)=+1])。
- **det F の平方自由核は {2, 3} のみに支持される** (8/8):
  det F_q = ±2^v·m·s²、m ∈ {1, 3}。対照的に det C の核は
  {1, 3, 5, 7} (q=13: 3, q=29: 5, q=41: 5, q=53: 7, q=61: 5)。
  F は C より算術的に「平方に近い」。
- m = 3 は q = 37, 61 のみ。q = 13, 37, 61 は全て 3 | h なので
  3|h は必要条件だが q=13 (m=1) により不十分。det F 核と det C 核の
  間に相関は見えない (q=13: 3/1, q=37: 1/3, q=61: 5/3)。
- 次のデータ点は q = 73 (1 mod 8・3 | h = 36・両分岐を同時テスト)。
  q ≥ 71 はメモリルート (K3178 notes §4) が必要。

## 運用上の注意

- 0400z の「extract 中は他の計算を一切走らせない」規則はオリジナル
  GF4 (~1GB) 向け。GF4Lite では peak RSS が約半分 (536MB) になり、
  軽量プローブ (数MB) との並行は実測で問題なかったが、重い解析との
  並行は引き続き避けること。q=59 抽出中も本セッションの軽量解析
  (数MB・モデル q≤23) は問題なく並走した (peak 811MB は抽出側)。
- 04:58Z にサンドボックスがリセットされローカルデータを失ったが、
  main push 済みの K 項目・log と旧キットから完全復旧し、q=41 は
  同一結果 (det E = 338249646080 等) を再計算で確認した。
