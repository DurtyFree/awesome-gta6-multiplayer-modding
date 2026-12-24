# TTPF Viewer

> Rust desktop viewer and extractor for GTA VI .ttpf texture archives (Xbox Series and PS5) with BCPack decoding, HDR and cubemap previews, PNG/DDS export.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

egui app plus CLI (extract, extract-folder, panorama, list). Detects Xbox RDS5 and PS5 ETPF layouts, decodes BC1-BC7, BC6H HDR and uncompressed formats, shows cube maps in 3D and exports PNG, DDS with mips, or 360° panoramas. Vendors a third-party Xbox BCPack decoder and table; credits SixNG, bcpack-rs, Percy6Stars/PercyStar and GTA6-Asset-Info for format research.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Six releases v0.1.0-v0.6.0 (2026-11-20 to 2026-11-27) with a Windows build; v0.6.0 added PS5 archives and Xbox BCPack decoding. Read/export only. No push since 2026-11-27. |
| Source | 🔓 Open source (MIT) |
| Languages | Rust |
| Repo | <https://github.com/paryzius/ttpf-viewer> |
| Created | 2026-11-20 <sub>(https://github.com/paryzius/ttpf-viewer)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (Ahmet-Dedeler/awesome-gta6-reverse-engineering))</sub> |
| Last sign of activity | 2026-11-27 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 27 stars · 🍴 3 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.6.0` (2026-11-27)

### Stars over time

<img src="../assets/sparklines/ttpf-viewer-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 27 | 3 | 0 |  |  |  |  |  |
| 2026-12-21 | 26 | 3 | 0 |  |  |  |  |  |
| 2026-12-18 | 26 | 3 | 0 |  |  |  |  |  |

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

- Release asset is a prebuilt Windows executable.
- Source is MIT, but the combined executable is GPL-3.0-only and the vendored BCPack table data is excluded from its upstream source license.

## Timeline

- **2026-11-27** · release · v0.6.0: PS5 archive support and Xbox BCPack decoding. ([source](https://github.com/paryzius/ttpf-viewer/releases/tag/v0.6.0))
- **2026-11-21** · release · v0.2.0 to v0.5.0 released the same day. ([source](https://github.com/paryzius/ttpf-viewer/releases/tag/v0.5.0))
- **2026-11-20** · release · First release v0.1.0. ([source](https://github.com/paryzius/ttpf-viewer/releases/tag/v0.1.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/ttpf-viewer.yml`](../data/projects/ttpf-viewer.yml) · [`data/history/ttpf-viewer.csv`](../data/history/ttpf-viewer.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+ttpf-viewer&project=ttpf-viewer).</sub>
