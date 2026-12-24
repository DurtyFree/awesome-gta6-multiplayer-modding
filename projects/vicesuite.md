# ViceSuite / ViceASI

> Small open-source x64 proxy ASI loader (winmm, dinput8 or version DLL) with a setup and plugin manager, plus a suite of DX12 plugins (menu, freecam, perf HUD, crash catcher).

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

ViceASI is a short, readable proxy ASI loader: Windows loads it under a system DLL name, it chain-loads an existing DLL of that name, and it has no injection or network code. ViceASI-Setup installs it and enables or disables plugins.
ViceSuite is the hub repository that bundles ViceASI with the author's plugins: VImenu (trainer), ViceCam (freecam), ViceMon (performance HUD), ViceDrive (dashboard) and ViceCrash (crash catcher with D3D12 DRED analysis). The suite is aimed at GTA VI but describes itself as usable with other DirectX 12 games.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | ViceASI reached v1.2.0 with a GUI setup tool; the loader itself is small and generic. No native invocation of its own; plugins bring their own game logic. No activity since 2026-12-13. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | C++, PowerShell |
| Also known as | ViceASI, ViceSuite |
| Repo | <https://github.com/PEVsufferer/ViceASI> |
| ViceSuite hub repository | <https://github.com/PEVsufferer/ViceSuite> |
| VImenu | <https://github.com/PEVsufferer/VImenu> |
| ViceCrash | <https://github.com/PEVsufferer/ViceCrash> |
| ViceMon | <https://github.com/PEVsufferer/ViceMon> |
| Created | 2026-12-09 <sub>(https://github.com/PEVsufferer/VImenu)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search))</sub> |
| Last sign of activity | 2026-12-22 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 4 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v1.2.1` (2026-12-22)

### Stars over time

<img src="../assets/sparklines/vicesuite-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 4 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 4 | 0 | 0 |  |  |  |  |  |
| 2026-12-17 | 4 | 0 | 0 |  |  |  |  |  |
| 2026-12-16 | 4 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| ASI / plugin loading | ✅ |
| Plugin / SDK API | ❌ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Prebuilt unsigned DLLs and setup executable (SHA-256 sums published).
- VImenu's own description mentions a built-in launcher/injector.

## Timeline

- **2026-12-22** · release · v1.2.1. ([source](https://github.com/PEVsufferer/ViceASI/releases))
- **2026-12-13** · release · ViceSuite v1.0.0 all-in-one bundle and ViceASI v1.2.0 released. ([source](https://github.com/PEVsufferer/ViceSuite/releases/tag/v1.0.0))
- **2026-12-10** · release · ViceASI v1.0.0, first release. ([source](https://github.com/PEVsufferer/ViceASI/releases/tag/v1.0.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vicesuite.yml`](../data/projects/vicesuite.yml) · [`data/history/vicesuite.csv`](../data/history/vicesuite.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vicesuite&project=vicesuite).</sub>
