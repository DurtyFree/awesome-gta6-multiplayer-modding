# Mod Loader Ext

> Extension DLL for the VIctory/Darner ports' mods folder that serves rebuilt .rpf archives and loose files over game paths without writing to the game install.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

mod_loader_ext.dll adds an archive and loose-file layer to the port's existing DLL mods folder. Each data mod is a subfolder with optional mod.json, rpf/ and files/ directories; later folders win on conflicts and a .disabled marker skips a mod.
It switches off the archive signature check in memory. The author's DualSense input mod is the first mod that depends on it.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | v0.1.0 with one documented test run on 2026-12-06 (VIctory-xmem fork under Proton) in which both redirects worked. All activity happened on a single day. |
| Source | 🔓 Open source (MIT) |
| Languages | C++ |
| Repo | <https://github.com/mexht/mod-loader-ext> |
| DualSense input mod (uses it) | <https://github.com/mexht/dualsense-input-mod> |
| Created | 2026-12-06 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search))</sub> |
| Last sign of activity | 2026-12-06 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.1.0` (2026-12-06)

### Stars over time

<img src="../assets/sparklines/mod-loader-ext-large.svg" alt="stars over time" width="480" height="120">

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
| ASI / plugin loading | ❌ |
| Documentation | 🟨 |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Patches the game's archive signature check in memory.
- Requires an unofficial PC port (VIctory/Darner) of a leaked console build.

## Timeline

- **2026-12-06** · release · v0.1.0 released. ([source](https://github.com/mexht/mod-loader-ext/releases/tag/v0.1.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/mod-loader-ext.yml`](../data/projects/mod-loader-ext.yml) · [`data/history/mod-loader-ext.csv`](../data/history/mod-loader-ext.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+mod-loader-ext&project=mod-loader-ext).</sub>
