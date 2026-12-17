# MANIFEST-sha256 — circle-65-canon-slice-whale-1840z-20261217

第3回進捗push時点のsnapshot:

| file | bytes | sha256 |
|---|---|---|
| README.md | 8,143 | 85d5e7f1e422b694644c26437b364d12b197e18273ae8c12db2e191bdc671bb5 |
| scripts/grind_driver.sh | 488 | da1162237fc3762de9c61a9139fc84f39a316bf806463268cad3adb5b1f2a417 |
| scripts/progress65.js | 2,153 | 91eb7dd7964eee4826e23fe67965e299bf50af533b096a725b88bcd2a7d1dda5 |
| output/whale-269412.jsonl | 194,704 | 648c6cdeab9494875b239315dec8c908007317cd1319d45bdc316b8337fe74b9 |
| output/whale-269414.jsonl | 184,719 | 665236d0dffde3806d4881ed02195820b67a78d276095ea2800dd9b3006334d8 |
| output/progress-269412.json | 310 | a16c85da5ea85f90d60e66cb90273f932f2b21c6b8054df9f26c26c332e89985 |
| output/progress-269414.json | 310 | 719cd4918f3e92025fcc378be12b0ce6d0cdd5f425fa6cba2239ef5dc77d92e5 |

備考: scripts 2件は1720z kitの公刊blobとverbatim（byte-exact）。output/whale-*.jsonl は
resume起動から第3回snapshot時点の生record（1720z出版分を含む累積・resume証書）。
progress-*.json は第3回snapshot時点のprogress65出力（第1回分はcommit eff21129・
第2回分はcommit 562f0e39のMANIFEST参照）。第2回READMEラベルの19:20Zはsandbox時計
（GitHub commit時刻は19:04:05Z）。
