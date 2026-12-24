# NMVI (Native Menus VI)

> Framework that lets independent GTA VI mods add screens to the game's native shop and phone menus, built on ViceHook and a VISE stream provider, with a C SDK header.

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

NMVI's VISE stream provider reads and verifies stock menu resources from the installed game at launch, builds screens from client recipes and adds routes to the shared shop and phone flows. Its runtime finds client .asi exports (NMVI_GetClient, NMVI_GetPhone), coordinates shop sessions and registers phone tiles. Generated game-derived screens are built locally and not distributed.
The first client is the same author's Brian's Boatworks & Marina mod. It targets standard VODKA with Xbox build 1.0.2.1 and needs ViceHook and VISE (both listed separately).

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Created 2026-12-17 with three releases the same day (up to v0.2.0); per the README and release notes, one client mod (Marina) was tested in game with VISE 0.7.1 and ViceHook 0.14.x. Very new, one client, custom prop loading untested. |
| Source | 🔓 Open source |
| Languages | C++ |
| Also known as | Native Menus VI |
| Repo | <https://github.com/sjackp/nmvi> |
| Docs | <https://github.com/sjackp/nmvi/blob/main/sdk/nmvi.h> |
| Created | 2026-12-17 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta vi"))</sub> |
| Last sign of activity | 2026-12-23 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.2.0` (2026-12-17)

### Stars over time

<img src="../assets/sparklines/nmvi-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-18 | 0 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ❌ |
| ASI / plugin loading | ❌ |
| Plugin / SDK API | ✅ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- No open-source license: the LICENSE file reserves all rights to the original code (third-party parts keep their licenses).
- Replaces VISE's stream provider (plugins/vise-vfs.asi); a VISE update can restore the stock one.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-17** · release · v0.2.0 adds VISE 0.7.1 add-on .ztyp handling and moves to semantic versions. ([source](https://github.com/sjackp/nmvi/releases/tag/v0.2.0))
- **2026-12-17** · release · build-1794606036.1 supports ViceHook 0.3.2 and newer; Marina shop and phone app checked live on ViceHook 0.14.0. ([source](https://github.com/sjackp/nmvi/releases/tag/build-1794606036.1))
- **2026-12-17** · release · First release (drop-in zip for VISE 0.6.0 and ViceHook 0.3.2). ([source](https://github.com/sjackp/nmvi/releases/tag/build-1794606036))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/nmvi.yml`](../data/projects/nmvi.yml) · [`data/history/nmvi.csv`](../data/history/nmvi.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+nmvi&project=nmvi).</sub>
