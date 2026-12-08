# START HERE: using this system from any Claude account

This GitHub repo is the system's **brain**. It holds the code, the rules (MASTER.md), the tracker, the run log and the lock. Every Claude account and every chat reads from it and writes back to it, so nothing needs explaining twice.

## Paste this one line into a new chat on any account

> Read github.com/sunil264000/archistudio-media START_HERE.md and MASTER.md, then continue the ArchiStudio autopilot from where the tracker and state/runlog.md left off.

If the `archistudio-autopilot` skill is installed on that account, a plain "ArchiStudio cycle chalao" is enough.

## One-time setup per new account (about 5 minutes, logins by Sunill)

1. Connect these connectors and log in to the same Instagram/YouTube-linked accounts:
   - GitHub (with the Claude GitHub App given access to `sunil264000/archistudio-media`)
   - ElevenLabs
   - Metricool
   - Buffer
2. Set each of those connectors' tool permissions to **Always allow**, so scheduled runs never wait for approval.
3. Settings → Capabilities → network: **All domains**.
4. Upload the `archistudio-autopilot` skill (optional, but it makes chats shorter).

## How accounts coordinate

- **Only one account keeps the daily scheduled task.** If that account runs out of usage, delete the task there and create it on another account. The prompt is in MASTER.md section 7.
- **Every run takes the repo lock first** with `python3 tools/lock.py acquire "<account/chat>"` and releases it at the end with `python3 tools/lock.py release "<one-line summary>"`. If another run holds the lock, the new run stops, so two accounts never post the same reel twice.
- **Before scheduling anything**, the run checks Metricool and Buffer for a post with the same video URL. If one already exists, it marks the tracker row `scheduled` and skips it.
- **Shared memory between accounts:**
  - `content/tracker.csv`: every reel and its status
  - `state/runlog.md`: one line per run (who, when, what)
  - `MASTER.md`: the rules
  - Change the rules only by editing MASTER.md and pushing.

## ElevenLabs on another account

ElevenLabs credits belong to the ElevenLabs account, not the Claude account. If a different Claude account connects the same ElevenLabs login, the voice (`xoIa9hP75TiOUbNcYvrL`) and the credits carry over. If a different ElevenLabs login is used, pick a similar Hindi male narrator voice once and update the voice_id in MASTER.md.
