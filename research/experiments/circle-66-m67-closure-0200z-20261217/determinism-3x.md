# Determinism record (3x / 4x byte-identical runs)

All runs executed in the 0200z long-lane session (2026-12-17), Node.js v22 sandbox, single-threaded, no randomness sources in the engine (fixed iteration order, sorted keys, no Date/Math.random in output paths).

| Artifact | Runs | Unique SHA-256 | Verdict |
| --- | --- | --- | --- |
| `output/run67on66.jsonl` (m=67 on board 66 closure run, 71 cases) | 3 | `508ea77709e3f12ae18c0e96d6ed91421348d1837174ed0c0e58fa692a23956a` | byte-identical |
| `output/vantage-1/2/3.json` (Python independent vantage, full) | 3 | `83b66d71adc1ac241318c47d36d12143b2d2bf73134d74e7217bc0c6c32ba5fe` | byte-identical |
| `census66on66` full table (m=66 on board 66 census, 146T enumeration, pre-compact JSON) | 4 | `356a2e91d2ed2be39367c69e5bd50329d1ed63648c3d0066a7ca0cf12ae764a6` | byte-identical |
| `census66on66-compact.jsonl` (compact projection of the same table; published as 4 line-boundary parts, joined sha256 below) | 4 | `d706cfec5dfcebab7e0522c76c72d7145dc6dc0ce400602105666f78453078af` | byte-identical |
| `output/mut66.json` (mutation battery on run67on66) | 3 | 1 unique | byte-identical |
| `output/census66.json` (campaign-66 census) | 3 | 1 unique | byte-identical |

Cross-language agreement: the Python vantage (`xr66_vantage.py`) recomputes the 71-case assignment structure, XR2 per-case enumeration counts, and the complement-side DFS closed/cyclic counts from scratch (Fraction-based incircle test, no x/y pruning) and reproduces `closed=49,656 / cyclic=0` and the `leaves == enumeration` identity (37,332,936) exactly, three times, byte-identical to itself and numerically identical to the Node engine outputs.
