# ag2q cross-family merge universal proof (K1497)

単項 hyperoval 指数の六変換軌道における古典 3 族（Segre x^6・Glynn x^{σ+γ}・
Glynn x^{3σ+4}）の**相互合流の全称分類**。K1496（古典×translation 非交差）の
残務 1 を閉じ、系として U(h)=18（奇数 h≥11）とセンサスサイズ閉式
|census| = 3φ(h)+15 を全称定理化する。

- `PROOF.md` — 証明本文（ω=2^g 還元・L0 普遍可許性・L1 ギャップ降下・
  18 条件の D 表・定理 X・系 C2）
- `verify_a.js` / `verify_b.js` — 2 独立実装（egcd BFS / PGL(2,Z_n) 分数）
- `run_all.sh` — 2 走ずつ・byte 同一・実装間数値一致の自動確認
- `out/` — 検証出力（h=5..61 の有限証明コア + h=63..93 標本 + 定数監査）

実行: `bash run_all.sh` → `KIT_OK`。
