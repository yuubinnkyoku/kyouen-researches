#!/usr/bin/env python3
"""Robust external subprocess guard for Windows.

Launches a solver command as a child, polls wall time and process-tree RSS,
and kills the whole process tree with `taskkill /F /T /PID` on timeout, RSS
cap (default 4096 MB), or controller interruption.  Solver-internal limits are
only a courtesy; this guard is the authoritative limit.
"""
from __future__ import annotations
import ctypes
import ctypes.wintypes as wt
import json
import os
import subprocess
import sys
import time
from pathlib import Path


class PROCESS_MEMORY_COUNTERS(ctypes.Structure):
    _fields_ = [
        ("cb", wt.DWORD),
        ("PageFaultCount", wt.DWORD),
        ("PeakWorkingSetSize", ctypes.c_size_t),
        ("WorkingSetSize", ctypes.c_size_t),
        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
        ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
        ("PagefileUsage", ctypes.c_size_t),
        ("PeakPagefileUsage", ctypes.c_size_t),
    ]


def rss_tree_mb(root_pid):
    """Working set of root and descendants (via Win32 Toolhelp snapshot)."""
    try:
        k32 = ctypes.windll.kernel32
        psapi = ctypes.windll.psapi
        TH32CS_SNAPPROCESS = 0x2

        class PROCESSENTRY32W(ctypes.Structure):
            _fields_ = [
                ("dwSize", wt.DWORD),
                ("cntUsage", wt.DWORD),
                ("th32ProcessID", wt.DWORD),
                ("th32DefaultHeapID", ctypes.POINTER(ctypes.c_size_t)),
                ("th32ModuleID", wt.DWORD),
                ("cntThreads", wt.DWORD),
                ("th32ParentProcessID", wt.DWORD),
                ("pcPriClassBase", ctypes.c_long),
                ("dwFlags", wt.DWORD),
                ("szExeFile", wt.WCHAR * 260),
            ]

        snap = k32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
        if snap == ctypes.c_void_p(-1).value:
            return None
        parent = {}
        try:
            e = PROCESSENTRY32W()
            e.dwSize = ctypes.sizeof(PROCESSENTRY32W)
            ok = k32.Process32FirstW(snap, ctypes.byref(e))
            while ok:
                parent[int(e.th32ProcessID)] = int(e.th32ParentProcessID)
                ok = k32.Process32NextW(snap, ctypes.byref(e))
        finally:
            k32.CloseHandle(snap)
        pids = {root_pid}
        changed = True
        while changed:
            changed = False
            for pid, ppid in parent.items():
                if ppid in pids and pid not in pids:
                    pids.add(pid)
                    changed = True
        total = 0
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        for pid in pids:
            h = k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
            if not h:
                continue
            try:
                c = PROCESS_MEMORY_COUNTERS()
                c.cb = ctypes.sizeof(PROCESS_MEMORY_COUNTERS)
                if psapi.GetProcessMemoryInfo(h, ctypes.byref(c), c.cb):
                    total += int(c.WorkingSetSize)
            finally:
                k32.CloseHandle(h)
        return total / (1024 * 1024)
    except Exception:
        return None


def kill_tree(pid):
    try:
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=15,
            check=False,
        )
    except Exception:
        try:
            os.kill(pid, 9)
        except Exception:
            pass


def run_guarded(cmd, cwd, timeout, rss_cap_mb=4096, out_prefix=None, env=None, poll_s=0.2):
    """Run cmd with external wall and RSS caps. Returns metadata dict."""
    if out_prefix is None:
        out_prefix = Path(cwd) / "guarded_last"
    out_prefix = Path(out_prefix)
    out_prefix.parent.mkdir(parents=True, exist_ok=True)
    stdout_path = str(out_prefix) + ".stdout"
    stderr_path = str(out_prefix) + ".stderr"
    t0 = time.time()
    with open(stdout_path, "wb") as fo, open(stderr_path, "wb") as fe:
        p = subprocess.Popen(cmd, cwd=str(cwd), stdout=fo, stderr=fe, env=env)
        peak = 0.0
        reason = "exit"
        killed = False
        try:
            while True:
                rc = p.poll()
                rss = rss_tree_mb(p.pid)
                if rss is not None:
                    peak = max(peak, rss)
                elapsed = time.time() - t0
                if rc is not None:
                    break
                if elapsed > timeout:
                    reason = "external_timeout"
                    killed = True
                    kill_tree(p.pid)
                    break
                if rss is not None and rss > rss_cap_mb:
                    reason = "rss_cap"
                    killed = True
                    kill_tree(p.pid)
                    break
                time.sleep(poll_s)
            try:
                rc = p.wait(timeout=12)
            except subprocess.TimeoutExpired:
                kill_tree(p.pid)
                try:
                    rc = p.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    rc = None
        except BaseException:
            kill_tree(p.pid)
            try:
                p.wait(timeout=5)
            except Exception:
                pass
            raise
    elapsed = time.time() - t0
    meta = dict(
        cmd=cmd,
        cwd=str(cwd),
        pid=p.pid,
        returncode=rc,
        elapsed_s=round(elapsed, 3),
        peak_rss_tree_mb=round(peak, 2),
        rss_cap_mb=rss_cap_mb,
        external_timeout_s=timeout,
        termination_reason=reason,
        externally_killed=killed,
        stdout_path=stdout_path,
        stderr_path=stderr_path,
        timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
    )
    Path(str(out_prefix) + ".guard.json").write_text(json.dumps(meta, indent=1) + "\n")
    return meta
