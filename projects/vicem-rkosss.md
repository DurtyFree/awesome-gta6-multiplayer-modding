# ViceM (RK-Osss)

> Private-source "FiveM for GTA VI" project with a Lua 5.4 dedicated server and launcher; only a public status page and an update channel hosting a closed launcher EXE.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

The vicem-status page describes a dedicated server with Lua 5.4 resources, net events and SQLite, an in-game client where players see each other with name tags, chat, spawn and teleport, a native bridge for scripts, and a launcher with a public server list. Vehicle sync between players, UDP transport and hardened internet play are listed as not done. The source is private.
Vicem_Update is the launcher's update channel: it holds vicem-launcher.exe (about 19 MB, with embedded mods and resources) and a version file; commit messages (Spanish) mention VODKA runner detection and car interpolation up to v0.2.20.
No evidence ties it to TeamViceM/ViceM-Project (different authors, licences and architecture) or to vicem.gg (tracked as vicem).

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Self-described pre-alpha; players reportedly see each other, chat and drive locally, but the source is private and no footage or independent report was found. |
| Source | 🔒 Closed source |
| Languages | Lua |
| Repo | <https://github.com/RK-Osss/vicem-status> |
| Launcher update channel (Vicem_Update) | <https://github.com/RK-Osss/Vicem_Update> |
| Created | 2026-12-10 <sub>(GitHub creation date of RK-Osss/vicem-status)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "vicem"))</sub> |
| Last sign of activity | 2026-12-13 <sub>(commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 0 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/vicem-rkosss-large.svg" alt="stars over time" width="480" height="120">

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
| Dedicated server | ✅ |
| Server-side scripting API | 🟨 |
| Client-side scripting API | 🟨 |
| Text chat | 🟨 |
| Launcher / client | ✅ |
| Server browser | 🟨 |

## ⚠️ Things to be careful about

- Closed launcher executable (vicem-launcher.exe) committed to a repository and self-updated from it; source private.
- Same name as the unrelated VICEM (vicem.gg), TeamViceM/ViceM-Project and several ViceMP projects.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-13** · commit · Launcher v0.2.20 pushed to the update channel (car driven by velocity). ([source](https://github.com/RK-Osss/Vicem_Update/commits/main))
- **2026-12-13** · release · Launcher v0.2.4 release (v0.2.0 to v0.2.4 from 2026-12-12). ([source](https://github.com/RK-Osss/Vicem_Update/releases/tag/v0.2.4))
- **2026-12-10** · website · Public status page and roadmap published. ([source](https://github.com/RK-Osss/vicem-status))

## Notes

The status page's MIT licence covers the page only.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vicem-rkosss.yml`](../data/projects/vicem-rkosss.yml) · [`data/history/vicem-rkosss.csv`](../data/history/vicem-rkosss.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vicem-rkosss&project=vicem-rkosss).</sub>
