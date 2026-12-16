# fetch 正真性記録（1815z xcheck・K2539 対象）

対象: `research/experiments/circle-square-corner-chop-1815z-20261216/`（出版 18:22Z・
in-place 表示修正 e8128744 後の現行版で検証完了）。

## 現行 HEAD の git blob SHA（get_file_contents 報告値 = ローカル再計算一致）

- README.md: 95569b3469cde00ba69cfae687a1703ab2479fca
- output/log.json: e8033024617b6717db53ab38d5d3048278aa80f3
- MANIFEST-sha256: dd6f915aa83ba4387c82b99c65aebc7d52f8f020
- scripts/circle_square_corner_chop.js: 222affe87fc9036945e027fffb72d1451c4dc969（32,755 bytes）

## sha256（fetch 再 hash vs 現行 MANIFEST 記載値）— 3/3 一致

- scripts/circle_square_corner_chop.js: ea8bb711c906be9b11247943eefe52e9d8a271e1b529b2c6e8f8ca4d44bd8b5b ✓
- output/log.json: e0766c25ff915563b9905c15ee452929f5a36e83fa3924015a4c4e0c47c9343f ✓
- README.md: ac6e0a6f9b4e916c4cd320abde67e8ebef932130ea44530cd9ada6d58c4d62cf ✓

## fetch タイミングの実例（更新境界のまたぎ取り）

検証中の 18:31-18:36Z に高速レーンの in-place 表示修正（e8128744: script・MANIFEST・
log.json・README・item の一括更新・「log.json再生成・MANIFESTハッシュ更新」）が push された。
本セッションの最初の fetch バッチ（README・log.json・MANIFEST）は修正前（旧 script hash
d0cfd399 記載の MANIFEST・旧表示の log.json・blob 57db5bf7/b090cacb/a75f5678）、
続く script fetch は修正後（blob 222affe8）で、一見「MANIFEST と実ファイルの hash 不整合」
に見えた。これは更新境界をまたぐ fetch のアーティファクトで、コミット済み状態は一貫
（再 fetch で現行 4 ファイルすべて整合・上記 3/3 一致）。
教訓: 並走が活発な時間帯は結論前に全ファイルを再 fetch する。

## X1 再実行（現行 script・fetch copy・scratch 出力）

- run1: generated 2026-12-16T18:37:31.044Z・totalMs 2771・allPass=true checks=11
  sha256 090f04325e7aad7ad2992a823515a8870a9e783db0702b8894e4d0bc0580a3f4
- run2: generated 2026-12-16T18:37:34.327Z・totalMs 2836
  sha256 f63fd58f95d4178286ac5819609dec0a1eaf7f24bad127ff546a0d19cd04c427
- run3: generated 2026-12-16T18:37:37.475Z・totalMs 2716
  sha256 28a33ab87139c107e1edb668a5009629ec7af0293488a01772b4ebc71138e8f2
- 現行出版 log.json（generated 18:29:21.217Z・blob e8033024）と 3 回とも内容一致
  （差分は meta.generated・totalMs・各チェック ms のみ）。

## XR（独立 Python）3 回 byte-identical

- sha256 b463983089b890e7ca82fb1a62203f3f30b522a37dca2f5bf95c640eea85f302（3 回同一）
