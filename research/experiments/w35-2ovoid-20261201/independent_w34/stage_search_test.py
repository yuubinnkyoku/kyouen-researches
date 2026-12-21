import time, sys
sys.path.insert(0, ".")
import w34lib as W

bd = W.build_board()

def run(m, cap, fix=None):
    t = time.time()
    res = W.constant_sets(m, bd, cap=cap, fix_point=fix)
    ex = res["examples"][0] if res["examples"] else None
    h = W.intersection_histogram(ex, bd) if ex is not None else None
    ok = W.is_constant(ex, m, bd) if ex is not None else None
    print("m=%d fix=%s count=%d complete=%s nodes=%d sec=%.2f exsize=%s hist=%s const=%s" % (
        m, fix, res["count"], res["complete"], res["nodes"], res["seconds"],
        len(ex) if ex is not None else None, h, ok), flush=True)

run(0, 5)
run(5, 5)
run(1, 5)
run(2, 60)
run(4, 60)
run(3, 120)
run(1, 5, fix=0)
run(2, 60, fix=0)
