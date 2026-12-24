# gta6-native-invoker (OnlyMoisties / XeMo)

> C++ library for PS5 plugins (.prx) that calls GTA VI script natives by 64-bit hash, with a static 6,472-entry handler table for PPSA38500 version 01.002.001.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

The invoker looks up a native's handler in a table built offline from the eboot (the code is execute-only, so it cannot be scanned at runtime) and calls it on the game thread, borrowing a running script thread's context when needed. An example gets the player ped, makes it invincible and reads its position. Names and parameters come from the same author's gta6-native-db (listed separately).

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Three commits on 2026-11-28 and none since; source and an example, no releases and no documented in-game results. Script-owned natives (for example REQUEST_ANIM_DICT, DELETE_ENTITY) have no effect when called from a plugin. |
| Source | 🔓 Open source |
| Languages | C++ |
| Repo | <https://github.com/OnlyMoisties/gta6-native-invoker> |
| gta6-native-db (native names and parameters, same author) | <https://github.com/OnlyMoisties/gta6-native-db> |
| Cyprus Network + XeMo Discord (general community server, not project-specific) | <https://discord.gg/J7uw733jUc> |
| Created | 2026-11-28 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (owner siblings of OnlyMoisties))</sub> |
| Last sign of activity | 2026-11-28 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 2 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/gta6-native-invoker-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 1 | 2 | 0 |  |  |  |  |  |
| 2026-12-21 | 1 | 2 | 0 |  |  |  |  |  |
| 2026-12-18 | 1 | 2 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | 🟨 |
| Script threads / fibers | ❌ |
| Plugin / SDK API | ❌ |
| Bundled native names / DB | 🟨 |
| Documentation | ✅ |
| Public binary release | ❌ |

## ⚠️ Things to be careful about

- No license file (README sets its own terms: credit XeMo, keep derived projects public, no selling).
- Requires a jailbroken PS5 and a .prx plugin loader.
- Works only with PPSA38500 version 01.002.001.

## Timeline

- **2026-11-28** · created · Native invoker published (6,472-entry handler table and example). ([source](https://github.com/OnlyMoisties/gta6-native-invoker/commit/1236963c9854219c739cea2a1a4281e416170396))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/gta6-native-invoker.yml`](../data/projects/gta6-native-invoker.yml) · [`data/history/gta6-native-invoker.csv`](../data/history/gta6-native-invoker.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+gta6-native-invoker&project=gta6-native-invoker).</sub>
