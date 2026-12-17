import search_f3_v2, time
t0 = time.time()
out = search_f3_v2.main(samples=20000, seed=4242, max_f81=2)
print({k: v for k, v in out.items() if k != "hits"})
for k, v in out["hits"].items():
    print("HIT", k, v[0]["counts"])
print("%.0fs" % (time.time()-t0))
