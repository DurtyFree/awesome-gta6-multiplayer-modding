# GTA6Coop (LiShuting-awa)

> ViceHook ASI client, Node.js UDP relay server, web dashboard and WPF launcher that let players on one server see each other in GTA VI on the LARP compatibility layer.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

GTA6Coop (README in Chinese, with an English version) has an in-game server browser (F7), position/heading sync at 20 Hz, walk/run animation sync, remote players' vehicles and a visual-only copy of held weapons (v1.1). The Node.js relay forwards state between players without authoritative simulation (default up to 8 players), and a read-only web dashboard shows players, tracks and traffic. A launcher adds LAN discovery and per-character save backups.
Missions, story and save sync are explicitly out of scope. The plugin refuses to load on anything other than the Xbox Series v1.0.2.1 executable.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Version 1.2.0 per the changelog with screenshots of the in-game server browser, HUD and dashboard, but no footage of two players together and no GitHub releases; clients get a zip from the server host. |
| Source | 🔓 Open source (MIT) |
| Languages | C++, JavaScript, C# |
| Repo | <https://github.com/LiShuting-awa/GTA6Coop> |
| Docs | <https://github.com/LiShuting-awa/GTA6Coop/blob/master/README.en.md> |
| Created | 2026-12-10 <sub>(GitHub repository creation date; changelog 1.0.0 dated 2026-12-10)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta6 coop" --sort stars))</sub> |
| Last sign of activity | 2026-12-13 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 0 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/gta6coop-lishuting-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 0 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 0 | 0 | 0 |  |  |  |  |  |
| 2026-12-18 | 0 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | 🟨 |
| Vehicle sync | 🟨 |
| Weapon & combat sync | ❌ |
| Dedicated server | ✅ |
| Launcher / client | ✅ |
| Server browser | ✅ |
| Anti-cheat | ❌ |
| Publicly playable build | ❌ |

## ⚠️ Things to be careful about

- Repository contains prebuilt ViceHook.dll and ViceMenu.asi binaries (vendored from ViceHook, MIT).
- No GitHub releases; the client zip is passed around by server hosts.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-13** · commit · Native WPF + WebView2 launcher replaces the Node SEA executable. ([source](https://github.com/LiShuting-awa/GTA6Coop/commits/master))
- **2026-12-11** · other · Changelog version 1.2.0. ([source](https://github.com/LiShuting-awa/GTA6Coop/blob/master/CHANGELOG.md))
- **2026-12-10** · created · Repository created; changelog versions 1.0.0 and 1.1.0. ([source](https://github.com/LiShuting-awa/GTA6Coop))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/gta6coop-lishuting.yml`](../data/projects/gta6coop-lishuting.yml) · [`data/history/gta6coop-lishuting.csv`](../data/history/gta6coop-lishuting.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+gta6coop-lishuting&project=gta6coop-lishuting).</sub>
