# vicerpf-modloader (vicerpf_mods)

> Open-source mod loader DLL for the GTA VI Xbox-build PC ports that makes the game open archives rebuilt by vicerpf in place of its own, without changing the game install.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

vicerpf_mods.dll is loaded by the port as a mod and redirects the game's archive and texture-store opens (CreateFileW, CreateFile2) to rebuilt copies under mods\rpf, logging opens and reads. It patches the archive signature check in memory unless every rebuilt archive keeps its signature (since v0.2.0 of the loader code).
It was split out of vicerpf (listed separately, same author as ViceHook) on 2026-12-16 with its history; vicerpf 0.3.0 to 0.3.4 shipped it next to vicerpf.exe. It works under VIctory and its forks, darner, and larp and its forks (VODKA among them). It does not invoke natives or load other plugins.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Two standalone releases (v0.1.0, v0.1.1) with SHA-256 files and build attestations, a CI harness, and README-documented in-game launches under VIctory (2026-12-01 to 2026-12-02) where rebuilt archives were read and modified texts and textures appeared. Narrow scope (archive redirection), Xbox build 1.0.2.1 only. |
| Source | 🔓 Open source (MIT) |
| Languages | C++ |
| Also known as | vicerpf_mods |
| Repo | <https://github.com/0x000NULL/vicerpf-modloader> |
| vicerpf (archive tool that builds the archives it loads) | <https://github.com/0x000NULL/vicerpf> |
| Created | 2026-12-01 <sub>(https://github.com/0x000NULL/vicerpf-modloader/commit/8542da66b4b867b4576b2e9e9826c64d2b4a40ad)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (owner siblings of 0x000NULL))</sub> |
| Last sign of activity | 2026-12-23 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 2 forks · 👀 0 watchers · 3 open issues · state `ok` · latest release `v0.2.6` (2026-12-23)

### Stars over time

<img src="../assets/sparklines/vicerpf-modloader-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 1 | 2 | 0 |  |  |  |  |  |
| 2026-12-21 | 0 | 1 | 0 |  |  |  |  |  |
| 2026-12-18 | 0 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ❌ |
| ASI / plugin loading | ❌ |
| Plugin / SDK API | ❌ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Turns off the game's archive signature check in memory unless all rebuilt archives keep their signatures.
- Prebuilt unsigned DLL (with SHA-256 file and GitHub build attestation).
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-23** · release · v0.2.6. ([source](https://github.com/0x000NULL/vicerpf-modloader/releases))
- **2026-12-17** · release · v0.1.1 leaves the archive signature check on when every rebuilt archive keeps its signature and logs other loaders. ([source](https://github.com/0x000NULL/vicerpf-modloader/releases/tag/v0.1.1))
- **2026-12-16** · release · v0.1.0, first release as a separate repository. ([source](https://github.com/0x000NULL/vicerpf-modloader/releases/tag/v0.1.0))
- **2026-12-16** · created · Split out of vicerpf into its own repository, with history. ([source](https://github.com/0x000NULL/vicerpf-modloader))
- **2026-12-01** · commit · First loader commit (then inside vicerpf); a rebuilt common.rpf was loaded in game the same day per the README. ([source](https://github.com/0x000NULL/vicerpf-modloader/commit/8542da66b4b867b4576b2e9e9826c64d2b4a40ad))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vicerpf-modloader.yml`](../data/projects/vicerpf-modloader.yml) · [`data/history/vicerpf-modloader.csv`](../data/history/vicerpf-modloader.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vicerpf-modloader&project=vicerpf-modloader).</sub>
