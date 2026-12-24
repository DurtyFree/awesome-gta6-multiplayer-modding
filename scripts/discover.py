#!/usr/bin/env python3
"""Find GTA VI modding projects that the tracker does not know yet.

Sources (configured in data/discovery/sources.yml): GitHub repository search, other
repositories of tracked owners, forks of tracked repositories, repository links in the
READMEs of tracked projects, Forgejo / GitLab search, and catalogue pages.
Only metadata and README text are read; nothing is downloaded or executed.

  python scripts/discover.py [--since DATE] [--limit N] [--all] [--stats]
      print new candidates, best first. Tracked and rejected repositories are left out.
  python scripts/discover.py reject REASON host/owner/repo [...]
      remember a reviewed candidate so that later sweeps skip it (data/discovery/rejected.csv)

Ports, leaks and malware must never be linked from this repository, so those rejections
are stored as a hash instead of a name.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import yaml

import tracker

SOURCES = tracker.DATA / "discovery" / "sources.yml"
REJECTED = tracker.DATA / "discovery" / "rejected.csv"
REASONS = {
    "port": "PC port, compatibility layer, port launcher or a fork of one",
    "leak": "leaked builds, decompiled game code or game files",
    "malware": "malware bait or fake popularity",
    "cheat": "cheat or online-advantage menu",
    "mod": "individual mod, trainer or save editor without a plugin API",
    "resource": "script or resource for one platform, not a platform or framework",
    "fork": "fork or copy without its own development",
    "placeholder": "no code and no dated announcement",
    "offtopic": "not GTA VI modding",
}
HIDDEN_REASONS = {"port", "leak", "malware", "cheat"}
FIELDS = ("nameWithOwner description createdAt pushedAt stargazerCount forkCount isFork diskUsage "
          "primaryLanguage{name} parent{nameWithOwner}")
WORKERS = 8

REPO_LINK = re.compile(r"(github\.com|gitlab\.com|codeberg\.org|git\.[a-z0-9.-]+)/([\w.-]+)/([\w.-]+)", re.I)
NOT_OWNERS = {"user-attachments", "sponsors", "orgs", "topics", "features", "about", "apps", "marketplace",
              "api", "assets", "search", "login", "explore", "settings", "-"}
ABOUT_VI = re.compile(
    r"gta[\s_-]*(6|vi\b|vi[^a-z]|vim|six)|gtavi|grand theft auto (vi\b|6)|rage[\s_-]*9|rpf[\s_-]*9|scripthook[\s_-]*vi|"
    r"\bvice(m|mp|hook|rpf|asi|lan|link)|sixm|six\.?mp|\bvi[\s:_-]mp|vimp|alt:vi|leonida|\bvise\b|vodka|\blarp\b|"
    r"larpcity|kerosene|pengvin|fastermp|openvi|гта|侠盗", re.I)
USEFUL = re.compile(
    r"multiplayer|co-?op|\bmp\b|online|sync|server|roleplay|\brp\b|script|hook|native|sdk|framework|\basi\b|loader|"
    r"launcher|manager|plugin|\bmod|menu|rpf|archive|asset|tool|editor|explorer|viewer|extract|convert|importer|"
    r"blender|format|hash|dump|reverse|research|lua|c#|\.net|shader|admin|联机|模组|мульт|мод", re.I)
CORE = re.compile(  # what the list is about, as opposed to individual mods
    r"multi-?player|co-?op\b|dedicated server|\bmp\b|sync|script ?hook|mod(ding)? (loader|manager|framework|sdk|api|kit)|"
    r"framework|\bsdk\b|(asi|dll|plugin) loader|native ?(db|s|names?|hash)|rpf|archive|reverse|offsets|"
    r"(asset|map|model|texture) (editor|converter|importer|viewer|tool)|blender|联机|мультиплеер|кооп", re.I)
NOISE = re.compile(
    r"compatib\w+ layer|\bruntime\b|\bports\b|title runner|xbox series|apple silicon|macos|launcher|frame ?gen|"
    r"free download|crack|repack|torrent|\bapk\b|unlock|aimbot|\besp\b|cheat|money glitch|key ?gen|emulator|countdown|"
    r"fan ?(site|made)|landing page|clone|website|portfolio|tailwind|scrolltrigger|gsap|prediction|sentiment|"
    r"polymarket|android|\bport\b|recomp|trailer|wallpaper|discord bot|unreal|unity|godot|three\.?js|hero section|"
    r"news|radio|speedometer|save (editor|game)", re.I)


def key_of(host: str, path: str) -> str:
    return re.sub(r"\.git$", "", f"{host}/{path}".lower().rstrip("/."))


def hashed(key: str) -> str:
    return "sha256:" + hashlib.sha256(key.encode()).hexdigest()[:16]


def links_in(text: str) -> set[str]:
    return {key_of(h, f"{o}/{r}") for h, o, r in REPO_LINK.findall(text or "") if o.lower() not in NOT_OWNERS}


def load_rejected() -> dict[str, dict]:
    if not REJECTED.exists():
        return {}
    with REJECTED.open(encoding="utf-8", newline="") as fh:
        return {row["repo"]: row for row in csv.DictReader(fh)}


def cmd_reject(reason: str, repos: list[str]) -> int:
    if reason not in REASONS:
        raise SystemExit("reason must be one of:\n" + "\n".join(f"  {k:12} {v}" for k, v in REASONS.items()))
    bad = [r for r in repos if not re.fullmatch(r"(https?://)?([\w-]+(\.[\w-]+)+/)?[\w.-]+/[\w.-]+/?", r.strip())]
    if bad:
        raise SystemExit("expected owner/repo or host/owner/repo: " + ", ".join(bad))
    rows = load_rejected()
    for repo in repos:
        repo = re.sub(r"^https?://", "", repo.strip().lower())
        key = key_of(*repo.split("/", 1)) if "." in repo.split("/")[0] and repo.count("/") >= 2 else key_of("github.com", repo)
        rows.pop(key, None)
        rows.pop(hashed(key), None)
        name = hashed(key) if reason in HIDDEN_REASONS else key
        rows[name] = {"repo": name, "reason": reason, "date": tracker.utc_today().isoformat()}
    with REJECTED.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["repo", "reason", "date"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows[k] for k in sorted(rows))
    print(f"{len(repos)} recorded, {len(rows)} rejected in total")
    return 0


def get(url: str, headers: dict | None = None, body: bytes | None = None, tries: int = 3):
    """Response text, or None after the last failed try (reported on stderr)."""
    error = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, body, {"User-Agent": tracker.USER_AGENT, **(headers or {})})
            with urllib.request.urlopen(req, timeout=45) as resp:
                return resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            error = exc
            if exc.code not in (429, 500, 502, 503, 504):
                break
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            error = exc
        time.sleep(2 * (attempt + 1))
    print(f"warning: {urllib.parse.urlsplit(url).netloc}: {error}", file=sys.stderr)
    return None


def get_json(url: str, default, **kwargs):
    """Decoded JSON, or `default` when the request fails or answers with something else (bot checks)."""
    text = get(url, **kwargs)
    try:
        data = json.loads(text) if text else default
    except ValueError:
        print(f"warning: {urllib.parse.urlsplit(url).netloc}: no JSON in the response", file=sys.stderr)
        return default
    return data if isinstance(data, type(default)) else default


def graphql(token: str, parts: list[str]) -> dict:
    query = "{" + " ".join(f"a{i}:{p}" for i, p in enumerate(parts)) + "}"
    return get_json("https://api.github.com/graphql", {}, headers={"Authorization": f"Bearer {token}"},
                    body=json.dumps({"query": query}).encode()).get("data") or {}


def chunks(items: list, size: int) -> list[list]:
    return [items[i:i + size] for i in range(0, len(items), size)]


class Candidates:
    def __init__(self) -> None:
        self.repos: dict[str, dict] = {}
        self.hits: Counter = Counter()

    def add(self, key: str, source: str, **facts) -> None:
        repo = self.repos.setdefault(key, {"key": key, "sources": set()})
        repo["sources"].add(source)
        repo.update({k: v for k, v in facts.items() if v is not None})
        self.hits[source] += 1

    def add_github(self, node: dict | None, source: str) -> None:
        if node:
            self.add(key_of("github.com", node["nameWithOwner"]), source, desc=node["description"] or "",
                     created=node["createdAt"][:10], pushed=(node["pushedAt"] or "")[:10], stars=node["stargazerCount"],
                     forks=node["forkCount"], fork_of=(node["parent"] or {}).get("nameWithOwner") or ("?" if node["isFork"] else None),
                     empty=not node["diskUsage"], lang=(node["primaryLanguage"] or {}).get("name"))


def collect(cfg: dict, projects: list[dict], token: str, since: str) -> Candidates:
    found = Candidates()
    q = json.dumps

    def search(part, sort):
        data = graphql(token, [f'search(type:REPOSITORY,first:40,query:{q(f"{t} fork:true created:>={since} sort:{sort}")})'
                               f"{{nodes{{...on Repository{{{FIELDS}}}}}}}" for t in part])
        return [(n, f"q:{t}") for i, t in enumerate(part) for n in (data.get(f"a{i}") or {}).get("nodes") or []]

    def owners(part):
        data = graphql(token, [f"repositoryOwner(login:{q(o)}){{repositories(first:30,orderBy:{{field:UPDATED_AT,direction:DESC}})"
                               f"{{nodes{{{FIELDS}}}}}}}" for o in part])
        return [(n, f"owner:{o}") for i, o in enumerate(part)
                for n in ((data.get(f"a{i}") or {}).get("repositories") or {}).get("nodes") or []]

    def forks_and_readmes(part):
        data = graphql(token, [f"repository(owner:{q(s.split('/')[0])},name:{q(s.split('/')[1])}){{forks(first:20,"
                               f"orderBy:{{field:STARGAZERS,direction:DESC}}){{nodes{{{FIELDS}}}}}"
                               f'object(expression:"HEAD:README.md"){{...on Blob{{text}}}}}}' for s in part])
        out = []
        for i, slug in enumerate(part):
            repo = data.get(f"a{i}") or {}
            out += [(n, f"fork:{slug}") for n in (repo.get("forks") or {}).get("nodes") or []]
            out += [(k, f"readme:{slug}") for k in links_in((repo.get("object") or {}).get("text"))]
        return out

    def forgejo(host):  # one request at a time per host
        out = []
        for term in cfg["forgejo_queries"]:
            data = get_json(f"https://{host}/api/v1/repos/search?limit=50&sort=updated&order=desc&q={urllib.parse.quote(term)}", {}, tries=1)
            if "data" not in data:
                break
            out += [({"key": key_of(host, r["full_name"]), "desc": r["description"], "created": r["created_at"][:10],
                      "pushed": r["updated_at"][:10], "stars": r["stars_count"], "forks": r["forks_count"],
                      "fork_of": (r.get("parent") or {}).get("full_name"), "empty": r["empty"], "lang": r.get("language")},
                     f"forge:{host}") for r in data["data"] or []
                    if r["created_at"][:10] >= since and f"{host}/{r['full_name'].split('/')[0]}" not in cfg["forgejo_copies"]]
        return out

    def gitlab(term):
        rows = get_json(f"https://gitlab.com/api/v4/projects?order_by=last_activity_at&per_page=50&search={urllib.parse.quote(term)}", [])
        return [({"key": key_of("gitlab.com", r["path_with_namespace"]), "desc": r["description"] or "",
                  "created": r["created_at"][:10], "pushed": (r.get("last_activity_at") or "")[:10], "stars": r.get("star_count", 0),
                  "forks": r.get("forks_count", 0)}, f"gitlab:{term}")
                for r in rows if (r.get("created_at") or "")[:10] >= since]

    def copies(source):  # an organisation of read-only copies named <owner>--<repo>; report the originals
        host, org = source.split("/")
        out = []
        for number in range(1, 41):
            rows = get_json(f"https://{host}/api/v1/orgs/{org}/repos?limit=50&page={number}", [])
            out += [(key_of("github.com", r["name"].replace("--", "/", 1)), f"copies:{host}") for r in rows if "--" in r["name"]]
            if len(rows) < 50:
                break
        return out

    def page(url):
        return [(k, f"list:{urllib.parse.urlsplit(url).netloc}") for k in links_in(get(url))]

    slugs = sorted({s for s in map(tracker.repo_slug, projects) if s})
    with ThreadPoolExecutor(WORKERS) as pool:
        jobs = [pool.submit(forgejo, h) for h in cfg["forgejo_hosts"]]
        jobs += [pool.submit(copies, s) for s in cfg["forgejo_copies"]]
        jobs += [pool.submit(page, u) for u in cfg["lists"]]
        jobs += [pool.submit(search, part, sort) for part in chunks(cfg["github_queries"], 3) for sort in ("updated", "stars")]
        jobs += [pool.submit(owners, part) for part in chunks(sorted({s.split("/")[0].lower() for s in slugs}), 8)]
        jobs += [pool.submit(forks_and_readmes, part) for part in chunks(slugs, 5)]
        jobs += [pool.submit(gitlab, t) for t in cfg["gitlab_queries"]]
        for job in jobs:
            for item, source in job.result():
                if isinstance(item, str):
                    found.add(item, source)
                elif "key" in item:
                    found.add(source=source, **item)
                else:
                    found.add_github(item, source)
    # repositories known only from a link need their metadata
    unknown = [k for k, r in found.repos.items() if "created" not in r and k.startswith("github.com/")]
    unknown = [k for k in unknown if not is_known(k, *KNOWN)]
    with ThreadPoolExecutor(WORKERS) as pool:
        def lookup(part):
            data = graphql(token, [f"repository(owner:{q(k.split('/')[1])},name:{q(k.split('/')[2])}){{{FIELDS}}}" for k in part])
            return [(k, data.get(f"a{i}")) for i, k in enumerate(part)]
        for rows in pool.map(lookup, chunks(unknown, 25)):
            for key, node in rows:
                if node:
                    source = next(iter(found.repos[key]["sources"]))
                    found.add_github(node, source)
                    if key_of("github.com", node["nameWithOwner"]) != key:
                        del found.repos[key]  # renamed: kept under its current name
    return found


KNOWN: tuple[set, set] = (set(), set())


def is_known(key: str, tracked: set, rejected: set) -> bool:
    return key in tracked or key in rejected or hashed(key) in rejected


def score(repo: dict, names: Counter) -> float | None:
    """None = noise. Higher = more likely to belong on the list."""
    kinds = Counter(s.split(":")[0] for s in repo["sources"])
    text = f"{repo['key'].rsplit('/', 1)[1]} {repo.get('desc', '')}"
    listed = kinds["list"] + kinds["readme"] + kinds["copies"]
    if "created" not in repo:
        return None if repo["key"].startswith("github.com/") else (1.0 if ABOUT_VI.search(text) else None)
    if repo.get("empty") or not USEFUL.search(text) or not (ABOUT_VI.search(text) or listed or kinds["forge"]):
        return None
    if repo.get("desc") and names[repo["desc"].strip().lower()] > 3:
        return None  # spam campaigns reuse one description
    if repo.get("fork_of") and not repo.get("stars"):
        return None
    points = min(repo.get("stars", 0), 30) / 6 + min(repo.get("forks", 0), 10) / 3
    points += 3 * bool(kinds["list"]) + 1.5 * bool(kinds["owner"] or kinds["readme"]) + min(kinds["q"], 8) / 2
    points += 4 * bool(CORE.search(text))
    points += 2 * bool(kinds["forge"] or kinds["gitlab"]) - 4 * bool(NOISE.search(text))
    return points


def cmd_find(args) -> int:
    global KNOWN
    cfg = yaml.safe_load(SOURCES.read_text(encoding="utf-8"))
    projects = tracker.load_projects()
    token = tracker.github_token()
    if not token:
        raise SystemExit("discover needs a GitHub token (gh auth login or GITHUB_TOKEN)")
    tracked = set()
    for p in projects:  # links and prose: a repository named in any entry has been looked at
        tracked |= links_in(json.dumps({k: v for k, v in p.items() if k != "_path"}, default=str, ensure_ascii=False))
    KNOWN = (tracked, set(load_rejected()))
    found = collect(cfg, projects, token, args.since or str(cfg["created_since"]))
    if args.stats:
        for source, n in sorted(found.hits.items(), key=lambda x: -x[1]):
            if source.startswith(("q:", "forge:", "gitlab:", "list:", "copies:")):
                print(f"{n:5} {source}")
    new = [r for k, r in found.repos.items() if not is_known(k, *KNOWN)]
    names = Counter((r.get("desc") or "").strip().lower() for r in new)
    ranked = sorted(((s, r) for r in new if (s := score(r, names)) is not None), key=lambda x: (-x[0], x[1]["key"]))
    since = args.since or str(cfg["created_since"])  # links also lead to old, unrelated libraries
    ranked = [x for x in ranked if x[1].get("created", since) >= since]
    for points, r in ranked if args.all else ranked[:args.limit]:
        fork = f" fork of {r['fork_of']}" if r.get("fork_of") else ""
        print(f"{points:5.1f} {r['key']} | {r.get('stars', '?')} stars, {r.get('lang') or '-'}, "
              f"{r.get('created', '?')} > {r.get('pushed', '?')}{fork} | {(r.get('desc') or '')[:110]}")
    print(f"\n{len(found.repos)} repositories seen, {len(new)} neither tracked nor rejected, {len(ranked)} plausible")
    return 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["reject"]:
        if len(sys.argv) < 4:
            raise SystemExit("usage: discover.py reject REASON host/owner/repo [...]")
        return cmd_reject(sys.argv[2], sys.argv[3:])
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--since", help="only repositories created on or after YYYY-MM-DD")
    parser.add_argument("--limit", type=int, default=150, help="number of candidates to print (default 150)")
    parser.add_argument("--all", action="store_true", help="print every plausible candidate")
    parser.add_argument("--stats", action="store_true", help="also print the number of hits per source")
    return cmd_find(parser.parse_args())


if __name__ == "__main__":
    sys.exit(main())
