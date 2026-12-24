"""Share of commits that credit an AI, by month: python3 ai-commits.py <since YYYY-MM-DD> <until YYYY-MM-DD> <repo> [<repo> ...]

Counts each repo's default branch as last fetched, without merges or bots; a commit in two repos counts once.
A commit with no credit is not proof of handwritten code, so say "signed with AI", never "written by hand".
"""
import collections, re, subprocess, sys

if len(sys.argv) < 4: sys.exit(__doc__)
AI = re.compile(r"(co-authored-by|assisted-by):[^\n]*(claude|anthropic|cursor|copilot|codex|openai|gemini|devin)|generated with \[?claude|claude-session:", re.I)
AUTHOR = re.compile(r"copilot|^claude|codex|noreply@anthropic|cursoragent", re.I)
BOT = re.compile(r"dependabot|renovate|github-actions|\[bot\]", re.I)
since, until, *repos = sys.argv[1:]
git = lambda r, *a: subprocess.run(["git", "-C", r, *a], capture_output=True, text=True, errors="replace")
seen = {}
for r in repos:
    ref = git(r, "symbolic-ref", "-q", "refs/remotes/origin/HEAD").stdout.strip() or "HEAD"
    p = git(r, "log", ref, "--no-merges", "--date=short", "--format=%x01%H%x02%ad%x02%an %ae%x02%B")
    if p.returncode: print("skipped", r, p.stderr.strip()[:80]); continue
    for c in p.stdout.split("\x01")[1:]:
        h, d, who, body = c.split("\x02", 3); ai = AI.search(body) or AUTHOR.search(who)
        if since <= d <= until and (ai or not BOT.search(who)): seen[h] = (d[:7], bool(ai))
n = collections.Counter(m for m, _ in seen.values()); a = collections.Counter(m for m, x in seen.values() if x)
for m in sorted(n): print(m, f"{a[m]}/{n[m]}", f"{a[m] / n[m]:.0%}")
if seen: print("total", f"{sum(a.values())}/{len(seen)}", f"{sum(a.values()) / len(seen):.0%}", f"in {len(repos)} repos")
