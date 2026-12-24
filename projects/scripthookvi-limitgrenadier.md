# Script Hook VI (LimitGrenadierEsteem)

> C++ ScriptHookV-style hook and SDK for GTA VI (formerly "Sunward Script Hook") loaded inside a launcher runtime; its own README says the gameplay ABI is still unverified.

[← Back to the list](../README.md#-graveyard) · Category: **Script hooks & mod loaders**

A Windows x64 C++17 hook host with an SDK, plugins, examples and a CTest suite. It is loaded by the "Sunward" launcher runtime inside the game process rather than by a remote injector, and logs the game executable's version metadata.
The README is a long series of development notes; up to v0.5.7 the native gameplay ABI is marked unverified and live sessions ended in a GPU device hang.

## At a glance

| | |
|---|---|
| Status | ⚫ **Removed** — Repository, website or invite no longer exists. Repository returns 404 (checked 2026-12-24); no notice, website or new location was found. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | One pre-release (0.4.12-ALPHA); the README at 0.5.7 reports that the hook initializes in a live session but native gameplay calls are unverified. |
| Source | 🔓 Open source |
| Languages | C++ |
| Also known as | Sunward Script Hook |
| Repo | <https://github.com/LimitGrenadierEsteem/ScriptHookVI> |
| Created | unknown |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-10 <sub>(commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: repository state `missing` (HTTP 404)

### Stars over time

<img src="../assets/sparklines/scripthookvi-limitgrenadier-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | 2 | 0 | 0 |  |  |  |  |  |
| 2026-12-17 | 2 | 0 | 0 |  |  |  |  |  |
| 2026-12-16 | 2 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | 🟨 |
| Plugin / SDK API | 🟨 |
| Documentation | 🟨 |
| Public binary release | 🟨 |

## ⚠️ Things to be careful about

- No license file and no repository description.
- Name collides with other unrelated "ScriptHookVI" projects.
- Built for the author's private port runtime; the same account hosts PC port forks (not linked).

## Timeline

- **2026-12-24** · removed · Repository returns 404; no notice or new location found. ([source](https://github.com/LimitGrenadierEsteem/ScriptHookVI))
- **2026-12-10** · commit · README updated for development version 0.5.7 (live initialization confirmed, gameplay ABI unverified). ([source](https://github.com/LimitGrenadierEsteem/ScriptHookVI))
- **2026-12-05** · release · 0.4.12-ALPHA pre-release. ([source](https://github.com/LimitGrenadierEsteem/ScriptHookVI/releases/tag/0.4.12-ALPHA))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/scripthookvi-limitgrenadier.yml`](../data/projects/scripthookvi-limitgrenadier.yml) · [`data/history/scripthookvi-limitgrenadier.csv`](../data/history/scripthookvi-limitgrenadier.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+scripthookvi-limitgrenadier&project=scripthookvi-limitgrenadier).</sub>
