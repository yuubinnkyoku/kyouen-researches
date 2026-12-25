import os, subprocess, sys, time, json, pathlib

prompt = sys.argv[1]
prefix = sys.argv[2]
timeout = float(sys.argv[3]) if len(sys.argv) > 3 else 295.0
outpath = prefix + '.stdout.jsonl'
errpath = prefix + '.stderr.log'
metapath = prefix + '.meta.json'
model = 'opencode/muse-ember-1.1-free#max'
cmd = ['opencode', 'run', '--standalone', '--auto', '-m', model, '--format', 'json']
env = os.environ.copy()
env['NO_COLOR'] = '1'
env['PYTHONIOENCODING'] = 'utf-8'
t0 = time.time()
meta = {'cmd': cmd, 'prompt': prompt, 'model': model, 'timeout_s': timeout, 'start_epoch': t0}
with open(prompt, 'rb') as fin, open(outpath, 'wb') as fout, open(errpath, 'wb') as ferr:
    p = subprocess.Popen(cmd, stdin=fin, stdout=fout, stderr=ferr, env=env, cwd=os.getcwd())
    meta['pid'] = p.pid
    try:
        rc = p.wait(timeout=timeout)
        meta['timed_out'] = False
        meta['returncode'] = rc
    except subprocess.TimeoutExpired:
        meta['timed_out'] = True
        subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
        try:
            rc = p.wait(timeout=15)
        except Exception:
            rc = None
        meta['returncode_after_kill'] = rc
meta['elapsed_s'] = round(time.time() - t0, 2)
meta['stdout_bytes'] = pathlib.Path(outpath).stat().st_size
meta['stderr_bytes'] = pathlib.Path(errpath).stat().st_size
pathlib.Path(metapath).write_text(json.dumps(meta, indent=2), encoding='utf-8')
print(json.dumps(meta, indent=2))
