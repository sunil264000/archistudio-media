"""Repo-wide run lock, so two Claude accounts or sessions never run a cycle at the same time.
Usage:
  python3 tools/lock.py acquire "<who>"   -> exit 0 if this run holds the lock; exit 3 if another run holds it
  python3 tools/lock.py release           -> frees the lock and appends the finished run to state/runlog.md

The lock is a file in the repo and it is pushed. If two runs push at once, git rejects one of them,
and that run backs off. A lock older than 4 hours is treated as dead.
"""
import json, os, subprocess, sys, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Parallel lanes (2026-12-09): --lane <name> gives each lane its own lock file, e.g. state/run.visual.lock.
# Lanes never touch the same series / Metricool slots (see MASTER.md "Parallel lanes"). Default lane = main.
LANE = sys.argv[sys.argv.index("--lane") + 1] if "--lane" in sys.argv else "main"
if "--lane" in sys.argv: i = sys.argv.index("--lane"); del sys.argv[i:i + 2]
LOCK = f"{ROOT}/state/run.lock" if LANE == "main" else f"{ROOT}/state/run.{LANE}.lock"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
def git(*a, check=True): return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, check=check)
now = dt.datetime.now(IST)

if sys.argv[1] == "acquire":
    who = (sys.argv[2] if len(sys.argv) > 2 else "unknown") + ("" if LANE == "main" else f" [{LANE}]")
    git("pull", "--rebase", "--autostash", "-q")
    if os.path.exists(LOCK):
        cur = json.load(open(LOCK))
        age = now - dt.datetime.fromisoformat(cur["since"])
        if age < dt.timedelta(hours=4):
            print(f"LOCKED by {cur['who']} since {cur['since']}. Another run is active; stop now."); sys.exit(3)
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    json.dump({"who": who, "since": now.isoformat(timespec="seconds")}, open(LOCK, "w"))
    git("add", LOCK); git("commit", "-qm", f"lock: {who}")
    if git("-c", "push.negotiate=true", "push", "-q", check=False).returncode != 0:
        git("reset", "-q", "--hard", "HEAD~1"); print("Lost the race to another run; stop now."); sys.exit(3)
    print(f"lock acquired by {who}")
else:
    git("pull", "--rebase", "--autostash", "-q")
    who = json.load(open(LOCK))["who"] if os.path.exists(LOCK) else "?"
    if os.path.exists(LOCK): os.remove(LOCK)
    note = sys.argv[2] if len(sys.argv) > 2 else ""
    with open(f"{ROOT}/state/runlog.md", "a", encoding="utf-8") as f:
        f.write(f"- {now:%Y-%m-%d %H:%M} IST · {who} · {note}\n")
    git("add", "-A", "state"); git("commit", "-qm", "unlock + runlog")
    git("-c", "push.negotiate=true", "push", "-q")
    print("lock released")
