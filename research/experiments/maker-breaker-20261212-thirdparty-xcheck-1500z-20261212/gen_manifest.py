#!/usr/bin/env python3
# gen_manifest.py — sha256 manifest of every kit file (explicit list, so
# stray working files like __pycache__ can never slip in).
import hashlib, os

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [
    'README.md', 'MANIFEST',
    'indep_mb_check.py', 'quads_sha_check.py', 'safe_census.py',
    'small_cells.py', 'big_cells.py', 'subgame_5x4_1.py',
    'readme_consistency.py', 'fill_bound_check.py',
    'test_brute_rerun.txt', 'indep_mb_run.txt', 'quads_sha_run.txt',
    'safe_census_run.txt', 'small_cells_run.txt', 'big_cells_run.txt',
    'subgame_run.txt', 'readme_consistency_run.txt', 'fill_bound_run.txt',
    'indep_mb_check.json', 'subgame_5x4_1.json',
    'brute.py', 'test_brute.py', 'run_all.py', 'results.json',
    'published_README.md',
]

def main():
    lines = []
    for f in FILES:
        if f == 'MANIFEST':
            continue  # self-entry impossible; manifest lists all other files
        p = os.path.join(HERE, f)
        h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        lines.append(f'{h}  {f}  {os.path.getsize(p)}')
    body = '\n'.join(lines) + '\n'
    open(os.path.join(HERE, 'MANIFEST'), 'w').write(body)
    print(body)

if __name__ == '__main__':
    main()
