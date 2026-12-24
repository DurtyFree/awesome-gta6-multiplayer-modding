# ScriptHookVI (nanoeray)

> ScriptHookV-style C++ script hook for GTA VI (Xbox build 930.048.020) under the darner, larp and VIctory runtimes, with the NativeTrainerVI menu and Lua mods.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

ScriptHookVI finds the game's natives at run time, runs mods on the game's own script thread and offers a ScriptHookV-style C++ API (scriptRegister, WAIT, nativeCall, invoke). It ships NativeTrainerVI, an F4 trainer in five languages that also runs Lua mods.
Since v0.10 it includes ViceHook's features (MIT, credited) and names for all 6,829 natives; the native names are provisional. Not related to modpapi's ScriptHook VI. VINet builds on it.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Releases v0.7.0 to v0.10.0 (2026-12-06 to 2026-12-16); README status table lists many trainer features confirmed in game on darner and larp, with some still experimental. Tied to one game build. |
| Source | 🔓 Open source (MIT) |
| Languages | C++, Lua |
| Repo | <https://github.com/nanoeray/ScriptHookVI> |
| Docs | <https://github.com/nanoeray/ScriptHookVI/blob/main/docs/DEVELOPING.md> |
| Created | 2026-12-06 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-16 <sub>(release v0.10.0)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 5 stars · 🍴 2 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.10.0` (2026-12-16)

### Stars over time

<img src="../assets/sparklines/scripthookvi-nanoeray-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 5 | 2 | 0 |  |  |  |  |  |
| 2026-12-21 | 5 | 2 | 0 |  |  |  |  |  |
| 2026-12-17 | 5 | 2 | 0 |  |  |  |  |  |
| 2026-12-16 | 5 | 1 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ✅ |
| Script threads / fibers | ✅ |
| ASI / plugin loading | ✅ |
| Plugin / SDK API | ✅ |
| Bundled native names / DB | 🟨 |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Unsigned proxy DLLs (xinput1_4.dll / winmm.dll) loaded by the runtime.
- Requires an unofficial PC port of a leaked console build.
- One of its target runtimes (larp) was taken down on GitHub by a Take-Two DMCA notice dated 2026-12-15.
- Name collides with other unrelated "ScriptHookVI" projects.

## Timeline

- **2026-12-16** · release · v0.10.0 merges ViceHook's SDK and features. ([source](https://github.com/nanoeray/ScriptHookVI/releases/tag/v0.10.0))
- **2026-12-10** · release · v0.9.0 released. ([source](https://github.com/nanoeray/ScriptHookVI/releases/tag/v0.9.0))
- **2026-12-06** · release · v0.7.0, first release. ([source](https://github.com/nanoeray/ScriptHookVI/releases/tag/v0.7.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/scripthookvi-nanoeray.yml`](../data/projects/scripthookvi-nanoeray.yml) · [`data/history/scripthookvi-nanoeray.csv`](../data/history/scripthookvi-nanoeray.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+scripthookvi-nanoeray&project=scripthookvi-nanoeray).</sub>
