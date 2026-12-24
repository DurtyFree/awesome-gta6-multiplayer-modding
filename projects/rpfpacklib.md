# RPFPackLib

> C# library and CLI for reading and extracting GTA VI RPF9 archives, written from static analysis; users must supply their own crypto keys.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

.NET 11 library plus a command-line extractor (`extract-all`) for RPF9 archives by Nenkai. Implements the RPF9 sections (file info, chunk tables, joaat and Murmur3 path hashes, resource info) and the TOC decryption flow; no keys are included and the CLI asks the user to provide them on first launch. Ships a hash-to-name string list for resolving paths. The author describes it as mainly a reference implementation.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Extraction of whole archives works per README (signature check added 2026-12-01); creating RSC8 headers and some file sections are still open TODOs. 5 commits, no releases, no push since 2026-12-01. |
| Source | 🔓 Open source (MIT) |
| Languages | C# |
| Repo | <https://github.com/Nenkai/RPFPackLib> |
| Created | 2026-11-29 <sub>(https://github.com/Nenkai/RPFPackLib)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (Ahmet-Dedeler/awesome-gta6-reverse-engineering))</sub> |
| Last sign of activity | 2026-12-01 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 27 stars · 🍴 1 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/rpfpacklib-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 27 | 1 | 0 |  |  |  |  |  |
| 2026-12-21 | 19 | 1 | 0 |  |  |  |  |  |
| 2026-12-18 | 14 | 1 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | ✅ |
| Write / repack archives | ❌ |
| View assets | ❌ |
| Export assets | 🟨 |
| Import / replace assets | ❌ |
| Public release | ❌ |

## Timeline

- **2026-12-01** · commit · Signature check made functional. ([source](https://github.com/Nenkai/RPFPackLib/commits/master))
- **2026-11-29** · created · Repository created. ([source](https://github.com/Nenkai/RPFPackLib))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/rpfpacklib.yml`](../data/projects/rpfpacklib.yml) · [`data/history/rpfpacklib.csv`](../data/history/rpfpacklib.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+rpfpacklib&project=rpfpacklib).</sub>
