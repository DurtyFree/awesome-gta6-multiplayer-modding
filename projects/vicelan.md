# ViceLAN

> Open-source Rust local-network fork of Kerosene Multi on ViceHook; one game hosts a lobby by IP and code (up to 16 players) with no Internet service involved.

[← Back to the list](../README.md#co-op-mods) · Category: **Co-op mods**

ViceLAN replaces Kerosene Multi's online relay with a TCP server inside the host's game (or a standalone ViceLAN-Server.exe) and adds its own F7 menu and per-player character models. The host's game supplies clock, weather, wanted level and nearby peds and traffic; each player keeps their own missions and story.
The README lists position/heading sync at 20 Hz, health, vehicles, held guns and fired rounds; animations are not synced. README in English and French.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | All code pushed on 2026-12-11 with tests for menu, protocol and server; a v2.0.0 tag exists but no published release, footage or test report was found. |
| Source | 🔓 Open source (CC-BY-NC-SA-4.0) |
| Languages | Rust |
| Repo | <https://github.com/CeDiBuG/ViceLan> |
| Kerosene Multi (upstream) | <https://github.com/Satanas1275/Kerosene-multiplayer> |
| Created | 2026-12-11 <sub>(GitHub repository creation date)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta vi multiplayer"))</sub> |
| Last sign of activity | 2026-12-11 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 0 stars · 🍴 1 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/vicelan-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 0 | 1 | 0 |  |  |  |  |  |
| 2026-12-21 | 0 | 0 | 0 |  |  |  |  |  |
| 2026-12-18 | 0 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | 🟨 |
| Vehicle sync | 🟨 |
| NPC / ped sync | 🟨 |
| Weapon & combat sync | 🟨 |
| World state sync (time, weather, objects) | 🟨 |
| Dedicated server | 🟨 |
| Publicly playable build | ❌ |

## ⚠️ Things to be careful about

- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-11** · commit · ViceLAN menu (host or join by IP and code), LAN-only server, English/French README; last push. ([source](https://github.com/CeDiBuG/ViceLan/commits/main))

## Notes

Category follows its upstream Kerosene Multi, which calls itself co-op; ViceLAN itself allows up to 16 players per lobby. GitHub reports the license as NOASSERTION; LICENSE states CC BY-NC-SA 4.0.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vicelan.yml`](../data/projects/vicelan.yml) · [`data/history/vicelan.csv`](../data/history/vicelan.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vicelan&project=vicelan).</sub>
