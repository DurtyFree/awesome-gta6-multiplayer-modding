# 6to5m

> Rust CLI and MCP server (6ixpack) that extracts GTA VI (Xbox Series) RPF9 assets and converts maps, vehicles, weapons and peds into GTA V / FiveM formats.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

Reads RPF9 archives from the user's own copy and writes ready-to-stream FiveM resources: terrain, buildings, interiors as MLOs, collision (ybn), placements (ymap/ytyp), paths, navmesh, lights, textures (ytd) and models (ydr/yft), plus single-vehicle, weapon and ped conversions. Also extracts audio, textures (including BCPack) and models to OBJ/GLB. Every CLI command is exposed as an MCP tool for AI agents. Vendors SixNG and builds on bcpack-rs, rpf9-explorer, OpenRPF9, CodeWalker and others with credits. No game files are included.

## At a glance

| | |
|---|---|
| Status | 🟡 **Slowing** — Last sign of activity 31-90 days ago. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Large feature list and outputs are checked against a CodeWalker loader, but the README marks most GTA V / FiveM outputs (vehicles, weapons, peds, MLOs, LODs) as not yet tested in game. No releases (build from source). No push since 2026-11-23. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Rust |
| Also known as | 6ixpack |
| Repo | <https://github.com/DesignWithTommy/6to5m> |
| Created | 2026-11-22 <sub>(https://github.com/DesignWithTommy/6to5m)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (Ahmet-Dedeler/awesome-gta6-reverse-engineering))</sub> |
| Last sign of activity | 2026-11-23 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 26 stars · 🍴 6 forks · 👀 1 watchers · 1 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/6to5m-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 26 | 6 | 1 |  |  |  |  |  |
| 2026-12-21 | 25 | 6 | 1 |  |  |  |  |  |
| 2026-12-18 | 24 | 6 | 1 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | ✅ |
| Write / repack archives | ❌ |
| View assets | ❌ |
| Export assets | ✅ |
| Import / replace assets | ❌ |
| Public release | ❌ |

## ⚠️ Things to be careful about

- Converts Rockstar game assets for use in another game; redistributing converted assets may raise IP issues.
- Commit history of 2026-11-23 briefly contained a launcher for running a dumped Xbox executable on Windows (since moved to a separate repository, not linked here).
- The GTA V part reads GTA V decryption keys from the user's own GTA5.exe at run time.

## Timeline

- **2026-11-23** · commit · Last push; a launcher component that had been added the same day was moved out of the repository. ([source](https://github.com/DesignWithTommy/6to5m/commits/main))
- **2026-11-22** · created · Repository created. ([source](https://github.com/DesignWithTommy/6to5m))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/6to5m.yml`](../data/projects/6to5m.yml) · [`data/history/6to5m.csv`](../data/history/6to5m.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+6to5m&project=6to5m).</sub>
