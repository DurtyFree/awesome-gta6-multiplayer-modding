# Vice Viewer VI

> Read-only Windows explorer for GTA VI PS5 RPF9 archives with in-file search, texture, model, audio and data-record viewers, and decoded or raw extraction.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

C# (.NET 8) desktop app with a command line for search, extraction and data-record export. Reads archives in place from a PS5 game folder or a ZArchive (.zar) file and never writes to them. Ships no keys: it locates them in the user's own decrypted eboot.bin (checked on 01.002.001, 01.002.002 and 01.003.000). About 1.9 million built-in file names, most from the OpenVI-CE strings database (not covered by the repository's MIT license).

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Two releases (v0.1.0 on 2026-11-27, v0.2.0 on 2026-12-17); browsing, search, texture/model/audio previews and extraction work per README; no write support, no skeletons, terrain and video have no viewer yet. Requires a decrypted PS5 eboot.bin. |
| Source | 🔓 Open source (MIT) |
| Languages | C# |
| Repo | <https://github.com/rpfexplorer/ViceViewerVI> |
| Created | 2026-11-27 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (Ahmet-Dedeler/awesome-gta6-reverse-engineering cross-reference))</sub> |
| Last sign of activity | 2026-12-18 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 16 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.3.0` (2026-12-18)

### Stars over time

<img src="../assets/sparklines/viceviewervi-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 16 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 14 | 0 | 0 |  |  |  |  |  |
| 2026-12-18 | 14 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | ✅ |
| Write / repack archives | ❌ |
| View assets | ✅ |
| Export assets | ✅ |
| Import / replace assets | ❌ |
| Public release | ✅ |

## ⚠️ Things to be careful about

- Built-in name list comes from a third-party database marked "all rights reserved", outside the MIT license.

## Timeline

- **2026-12-17** · release · v0.2.0: in-file search, fxdb shader databases, texture packs (ttdb), models with textures, data-record export; release exe built on GitHub Actions. ([source](https://github.com/rpfexplorer/ViceViewerVI/releases/tag/v0.2.0))
- **2026-11-27** · release · v0.1.0: first release (single Windows exe). ([source](https://github.com/rpfexplorer/ViceViewerVI/releases/tag/v0.1.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/viceviewervi.yml`](../data/projects/viceviewervi.yml) · [`data/history/viceviewervi.csv`](../data/history/viceviewervi.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+viceviewervi&project=viceviewervi).</sub>
