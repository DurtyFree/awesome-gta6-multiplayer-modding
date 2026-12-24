# VINet

> .NET Framework 4.8 script host for GTA VI in the style of ScriptHookVDotNet, running C# mods with hot reload as an .asi on ScriptHookVI (nanoeray).

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

VINet is an .asi plugin for ScriptHookVI that starts the .NET runtime in the game and gives C# scripts typed native calls (about 110, each marked confirmed, observed or guessed), a small SHVDN-style API, coroutines, async ped spawning and an overlay.
It was tested on build 1.0.2.1 under larp with ScriptHookVI v0.8.1 and describes itself as early groundwork with breaking changes expected.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Works in game for a limited set of natives per the README; first release v0.1.0 on 2026-12-15. |
| Source | 🔓 Open source (MIT) |
| Languages | C#, C++ |
| Repo | <https://github.com/Kassiter/VINet> |
| ScriptHookVI (nanoeray), required base | <https://github.com/nanoeray/ScriptHookVI> |
| Created | 2026-12-08 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-15 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 2 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.1.0` (2026-12-15)

### Stars over time

<img src="../assets/sparklines/vinet-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 1 | 2 | 0 |  |  |  |  |  |
| 2026-12-21 | 1 | 2 | 0 |  |  |  |  |  |
| 2026-12-17 | 1 | 2 | 0 |  |  |  |  |  |
| 2026-12-16 | 1 | 1 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | 🟨 |
| Script threads / fibers | ✅ |
| Plugin / SDK API | 🟨 |
| Hot reload | ✅ |
| Documentation | 🟨 |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-15** · release · v0.1.0, first release. ([source](https://github.com/Kassiter/VINet/releases/tag/v0.1.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vinet.yml`](../data/projects/vinet.yml) · [`data/history/vinet.csv`](../data/history/vinet.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vinet&project=vinet).</sub>
