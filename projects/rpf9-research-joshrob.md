# rpf9-research (JoshRob297)

> Measured reverse engineering of the GTA VI (Xbox Series) RPF9 container: header, TOC packing, name recovery, nested containers, with Python tools and Spanish/English docs.

[← Back to the list](../README.md#native-databases--research) · Category: **Native databases & research**

Every documented number is backed by a command transcript under raw/. Covers the header and table-region geometry, TOC entry packing, name sources and coverage (215,028 named streams, 9.62%, from a full scan), PSIN, ETPF/EDUP index tables, virtual devices and the package content tree. Tools include an RPF9 header reader, a name-recovery scanner, an index merger and a path-to-bytes resolver for the user's own files. The recovered path index is not published; only salted hashes and a small sample are.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Bilingual docs set with transcripts and tests; one snapshot release (snapshot-2026-11-24, published 2026-12-09). The TOC cipher key is not recovered. Last push 2026-12-09. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Python |
| Repo | <https://github.com/JoshRob297/rpf9-research> |
| Created | 2026-11-21 <sub>(https://github.com/JoshRob297/rpf9-research)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (Ahmet-Dedeler/awesome-gta6-reverse-engineering))</sub> |
| Last sign of activity | 2026-12-23 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 11 stars · 🍴 2 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `snapshot-2026-11-24` (2026-12-09)

### Stars over time

<img src="../assets/sparklines/rpf9-research-joshrob-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 11 | 2 | 0 |  |  |  |  |  |
| 2026-12-21 | 10 | 2 | 0 |  |  |  |  |  |
| 2026-12-18 | 10 | 2 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native names / hashes | ❌ |
| Parameter & return types | ❌ |
| Descriptions / documentation | ✅ |
| Searchable web UI | ❌ |
| Machine-readable export (JSON, headers) | 🟨 |

## ⚠️ Things to be careful about

- Ships the 64-byte headers of the 22 retail archives (1,408 bytes) as test fixtures.
- README positions the data as support for PC recompilation and compatibility-layer projects (not linked here).

## Timeline

- **2026-12-09** · release · Snapshot release snapshot-2026-11-24 published; docs on TOC packing, virtual devices and the package content tree merged the same day. ([source](https://github.com/JoshRob297/rpf9-research/releases/tag/snapshot-2026-11-24))
- **2026-11-21** · created · Repository created. ([source](https://github.com/JoshRob297/rpf9-research))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/rpf9-research-joshrob.yml`](../data/projects/rpf9-research-joshrob.yml) · [`data/history/rpf9-research-joshrob.csv`](../data/history/rpf9-research-joshrob.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+rpf9-research-joshrob&project=rpf9-research-joshrob).</sub>
