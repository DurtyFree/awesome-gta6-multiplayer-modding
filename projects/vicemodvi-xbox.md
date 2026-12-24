# ViceModVI - Xbox

> Rust Windows viewer and CLI for GTA VI Xbox Series RPF9 archives and TTPF texture pools with mesh/texture preview, OBJ/DDS/PNG export and texture replacement.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

Desktop viewer and CLI built from one Rust workspace, with vendored RPF9 reader crates from gta6-resource-tools. Follows materials to their textures across archives and pools, stages replacement images on the model, and writes verified archive copies through the CLI. Documented against Xbox Series build 1.0.2.1; PS5 and PC formats not yet supported.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | One release (v1.0.0-beta, 2026-11-23); browse, preview, export and single-texture replacement copies work offline per README; loading the modified copies in the game is untested and the RPF9 path table is unresolved (entries shown under aliases). |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Rust |
| Repo | <https://github.com/cayetanobp/ViceModVI-XBOX> |
| Created | 2026-11-22 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "vicem"))</sub> |
| Last sign of activity | 2026-11-27 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 3 stars · 🍴 0 forks · 👀 0 watchers · 2 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/vicemodvi-xbox-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 3 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 3 | 0 | 0 |  |  |  |  |  |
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

## Timeline

- **2026-11-27** · commit · Model previews distinguish colour textures from technical shader maps. ([source](https://github.com/cayetanobp/ViceModVI-XBOX/commits/main))
- **2026-11-23** · release · v1.0.0-beta: first Windows x64 release. ([source](https://github.com/cayetanobp/ViceModVI-XBOX/releases/tag/v1.0.0-beta))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vicemodvi-xbox.yml`](../data/projects/vicemodvi-xbox.yml) · [`data/history/vicemodvi-xbox.csv`](../data/history/vicemodvi-xbox.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vicemodvi-xbox&project=vicemodvi-xbox).</sub>
