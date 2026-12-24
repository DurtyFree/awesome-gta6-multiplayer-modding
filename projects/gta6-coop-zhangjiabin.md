# GTA VI Co-op (Zhangjiabin12)

> Source-only story-mode co-op experiment for larp + ViceHook; guests join the host over encrypted TCP and appear as a generic ped body in the host's world.

[← Back to the list](../README.md#co-op-mods) · Category: **Co-op mods**

Two plugins: coop.asi (session, encryption, pose, chat, kick, rally point, F5 panel in Chinese/English) and CoopBody.asi (spawns the remote player's body through ViceHook). The story protagonists cannot be duplicated, so remote players use an ambient ped model. README and docs in Chinese, with a test plan and engine notes.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Per the README status table, only "guest joins and a body appears at the rally point" was verified in game; name tags, despawn and body movement are implemented but untested. No releases. |
| Source | 🔓 Open source |
| Languages | Rust, C++ |
| Repo | <https://github.com/Zhangjiabin12/gta6-coop> |
| Created | 2026-12-06 <sub>(GitHub repository creation date)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta6 coop"))</sub> |
| Last sign of activity | 2026-12-09 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/gta6-coop-zhangjiabin-large.svg" alt="stars over time" width="480" height="120">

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
| Player sync | 🟨 |
| Dedicated server | ❌ |
| Text chat | 🟨 |
| Publicly playable build | ❌ |

## ⚠️ Things to be careful about

- No license file (README says MIT for the project's own code).
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-09** · commit · Spring-based pose smoothing; references menyoo-dx12. Last push. ([source](https://github.com/Zhangjiabin12/gta6-coop/commits/main))
- **2026-12-07** · commit · STATUS.md records what was verified in game. ([source](https://github.com/Zhangjiabin12/gta6-coop/blob/main/docs/STATUS.md))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/gta6-coop-zhangjiabin.yml`](../data/projects/gta6-coop-zhangjiabin.yml) · [`data/history/gta6-coop-zhangjiabin.csv`](../data/history/gta6-coop-zhangjiabin.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+gta6-coop-zhangjiabin&project=gta6-coop-zhangjiabin).</sub>
