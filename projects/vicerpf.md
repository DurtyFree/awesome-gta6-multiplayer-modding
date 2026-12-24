# vicerpf

> OpenIV-style desktop app, CLI, TUI and library for GTA VI RPF9 archives (Xbox build): extract, search, convert and repack files, then build and install mods.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

By the author of ViceHook. Also available as a Rust crate, Python module and MCP server. Reads keys and cipher tables from the user's own executable; README instructions target the Xbox Series 1.0.2.1 build under PC compatibility layers.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Frequent releases (v0.4.0 on 2026-12-17); decrypts and rewrites archives; its mod loader DLL for rebuilt archives moved to a separate repository (vicerpf-modloader) on 2026-12-16. Targets the Xbox build run through PC compatibility layers. |
| Source | 🔓 Open source (MIT) |
| Languages | Rust |
| Repo | <https://github.com/0x000NULL/vicerpf> |
| Website | <https://projects.ethanaldrich.net/vicerpf/> |
| ViceHook Discord (author's server) | <https://discord.gg/JMUHz5CDF3> |
| vicerpf-modloader (mod loader split out of vicerpf) | <https://github.com/0x000NULL/vicerpf-modloader> |
| Created | 2026-12-01 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-24 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 40 stars · 🍴 8 forks · 👀 0 watchers · 7 open issues · state `ok` · latest release `v0.11.0` (2026-12-24)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/vicerpf-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 40 | 8 | 0 |  |  |  |  |  |
| 2026-12-21 | 34 | 7 | 0 |  |  |  |  |  |
| 2026-12-17 | 22 | 5 | 0 |  |  |  |  |  |
| 2026-12-16 | 16 | 5 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | ✅ |
| Write / repack archives | ✅ |
| View assets | ✅ |
| Export assets | ✅ |
| Import / replace assets | ✅ |
| Public release | ✅ |

## Timeline

- **2026-12-24** · release · v0.11.0 moves GTA V assets into GTA VI archives. ([source](https://github.com/0x000NULL/vicerpf/releases))
- **2026-12-17** · release · v0.4.0: mod install from zip, mod loader split into its own repository (vicerpf-modloader), build attestations for release files. ([source](https://github.com/0x000NULL/vicerpf/releases/tag/v0.4.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vicerpf.yml`](../data/projects/vicerpf.yml) · [`data/history/vicerpf.csv`](../data/history/vicerpf.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vicerpf&project=vicerpf).</sub>
