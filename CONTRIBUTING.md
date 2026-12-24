# Contributing

Thanks for helping keep this GTA VI multiplayer & modding tracker accurate. Two ways to contribute:

1. **Issue forms (no Git needed):** [suggest a project](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=add-project.yml) or [report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml).
2. **Pull request:** add or edit **one YAML file per project** in [`data/projects/`](data/projects). Do not edit `README.md` tables, `projects/*.md`, `data/history/`, `data/snapshot.json` or `assets/sparklines/`; they are generated after merge.

## What belongs here

| In scope | Not in scope |
|---|---|
| Multiplayer platforms (client/server) | Individual mods (cars, skins, maps, scripts) |
| Co-op mods | Cheats, mod menus or exploits for online play |
| Script hooks, ASI / mod loaders | "Free GTA 6 PC download" or cracks |
| Scripting frameworks, SDKs, runtimes | Fan remakes in other engines |
| Native databases, reverse-engineering research | Pure news or fan sites |
| Modding tools (archives, assets, formats), server tools | PC ports / compatibility layers, leaked builds, decompiled game code (never linked) |

A project only needs to exist publicly (repository, website, Discord, announcement). Vaporware is fine; this list exists to show what happens to it. Listing is never an endorsement.

## Entry format

Create `data/projects/<id>.yml` (or run `python scripts/tracker.py new <id>`). The `id` is lowercase kebab-case and matches the file name.

```yaml
id: example-mp
name: Example MP
category: multiplayer        # multiplayer | coop | scripthook | framework | research | tooling
summary: Neutral one-sentence description (max 180 characters).
description: |               # optional, longer, shown on the detail page
  ...
source: open                 # open | closed | mixed | unknown
license: MIT                 # optional
languages: [C++, Lua]        # optional
aliases: [ExMP]              # optional, other names
links:                       # at least one; repos on GitHub, gitlab.com and Forgejo/Gitea hosts (https://HOST/OWNER/REPO) get automatic metrics
  repo: https://github.com/example/example-mp
  website: https://example.com
  discord: https://discord.gg/abcdef   # project's own permanent invite → automatic member count
  fluxer: https://fluxer.gg/abcdef     # same for Fluxer
  docs:
  forum:
  other:
    - label: Announcement video
      url: https://www.youtube.com/watch?v=...
maturity: prototype          # unknown | concept | prototype | early-alpha | alpha | beta | released
maturity_note: Two clients can see each other on foot; no vehicles yet.
capabilities:                # keys depend on the category, values: done | partial | planned | no | unknown
  player_sync: partial
  vehicle_sync: planned
status: auto                 # auto (computed) | removed | discontinued (needs status_note)
status_note:
dates:
  first_seen: 2026-12-16     # when this list first recorded it; never change it later
  first_seen_via: issue #12  # how it was found
  created: 2026-06-01        # earliest public evidence, if older than the repo
  created_source: https://...
events:                      # dated signs of activity, newest first
  - date: 2026-12-01
    type: announcement       # commit | release | announcement | website | discord | video | news | forum | removed | created | other
    note: Devlog 3 shows vehicle sync.
    url: https://...
red_flags:                   # optional, factual
  - Closed-source launcher download.
last_reviewed: 2026-12-16
```

### Maturity scale

| Value | Meaning |
|---|---|
| `concept` | Announced or described only; no public code or footage of it working. |
| `prototype` | Proof of concept or early code; core features not working end-to-end. |
| `early-alpha` | Core feature works in a limited way (e.g. two players see each other). |
| `alpha` | Usable by testers; many features missing or unstable. |
| `beta` | Feature-complete for its scope; public testing, known bugs. |
| `released` | Stable public release that end users can actually use. |

Judge from **evidence** (code, builds, unedited footage), not from roadmaps. When in doubt, pick the lower level and explain in `maturity_note`.

### Capability keys

- **multiplayer, coop:** `player_sync`, `vehicle_sync`, `npc_sync`, `combat_sync`, `world_sync`, `dedicated_server`, `server_scripting`, `client_scripting`, `custom_assets`, `voice_chat`, `text_chat`, `launcher`, `server_browser`, `anti_cheat`, `public_test`
- **scripthook, framework:** `native_invocation`, `script_threads`, `asi_loading`, `plugin_api`, `hot_reload`, `native_db`, `docs`, `public_release`
- **research:** `native_names`, `native_signatures`, `documentation`, `browser_ui`, `machine_readable`
- **tooling:** `archive_read`, `archive_write`, `asset_view`, `asset_export`, `asset_import`, `public_release`

### Status

Leave `status: auto`. The status is computed from the most recent of: last commit, latest release, and the newest entry in `events`. Use `removed` or `discontinued` only with evidence in `status_note`. Archived repositories are detected automatically.

## Local checks

```sh
pip install -r requirements.txt
python scripts/tracker.py validate
python scripts/tracker.py refresh --only <id>   # optional, needs network; uses GITHUB_TOKEN or gh auth
python scripts/tracker.py render
```

## Tone

Neutral and factual. No advertising, no download links pitched to users, no judgments about people. If you are affiliated with a project, say so in the PR or issue.
