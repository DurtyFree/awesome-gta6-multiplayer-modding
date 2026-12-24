# VIMP (getvimp.com)

> Small open-source GTA VI multiplayer for the VODKA layer: ASI client plugin, Node.js server with JavaScript resources, launcher and a central server list.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

VIMP (Vice-City-Multiplayer organisation) installs a VIMP.asi plugin into VODKA's mods folder and joins servers picked in its launcher. Servers run on Node.js or Docker, are listed in a central server list and can push mod folders and server-side JavaScript resources.
Not related to VI:MP (vimp.app) or VI:MP by SuccessorFX.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Eleven releases (v0.3.0 to v0.10.1) all on 2026-12-13; README documents joining, /tp into another player's car as passenger, chat commands and a bot client for testing. No independent gameplay footage found. |
| Source | 🔓 Open source (Apache-2.0) |
| Languages | TypeScript |
| Repo | <https://github.com/Vice-City-Multiplayer/VIMP> |
| Website | <https://getvimp.com> |
| Docs | <https://docs.getvimp.com> |
| Discord (temporary invite, expires 2027-01-13) | <https://discord.gg/Tv7yppXmz> |
| Created | 2026-12-12 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search / GitHub search))</sub> |
| Last sign of activity | 2026-12-14 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 5 stars · 🍴 3 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.10.1` (2026-12-13)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/vimp-getvimp-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 5 | 3 | 0 |  |  |  |  |  |
| 2026-12-21 | 3 | 3 | 0 |  |  |  |  |  |
| 2026-12-17 | 2 | 3 | 0 |  |  |  |  |  |
| 2026-12-16 | 2 | 3 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | 🟨 |
| Vehicle sync | 🟨 |
| Dedicated server | ✅ |
| Server-side scripting API | ✅ |
| Custom asset streaming | 🟨 |
| Text chat | ✅ |
| Launcher / client | ✅ |
| Server browser | ✅ |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Server installer is piped from the website into 'sudo bash'.
- Servers push native .asi mods into players' game folders.
- Requires an unofficial PC port of a leaked console build.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vimp-getvimp.yml`](../data/projects/vimp-getvimp.yml) · [`data/history/vimp-getvimp.csv`](../data/history/vimp-getvimp.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vimp-getvimp&project=vimp-getvimp).</sub>
