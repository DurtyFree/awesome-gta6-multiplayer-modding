# GTA VI Scripthook (larpingvibecoder)

> Rust script hook for GTA VI on Windows with its own loader, D3D12 overlay, mod menu, trainer and a versioned C ABI plugin SDK for C, C++ and Rust.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

gta-vi-scripthook is a self-contained DLL that pattern-scans the game for the natives table and script tick, runs script fibers, draws an overlay by hooking the DXGI swap chain and exposes a C ABI (scripthook.h) to plugins. It ships a menu, a 44-feature trainer and examples.
Users must build their own natives database from their own executable. The README screenshots come from a synthetic D3D12 test target, not from the game.

## At a glance

| | |
|---|---|
| Status | 🟡 **Slowing** — Last sign of activity 31-90 days ago. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | One pre-release (v0.1.0) published on the day the repository was created (2026-11-23); no evidence of it running in the game. No activity since. |
| Source | 🔓 Open source (MIT OR Apache-2.0) |
| Languages | Rust, C, C++ |
| Repo | <https://github.com/larpingvibecoder/gta-vi-scripthook> |
| Created | 2026-11-23 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search))</sub> |
| Last sign of activity | 2026-11-23 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 2 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/gta-vi-scripthook-larpingvibecoder-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 2 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 2 | 0 | 0 |  |  |  |  |  |
| 2026-12-17 | 2 | 0 | 0 |  |  |  |  |  |
| 2026-12-16 | 2 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | 🟨 |
| Script threads / fibers | 🟨 |
| Plugin / SDK API | ✅ |
| Bundled native names / DB | 🟨 |
| Documentation | ✅ |
| Public binary release | 🟨 |

## ⚠️ Things to be careful about

- Ships a loader executable that launches or attaches to the game process and injects a DLL.
- Screenshots show a synthetic test window, not the game.

## Timeline

- **2026-11-23** · release · v0.1.0 pre-release, same day as the initial commit. ([source](https://github.com/larpingvibecoder/gta-vi-scripthook/releases/tag/v0.1.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/gta-vi-scripthook-larpingvibecoder.yml`](../data/projects/gta-vi-scripthook-larpingvibecoder.yml) · [`data/history/gta-vi-scripthook-larpingvibecoder.csv`](../data/history/gta-vi-scripthook-larpingvibecoder.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+gta-vi-scripthook-larpingvibecoder&project=gta-vi-scripthook-larpingvibecoder).</sub>
