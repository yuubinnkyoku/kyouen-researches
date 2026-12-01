"""Summarise a w37k53 batch log into sweep_summary.txt / json."""
import json
import re
import sys


def main(path, out):
    rows = []
    done = None
    for ln in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'ORBIT (\d+) E ([\d ]+) status=(\w+) nodes=(\d+) wall_ms=(\d+) tid=(\d+)', ln)
        if m:
            rows.append(dict(orbit=int(m.group(1)),
                             E=[int(x) for x in m.group(2).split()],
                             status=m.group(3),
                             nodes=int(m.group(4)),
                             wall_ms=int(m.group(5)),
                             tid=int(m.group(6))))
        if ln.startswith('DONE'):
            done = ln.strip()
    by = {}
    for r in rows:
        by[r['status']] = by.get(r['status'], 0) + 1
    tot = sum(r['nodes'] for r in rows)
    wal = sum(r['wall_ms'] for r in rows)
    lines = []
    lines.append("orbits reported: %d / 86" % len(rows))
    lines.append("status counts  : %s" % by)
    lines.append("total nodes    : %d" % tot)
    lines.append("total core-sec : %.1f" % (wal / 1000.0))
    if rows:
        lines.append("nodes/min..max : %d .. %d" % (min(r['nodes'] for r in rows), max(r['nodes'] for r in rows)))
        ns = sorted(r['nodes'] // 1000000 for r in rows)
        lines.append("nodes/Msorted  : %s" % ns)
        lines.append("wall_ms/min..max: %d .. %d" % (min(r['wall_ms'] for r in rows), max(r['wall_ms'] for r in rows)))
        agg = tot / max(1e-9, wal / 1000.0)
        lines.append("aggregate node rate: %.0f nodes/s (all threads)" % agg)
    if done:
        lines.append(done)
    txt = "\n".join(lines) + "\n"
    open(out, 'w', encoding='utf-8').write(txt)
    json.dump(dict(rows=rows, summary=lines), open(out.replace('.txt', '.json'), 'w'), indent=1)
    print(txt)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'sweep_summary.txt')
