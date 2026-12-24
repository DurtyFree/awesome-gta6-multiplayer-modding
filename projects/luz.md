# Luz / LuzHook SDK

> LuzHook C++ SDK and ASI loader for GTA VI story mode, based on ViceHook, with the Luz mod manager, LuzMenu trainer/HUD and a Windows installer for VODKA.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

LuzHook is the base DLL; Luz (F3) turns plugins and layer mods on and off with profiles and per-mod settings from manifests, and LuzMenu (F2) is a trainer and driving HUD. An installer detects VODKA, resolves dependencies, verifies SHA-256 and can add the LuzLink co-op mod.
Other layers (VIctory, darner, larp) are supported through a manual zip. The license credits ViceHook as the base of LuzHook.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Three 1.0.0 release candidates (2026-12-13 to 2026-12-14) with installer and updater; little outside adoption (1 star) and no activity since 2026-12-14. |
| Source | 🔓 Open source (MIT) |
| Languages | C++ |
| Also known as | LuzHook, LuzMenu |
| Repo | <https://github.com/acuteflower/luz> |
| Website | <https://acuteflower.github.io/luz/index.html> |
| LuzLink co-op (separate entry) | <https://github.com/acuteflower/luzlink> |
| Created | 2026-12-11 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-14 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 1 forks · 👀 1 watchers · 1 open issues · state `ok`
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/luz-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 1 | 1 | 1 |  |  |  |  |  |
| 2026-12-21 | 1 | 0 | 1 |  |  |  |  |  |
| 2026-12-17 | 1 | 0 | 1 |  |  |  |  |  |
| 2026-12-16 | 1 | 0 | 1 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| ASI / plugin loading | ✅ |
| Plugin / SDK API | ✅ |
| Documentation | 🟨 |
| Public binary release | 🟨 |

## ⚠️ Things to be careful about

- Prebuilt unsigned installer executable that installs and updates components.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-14** · release · v1.0.0-rc.3 pre-release. ([source](https://github.com/acuteflower/luz/releases/tag/v1.0.0-rc.3))
- **2026-12-13** · release · v1.0.0-rc.1, first pre-release. ([source](https://github.com/acuteflower/luz/releases/tag/v1.0.0-rc.1))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/luz.yml`](../data/projects/luz.yml) · [`data/history/luz.csv`](../data/history/luz.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+luz&project=luz).</sub>
