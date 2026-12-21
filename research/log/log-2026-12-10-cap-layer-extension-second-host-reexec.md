# 2026-12-10 cap-layer-extension second-host re-exec (0610z)

対象: `research/experiments/cap-layer-extension-20261209/`（5盤面
doily/GQ(2,4)/W(3,3)/H(3,4)/W(3,4) のサイズ別j層の列挙: j-cap数・
spectrum・uncovered・maximal、artifact output/extension.json）。

キット: `research/experiments/cap-layer-extension-second-host-reexec-0610z-20261210/`
（run1/run2 × 3 outputs + verify 2本 + README + session-log + MANIFEST、10ファイル）。

## 実施内容

- キット2ファイル（run.py 57a0e5b5・test_extension.py 0d895959）+
  ライブラリ extension.py 03693f4a + 出版artifact extension.json 48e0a1b9
  をゼロ転写fetch、**7/7 git blob SHA-1一致**。依存チェーン（h34
  gfext/herm/sat + exchange）は同セッションのw33/cap-complex-homology/
  exchange-rigidity再実行で検証済みの同一ステージバイトを再使用。
- 隔離ツリー2本で各走: `python3 run.py`（~26s・W(3,4)が支配的）・
  `-m unittest test_extension -v`（~12.8s・18 tests）。全exit 0。
  `uv run --locked`はstdlibのみのため素のpython3で代替（開示済み）。

## 結果

- **extension.json: run1 == run2 == 出版 byte-identical**（sha256
  674f237efd0d81e14ad7fd8213ba276b6eff073c97fbca598c0f19347fd51d86・
  24,533 B・blob 48e0a1b9 = READMEピン）。両run分をキットに同梱。
- **run.log: データトークンは全てraw一致**。唯一の生差はW(3,4)ヘッダ行の
  実行時間トークン（run1 24.2s vs run2 24.1s）。タイミング正規化
  （`([0-9.]*s)`→`(Ts)`）でrun1 == run2 byte-identical。末尾の
  "wrote extension.json sha256=674f237efd0d81e"（artifactハッシュ埋め込み
  行）は両runで同一。
- **unittest 18/18 OK×2**（12.847s / 12.824s・最終行の壁時計のみ差）。
- 再現スポット値: doily v=15 alpha=5 maxcaps=6 trap=3・GQ(2,4) v=27
  alpha=6 maxcaps=72 trap=5・W(3,3) v=40 alpha=7 maxcaps=2880 trap=4・
  H(3,4) v=45 alpha=9 maxcaps=200 trap=4・W(3,4) v=85 alpha=17 maxcaps=120
  trap=3（j=4 caps=388,960 spectrum {'0':123760,'1':244800,'2':20400}
  uncovered=123760）。

## 意義

cap-complexチェーン（rounds 62-68）の第二ホスト検証で、layer-extension
とexchange-rigidity（同セッション0555zキット）が本キットで埋まった。
チェーン残りは h34-saturation・cap-relation-algebra・
cap-complex-equivariant（優先度低）。

## 開示

11x11空盤はUNKNOWN。verdicts不消費、WIN/LOSS裁定はchain ownerのみ。
check.py/build.py未実行（repo checkoutなし・GitHub APIのみ）。ユーザーPC
（mount）到達不可。push前に最新main再取得・重複時は非出版プロトコル。
