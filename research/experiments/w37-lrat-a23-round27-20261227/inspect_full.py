from pathlib import Path
import collections, json
p=Path("full/results.tsv"); lines=p.read_text(errors="replace").splitlines(); hdr=lines[0].split("\t"); rows=[dict(zip(hdr,l.split("\t"))) for l in lines[1:]]
print("results data rows",len(rows)); print("status",dict(collections.Counter(r.get("status") for r in rows))); print("modes",dict(collections.Counter(r.get("proof_mode") for r in rows)))
good=[int(r["idx"]) for r in rows if r.get("status")=="UNSAT_VERIFIED"]; gs=set(good); print("good",len(good),"distinct",len(gs),"min/max",min(good),max(good)); missing=[i for i in range(16807) if i not in gs]; print("missing",len(missing),"first",missing[:30],"last",missing[-5:])
# contiguous missing ranges
ranges=[]; st=pr=missing[0]
for i in missing[1:]:
    if i!=pr+1: ranges.append((st,pr)); st=i
    pr=i
ranges.append((st,pr)); print("missing ranges",ranges)
pf=list(Path("full/proofs").glob("*")); print("proof files",len(pf),"bytes",sum(x.stat().st_size for x in pf),"MiB",round(sum(x.stat().st_size for x in pf)/1048576,2))
print("alerts",dict(collections.Counter(x.name.split("_idx")[0] for x in Path("full").glob("ALERT*"))))
print("tmp entries",[x.name for x in Path("full/tmp").glob("*")][:20] if Path("full/tmp").exists() else "no tmp dir")
log=Path("full/run.log").read_text(errors="replace").splitlines(); print("log lines",len(log))
# print lines around first ALERT excluding repetitive FUTURE EXCEPTION tail
for i,l in enumerate(log):
    if "ALERT" in l:
        print("first ALERT at log line",i, l[:300]); print("context:"); print("\n".join(x[:250] for x in log[max(0,i-4):i+3])); break
# last non-alert progress
prog=[l for l in log if l.startswith("PROGRESS")]; print("last progress",prog[-3:])
# first exception json contents
ex=sorted(Path("full").glob("ALERT_EXCEPTION*")); print("exception alert count",len(ex));
if ex:
    print("first exception alert",ex[0].name,ex[0].read_text()[:500])
