# K1445 kit: 標数2 対角線定理 (u(S)=4 全称不在) + external h 偶数 max_u(4)=q−4 全称確定

- `PROOF.md`: 補題M1 (matching ⟺ 対角点 on ℓ∞)・定理D (対角線定理)・
  系1 (K1444 観察D 閉鎖)・系2 (u=3 ⟺ δ(S)=ℓ∞)・定理E (external h 偶数
  u=5 witness {P(0),P(c),INF,N} → max_u(4)=q−4 全称)・対照定理 (奇 p で
  u=4 実在)・ffff 和の恒等式・開示。
- `probe_k1445.js`: 決定的 probe (LCG seed 固定・GF 原始性 assert つき)。
  P1 対角点共線 q=4..256 / P2 held∈{0,1,3}・u=6−held / P3 external 全 c
  q=8,16 + q=32 held2=u4=0・case spectra・u3⟺δ=ℓ∞・λ≡対角点・count3 /
  P5 奇 p 対照 / P6 ffff 和恒等式 / P7 tangent・secant スペクトラ再導出 /
  P8 定理E witness q=4..1024。18 checks。
- `verify_k1445.py`: 独立検証器 (carry-less GF・cross product・Fermat 逆元)。
  V1..V8 13 checks + probe 出力突合。2 走 byte 同一。
- `fresh_run.sh`: FRESH-RUN OK (両出力の再生成 hash 一致)。
- `out/`: probe_k1445.json (sha256 68c35e01…)・verify_k1445.json (db26a88c…)。
- `MANIFEST.md`: 全ファイル sha256 表。

スコープ: PG(2,q) 標数2 の全称定理。標準 11×11 空盤・19 roots の
verdict は全時点 UNKNOWN・不消費。
