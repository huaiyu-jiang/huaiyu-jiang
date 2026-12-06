"""Rebuild assets/upstream-{dark,light}.svg from your PRs in other people's repos.

States: MERGED, APPROVED (open, latest reviews include an approval and no
changes requested), WORKING (any other open PR). Closed-unmerged PRs are skipped
unless they belong to a group in upstream.json whose stack was merged.
Descriptions, metrics and grouping come from upstream.json; anything not listed
there uses the PR title.

Usage: GITHUB_TOKEN=... python scripts/upstream.py [--fixture prs.json]
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cards  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.github.com"


def get(path):
    req = urllib.request.Request(API + path, headers={"Accept": "application/vnd.github+json",
                                                      "User-Agent": "profile-upstream-card"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def approved(repo, num):
    try:
        return _approved(repo, num)
    except Exception as e:  # reviews unreadable: treat as not approved
        print(f"warn: reviews for {repo}#{num}: {e}", file=sys.stderr)
        return False


def _approved(repo, num):
    latest = {}
    page = 1
    while True:
        revs = get(f"/repos/{repo}/pulls/{num}/reviews?per_page=100&page={page}")
        for r in revs:
            if r["state"] in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
                latest[r["user"]["login"]] = r["state"]
        if len(revs) < 100:
            break
        page += 1
    states = set(latest.values())
    return "APPROVED" in states and "CHANGES_REQUESTED" not in states


def fetch(author):
    """Return {"owner/repo#n": {state, title, date}}."""
    q = urllib.parse.quote(f"type:pr author:{author} -user:{author}")
    out, page = {}, 1
    while True:
        res = get(f"/search/issues?q={q}&per_page=100&page={page}")
        for it in res["items"]:
            repo = it["repository_url"].split("/repos/", 1)[1]
            merged_at = (it.get("pull_request") or {}).get("merged_at")
            if merged_at:
                state, date = "MERGED", merged_at
            elif it["state"] == "open":
                state = "APPROVED" if approved(repo, it["number"]) else "WORKING"
                date = it["updated_at"]
            else:
                state, date = "CLOSED", it["closed_at"]  # only used inside groups
            out[f"{repo}#{it['number']}"] = {"state": state, "title": it["title"], "date": date}
        if len(res["items"]) < 100:
            break
        page += 1
    return out


def clean(title):
    """Drop leading [Tag] markers: '[Perf] [NVIDIA] x: y' -> 'x: y'."""
    return re.sub(r"^(\s*\[[^\]]*\])+\s*", "", title)


def short(t, n):
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def build(prs, cfg):
    """Return (rows, counts, hidden). Rows: MERGED, then APPROVED, then WORKING, newest first.
    Merged and approved rows are always shown; working rows fill up to max_rows."""
    rows, used, counts = [], set(), {}
    for g in cfg.get("groups", []):
        members = [prs[k] for k in g["prs"] if k in prs]
        if not members:
            continue
        used.update(g["prs"])
        sts = {m["state"] for m in members}
        # A stack that landed through one of its PRs counts as merged as a whole.
        st = "MERGED" if "MERGED" in sts else ("WORKING" if "WORKING" in sts else "APPROVED")
        if st != "MERGED":
            members = [m for m in members if m["state"] != "CLOSED"]
            if not members:
                continue
        counts[st] = counts.get(st, 0) + len(members)
        rows.append((st, g["label"], g.get("desc") or clean(members[0]["title"]), g.get("metric", ""),
                     max(m["date"] for m in members), True))
    ov = cfg.get("overrides", {})
    skip_tags = {t.lower() for t in cfg.get("exclude_tags", [])}
    for key, pr in prs.items():
        tags = {t.lower() for t in re.findall(r"\[([^\]]*)\]", pr["title"].split(":")[0])}
        if tags & skip_tags:
            if pr["state"] != "CLOSED":  # still counted in the header pill, just not listed
                counts[pr["state"]] = counts.get(pr["state"], 0) + 1
            continue
        if key in used or key in cfg.get("exclude", []) or pr["state"] == "CLOSED":
            continue
        counts[pr["state"]] = counts.get(pr["state"], 0) + 1
        o = ov.get(key, {})
        repo, num = key.split("#")
        label = o.get("label") or (key if len(key) <= 28 else f"{repo.split('/')[1]}#{num}")
        metric = o.get("metric") or (pr["date"][:10] if pr["state"] == "MERGED" else
                                     "approved" if pr["state"] == "APPROVED" else "in review")
        rows.append((pr["state"], label, o.get("desc") or clean(pr["title"]), metric, pr["date"], o.get("pin", False)))
    order = {"MERGED": 0, "APPROVED": 1, "WORKING": 2}
    rows.sort(key=lambda r: r[4], reverse=True)
    rows.sort(key=lambda r: order[r[0]])
    fixed = [r for r in rows if r[0] != "WORKING" or r[5]]
    working = [r for r in rows if r[0] == "WORKING" and not r[5]]
    room = max(cfg.get("max_rows", 8) - len(fixed), 0)
    shown = fixed + working[:room]
    hidden = len(working) - min(room, len(working))
    return [(s, short(l, 30), short(d, 52), short(m, 22)) for s, l, d, m, *_ in shown], counts, hidden


def main():
    with open(os.path.join(ROOT, "upstream.json")) as f:
        cfg = json.load(f)
    if "--fixture" in sys.argv:
        with open(sys.argv[sys.argv.index("--fixture") + 1]) as f:
            prs = json.load(f)
    else:
        prs = fetch(cfg["author"])
    rows, counts, hidden = build(prs, cfg)
    cards.write("upstream", lambda c: cards.upstream(c, rows, counts, cfg["author"], hidden))
    for r in rows:
        print(*r, sep=" | ")
    print(counts)


if __name__ == "__main__":
    main()
