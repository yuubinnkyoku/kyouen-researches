# 宣言: PG(2,5) s=4 残余軌道の構造特徴付け (2026-11-28)

- 作業: 高速レーン・単一オーナー。publish-then-execute (本宣言を先に出版する)。
  ただし較正値 (既出版 orbits25s4.json の軌道size/stabilizer/line_hist) との照合を含む
  scratch 実行を宣言前にローカルで行い得る (従来のscratch-first開示規約)。
- 宣言時HEAD pin: b71d141545d87c4e34189b49e573423a20a4ef51 (main)。
- 対象: research/experiments/pg25-s4-orbit-census-20261128 (kit 603aa78b)・
  research/experiments/pg25-s4-orbit-structure-20261128 (kit 0b59a20a / addendum 59e21cef) の
  PG(2,5) s=4 極大safe 13軌道のうち、未特徴付けの9軌道:
  size-14 (regular), 15-0, 15-1, 15-2, 15-3, 16-0, 16-1, 16-3, 16-4。
  (既特徴付け済み: size-13, 15-4, 16-2, 16-5。line_hist/conic数の完全不変量は addendum 59e21cef 済み。)
- 手法: PGL(3,5) (372,000) 全要素BFS・出版rep maskからの軌道再構成 (出版size/stabilizer/histと
  較正一致を必須とする)・各軌道の構造不変量計算 (0/1-secant直線の幾何、stabilizerの点軌道、
  含まれるarc/conic/三角形・四角形との関係、補集合対応)・自然な族 (conic内外点・三角形辺・
  四角形対角構造など) からの構成探索と、構成の全数検証 (構成総数=軌道size・表現一意性)。
  独立検証はGF(5)アフィンモデル + 群計算の二系統で行う。
- 出版物: research/experiments/pg25-s4-orbit-characterization-20261128/ (kit)・
  仮K番号 (K1378候補・衝突時はAGENTS.md規約で再採番)・完了log。
- 主張の区別: 有限全数計算・群計算・組合せ証明を明確に区別し、一般q外挿はしない。
  構成が得られなかった軌道は不変量表の拡張のみを記録する。
- 11×11系・closure ladder系・W_24系 (K1377)・8x29系には不参入 (他レーン所有中)。
- 標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  全closure class は全時点UNKNOWN・verdict不消費。
