# ScriptHookVI (jamubc)

> Rust Lua script engine injected into the GTA VI process; ships no game addresses or native names, with a companion Lua trainer (NativeTrainerVI).

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

The library runs Lua scripts inside a process: memory read/write, function calls, signature scanning, overlay drawing and a menu library. The repository is engine-only and contains no game-specific data; the build optionally compiles one source file that is not published.
It is developed under Wine on Linux; Windows is unverified per the README. NativeTrainerVI is a trainer written for it.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | No releases; activity limited to 2026-11-25 and 2026-11-26. Game-specific parts (addresses, natives) are not published. |
| Source | 🔓 Open source (MIT) |
| Languages | Rust, Lua |
| Repo | <https://github.com/jamubc/ScriptHookVI> |
| Docs | <https://docs.page/jamubc/ScriptHookVI> |
| NativeTrainerVI | <https://github.com/jamubc/NativeTrainerVI> |
| Created | 2026-11-25 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-11-26 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/scripthookvi-lua-jamubc-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-17 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-16 | 1 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ❌ |
| Script threads / fibers | 🟨 |
| Bundled native names / DB | ❌ |
| Documentation | ✅ |
| Public binary release | ❌ |

## ⚠️ Things to be careful about

- Generic process injector (ScriptHookVI-inject.exe) with arbitrary memory read/write.
- Name collides with other unrelated "ScriptHookVI" projects.

## Timeline

- **2026-11-26** · commit · Last push; companion NativeTrainerVI pushed the same day. ([source](https://github.com/jamubc/ScriptHookVI))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/scripthookvi-lua-jamubc.yml`](../data/projects/scripthookvi-lua-jamubc.yml) · [`data/history/scripthookvi-lua-jamubc.csv`](../data/history/scripthookvi-lua-jamubc.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+scripthookvi-lua-jamubc&project=scripthookvi-lua-jamubc).</sub>
