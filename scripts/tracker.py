#!/usr/bin/env python3
"""Data pipeline for the GTA 6 multiplayer & modding tracker.

Curated facts live in data/projects/<id>.yml (edited by humans and the AI skill).
Automatically collected facts live in data/snapshot.json (latest values) and
data/history/<id>.csv (one row per refresh day). README.md sections between
<!-- tracker:NAME --> markers and projects/<id>.md are generated from both.

Commands:
  validate             check every project file against the schema
  refresh [--only ID]  fetch repository (GitHub, GitLab, Forgejo), Discord,
                       Fluxer and website facts, append history
                       (GitHub no longer exposes stargazer dates, so trends
                       start with the first refresh)
  render  [--check]    regenerate README sections, project pages and sparklines
  report               list entries that need a human/AI look
  new ID               scaffold data/projects/ID.yml

Finding new projects: scripts/discover.py

Only dependency: PyYAML (see requirements.txt).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PROJECTS_DIR = DATA / "projects"
HISTORY_DIR = DATA / "history"
SNAPSHOT = DATA / "snapshot.json"
PAGES_DIR = ROOT / "projects"
SPARK_DIR = ROOT / "assets" / "sparklines"
README = ROOT / "README.md"
REPO_URL = "https://github.com/DurtyFree/awesome-gta6-multiplayer-modding"
USER_AGENT = "awesome-gta6-multiplayer-modding-tracker"

# --------------------------------------------------------------------------- #
# Vocabulary
# --------------------------------------------------------------------------- #
CATEGORIES = {
    "multiplayer": (
        "Multiplayer platforms",
        "Client/server platforms that aim to turn GTA VI into a custom multiplayer environment "
        "(FiveM / RAGE:MP / alt:V style): dedicated servers, server-side scripting, custom resources.",
    ),
    "coop": (
        "Co-op mods",
        "Smaller mods that share the single-player world between a few friends, usually peer-to-peer.",
    ),
    "scripthook": (
        "Script hooks & mod loaders",
        "Low-level hooks that let mods call game natives, run script threads or load ASI / plugin modules.",
    ),
    "framework": (
        "Scripting frameworks & SDKs",
        "Higher-level runtimes and SDKs (C#, Lua, JavaScript, ...) for writing mods, usually built on a hook.",
    ),
    "research": (
        "Native databases & research",
        "Native function databases, reverse-engineering notes and documentation used by tool and mod authors.",
    ),
    "tooling": (
        "Modding tools",
        "Archive, asset and file-format tools for inspecting or modifying game data, plus server administration tools.",
    ),
}

MATURITY = {  # key: (rank, label, meaning)
    "unknown": (0, "Unknown", "No reliable information about the development state."),
    "concept": (1, "Concept", "Announced or described only; no public code or footage of it working."),
    "prototype": (2, "Prototype", "Proof of concept or early code; core features not working end-to-end."),
    "early-alpha": (3, "Early alpha", "Core feature works in a limited way (e.g. two players see each other)."),
    "alpha": (4, "Alpha", "Usable by testers; many features missing or unstable."),
    "beta": (5, "Beta", "Feature-complete for its scope; public testing, known bugs."),
    "released": (6, "Released", "Stable public release that end users can actually use."),
}
MATURITY_STEPS = 6

STATUS = {  # key: (emoji, label, meaning)
    "active": ("🟢", "Active", "Sign of activity within the last 30 days."),
    "slowing": ("🟡", "Slowing", "Last sign of activity 31-90 days ago."),
    "stale": ("🟠", "Stale", "Last sign of activity 91-180 days ago."),
    "inactive": ("🔴", "Inactive", "No sign of activity for more than 180 days."),
    "unknown": ("❔", "Unknown", "No dated sign of activity could be found."),
    "archived": ("📦", "Archived", "Repository archived (read-only) by its owner."),
    "removed": ("⚫", "Removed", "Repository, website or invite no longer exists."),
    "discontinued": ("🪦", "Discontinued", "Officially stopped or abandoned by its authors."),
}
GRAVEYARD = {"archived", "removed", "discontinued"}
MANUAL_STATUS = {"auto", "removed", "discontinued"}

CAPABILITIES = {
    "multiplayer": {
        "player_sync": "Player sync",
        "vehicle_sync": "Vehicle sync",
        "npc_sync": "NPC / ped sync",
        "combat_sync": "Weapon & combat sync",
        "world_sync": "World state sync (time, weather, objects)",
        "dedicated_server": "Dedicated server",
        "server_scripting": "Server-side scripting API",
        "client_scripting": "Client-side scripting API",
        "custom_assets": "Custom asset streaming",
        "voice_chat": "Voice chat",
        "text_chat": "Text chat",
        "launcher": "Launcher / client",
        "server_browser": "Server browser",
        "anti_cheat": "Anti-cheat",
        "public_test": "Publicly playable build",
    },
    "scripthook": {
        "native_invocation": "Native invocation",
        "script_threads": "Script threads / fibers",
        "asi_loading": "ASI / plugin loading",
        "plugin_api": "Plugin / SDK API",
        "hot_reload": "Hot reload",
        "native_db": "Bundled native names / DB",
        "docs": "Documentation",
        "public_release": "Public binary release",
    },
    "research": {
        "native_names": "Native names / hashes",
        "native_signatures": "Parameter & return types",
        "documentation": "Descriptions / documentation",
        "browser_ui": "Searchable web UI",
        "machine_readable": "Machine-readable export (JSON, headers)",
    },
    "tooling": {
        "archive_read": "Read game archives",
        "archive_write": "Write / repack archives",
        "asset_view": "View assets",
        "asset_export": "Export assets",
        "asset_import": "Import / replace assets",
        "public_release": "Public release",
    },
}
CAPABILITIES["coop"] = CAPABILITIES["multiplayer"]
CAPABILITIES["framework"] = CAPABILITIES["scripthook"]
CAP_VALUES = {"done": "✅", "partial": "🟨", "planned": "🗓️", "no": "❌", "unknown": "❔"}
SOURCES = {"open": "🔓 Open source", "closed": "🔒 Closed source", "mixed": "🔓/🔒 Partly open", "unknown": "❔ Unknown"}
EVENT_TYPES = {"commit", "release", "announcement", "website", "discord", "video", "news", "forum", "removed", "created", "other"}
REQUIRED = ["id", "name", "category", "summary", "source", "maturity", "status", "links", "dates", "last_reviewed"]
ALLOWED_KEYS = set(REQUIRED) | {
    "description", "license", "languages", "maturity_note", "capabilities", "status_note",
    "events", "red_flags", "notes", "aliases",
}
ALLOWED_LINKS = {"repo", "website", "discord", "fluxer", "docs", "forum", "other"}


# --------------------------------------------------------------------------- #
# Loading
# --------------------------------------------------------------------------- #
def utc_today() -> dt.date:
    return dt.datetime.now(dt.timezone.utc).date()


def as_date(value) -> dt.date | None:
    if value in (None, ""):
        return None
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(str(value)[:10])


LOAD_ERRORS: list[str] = []


def load_projects() -> list[dict]:
    projects = []
    LOAD_ERRORS.clear()
    for path in sorted(PROJECTS_DIR.iterdir()) if PROJECTS_DIR.exists() else []:
        if path.suffix != ".yml":
            LOAD_ERRORS.append(f"{path.name}: project files must use the .yml extension")
            continue
        try:
            with path.open(encoding="utf-8") as fh:
                data = yaml.safe_load(fh) or {}
        except (yaml.YAMLError, ValueError) as exc:
            LOAD_ERRORS.append(f"{path.name}: cannot parse YAML ({str(exc).splitlines()[0]})")
            continue
        if not isinstance(data, dict):
            LOAD_ERRORS.append(f"{path.name}: file must contain a mapping")
            continue
        data["_path"] = path
        # YAML 1.1 reads a bare `no` as False; capability values are strings
        caps = data.get("capabilities")
        if isinstance(caps, dict):
            data["capabilities"] = {k: ("no" if v is False else v) for k, v in caps.items()}
        projects.append(data)
    return projects


def load_snapshot() -> dict:
    if SNAPSHOT.exists():
        return json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    return {"refreshed_at": None, "projects": {}}


METRIC_FIELDS = ["stars", "forks", "watchers", "discord_members", "discord_online",
                 "fluxer_members", "fluxer_online"]
# repo_host is empty for github.com; stars are only comparable between rows of the same host
HISTORY_FIELDS = ["date", *METRIC_FIELDS, "repo_host"]
REPO_METRICS = {"stars", "forks", "watchers"}


def load_history(pid: str) -> list[dict]:
    path = HISTORY_DIR / f"{pid}.csv"
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    for row in rows:
        for key in METRIC_FIELDS:
            row[key] = int(row[key]) if row.get(key) not in (None, "") else None
    return sorted(rows, key=lambda r: r["date"])


def save_history(pid: str, rows: list[dict]) -> None:
    if not rows:
        return
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    rows = sorted(rows, key=lambda r: r["date"])
    with (HISTORY_DIR / f"{pid}.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=HISTORY_FIELDS, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: ("" if row.get(k) is None else row.get(k)) for k in HISTORY_FIELDS})


def repo_slug(project: dict) -> str | None:
    url = str((project.get("links") or {}).get("repo") or "")
    m = re.match(r"https://github\.com/([^/\s]+)/([^/\s#?]+?)(?:\.git)?/?$", url)
    return f"{m.group(1)}/{m.group(2)}" if m else None


def forge_repo(project: dict) -> tuple[str, str] | None:
    """(host, path) of a repository outside GitHub: gitlab.com, or any Forgejo / Gitea host."""
    url = str((project.get("links") or {}).get("repo") or "")
    m = re.match(r"https://([a-z0-9.-]+)/([\w.-]+(?:/[\w.-]+)+?)(?:\.git)?/?$", url)
    if not m or m.group(1) in ("github.com", "www.github.com"):
        return None
    host, path = m.groups()
    if not re.search(r"\.[a-z][a-z0-9-]+$", host) or {".", ".."} & set(path.split("/")):
        return None  # public host names only: no localhost, IP addresses or path tricks
    return (host, path) if host == "gitlab.com" or path.count("/") == 1 else None


def repo_info(snap: dict) -> dict:
    """Repository facts of a snapshot entry, whichever host they come from."""
    return snap.get("github") or snap.get("forge") or {}


def discord_code(project: dict) -> str | None:
    url = str((project.get("links") or {}).get("discord") or "")
    m = re.search(r"(?:discord\.gg|discord(?:app)?\.com/invite)/([A-Za-z0-9-]+)", url)
    return m.group(1) if m else None


def fluxer_code(project: dict) -> str | None:
    url = str((project.get("links") or {}).get("fluxer") or "")
    m = re.search(r"(?:fluxer\.gg|fluxer\.app/invite)/([A-Za-z0-9-]+)", url)
    return m.group(1) if m else None


# --------------------------------------------------------------------------- #
# Validation
# --------------------------------------------------------------------------- #
URL_FORBIDDEN = re.compile(r"[\s|<>\"'`\\]")
TEXT_FIELDS = ("name", "summary", "description", "license", "maturity_note", "status_note", "notes")
SINGLE_LINE = ("name", "summary", "license")


def url_problem(url) -> str | None:
    if not isinstance(url, str):
        return "must be a string"
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return "must be an absolute http(s) URL"
    if URL_FORBIDDEN.search(url) or not url.isascii():
        return "contains spaces, quotes, |, <, > or non-ASCII characters (percent-encode them)"
    return None


def text_problem(value) -> str | None:
    if "<!--" in value or "-->" in value:
        return "must not contain HTML comments"
    return None


def validate_project(p: dict, today: dt.date) -> list[str]:
    try:
        return _validate_project(p, today)
    except Exception as exc:  # never crash: report odd input as an error
        return [f"{p['_path'].name}: could not validate ({type(exc).__name__}: {exc})"]


def _validate_project(p: dict, today: dt.date) -> list[str]:
    errs = []
    name = p["_path"].name
    tomorrow = today + dt.timedelta(days=1)
    for key in REQUIRED:
        if key not in p or p[key] in (None, ""):
            errs.append(f"{name}: missing required field '{key}'")
    for key in p:
        if key != "_path" and key not in ALLOWED_KEYS:
            errs.append(f"{name}: unknown field '{key}'")
    for key in TEXT_FIELDS:
        val = p.get(key)
        if val is None:
            continue
        if not isinstance(val, str):
            errs.append(f"{name}: {key} must be text (quote it in YAML)")
            continue
        if key in SINGLE_LINE and "\n" in val.strip():
            errs.append(f"{name}: {key} must be a single line")
        if problem := text_problem(val):
            errs.append(f"{name}: {key} {problem}")
    pid = p.get("id")
    if pid and p["_path"].stem != pid:
        errs.append(f"{name}: id '{pid}' must match file name")
    if pid and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(pid)):
        errs.append(f"{name}: id must be lowercase kebab-case")
    cat = p.get("category")
    if cat not in CATEGORIES:
        errs.append(f"{name}: category must be one of {sorted(CATEGORIES)}")
    if p.get("maturity") not in MATURITY:
        errs.append(f"{name}: maturity must be one of {list(MATURITY)}")
    if p.get("status") not in MANUAL_STATUS:
        errs.append(f"{name}: status must be one of {sorted(MANUAL_STATUS)} (others are computed)")
    if p.get("status") in ("removed", "discontinued") and not p.get("status_note"):
        errs.append(f"{name}: status '{p.get('status')}' needs a status_note explaining the evidence")
    if p.get("source") not in SOURCES:
        errs.append(f"{name}: source must be one of {list(SOURCES)}")
    summary = p.get("summary") if isinstance(p.get("summary"), str) else ""
    if len(summary) > 180:
        errs.append(f"{name}: summary longer than 180 characters ({len(summary)})")

    links = p.get("links") or {}
    if not isinstance(links, dict):
        errs.append(f"{name}: links must be a mapping")
        links = {}
    for key, val in links.items():
        if key not in ALLOWED_LINKS:
            errs.append(f"{name}: unknown link '{key}'")
        elif key == "other":
            if val is not None and not isinstance(val, list):
                errs.append(f"{name}: links.other must be a list")
                continue
            for item in val or []:
                if not isinstance(item, dict) or not isinstance(item.get("label"), str) or not item.get("label"):
                    errs.append(f"{name}: links.other entries need a text label and a url")
                elif problem := url_problem(item.get("url")):
                    errs.append(f"{name}: links.other url {problem}")
        elif val and (problem := url_problem(val)):
            errs.append(f"{name}: link '{key}' {problem}")
    if links.get("repo") and "github.com" in str(links["repo"]) and not repo_slug(p):
        errs.append(f"{name}: links.repo must look like https://github.com/OWNER/REPO")
    elif links.get("repo") and not repo_slug(p) and not forge_repo(p):
        errs.append(f"{name}: links.repo must look like https://HOST/OWNER/REPO")
    if links.get("discord") and not discord_code(p):
        errs.append(f"{name}: links.discord must be a discord.gg/<code> invite")
    if links.get("fluxer") and not fluxer_code(p):
        errs.append(f"{name}: links.fluxer must be a fluxer.gg/<code> invite")
    if not any(links.get(k) for k in ALLOWED_LINKS):
        errs.append(f"{name}: at least one link is required")

    dates = p.get("dates") or {}
    if not isinstance(dates, dict):
        errs.append(f"{name}: dates must be a mapping")
        dates = {}
    for key, label in (("first_seen", "dates.first_seen"), ("created", "dates.created"), ("_lr", "last_reviewed")):
        raw = p.get("last_reviewed") if key == "_lr" else dates.get(key)
        try:
            value = as_date(raw)
        except (ValueError, TypeError) as exc:
            errs.append(f"{name}: bad date in {label} ({exc})")
            continue
        if key == "first_seen" and not value:
            errs.append(f"{name}: dates.first_seen is required")
        if value and value > tomorrow:
            errs.append(f"{name}: {label} {value} is in the future")
    for key in dates:
        if key not in ("first_seen", "first_seen_via", "created", "created_source"):
            errs.append(f"{name}: unknown dates field '{key}'")
    for key in ("first_seen_via", "created_source"):
        if dates.get(key) is not None and not isinstance(dates.get(key), str):
            errs.append(f"{name}: dates.{key} must be text")

    caps = p.get("capabilities") or {}
    if not isinstance(caps, dict):
        errs.append(f"{name}: capabilities must be a mapping")
        caps = {}
    vocab = CAPABILITIES.get(cat, {})
    for key, val in caps.items():
        if key not in vocab:
            errs.append(f"{name}: capability '{key}' not valid for category '{cat}' (use {sorted(vocab)})")
        if val not in CAP_VALUES:
            errs.append(f"{name}: capability '{key}' value must be one of {list(CAP_VALUES)}")

    events = p.get("events") or []
    if not isinstance(events, list):
        errs.append(f"{name}: events must be a list")
        events = []
    for i, ev in enumerate(events):
        if not isinstance(ev, dict):
            errs.append(f"{name}: events[{i}] must be a mapping")
            continue
        try:
            when = as_date(ev.get("date"))
            if not when:
                errs.append(f"{name}: events[{i}] needs a date")
            elif when > tomorrow:
                errs.append(f"{name}: events[{i}] date {when} is in the future")
        except (ValueError, TypeError) as exc:
            errs.append(f"{name}: events[{i}] bad date ({exc})")
        if ev.get("type") not in EVENT_TYPES:
            errs.append(f"{name}: events[{i}].type must be one of {sorted(EVENT_TYPES)}")
        if not isinstance(ev.get("note"), str) or not ev.get("note"):
            errs.append(f"{name}: events[{i}] needs a text note")
        elif problem := text_problem(ev["note"]):
            errs.append(f"{name}: events[{i}].note {problem}")
        if ev.get("url") and (problem := url_problem(ev["url"])):
            errs.append(f"{name}: events[{i}].url {problem}")
    for key in ("languages", "red_flags", "aliases"):
        val = p.get(key)
        if val is None:
            continue
        if not isinstance(val, list) or not all(isinstance(x, str) for x in val):
            errs.append(f"{name}: {key} must be a list of text items (quote yes/no/numbers)")
        elif any(text_problem(x) for x in val):
            errs.append(f"{name}: {key} must not contain HTML comments")
    return errs


def normalize_url(url: str) -> str:
    url = url.strip().lower().rstrip("/")
    url = re.sub(r"^https?://(www\.)?", "", url)
    return re.sub(r"\.git$", "", url)


def cmd_validate(_args) -> int:
    projects = load_projects()
    today = utc_today()
    errs = list(LOAD_ERRORS)
    for p in projects:
        errs += validate_project(p, today)
    seen = {}
    for p in projects:
        keys = []
        for key in ("repo", "website", "discord", "fluxer"):
            url = (p.get("links") or {}).get(key) if isinstance(p.get("links"), dict) else None
            if isinstance(url, str) and url:
                keys.append((key, normalize_url(url)))
        if discord_code(p):
            keys.append(("discord", f"discord:{discord_code(p).lower()}"))
        if fluxer_code(p):
            keys.append(("fluxer", f"fluxer:{fluxer_code(p).lower()}"))
        for key, norm in dict.fromkeys(keys):
            if norm in seen and seen[norm] != p["_path"].name:
                errs.append(f"{p['_path'].name}: {key} link duplicates {seen[norm]}")
            seen.setdefault(norm, p["_path"].name)
    for e in errs:
        print(f"ERROR {e}")
    print(f"{len(projects)} project(s), {len(errs)} error(s)")
    return 1 if errs else 0


# --------------------------------------------------------------------------- #
# Refresh (network)
# --------------------------------------------------------------------------- #
def github_token() -> str | None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token
    try:
        out = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=15)
        return out.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def http_json(url: str, token: str | None = None, accept: str = "application/vnd.github+json", retry: bool = True):
    """GET JSON. Never raises: network failures return status 0, non-JSON bodies return data None."""
    headers = {"User-Agent": USER_AGENT, "Accept": accept}
    if token and url.startswith("https://api.github.com"):
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8", "replace")
            try:
                return resp.status, json.loads(body or "null"), resp.headers
            except json.JSONDecodeError:
                return 0, None, resp.headers
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            data = None
        if exc.code == 429 and retry:
            wait = exc.headers.get("Retry-After") or (data or {}).get("retry_after") or 5
            try:
                time.sleep(min(float(wait), 60))
            except (TypeError, ValueError):
                time.sleep(5)
            return http_json(url, token, accept, retry=False)
        return exc.code, data, exc.headers
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return 0, None, {}


def fetch_github(slug: str, token: str | None) -> dict:
    status, repo, _ = http_json(f"https://api.github.com/repos/{slug}", token)
    if status != 200 or not isinstance(repo, dict):
        state = {404: "missing", 451: "dmca"}.get(status, f"error-{status}")
        return {"state": state, "http_status": status}
    info = {
        "state": "archived" if repo.get("archived") else ("disabled" if repo.get("disabled") else "ok"),
        "full_name": repo.get("full_name"),
        "stars": repo.get("stargazers_count"),
        "forks": repo.get("forks_count"),
        "watchers": repo.get("subscribers_count"),
        "open_issues": repo.get("open_issues_count"),
        "created_at": repo.get("created_at"),
        "pushed_at": repo.get("pushed_at"),
        "license": (repo.get("license") or {}).get("spdx_id"),
        "language": repo.get("language"),
        "default_branch": repo.get("default_branch"),
    }
    status, commits, _ = http_json(f"https://api.github.com/repos/{slug}/commits?per_page=1", token)
    if status == 200 and isinstance(commits, list) and commits:
        info["last_commit_at"] = commits[0]["commit"]["committer"]["date"]
    status, rel, _ = http_json(f"https://api.github.com/repos/{slug}/releases/latest", token)
    if status == 200 and isinstance(rel, dict):
        info["latest_release"] = {"tag": rel.get("tag_name"), "published_at": rel.get("published_at")}
    return info


def fetch_forge(host: str, path: str) -> dict:
    """Same facts as fetch_github for gitlab.com and Forgejo / Gitea hosts (public APIs, no token)."""
    gitlab = host == "gitlab.com"
    if gitlab:
        base = f"https://{host}/api/v4/projects/{urllib.parse.quote(path, safe='')}"
        commits_url, releases_url = f"{base}/repository/commits?per_page=1", f"{base}/releases?per_page=1"
    else:
        base = f"https://{host}/api/v1/repos/{path}"
        commits_url, releases_url = f"{base}/commits?limit=1&stat=false&files=false", f"{base}/releases?limit=1"
    status, repo, _ = http_json(base, accept="application/json")
    if status != 200 or not isinstance(repo, dict):
        state = {404: "missing", 451: "dmca"}.get(status, f"error-{status}")
        return {"host": host, "state": state, "http_status": status}
    info = {
        "host": host,
        "state": "archived" if repo.get("archived") else "ok",
        "full_name": repo.get("path_with_namespace" if gitlab else "full_name"),
        "stars": repo.get("star_count" if gitlab else "stars_count"),
        "forks": repo.get("forks_count"),
        "watchers": repo.get("watchers_count"),
        "open_issues": repo.get("open_issues_count"),
        "created_at": repo.get("created_at"),
        "language": repo.get("language"),
        "default_branch": repo.get("default_branch"),
    }
    status, commits, _ = http_json(commits_url, accept="application/json")
    if status == 200 and isinstance(commits, list) and commits:
        info["last_commit_at"] = (commits[0].get("committed_date") if gitlab
                                  else ((commits[0].get("commit") or {}).get("committer") or {}).get("date"))
    status, rels, _ = http_json(releases_url, accept="application/json")
    if status == 200 and isinstance(rels, list) and rels:
        info["latest_release"] = {"tag": rels[0].get("tag_name"),
                                  "published_at": rels[0].get("released_at" if gitlab else "published_at")}
    return info


def snowflake_date(guild_id) -> str | None:
    try:
        ms = (int(guild_id) >> 22) + 1420070400000
    except (TypeError, ValueError):
        return None
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).date().isoformat()


REFRESH_WORKERS = 8  # projects fetched in parallel; GitHub allows far more concurrent requests
INVITE_LOCKS = {"discord": threading.Lock(), "fluxer": threading.Lock()}


def invite_json(platform: str, url: str):
    """One invite request at a time per platform, spaced to stay well below the rate limits."""
    with INVITE_LOCKS[platform]:
        time.sleep(0.5)
        return http_json(url, accept="application/json")


def fetch_discord(code: str) -> dict:
    status, data, _ = invite_json("discord", f"https://discord.com/api/v10/invites/{code}?with_counts=true")
    if status == 200 and isinstance(data, dict):
        guild = data.get("guild") or {}
        return {
            "state": "ok",
            "guild": guild.get("name"),
            "guild_created": snowflake_date(guild.get("id")),
            "members": data.get("approximate_member_count"),
            "online": data.get("approximate_presence_count"),
            "expires_at": data.get("expires_at"),
        }
    if status == 404:
        return {"state": "invalid"}
    return {"state": f"error-{status}"}


def fetch_fluxer(code: str) -> dict:
    status, data, _ = invite_json("fluxer", f"https://api.fluxer.app/v1/invites/{code}?with_counts=true")
    if status == 200 and isinstance(data, dict):
        return {"state": "ok", "guild": (data.get("guild") or {}).get("name"),
                "members": data.get("member_count"), "online": data.get("presence_count")}
    if status == 404:
        return {"state": "invalid"}
    return {"state": f"error-{status}"}


def fetch_website(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; " + USER_AGENT + ")"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return {"state": "up", "http_status": resp.status, "last_modified": resp.headers.get("Last-Modified")}
    except urllib.error.HTTPError as exc:
        # 403/429/503 are usually bot protection (Cloudflare); 404/410 and Cloudflare
        # "origin unreachable" codes (52x) mean the site itself is gone or down
        down = exc.code in (404, 410) or 520 <= exc.code <= 530
        return {"state": "down" if down else "blocked", "http_status": exc.code}
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        return {"state": "down", "error": str(getattr(exc, "reason", exc))[:120]}


def refresh_project(p: dict, previous: dict, token: str | None, today: str) -> dict:
    links = p.get("links") or {}
    entry = {"checked_at": today}
    slug, forge, code, fcode = repo_slug(p), forge_repo(p), discord_code(p), fluxer_code(p)
    if slug:
        entry["github"] = fetch_github(slug, token)
    elif forge:
        entry["forge"] = fetch_forge(*forge)
    if code:
        entry["discord"] = fetch_discord(code)
    if fcode:
        entry["fluxer"] = fetch_fluxer(fcode)
    if links.get("website"):
        entry["website"] = fetch_website(links["website"])
    # a transient failure keeps the last known values and state, and records the error separately
    for key in ("github", "forge", "discord", "fluxer"):
        new = entry.get(key) or {}
        if str(new.get("state", "")).startswith("error") and key in previous:
            old = {k: v for k, v in previous[key].items() if k not in ("fetch_error", "http_status")}
            entry[key] = {**old, "fetch_error": new["state"], "fetch_error_on": today}
    return entry


def cmd_refresh(args) -> int:
    token = github_token()
    if not token:
        print("warning: no GitHub token; unauthenticated rate limit is 60 requests/hour", file=sys.stderr)
    today = utc_today().isoformat()
    snapshot = load_snapshot()
    snap_projects = snapshot.setdefault("projects", {})
    projects = load_projects()
    if args.only:
        projects = [p for p in projects if p.get("id") in args.only]
    histories: dict[str, list[dict]] = {}
    failures = 0
    pool = ThreadPoolExecutor(max_workers=REFRESH_WORKERS)
    futures = [(p["id"], pool.submit(refresh_project, p, snap_projects.get(p["id"], {}), token, today))
               for p in projects]
    pool.shutdown(wait=False)
    for pid, future in futures:
        try:
            entry = future.result()
        except Exception as exc:  # keep going; one odd project must not stop the run
            failures += 1
            print(f"{pid:32} FAILED {type(exc).__name__}: {exc}", file=sys.stderr)
            continue
        snap_projects[pid] = entry
        rows = load_history(pid)
        gh, dc, fx = repo_info(entry), entry.get("discord") or {}, entry.get("fluxer") or {}
        fresh = lambda src, key: None if src.get("fetch_error") else src.get(key)  # noqa: E731
        row = {"date": today, "stars": fresh(gh, "stars"), "forks": fresh(gh, "forks"),
               "watchers": fresh(gh, "watchers"), "discord_members": fresh(dc, "members"),
               "discord_online": fresh(dc, "online"), "fluxer_members": fresh(fx, "members"),
               "fluxer_online": fresh(fx, "online"), "repo_host": gh.get("host")}
        if any(row[k] is not None for k in METRIC_FIELDS):
            rows = [r for r in rows if r["date"] != today] + [row]
        histories[pid] = rows
        print(f"{pid:32} repo={gh.get('fetch_error') or gh.get('state', '-'):9} stars={gh.get('stars', '-')!s:6} "
              f"discord={dc.get('fetch_error') or dc.get('state', '-')}:{dc.get('members', '-')} "
              f"fluxer={fx.get('fetch_error') or fx.get('state', '-')}:{fx.get('members', '-')} "
              f"web={(entry.get('website') or {}).get('state', '-')}")
    # write everything at the end so an interrupted run leaves no half-written state
    for pid, rows in histories.items():
        save_history(pid, rows)
    known_ids = {p.get("id") for p in load_projects()}
    snapshot["projects"] = {k: v for k, v in sorted(snap_projects.items()) if k in known_ids}
    if not args.only:
        snapshot["refreshed_at"] = today
    SNAPSHOT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    if failures:
        print(f"{failures} project(s) failed to refresh", file=sys.stderr)
    return 0


# --------------------------------------------------------------------------- #
# Derived facts
# --------------------------------------------------------------------------- #
def ref_date(snapshot: dict) -> dt.date:
    return as_date(snapshot.get("refreshed_at")) or utc_today()


def last_activity(p: dict, snap: dict) -> tuple[dt.date | None, str]:
    candidates: list[tuple[dt.date, str]] = []
    gh = repo_info(snap)
    for key, label in (("last_commit_at", "last commit"), ("pushed_at", "last push")):
        if gh.get(key):
            candidates.append((as_date(gh[key]), label))
            break
    rel = gh.get("latest_release") or {}
    if rel.get("published_at"):
        candidates.append((as_date(rel["published_at"]), f"release {rel.get('tag')}"))
    for ev in p.get("events") or []:
        if ev.get("type") not in ("removed",):
            candidates.append((as_date(ev["date"]), ev.get("type", "event")))
    # ignore dates in the future (skewed committer clocks, typos) so they cannot pin a project to Active
    limit = utc_today() + dt.timedelta(days=1)
    candidates = [c for c in candidates if c[0] and c[0] <= limit]
    if not candidates:
        return None, ""
    return max(candidates, key=lambda c: c[0])


def compute_status(p: dict, snap: dict, today: dt.date) -> str:
    if p.get("status") in ("removed", "discontinued"):
        return p["status"]
    gh = repo_info(snap)
    if gh.get("state") == "archived":
        return "archived"
    if gh.get("state") in ("missing", "dmca") and not (p.get("links") or {}).get("website") \
            and not discord_code(p) and not fluxer_code(p):
        return "removed"
    last, _ = last_activity(p, snap)
    if not last:
        return "unknown"
    age = (today - last).days
    if age <= 30:
        return "active"
    if age <= 90:
        return "slowing"
    if age <= 180:
        return "stale"
    return "inactive"


def created_date(p: dict, snap: dict) -> dt.date | None:
    dates = [as_date((p.get("dates") or {}).get("created"))]
    gh = repo_info(snap)
    if gh.get("created_at"):
        dates.append(as_date(gh["created_at"]))
    dates = [d for d in dates if d]
    return min(dates) if dates else None


def metric_rows(rows: list[dict], key: str) -> list[dict]:
    """Rows with a value for key; repository metrics only since the last move to another host."""
    rows = [r for r in rows if r.get(key) is not None]
    if key not in REPO_METRICS or not rows:
        return rows
    host = rows[-1].get("repo_host") or ""
    start = max((i + 1 for i, r in enumerate(rows) if (r.get("repo_host") or "") != host), default=0)
    return rows[start:]


def metric_delta(rows: list[dict], key: str, today: dt.date, days: int = 30) -> int | None:
    values = [(r["date"], r[key]) for r in metric_rows(rows, key)]
    if len(values) < 2:
        return None
    cutoff = (today - dt.timedelta(days=days)).isoformat()
    older = [v for d, v in values if d <= cutoff]
    if not older:
        return None
    return values[-1][1] - older[-1]


def fmt_num(n) -> str:
    if n is None:
        return "—"
    if n >= 10000:
        return f"{n / 1000:.0f}k"
    if n >= 1000:
        return f"{n / 1000:.1f}k"
    return str(n)


def fmt_delta(d) -> str:
    if not d:
        return ""
    return f" <sub>{'+' if d > 0 else ''}{d}</sub>"


def maturity_bar(key: str) -> str:
    rank, label, _ = MATURITY[key]
    return f"{'▰' * rank}{'▱' * (MATURITY_STEPS - rank)}<br>{label}"


# --------------------------------------------------------------------------- #
# Sparklines
# --------------------------------------------------------------------------- #
def series_for(rows: list[dict]) -> tuple[str, list[tuple[dt.date, int]]]:
    for key, label in (("stars", "stars"), ("discord_members", "Discord members"), ("fluxer_members", "Fluxer members")):
        pts = [(as_date(r["date"]), r[key]) for r in metric_rows(rows, key)]
        if len(pts) >= 2:
            return label, pts
    return "", []


def sparkline_svg(points: list[tuple[dt.date, int]], width: int, height: int, label: str = "",
                  axes: bool = False) -> str:
    pad_l, pad_r, pad_t, pad_b = (34, 6, 8, 16) if axes else (2, 4, 3, 3)
    xs = [d.toordinal() for d, _ in points]
    ys = [v for _, v in points]
    x0, x1 = min(xs), max(xs)
    y0, y1 = min(ys), max(ys)
    if x1 == x0:
        x1 += 1
    if y1 == y0:
        y0, y1 = y0 - 1, y1 + 1
    pw, ph = width - pad_l - pad_r, height - pad_t - pad_b

    def px(x):
        return pad_l + (x - x0) / (x1 - x0) * pw

    def py(y):
        return pad_t + (1 - (y - y0) / (y1 - y0)) * ph

    coords = [f"{px(x):.1f},{py(y):.1f}" for x, y in zip(xs, ys)]
    line = " ".join(coords)
    area = f"{px(xs[0]):.1f},{pad_t + ph:.1f} {line} {px(xs[-1]):.1f},{pad_t + ph:.1f}"
    color = "#2f81f7"
    title = f"{label}: {ys[0]} → {ys[-1]} ({points[0][0]} – {points[-1][0]})"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f"<title>{title}</title>",
        f'<polygon points="{area}" fill="{color}" fill-opacity="0.15"/>',
        f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="1.5" stroke-linejoin="round"/>',
        f'<circle cx="{px(xs[-1]):.1f}" cy="{py(ys[-1]):.1f}" r="2" fill="{color}"/>',
    ]
    if axes:
        font = 'font-family="sans-serif" font-size="10" fill="#8b949e"'
        parts += [
            f'<line x1="{pad_l}" y1="{pad_t + ph}" x2="{width - pad_r}" y2="{pad_t + ph}" stroke="#8b949e" stroke-width="0.5"/>',
            f'<text x="{pad_l - 4}" y="{pad_t + 4}" text-anchor="end" {font}>{fmt_num(max(ys))}</text>',
            f'<text x="{pad_l - 4}" y="{pad_t + ph}" text-anchor="end" {font}>{fmt_num(min(ys))}</text>',
            f'<text x="{pad_l}" y="{height - 3}" {font}>{points[0][0]}</text>',
            f'<text x="{width - pad_r}" y="{height - 3}" text-anchor="end" {font}>{points[-1][0]}</text>',
        ]
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #
def md_escape(text: str) -> str:
    """Escape a value for a single Markdown table cell or inline position."""
    text = re.sub(r"\s+", " ", str(text)).strip()
    return (text.replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|")
            .replace("[", "\\[").replace("]", "\\]"))


def md_url(url: str) -> str:
    """URLs are validated; encode the characters that still end Markdown links early."""
    return str(url).replace("(", "%28").replace(")", "%29")


def block_escape(text: str) -> str:
    """Multi-line Markdown block from contributed text: keep Markdown, neutralise raw HTML."""
    return str(text).replace("\r\n", "\n").replace("<", "&lt;").strip()


def link_icons(p: dict) -> str:
    links = p.get("links") or {}
    icons = []
    for key, label in (("repo", "Repo"), ("website", "Website"), ("discord", "Discord"), ("fluxer", "Fluxer"),
                       ("docs", "Docs"), ("forum", "Forum")):
        if links.get(key):
            icons.append(f"[{label}]({md_url(links[key])})")
    return " · ".join(icons)


def build_context(projects: list[dict], snapshot: dict) -> list[dict]:
    today = ref_date(snapshot)
    out = []
    for p in projects:
        snap = (snapshot.get("projects") or {}).get(p["id"], {})
        rows = load_history(p["id"])
        last, last_src = last_activity(p, snap)
        out.append({
            "p": p, "snap": snap, "rows": rows,
            "status": compute_status(p, snap, today),
            "last": last, "last_src": last_src,
            "created": created_date(p, snap),
            "first_seen": as_date(p["dates"]["first_seen"]),
            "today": today,
        })
    return out


def write_if_changed(path: Path, content: str, changed: list[str], check: bool) -> None:
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old != content:
        changed.append(str(path.relative_to(ROOT)))
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")


def latest(rows: list[dict], key: str):
    vals = [r[key] for r in rows if r.get(key) is not None]
    return vals[-1] if vals else None


def table_row(c: dict) -> str:
    p, snap, rows = c["p"], c["snap"], c["rows"]
    emoji, label, _ = STATUS[c["status"]]
    src = {"open": "🔓", "closed": "🔒", "mixed": "🔓🔒", "unknown": "❔"}[p["source"]]
    name = f"**[{md_escape(p['name'])}](projects/{p['id']}.md)** {src}"
    cell = f"{name}<br><sub>{md_escape(p['summary'])}</sub><br><sub>{link_icons(p)}</sub>"
    stars = latest(rows, "stars")
    forks = latest(rows, "forks")
    gh_cell = "—" if stars is None else f"⭐ {fmt_num(stars)}{fmt_delta(metric_delta(rows, 'stars', c['today']))}<br>🍴 {fmt_num(forks)}"
    if stars is not None and snap.get("forge"):
        gh_cell += f"<br><sub>{snap['forge']['host']}</sub>"
    community = []
    for key, platform in (("discord", "Discord"), ("fluxer", "Fluxer")):
        state = (snap.get(key) or {}).get("state")
        members = latest(rows, f"{key}_members")
        if state == "invalid":
            community.append(f"{platform}: invite invalid")
        elif members is not None:
            community.append(f"{platform} {fmt_num(members)}{fmt_delta(metric_delta(rows, f'{key}_members', c['today']))}")
    dc_cell = "<br>".join(community) or "—"
    label_s, pts = series_for(rows)
    trend = f'<img src="assets/sparklines/{p["id"]}.svg" alt="{label_s} trend" width="100" height="22">' if pts else "—"
    last = f"{nb(c['last'])}<br><sub>{md_escape(c['last_src'])}</sub>" if c["last"] else "—"
    created = nb(c["created"]) if c["created"] else "—"
    return (f"| {cell} | {emoji} {label} | {maturity_bar(p['maturity'])} | {gh_cell} | {dc_cell} | {trend} "
            f"| {created}<br><sub>seen {nb(c['first_seen'])}</sub> | {last} |")


def nb(date) -> str:
    """Date with non-breaking hyphens so table cells do not wrap mid-date."""
    return str(date).replace("-", "\u2011")


TABLE_HEAD = ("| Project | Status | Maturity | Repository | Community | Trend | Created / first seen | Last activity |\n"
              "|---|---|---|---|---|---|---|---|")


def sort_key(c: dict):
    status_rank = list(STATUS).index(c["status"])
    return (status_rank, -MATURITY[c["p"]["maturity"]][0], -(latest(c["rows"], "stars") or 0), c["p"]["name"].lower())


def render_list(ctx: list[dict]) -> str:
    out = []
    alive = [c for c in ctx if c["status"] not in GRAVEYARD]
    dead = [c for c in ctx if c["status"] in GRAVEYARD]
    for key, (title, blurb) in CATEGORIES.items():
        items = sorted([c for c in alive if c["p"]["category"] == key], key=sort_key)
        out.append(f"### {title}\n\n{blurb}\n")
        if items:
            out.append(TABLE_HEAD)
            out += [table_row(c) for c in items]
        else:
            out.append(f"_No tracked projects yet. [Suggest one]({REPO_URL}/issues/new?template=add-project.yml)._")
        out.append("")
    out.append("### 🪦 Graveyard\n")
    out.append("Projects that were archived, removed or discontinued. They stay listed so the history remains "
               "transparent. If one comes back, it moves back up.\n")
    if dead:
        out.append(f"<details>\n<summary>Show {len(dead)} project(s)</summary>\n")
        out.append(TABLE_HEAD)
        out += [table_row(c) for c in sorted(dead, key=lambda c: c["p"]["name"].lower())]
        out.append("\n</details>")
    else:
        out.append("_Empty — for now._")
    return "\n".join(out)


def render_stats(ctx: list[dict], snapshot: dict) -> str:
    counts = {k: 0 for k in STATUS}
    for c in ctx:
        counts[c["status"]] += 1
    parts = [f"{STATUS[k][0]} {STATUS[k][1]}: **{v}**" for k, v in counts.items() if v]
    cats = " · ".join(f"[{CATEGORIES[k][0]}](#{anchor(CATEGORIES[k][0])}) ({sum(1 for c in ctx if c['p']['category'] == k and c['status'] not in GRAVEYARD)})"
                      for k in CATEGORIES)
    refreshed = snapshot.get("refreshed_at") or "never"
    return (f"**{len(ctx)} projects tracked** · metrics refreshed **{refreshed}**\n\n"
            f"{' · '.join(parts)}\n\n{cats} · [Graveyard](#-graveyard) "
            f"({sum(1 for c in ctx if c['status'] in GRAVEYARD)})")


def anchor(title: str) -> str:
    return re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")


def render_timeline(ctx: list[dict]) -> str:
    lines = ["```mermaid", "gantt", "    title First public evidence → last sign of activity",
             "    dateFormat YYYY-MM-DD", "    axisFormat %d %b"]
    for key, (title, _) in CATEGORIES.items():
        items = [c for c in ctx if c["p"]["category"] == key]
        items = [c for c in items if (c["created"] or c["first_seen"])]
        if not items:
            continue
        lines.append(f"    section {title.replace('&', 'and')}")
        for c in sorted(items, key=lambda c: c["created"] or c["first_seen"]):
            start = c["created"] or c["first_seen"]
            end = max(c["last"] or start, start + dt.timedelta(days=1))
            if end <= start:
                end = start + dt.timedelta(days=1)
            tag = {"active": "active, ", "slowing": "active, "}.get(c["status"], "crit, " if c["status"] in GRAVEYARD else "done, ")
            name = re.sub(r"[:#;%]", " ", re.sub(r"\s+", " ", c["p"]["name"])).strip() or c["p"]["id"]
            if re.match(r"(?i)(section|title|click|excludes|includes|todaymarker|dateformat|axisformat|tickinterval|weekday)\b", name):
                name = f"· {name}"
            lines.append(f"    {name} :{tag}{start}, {end}")
    lines.append("```")
    lines.append("\n<sub>Highlighted bars = active or slowing · plain bars = stale, inactive or unknown · "
                 "red bars = graveyard. Bars start at the earliest public evidence (repo creation or announcement).</sub>")
    return "\n".join(lines)


def render_page(c: dict) -> str:
    p, snap, rows = c["p"], c["snap"], c["rows"]
    emoji, slabel, smeaning = STATUS[c["status"]]
    rank, mlabel, mmeaning = MATURITY[p["maturity"]]
    cat_title = CATEGORIES[p["category"]][0]
    links = p.get("links") or {}
    o = [f"# {p['name']}", "",
         f"> {md_escape(p['summary'])}", "",
         f"[← Back to the list](../README.md#{'-graveyard' if c['status'] in GRAVEYARD else anchor(cat_title)}) · Category: **{cat_title}**", ""]
    if p.get("description"):
        o += [block_escape(p["description"]), ""]
    o += ["## At a glance", "", "| | |", "|---|---|",
          f"| Status | {emoji} **{slabel}** — {smeaning}" + (f" {md_escape(p['status_note'])}" if p.get("status_note") else "") + " |",
          f"| Maturity | {'▰' * rank}{'▱' * (MATURITY_STEPS - rank)} **{mlabel}** — {mmeaning} |"]
    if p.get("maturity_note"):
        o.append(f"| Maturity notes | {md_escape(p['maturity_note'])} |")
    o.append(f"| Source | {SOURCES[p['source']]}" + (f" ({md_escape(p['license'])})" if p.get("license") else "") + " |")
    if p.get("languages"):
        o.append(f"| Languages | {md_escape(', '.join(p['languages']))} |")
    if p.get("aliases"):
        o.append(f"| Also known as | {md_escape(', '.join(p['aliases']))} |")
    for key in ("repo", "website", "discord", "fluxer", "docs", "forum"):
        if links.get(key):
            o.append(f"| {key.capitalize()} | <{md_url(links[key])}> |")
    for item in links.get("other") or []:
        o.append(f"| {md_escape(item['label'])} | <{md_url(item['url'])}> |")
    dates = p["dates"]
    created_src = dates.get("created_source") or ("repository creation" if repo_info(snap).get("created_at") else "")
    o += [f"| Created | {c['created'] or 'unknown'}" + (f" <sub>({md_escape(created_src)})</sub>" if created_src else "") + " |",
          f"| First seen by this list | {c['first_seen']}" + (f" <sub>({md_escape(dates['first_seen_via'])})</sub>" if dates.get("first_seen_via") else "") + " |",
          f"| Last sign of activity | {c['last'] or 'unknown'}" + (f" <sub>({md_escape(c['last_src'])})</sub>" if c["last_src"] else "") + " |",
          f"| Last reviewed | {as_date(p['last_reviewed'])} |", ""]

    gh = repo_info(snap)
    host = gh.get("host") or "GitHub"
    dc = snap.get("discord") or {}
    web = snap.get("website") or {}
    if snap:
        o += ["## Latest metrics", "", f"Checked {snap.get('checked_at')}.", ""]
        if gh:
            if gh.get("state") in ("ok", "archived"):
                rel = gh.get("latest_release") or {}
                o.append(f"- {host}: ⭐ {gh['stars']} stars · 🍴 {gh['forks']} forks · "
                         + (f"👀 {gh['watchers']} watchers · " if gh.get("watchers") is not None else "")
                         + (f"{gh['open_issues']} open issues · " if gh.get("open_issues") is not None else "")
                         + f"state `{gh['state']}`"
                         + (f" · latest release `{rel['tag']}` ({(rel.get('published_at') or 'undated')[:10]})" if rel else ""))
            else:
                o.append(f"- {host}: repository state `{gh.get('state')}` (HTTP {gh.get('http_status')})")
        for key, label in (("discord", "Discord"), ("fluxer", "Fluxer")):
            info = snap.get(key) or {}
            if not info:
                continue
            if info.get("state") == "ok":
                created = f", server created {info['guild_created']}" if info.get("guild_created") else ""
                o.append(f"- {label}: {info['members']} members, {info['online']} online "
                         f"(server “{md_escape(info.get('guild') or '')}”{created})")
            else:
                o.append(f"- {label}: invite state `{info.get('state')}`")
        if web:
            o.append(f"- Website: `{web.get('state')}`" + (f" (HTTP {web['http_status']})" if web.get("http_status") else ""))
        o.append("")
    label_s, pts = series_for(rows)
    if pts:
        o += [f"### {label_s.capitalize()} over time", "",
              f'<img src="../assets/sparklines/{p["id"]}-large.svg" alt="{label_s} over time" width="480" height="120">', ""]
    if rows:
        o += ["<details><summary>Recorded history</summary>", "",
              "| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |",
              "|---|---|---|---|---|---|---|---|---|"]
        for r in rows[-30:][::-1]:
            o.append("| " + " | ".join("" if r.get(k) is None else str(r[k]) for k in HISTORY_FIELDS) + " |")
        o += ["", "</details>", ""]

    caps = p.get("capabilities") or {}
    if caps:
        vocab = CAPABILITIES[p["category"]]
        o += ["## Capabilities", "", "Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown", "",
              "| Capability | State |", "|---|---|"]
        for key, label in vocab.items():
            if key in caps:
                o.append(f"| {label} | {CAP_VALUES[caps[key]]} |")
        o.append("")
    if p.get("red_flags"):
        o += ["## ⚠️ Things to be careful about", ""] + [f"- {md_escape(f)}" for f in p["red_flags"]] + [""]
    events = sorted(p.get("events") or [], key=lambda e: as_date(e["date"]), reverse=True)
    if events:
        o += ["## Timeline", ""]
        for ev in events:
            text = md_escape(ev["note"])
            if ev.get("url"):
                text = f"{text} ([source]({md_url(ev['url'])}))"
            o.append(f"- **{as_date(ev['date'])}** · {ev['type']} · {text}")
        o.append("")
    if p.get("notes"):
        o += ["## Notes", "", block_escape(p["notes"]), ""]
    o += ["---", "",
          "<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with "
          "Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). "
          f"Data: [`data/projects/{p['id']}.yml`](../data/projects/{p['id']}.yml) · "
          f"[`data/history/{p['id']}.csv`](../data/history/{p['id']}.csv). "
          f"Something wrong? [Report an update]({REPO_URL}/issues/new?template=update-project.yml&title=%5BUpdate%5D+{p['id']}&project={p['id']}).</sub>", ""]
    return "\n".join(o)


def replace_section(text: str, name: str, content: str) -> str:
    pattern = re.compile(rf"(<!-- tracker:{name} -->\n).*?(<!-- /tracker:{name} -->)", re.S)
    if text.count(f"<!-- tracker:{name} -->") != 1 or text.count(f"<!-- /tracker:{name} -->") != 1:
        raise SystemExit(f"README.md must contain each <!-- tracker:{name} --> marker exactly once")
    if not pattern.search(text):
        raise SystemExit(f"README.md is missing the <!-- tracker:{name} --> ... <!-- /tracker:{name} --> markers")
    return pattern.sub(lambda m: m.group(1) + content.rstrip("\n") + "\n" + m.group(2), text)


def valid_projects_or_exit() -> list[dict]:
    projects = load_projects()
    today = utc_today()
    errs = list(LOAD_ERRORS) + [e for p in projects for e in validate_project(p, today)]
    if errs:
        for e in errs:
            print(f"ERROR {e}")
        raise SystemExit("Fix the validation errors first (python scripts/tracker.py validate)")
    return projects


def cmd_render(args) -> int:
    projects = valid_projects_or_exit()
    snapshot = load_snapshot()
    ctx = build_context(projects, snapshot)
    changed: list[str] = []
    expected_files = set()
    for c in ctx:
        pid = c["p"]["id"]
        page = PAGES_DIR / f"{pid}.md"
        expected_files.add(page)
        write_if_changed(page, render_page(c), changed, args.check)
        label_s, pts = series_for(c["rows"])
        if pts:
            for suffix, w, h, axes in (("", 100, 22, False), ("-large", 480, 120, True)):
                svg = SPARK_DIR / f"{pid}{suffix}.svg"
                expected_files.add(svg)
                write_if_changed(svg, sparkline_svg(pts, w, h, label_s, axes), changed, args.check)
    for folder, pattern in ((PAGES_DIR, "*.md"), (SPARK_DIR, "*.svg")):
        for stale in folder.glob(pattern):
            if stale not in expected_files:
                changed.append(f"{stale.relative_to(ROOT)} (stale)")
                if not args.check:
                    stale.unlink()
    text = README.read_text(encoding="utf-8")
    new = replace_section(text, "stats", render_stats(ctx, snapshot))
    new = replace_section(new, "list", render_list(ctx))
    new = replace_section(new, "timeline", render_timeline(ctx))
    write_if_changed(README, new, changed, args.check)
    if args.check and changed:
        print("Generated files are out of date. Run: python scripts/tracker.py render")
        for f in changed:
            print(f"  {f}")
        return 1
    print(f"rendered {len(ctx)} project(s); {len(changed)} file(s) changed")
    return 0


def cmd_report(_args) -> int:
    projects = valid_projects_or_exit()
    snapshot = load_snapshot()
    ctx = build_context(projects, snapshot)
    today = ref_date(snapshot)
    print(f"Reference date: {today} (snapshot refreshed_at)\n")
    for c in sorted(ctx, key=lambda c: c["p"]["id"]):
        p, snap = c["p"], c["snap"]
        issues = []
        reviewed = as_date(p["last_reviewed"])
        if (today - reviewed).days > 30:
            issues.append(f"not reviewed for {(today - reviewed).days} days")
        gh, dc, web = repo_info(snap), snap.get("discord") or {}, snap.get("website") or {}
        if gh and gh.get("state") not in ("ok",):
            issues.append(f"repo state {gh.get('state')}")
        slug = repo_slug(p) or (forge_repo(p) or ("", ""))[1]
        if gh.get("full_name") and slug and gh["full_name"].lower() != slug.lower():
            issues.append(f"repo moved to {gh['full_name']} — update links.repo")
        for key in ("github", "forge", "discord", "fluxer"):
            if (snap.get(key) or {}).get("fetch_error"):
                issues.append(f"{key} fetch failed ({snap[key]['fetch_error']}), showing last known values")
        if dc.get("expires_at"):
            issues.append(f"discord invite expires {dc['expires_at'][:10]} — find a permanent invite")
        if dc and dc.get("state") != "ok":
            issues.append(f"discord invite {dc.get('state')}")
        fx = snap.get("fluxer") or {}
        if fx and fx.get("state") != "ok":
            issues.append(f"fluxer invite {fx.get('state')}")
        if web and web.get("state") == "down":
            issues.append("website down")
        if not snap:
            issues.append("never refreshed")
        if c["status"] in ("stale", "inactive", "unknown") and p.get("status") == "auto":
            issues.append(f"computed status {c['status']} — confirm or find newer activity")
        if p["maturity"] == "unknown":
            issues.append("maturity unknown")
        flag = "!!" if issues else "ok"
        print(f"{flag:2} {p['id']:32} {STATUS[c['status']][1]:12} {MATURITY[p['maturity']][1]:12} "
              f"last={c['last'] or '-'}  {'; '.join(issues)}")
    known = {p["id"] for p in projects}
    for csv_path in sorted(HISTORY_DIR.glob("*.csv")):
        if csv_path.stem not in known:
            print(f"!! orphaned history file {csv_path.relative_to(ROOT)} (no matching project; rename or delete)")
    return 0


NEW_TEMPLATE = """id: {id}
name: {name}
category: multiplayer  # multiplayer | coop | scripthook | framework | research | tooling
summary: One neutral sentence about what it is (max 180 characters).
source: unknown  # open | closed | mixed | unknown
license:
languages: []
links:
  repo:
  website:
  discord:
  fluxer:
maturity: unknown  # unknown | concept | prototype | early-alpha | alpha | beta | released
maturity_note:
capabilities: {{}}
status: auto  # auto | removed | discontinued
status_note:
dates:
  first_seen: {today}
  first_seen_via: manual addition
  created:
  created_source:
events: []
red_flags: []
last_reviewed: {today}
"""


def cmd_new(args) -> int:
    pid = args.id
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", pid):
        raise SystemExit("id must be lowercase kebab-case")
    path = PROJECTS_DIR / f"{pid}.yml"
    if path.exists():
        raise SystemExit(f"{path} already exists")
    path.write_text(NEW_TEMPLATE.format(id=pid, name=pid, today=utc_today()), encoding="utf-8", newline="\n")
    print(f"created {path.relative_to(ROOT)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    r = sub.add_parser("refresh")
    r.add_argument("--only", nargs="+")
    rd = sub.add_parser("render")
    rd.add_argument("--check", action="store_true")
    sub.add_parser("report")
    n = sub.add_parser("new")
    n.add_argument("id")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    return {"validate": cmd_validate, "refresh": cmd_refresh, "render": cmd_render,
            "report": cmd_report, "new": cmd_new}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
