# oddq-divisor-orbits-1630z-20261224

高速レーン 1630z セッション (2026-12-24・継続セッション)。
DIVISOR-ORBIT-ZEROSUM 定理 (K3204・proved) の独立数値検証と
ATOM-ORBIT 予想 (K3204・conjectured) の再検証。

1630z 前半は q=83 stack4 抽出に成功したが ~17:18Z の sandbox
reset でアーティファクトを喪失 (q=83 再抽出 = K3203 は次回)。
本キットは 0400z コアキットの直接 model 構築で q ≤ 43 の
検証をやり直したもの。詳細は
research/log/log-2026-12-24-oddq-divisor-orbits-1630z.md と
notes/notes-1630z.md。

## 内容

1. **divisor_orbits.py**: DO0 (ペア整合)・DO1 (ブロック分割・
   M|ncls でのサイズ公式)・DO2 (全 M ∈ 1..ncls の
   ι 軌道ブロック零和)・DO3 (pass 集合 = 真因数集合)。
   q = 3,5,7,11,13,17,19,23,29,31,37,41,43 で実行
   (outputs/cprime_data_q*.json・divisor_orbits_q*.json)。
2. **mod6_orbits.py**: MO1/MO2 (M=6 ブロック零和 ⟺ 6 が
   ncls の真因数)・MO3 (1550z atoms_all.json との d・ペア
   集合・tP 全件一致)・MO4 (ATOM-ORBIT: k=1 原子 = ブロック・
   k=2 の 2:1 細分)・MO5 (s-ブロック公式 r ↦ r+h mod 6 の
   原子 s 作用との一致)・MO6 (M=3 ブロック vs 1550z SZ4 の
   r・サイズ・零和の再現)。q=59 は直接構築が重いため
   atoms_all.json をデータソースにフォールバック
   (data_source フィールドで区別)。
3. **入力データ (他キットから byte-exact コピー)**:
   outputs/atoms_all.json・outputs/sector_analysis.json
   (いずれも research/experiments/oddq-q71-sectors-1550z-20261224/
   outputs/ から・sha256 は MANIFEST-dependencies.txt 参照)。
4. **q83_light.py / verify_q83_light.py**: q=83 の divisor-orbit 部分
   の軽量再検証 (1630z 前半の stack4 抽出アーティファクト喪失の
   復旧)。d = Klog(τ²) mod ncls と tP は GF(q^4) 演算のみで
   (幾何構築なし・cprime_data と同一の公式) 計算できるので、
   GF4Lite3(83) 単一インスタンス (log/alog array('i') 380MB・
   frob テーブルなし・2 番目のインスタンスなし) で全 42 ペアの
   tP を直接計算し、DO0-DO3 の全 M スイープと M=6 ブロックを
   再実行した (113.6s)。**結果: d=59・全真因数
   M ∈ {1,2,3,4,6,7,12,14,21,28,42} PASS・converse OK・
   M=6 ブロックが 1630z 記録の E3K 原子 B1/B2/B3 と完全一致**
   (ATOM-ORBIT の q=83 データ点が出版済みアーティファクトで
   再確定)。verify_q83_light.py は同一計算を q=5,11,13,19 で
   フル抽出パイプラインと全件比較し MATCH (軽量パスの等価証明)。
   dim ker B・det・SNF・E3K カーネル構造は幾何が必要なので
   引き続き K3203 (stack4 再 build + 全再抽出) 待ち。

## 再現

```sh
# 依存スクリプト (0400z コアキット + gf4_lite2 [0830z] + gf4_lite3
# [1550z]) を scripts/ に配置してから:
python3 scripts/divisor_orbits.py 3 5 7 11 13 17 19 23 29 31 37 41 43
python3 scripts/mod6_orbits.py 3 5 7 11 13 17 19 23 29 31 37 41 43 59
python3 scripts/verify_q83_light.py
python3 scripts/q83_light.py
```

抽出は q=43 で ~5 分・メモリ ~650MB (GF4._pow log-table patch を
最初の GF4(q) の前に適用する点に注意・divisor_orbits.py 参照)。
q83_light.py は GF4Lite3(83) の log/alog walk が律速 (~2 分・
~400MB)。

## 結果

- DO2/DO3: 全 13 素数で pass 集合 = 真因数集合 (converse OK・
  無例外)。定理 (真因数 M は全ブロック零和) とその逆の
  経験的 sharpness を確認。
- MO1/MO2: M=6 零和は q ≡ 5 mod 6 (q ≥ 11) ちょうど。
- MO3: q=11,17,41 で独立抽出スタック間の全件一致。
- MO4: ATOM-ORBIT q=11,17,41 (k=1)・q=59 (k=2) 再確認。
- MO5: s-ブロック公式 4 素数で一致。
- MO6: SZ4 (q=5,11,17,23,29,59) の r・サイズ・零和を再現。
- **q=83 (軽量再検証・本キット)**: d=59・全真因数 ALL PASS・
  M=6 ブロック = 1630z 記録の E3K 原子 B1/B2/B3 と完全一致
  (q83_light.py・verify_q83_light.py で等価検証済み)。
  dim ker B・det・SNF・E3K カーネル構造は K3203 (次回・全再抽出)
  待ち。
