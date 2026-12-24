# NextGenM

> Open FiveM-style multiplayer for GTA VI on jailbroken PS5: Rust server with Lua resources, a C client core and a PS5 launcher app.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

NextGenM runs "standard" servers (one shared world) and "modded" servers with FiveM-style Lua resources, downloads and client scripts. Players on a jailbroken PS5 (game build PPSA38500 01.002.001) start a launcher app that boots GTA VI connected to a server.
Xbox and PC clients are prepared but not available.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | README status table: on the console, other players appear as characters that walk, run and drive, and players can ride in each other's cars; script-driven features are written but not yet tested on the console. Three releases (v0.1.0 to v2.1.0) between 2026-12-13 and 2026-12-15. |
| Source | 🔓 Open source (MIT) |
| Languages | C++, Rust, Lua |
| Repo | <https://github.com/skbenni/NextGenM> |
| Website | <https://skbenni.github.io/NextGenM/> |
| Created | 2026-12-13 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-19 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 7 stars · 🍴 1 forks · 👀 0 watchers · 7 open issues · state `ok` · latest release `v2.1.0` (2026-12-15)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/nextgenm-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 7 | 1 | 0 |  |  |  |  |  |
| 2026-12-21 | 7 | 1 | 0 |  |  |  |  |  |
| 2026-12-17 | 3 | 1 | 0 |  |  |  |  |  |
| 2026-12-16 | 3 | 1 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | ✅ |
| Vehicle sync | 🟨 |
| Weapon & combat sync | 🗓️ |
| Dedicated server | ✅ |
| Server-side scripting API | ✅ |
| Client-side scripting API | 🟨 |
| Text chat | 🟨 |
| Launcher / client | ✅ |
| Server browser | ✅ |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Requires a jailbroken PS5 and console payloads.
- Server install script is piped into 'sudo bash'.
- Version 2.1.0 published two days after the repository was created.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/nextgenm.yml`](../data/projects/nextgenm.yml) · [`data/history/nextgenm.csv`](../data/history/nextgenm.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+nextgenm&project=nextgenm).</sub>
