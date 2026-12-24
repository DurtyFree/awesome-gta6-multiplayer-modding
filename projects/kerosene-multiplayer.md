# Kerosene Multi

> Open-source Rust free-roam co-op addon for the Kerosene menu on ViceHook; lobby players see each other via third-party ROCKNITE relay nodes, host owns clock, weather, police.

[← Back to the list](../README.md#co-op-mods) · Category: **Co-op mods**

Kerosene Multi (Multi.asi) is an addon page in Kerosene's menu. Players create a private lobby (6-character code) or a public one listed for everyone; packets go through the ROCKNITE online-services relay nodes, so nobody hosts a server. The lobby creator's game owns clock, weather and wanted level; each player keeps their own story.
The README lists position sync at 20 Hz, character model and outfit sync, shared cars with passengers (1.2.0) and puppets of the host's nearby peds and traffic. Weapons and damage are not synced yet.
Separate from Kerosene itself (tracked as kerosene). ViceLAN (CeDiBuG) is a LAN fork of it.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Five releases (1.0.0 to 1.2.0, about 820 downloads by 2026-12-18), but the 1.2.0 notes say it was tested with one game and a bot; a second human client and extended driving still need in-game verification. |
| Source | 🔓 Open source (CC-BY-NC-SA-4.0) |
| Languages | Rust, C++ |
| Also known as | Kerosene Multiplayer, Multi.asi |
| Repo | <https://github.com/Satanas1275/Kerosene-multiplayer> |
| ViceLAN (LAN fork) | <https://github.com/CeDiBuG/ViceLan> |
| Created | 2026-12-07 <sub>(GitHub repository creation date)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (forks and derivatives of tracked Kerosene))</sub> |
| Last sign of activity | 2026-12-21 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 24 stars · 🍴 6 forks · 👀 0 watchers · 1 open issues · state `ok` · latest release `1.4.0` (2026-12-20)

### Stars over time

<img src="../assets/sparklines/kerosene-multiplayer-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 24 | 6 | 0 |  |  |  |  |  |
| 2026-12-21 | 23 | 6 | 0 |  |  |  |  |  |
| 2026-12-18 | 22 | 5 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | 🟨 |
| Vehicle sync | 🟨 |
| NPC / ped sync | 🟨 |
| Weapon & combat sync | ❌ |
| World state sync (time, weather, objects) | 🟨 |
| Dedicated server | ❌ |
| Server browser | 🟨 |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Depends on a third-party relay service (ROCKNITE nodes); players without an account are placed in the node's anonymous "crack" lobby class.
- Release zips ship a prebuilt ASI binary.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-20** · release · 1.4.0 with chat and optional voice. ([source](https://github.com/Satanas1275/Kerosene-multiplayer/releases))
- **2026-12-17** · commit · Street replication fixes (removed faulting vehicle queries, deferred deletion checks). ([source](https://github.com/Satanas1275/Kerosene-multiplayer/commits/main))
- **2026-12-16** · release · 1.2.0 with shared cars for passengers and character/outfit sync. ([source](https://github.com/Satanas1275/Kerosene-multiplayer/releases/tag/1.2.0))
- **2026-12-13** · release · 1.1.1 released. ([source](https://github.com/Satanas1275/Kerosene-multiplayer/releases/tag/1.1.1))
- **2026-12-09** · release · 1.0.0, 1.0.1 and 1.1.0 released. ([source](https://github.com/Satanas1275/Kerosene-multiplayer/releases/tag/1.1.0))
- **2026-12-07** · created · Repository created. ([source](https://github.com/Satanas1275/Kerosene-multiplayer))

## Notes

GitHub reports the license as NOASSERTION; the LICENSE file and README state CC BY-NC-SA 4.0.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/kerosene-multiplayer.yml`](../data/projects/kerosene-multiplayer.yml) · [`data/history/kerosene-multiplayer.csv`](../data/history/kerosene-multiplayer.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+kerosene-multiplayer&project=kerosene-multiplayer).</sub>
