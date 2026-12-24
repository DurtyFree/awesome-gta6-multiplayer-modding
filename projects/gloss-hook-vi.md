# Gloss-Hook-VI

> C++17 script-hook runtime for GTA VI Xbox build 1.0.2.1 on a PC port, loading .asi plugins through a versioned C ABI; ships a coordinates example and a Chinese ImGui trainer.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

GlossHookVI.dll is loaded into the game process by a port launcher (Leila, not linked). It checks the build fingerprint, discovers .asi plugins in plugins/, and drives start/update/stop callbacks each frame. The SDK header lists 6,829 native descriptions, but only PLAYER_PED_ID and GET_ENTITY_COORDS have callable wrappers. The README and dev notes are in Chinese.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Four commits on 2026-12-03 and 2026-12-04, no releases; two callable natives and a sample plugin. Tied to one launcher and build 1.0.2.1. |
| Source | 🔓 Open source |
| Languages | C++ |
| Repo | <https://github.com/GTAVIMod/Gloss-Hook-VI> |
| Created | 2026-12-03 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta6 hook"))</sub> |
| Last sign of activity | 2026-12-04 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/gloss-hook-vi-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-18 | 1 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | 🟨 |
| ASI / plugin loading | ✅ |
| Plugin / SDK API | 🟨 |
| Bundled native names / DB | 🟨 |
| Documentation | 🟨 |
| Public binary release | ❌ |

## ⚠️ Things to be careful about

- No license file.
- Built to be loaded by a port launcher (Leila) that bundles it.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-04** · commit · Adds the GlossTrainer ImGui plugin. ([source](https://github.com/GTAVIMod/Gloss-Hook-VI/commit/29f9caf4261407b1d3cdb9ea1e01cf7d6a580da9))
- **2026-12-04** · commit · Basic runtime implementation. ([source](https://github.com/GTAVIMod/Gloss-Hook-VI/commit/bdafc271984ca0aef0ed3634d750f761bc3d4be9))
- **2026-12-03** · created · Repository created. ([source](https://github.com/GTAVIMod/Gloss-Hook-VI/commit/ba930bb8b54ffebe45ec406031c8c187a2e58b62))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/gloss-hook-vi.yml`](../data/projects/gloss-hook-vi.yml) · [`data/history/gloss-hook-vi.csv`](../data/history/gloss-hook-vi.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+gloss-hook-vi&project=gloss-hook-vi).</sub>
