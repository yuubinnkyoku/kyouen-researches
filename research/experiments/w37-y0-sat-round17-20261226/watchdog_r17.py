"""Independent watchdog for run_portfolio.py + solve_one.py children.

Launched by run_portfolio.py as a detached grandchild.  It reads the
launcher's atomic active_pids.txt and:
  * exits normally once the launcher writes done.flag;
  * if the launcher process disappears without done.flag, terminates every
    listed active worker immediately;
  * if the launcher is still alive at deadline+backstop but has not finished
    (hung), terminates every listed active worker (external kill backstop).
Only PIDs written by our own launcher are ever touched.
"""
from __future__ import annotations
import argparse
import ctypes
import os
import sys
import time
from pathlib import Path

PROCESS_TERMINATE = 0x0001
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
SYNCHRONIZE = 0x00100000

k32 = ctypes.windll.kernel32


def parent_alive(pid: int) -> bool:
    h = k32.OpenProcess(SYNCHRONIZE | PROCESS_QUERY_LIMITED_INFORMATION, False, int(pid))
    if not h:
        return False
    try:
        # WAIT_TIMEOUT (258) means the process object is still signaled-alive.
        return k32.WaitForSingleObject(h, 0) == 258
    finally:
        k32.CloseHandle(h)


def terminate(pid: int) -> bool:
    h = k32.OpenProcess(PROCESS_TERMINATE | PROCESS_QUERY_LIMITED_INFORMATION, False, int(pid))
    if not h:
        return False
    try:
        ok = bool(k32.TerminateProcess(h, 1))
        return ok
    finally:
        k32.CloseHandle(h)


def read_active(path: Path):
    try:
        txt = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    out = []
    for line in txt.splitlines():
        parts = line.split()
        if parts and parts[0].isdigit():
            out.append((int(parts[0]), parts[1] if len(parts) > 1 else "?"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parent-pid", type=int, required=True)
    ap.add_argument("--active", required=True)
    ap.add_argument("--done", required=True)
    ap.add_argument("--deadline", type=float, required=True)
    ap.add_argument("--backstop", type=float, default=12.0)
    ap.add_argument("--log", required=True)
    args = ap.parse_args()
    active = Path(args.active)
    done = Path(args.done)
    logp = Path(args.log)
    backstop_t = args.deadline + args.backstop
    errors = 0

    def log(msg):
        with open(logp, "a", encoding="utf-8") as fh:
            fh.write(f"[{time.strftime('%Y-%m-%dT%H:%M:%S%z')} epoch={time.time():.2f}] {msg}\n")

    log(f"WATCHDOG start parent={args.parent_pid} deadline={args.deadline:.2f} backstop={backstop_t:.2f} active={active}")
    reason = None
    while True:
        if done.exists():
            reason = "DONE_FLAG_NORMAL"
            break
        now = time.time()
        if now >= backstop_t:
            reason = "BACKSTOP_DEADLINE_EXCEEDED"
            break
        try:
            alive = parent_alive(args.parent_pid)
        except Exception as e:  # pragma: no cover
            errors += 1
            alive = True
            if errors <= 3:
                log(f"parent_alive error {type(e).__name__}: {e}")
        if not alive:
            reason = "PARENT_GONE_WITHOUT_DONE_FLAG"
            break
        time.sleep(1.0)
    if reason == "DONE_FLAG_NORMAL":
        log("launcher wrote done.flag; watchdog exiting normally, no action")
        return 0
    victims = read_active(active)
    log(f"WATCHDOG ACTION reason={reason} victims={victims}")
    for pid, jid in victims:
        try:
            ok = terminate(pid)
        except Exception as e:  # pragma: no cover
            ok = False
            log(f"terminate {jid} pid={pid} error {type(e).__name__}: {e}")
        log(f"terminate {jid} pid={pid} ok={ok}")
    # Give the OS a moment; report survivors once.
    time.sleep(1.0)
    for pid, jid in victims:
        try:
            if parent_alive(pid):
                log(f"SURVIVOR {jid} pid={pid}")
        except Exception:
            pass
    log(f"WATCHDOG END reason={reason}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
