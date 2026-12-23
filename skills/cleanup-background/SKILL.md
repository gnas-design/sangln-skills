---
name: cleanup-background
description: Find and stop leftover background processes that make the Mac slow — dev servers (wrangler/workerd/esbuild, vite, next, node server), automation Chrome with --remote-debugging-port, sim/test scripts — that AI sessions started and forgot. Use when the user says the machine is slow/heavy ("máy nặng", "máy lag", "có gì chạy ngầm"), asks to kill background processes, or at the end of any task that started servers or browsers for testing.
---

# cleanup-background

Goal: stop what was started for testing and is no longer used, without touching the user's own apps or another session's active work.

## 1. Measure

```bash
uptime; sysctl vm.swapusage; sysctl -n hw.ncpu
ps -Ao pid,ppid,%cpu,rss,etime,command -r | head -20 | cut -c1-180
ps -Ao comm | sed 's#.*/##' | sort | uniq -c | sort -rn | head -15
```

## 2. Find candidates

```bash
ps -Ao pid,ppid,etime,command | grep -E '[w]rangler.*dev|[w]orkerd|[e]sbuild --service|[v]ite|[n]ext dev|[n]ode server/|[s]cripts/sim-|remote-debugging-port' | cut -c1-200
```

For each one decide:
- **Orphaned** (ppid 1, or its `npm exec` launcher has ppid 1) → candidate.
- **Port not actually listening** (`lsof -nP -iTCP:<port> -sTCP:LISTEN` empty), or several copies on the same port → broken, kill.
- **Automation Chrome** (`--remote-debugging-port`, temp `--user-data-dir` such as `/var/folders/.../T/...`) with no client connected (`lsof -nP -iTCP:<port> -sTCP:ESTABLISHED` shows only Chrome) → kill.
- **Started seconds/minutes ago** by a session that is clearly still working → leave it, mention it.
- **Never kill**: the user's real Chrome (no `--remote-debugging-port`, no temp profile), Claude/Claude Code processes, system processes, apps (Zalo, Slack…).

## 3. Kill

Note: in zsh, `$VAR` with several PIDs is NOT word-split — use pkill patterns or `${=VAR}`. macOS `pgrep -P` needs a pattern (`pgrep -P <pid> .`).

```bash
pkill -f 'wrangler dev --port <PORT>'          # one server tree
pkill -f 'user-data-dir=/var/folders/.*/<prefix>'   # automation Chrome
kill <pid> ...; sleep 3; pkill -9 -f '<same pattern>'   # escalate if still alive
```

After killing wrangler, also clear leftovers: `pkill -f 'esbuild --service'` only if no live wrangler remains.

## 4. Verify and report

Re-run step 1. Report to the user in a short table: what was killed (count + type), what was kept and why, load and swap before → after. Point out anything heavy that belongs to the user (e.g. a Chrome tab) instead of killing it.
