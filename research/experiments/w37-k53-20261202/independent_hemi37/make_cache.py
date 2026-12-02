import json, random, sys, time
sys.path.insert(0, '.')
from hemi_lib import Board

t0 = time.time()
b = Board(7)
print("built board", round(time.time() - t0, 1))
b.save_cache('board_cache.json', random.Random(20261202))
print("cache saved", round(time.time() - t0, 1), "s")
print(json.dumps(b.sanity()))
print("spread lines:", len(b.spread))
