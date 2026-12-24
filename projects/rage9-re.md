# rage9-re

> Rust and Python decoder for GTA VI script.rpf (PSIN/PSO script data to XML/JSON) and anim.rpf (crAnimation channels) with glTF 2.0 clip export.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

Carves and stitches the zlib streams of nested RPF9 containers, parses PSIN (PSO v122) containers and rebuilds the binary-XML script-data DOM and object graph. For animations it parses crClipDictionary to crAnimSequence, decodes the observed channel classes and exports clips as .glb. Format notes in docs/SCRIPT_FORMAT.md and docs/ANIM_FORMAT.md; tests use synthetic data. No game code or data included.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | README reports all 1,012 script files parse; animation export works but the skeleton is only partly mapped, about 1% of frame steps jump and not every clip dictionary has been checked. 9 commits, no releases, no push since 2026-11-24. |
| Source | 🔓 Open source (MIT OR Apache-2.0) |
| Languages | Rust, Python |
| Repo | <https://github.com/Ahmet-Dedeler/rage9-re> |
| Author's Discord server (shared with bcpack-rs) | <https://discord.gg/CjcDBg3nf> |
| Created | 2026-11-21 <sub>(https://github.com/Ahmet-Dedeler/rage9-re)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (Ahmet-Dedeler/awesome-gta6-reverse-engineering))</sub> |
| Last sign of activity | 2026-11-24 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 13 stars · 🍴 4 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/rage9-re-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 13 | 4 | 0 |  |  |  |  |  |
| 2026-12-21 | 12 | 4 | 0 |  |  |  |  |  |
| 2026-12-18 | 12 | 4 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | 🟨 |
| Write / repack archives | ❌ |
| View assets | ❌ |
| Export assets | 🟨 |
| Import / replace assets | ❌ |
| Public release | ❌ |

## Timeline

- **2026-11-23** · commit · Fixed parser bounds, glTF 2.0 export, CLI and Python parity bugs. ([source](https://github.com/Ahmet-Dedeler/rage9-re/commits/master))
- **2026-11-21** · created · Repository created. ([source](https://github.com/Ahmet-Dedeler/rage9-re))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/rage9-re.yml`](../data/projects/rage9-re.yml) · [`data/history/rage9-re.csv`](../data/history/rage9-re.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+rage9-re&project=rage9-re).</sub>
