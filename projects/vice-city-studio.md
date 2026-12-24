# Vice City Studio

> All-in-one Windows modding app for GTA VI (Xbox build on PC): vehicle, part, character, outfit, map, menu and lighting editors, archive browser, mod manager and save editor.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

WinUI 3 app with a Rust model backend, a C++ mod loader that also runs Lua scripts, and plugin support. Bundles a modified vicerpf for archives and a modified copy of Save Garage's engine for its save editor. Mods live in their own folder; the loader adds winmm.dll to the game folder and disables the archive signature check in memory while the game runs. States it contains no game files or keys.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Seven releases in three days (v0.1.0 to v0.5.1, 2026-12-13 to 2026-12-15); README calls it an early version. Feature claims are broad and unverified; requires the Xbox build run on PC through compatibility layers. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | C#, Rust, C++, Python |
| Repo | <https://github.com/DVS-code/Vice-City-Studio> |
| Created | 2026-12-13 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta6 modding"))</sub> |
| Last sign of activity | 2026-12-24 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 12 stars · 🍴 2 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.6.9` (2026-12-24)

### Stars over time

<img src="../assets/sparklines/vice-city-studio-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 12 | 2 | 0 |  |  |  |  |  |
| 2026-12-21 | 6 | 0 | 0 |  |  |  |  |  |
| 2026-12-18 | 3 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | ✅ |
| Write / repack archives | 🟨 |
| View assets | ✅ |
| Export assets | ✅ |
| Import / replace assets | 🟨 |
| Public release | ✅ |

## ⚠️ Things to be careful about

- Installer is unsigned; README tells users to bypass the Windows SmartScreen warning.
- PS5 save editing sends the save file and PSN account ID to a third-party online service (GarlicSaves).
- Mod loader disables the game's archive signature check in memory; README says story mode only.
- Mods can include scripts and buttons that start external programs.

## Timeline

- **2026-12-24** · release · v0.6.9. ([source](https://github.com/DVS-code/Vice-City-Studio/releases))
- **2026-12-15** · release · v0.5.1: menu and folder migration hotfix. ([source](https://github.com/DVS-code/Vice-City-Studio/releases/tag/v0.5.1))
- **2026-12-13** · release · v0.1.0: first release. ([source](https://github.com/DVS-code/Vice-City-Studio/releases/tag/v0.1.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vice-city-studio.yml`](../data/projects/vice-city-studio.yml) · [`data/history/vice-city-studio.csv`](../data/history/vice-city-studio.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vice-city-studio&project=vice-city-studio).</sub>
