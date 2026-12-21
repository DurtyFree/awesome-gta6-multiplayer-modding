# ReVIvedMP

> Open-source Rust multiplayer for GTA VI on the larp PC port: drop-in mod DLL, player-hosted dedicated server and launcher; formerly DerpyLeader/SixM.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

ReVIvedMP (revive.mp) is a drop-in DLL for larp's mods folder, a small dedicated server and the ReVIvedMP Launcher (server list, Quick Join, host form, updates with SHA-256 checks and roll-back).
Its README keeps a per-feature progress table (player bodies, weapons, vehicles, traffic, police, robberies, session stability) and test logs.
The project started as DerpyLeader/SixM, whose repository and account returned 404 by 2026-12-16.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Self-reported progress: other players' bodies 80%, traffic and pedestrians 70%, vehicles 50%, weapons 40%, long sessions 30%. Three players on three PCs held an 18-minute session; a stable 30-minute session is the current goal. Public server list, join codes and relay are not built yet, so players join over LAN or VPN. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Rust |
| Also known as | ReVIved-MP, SixM (DerpyLeader) |
| Repo | <https://github.com/ReVIvedMP/ReVIved-MP> |
| Website | <https://revive.mp> |
| Discord | <https://discord.gg/7S5CHNYCnN> |
| Docs | <https://docs.revive.mp/> |
| Roadmap | <https://github.com/ReVIvedMP/ReVIved-MP/blob/main/docs/ROADMAP.md> |
| Created | 2026-12-09 <sub>(GitHub repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search / GitHub search))</sub> |
| Last sign of activity | 2026-12-18 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-18 |

## Latest metrics

Checked 2026-12-21.

- GitHub: ⭐ 90 stars · 🍴 20 forks · 👀 1 watchers · 13 open issues · state `ok` · latest release `v0.1.173-l4.1.22` (2026-12-16)
- Discord: 725 members, 192 online (server “ReVIvedMP”, server created 2026-12-09)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/revivedmp-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online |
|---|---|---|---|---|---|---|---|
| 2026-12-21 | 90 | 20 | 1 | 725 | 192 |  |  |
| 2026-12-17 | 75 | 17 | 1 | 628 | 244 |  |  |
| 2026-12-16 | 67 | 14 | 0 | 568 | 237 |  |  |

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
| Dedicated server | ✅ |
| Server-side scripting API | 🟨 |
| Voice chat | 🟨 |
| Text chat | 🗓️ |
| Launcher / client | ✅ |
| Server browser | 🟨 |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Ships prebuilt binaries and a launcher that updates itself.
- Website claims proximity voice and Lua scripting while the README progress table still lists voice as to do; figures are self-reported.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-16** · release · v0.1.173-l4.1.22 released (several releases per day). ([source](https://github.com/ReVIvedMP/ReVIved-MP/releases))
- **2026-12-16** · other · Predecessor DerpyLeader/SixM and its account return 404 (last Wayback capture 2026-12-12). ([source](https://web.archive.org/web/20261212141635/https://github.com/DerpyLeader/SixM))

## Notes

senchsus/SenchMP copies ReVIvedMP's description and layout without clear attribution; it is not listed separately.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/revivedmp.yml`](../data/projects/revivedmp.yml) · [`data/history/revivedmp.csv`](../data/history/revivedmp.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+revivedmp&project=revivedmp).</sub>
