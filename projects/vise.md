# VISE

> Open-source mod loader and scripting framework for GTA VI story mode on PC ports and Linux runners, with hot-reloadable Luau scripts, a C ABI for .asi plugins and a trainer menu.

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

VISE (VI Script Extender) loads C/C++ .asi (Windows) and .so (Linux) plugins through a versioned C ABI and runs hot-reloadable Luau scripts. It can also load ViceHook and ScriptHook VI mods and ships a built-in trainer (VISE Menu).
It targets build 1.0.2.1 under many compatibility layers and is integrated into the VODKA launcher's Mods tab and the Ignition launcher. A Native DB portal is published on GitHub Pages.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▰▱ **Beta** — Feature-complete for its scope; public testing, known bugs. |
| Maturity notes | Frequent tagged releases (v0.4.0 to v0.7.1 between 2026-12-11 and 2026-12-17), Windows and Linux builds with CI, C ABI 1.8, and integration by third-party launchers. Pre-1.0 and tied to build 1.0.2.1. |
| Source | 🔓 Open source (MIT) |
| Languages | C++, Luau |
| Also known as | VI Script Extender |
| Repo | <https://github.com/letilav0/VISE> |
| Fluxer | <https://fluxer.gg/qVj9nZUv> |
| Native DB portal | <https://letilav0.github.io/VISE/> |
| Created | 2026-12-03 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(maintainer starter list)</sub> |
| Last sign of activity | 2026-12-24 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 528 stars · 🍴 87 forks · 👀 3 watchers · 26 open issues · state `ok` · latest release `v0.9.10` (2026-12-24)
- Fluxer: 1762 members, 229 online (server “VISE Community”)

### Stars over time

<img src="../assets/sparklines/vise-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 528 | 87 | 3 |  |  | 1762 | 229 |  |
| 2026-12-21 | 422 | 71 | 2 |  |  | 1383 | 157 |  |
| 2026-12-17 | 327 | 51 | 0 |  |  | 941 | 151 |  |
| 2026-12-16 | 292 | 45 | 0 |  |  | 835 | 156 |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ✅ |
| ASI / plugin loading | ✅ |
| Plugin / SDK API | ✅ |
| Hot reload | ✅ |
| Bundled native names / DB | ✅ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Installs as an unsigned xinput1_4.dll proxy DLL next to the runner executable.
- The installer can optionally download a third-party trainer (Kerosene) from another repository.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-24** · release · v0.9.10. ([source](https://github.com/letilav0/VISE/releases))
- **2026-12-17** · release · v0.7.1 hotfix for map stalls, a map-open crash and an FPS regression in v0.7.0. ([source](https://github.com/letilav0/VISE/releases/tag/v0.7.1))
- **2026-12-16** · release · v0.7.0 with menu previews, ViceHook 0.10.1 bridge and C ABI 1.8. ([source](https://github.com/letilav0/VISE/releases/tag/v0.7.0))
- **2026-12-15** · release · v0.6.2 released. ([source](https://github.com/letilav0/VISE/releases/tag/v0.6.2))
- **2026-12-15** · release · v0.6.0 released. ([source](https://github.com/letilav0/VISE/releases/tag/v0.6.0))
- **2026-12-11** · release · v0.4.0 released. ([source](https://github.com/letilav0/VISE/releases/tag/v0.4.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vise.yml`](../data/projects/vise.yml) · [`data/history/vise.csv`](../data/history/vise.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vise&project=vise).</sub>
