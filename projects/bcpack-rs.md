# bcpack-rs

> Rust crate, CLI and Python reference decoder for Xbox Series BCPack (MDU rANS) textures as used in GTA VI TTPF stores; exports BC1-BC7 to DDS/PNG.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

Clean-room decoder for BCPack, the entropy codec of the Xbox Series X|S Media Decompression Unit, with a written spec (docs/BCPACK_SPEC.md). The rANS layer uses Microsoft's public silicon-rans tables; block reconstruction covers BC1, BC3, BC4, BC5, BC6H and BC7 using bundled fitted tables. The CLI exports textures from .ttpf pools to DDS (all mips, arrays, cubemaps) or PNG previews. Used as a dependency by other GTA VI tools such as 6to5m and in ttpf-viewer's tests. No game data in the repository.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | README reports byte-exact agreement with independent SDK output on 392 reference chunks and 22 full textures across all six formats; unknown table entries are refused rather than guessed. No tagged releases (build from source). Last push 2026-12-05. |
| Source | 🔓 Open source (MIT OR Apache-2.0) |
| Languages | Rust, Python |
| Repo | <https://github.com/Ahmet-Dedeler/bcpack-rs> |
| Author's Discord server (shared with rage9-re) | <https://discord.gg/CjcDBg3nf> |
| Created | 2026-11-21 <sub>(https://github.com/Ahmet-Dedeler/bcpack-rs)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (Ahmet-Dedeler/awesome-gta6-reverse-engineering))</sub> |
| Last sign of activity | 2026-12-05 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 29 stars · 🍴 7 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/bcpack-rs-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 29 | 7 | 0 |  |  |  |  |  |
| 2026-12-21 | 28 | 7 | 0 |  |  |  |  |  |
| 2026-12-18 | 28 | 7 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | 🟨 |
| Write / repack archives | ❌ |
| View assets | ❌ |
| Export assets | ✅ |
| Import / replace assets | ❌ |
| Public release | ❌ |

## Timeline

- **2026-12-05** · commit · Merged PR ([source](https://github.com/Ahmet-Dedeler/bcpack-rs/pull/15))
- **2026-12-02** · commit · Fixed RDS5 table termination and documented pixel precision. ([source](https://github.com/Ahmet-Dedeler/bcpack-rs/commits/master))
- **2026-11-21** · created · Repository created. ([source](https://github.com/Ahmet-Dedeler/bcpack-rs))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/bcpack-rs.yml`](../data/projects/bcpack-rs.yml) · [`data/history/bcpack-rs.csv`](../data/history/bcpack-rs.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+bcpack-rs&project=bcpack-rs).</sub>
