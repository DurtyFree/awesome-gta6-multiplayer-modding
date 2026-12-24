# VI-DLL-Loader

> Rust winmm.dll proxy that loads mod DLLs from one folder for the GTA VI PC ports, with per-mod toggles in an ini file and a load log.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

The proxy sits next to the port's executable (VIctory, CNF/larp, PengVIn, Mandy/Leonida and their forks), forwards winmm calls to the system DLL and loads each enabled DLL in DLL_Loader/dlls/. config.ini is synchronized on launch and mod ini files are hard-linked into DLL_Loader/configs/. It does not invoke natives or offer a plugin API.
The README's test table lists one mod (VI-Ultrawide) on six forks under Arch Linux/Proton.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | One release (v0.1.0 on 2026-12-04) and a README test table with one mod (VI-Ultrawide) loading on six port forks; no commits since 2026-12-08. |
| Source | 🔓 Open source |
| Languages | Rust |
| Repo | <https://github.com/outcome/VI-DLL-Loader> |
| Created | 2026-12-04 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta vi mod loader"))</sub> |
| Last sign of activity | 2026-12-08 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 4 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.1.0` (2026-12-04)

### Stars over time

<img src="../assets/sparklines/vi-dll-loader-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 4 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 4 | 0 | 0 |  |  |  |  |  |
| 2026-12-18 | 4 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ❌ |
| ASI / plugin loading | ✅ |
| Plugin / SDK API | ❌ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- No license file.
- Prebuilt unsigned winmm.dll proxy in the release.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-08** · commit · README documents installs and test results for VIctory, CNF/larp, PengVIn and Mandy/Leonida. ([source](https://github.com/outcome/VI-DLL-Loader/commit/a20dd9ecffb5905654a970b3c19d478d786d85e6))
- **2026-12-04** · release · v0.1.0, first release. ([source](https://github.com/outcome/VI-DLL-Loader/releases/tag/v0.1.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vi-dll-loader.yml`](../data/projects/vi-dll-loader.yml) · [`data/history/vi-dll-loader.csv`](../data/history/vi-dll-loader.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vi-dll-loader&project=vi-dll-loader).</sub>
