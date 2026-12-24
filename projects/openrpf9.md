# OpenRPF9

> Lightweight C# WinForms tool for inspecting GTA VI RPF9 archives by carving unencrypted zlib streams, with hex/text preview, export and a TTPF texture view.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

Bypasses the encrypted RPF9 table of contents: checks the header magic, scans aligned offsets for compressed payloads, inflates them and tags each stream as text or binary. Streams can be previewed and exported one by one or in bulk; TTPF texture files can be opened and viewed. Credited by 6to5m for its stream-carving approach.

## At a glance

| | |
|---|---|
| Status | 🟡 **Slowing** — Last sign of activity 31-90 days ago. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Two releases (ORPF-v0.1 on 2026-11-21, ORPF-v1.1 on 2026-11-23) with a Windows build; works without file names since the TOC is not decrypted. 7 commits, no push since 2026-11-23. |
| Source | 🔓 Open source (MIT) |
| Languages | C# |
| Repo | <https://github.com/shrewbrewsh/OpenRPF9> |
| Created | 2026-11-21 <sub>(https://github.com/shrewbrewsh/OpenRPF9)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (credited in 6to5m README))</sub> |
| Last sign of activity | 2026-11-23 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 18 stars · 🍴 2 forks · 👀 1 watchers · 1 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/openrpf9-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 18 | 2 | 1 |  |  |  |  |  |
| 2026-12-21 | 18 | 2 | 1 |  |  |  |  |  |
| 2026-12-18 | 18 | 2 | 1 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | 🟨 |
| Write / repack archives | ❌ |
| View assets | 🟨 |
| Export assets | 🟨 |
| Import / replace assets | ❌ |
| Public release | ✅ |

## ⚠️ Things to be careful about

- Release asset is a prebuilt Windows executable.

## Timeline

- **2026-11-23** · release · ORPF-v1.1 released. ([source](https://github.com/shrewbrewsh/OpenRPF9/releases/tag/ORPF-v1.1))
- **2026-11-21** · release · First release ORPF-v0.1. ([source](https://github.com/shrewbrewsh/OpenRPF9/releases/tag/ORPF-v0.1))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/openrpf9.yml`](../data/projects/openrpf9.yml) · [`data/history/openrpf9.csv`](../data/history/openrpf9.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+openrpf9&project=openrpf9).</sub>
