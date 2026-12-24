# ReVIvedMP

> Open-source Rust multiplayer for GTA VI PC ports: drop-in mod DLL, launcher with server list, proximity voice and player-hosted servers for up to 48 players.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

ReVIvedMP (revive.mp) is a drop-in DLL for larp's mods folder, a small dedicated server and the ReVIvedMP Launcher (server list, Quick Join, host form, updates with SHA-256 checks and roll-back).
Its README keeps a per-feature progress table (player bodies, weapons, vehicles, traffic, police, robberies, session stability) and test logs.
The project started as DerpyLeader/SixM, whose repository and account returned 404 by 2026-12-16.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Public launcher and server builds several times a week (v0.1.439-rc2 on 2026-12-24) with a public server list, relay hosting, proximity voice, Lua plugins and PvP modes described in the docs; usable by testers, long-session stability still a stated goal. No independent test reports checked. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Rust |
| Also known as | ReVIved-MP, ReVIvedMP/ReVIved-MP (GitHub), SixM (DerpyLeader) |
| Repo | <https://git.revive.mp/ReVIved/ReVIved-MP> |
| Website | <https://revive.mp> |
| Discord | <https://discord.gg/7S5CHNYCnN> |
| Docs | <https://revive.mp/docs/> |
| Roadmap | <https://git.revive.mp/ReVIved/ReVIved-MP/src/branch/main/docs/ROADMAP.md> |
| Created | 2026-12-09 <sub>(creation date of the original GitHub repository)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search / GitHub search))</sub> |
| Last sign of activity | 2026-12-24 <sub>(release v0.1.439-rc2)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- git.revive.mp: ⭐ 2 stars · 🍴 0 forks · 👀 4 watchers · 0 open issues · state `ok` · latest release `v0.1.439-rc2` (2026-12-24)
- Discord: 807 members, 234 online (server “ReVIvedMP”, server created 2026-12-09)
- Website: `up` (HTTP 200)

### Discord members over time

<img src="../assets/sparklines/revivedmp-large.svg" alt="Discord members over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 2 | 0 | 4 | 807 | 234 |  |  | git.revive.mp |
| 2026-12-21 | 90 | 20 | 1 | 725 | 192 |  |  |  |
| 2026-12-17 | 75 | 17 | 1 | 628 | 244 |  |  |  |
| 2026-12-16 | 67 | 14 | 0 | 568 | 237 |  |  |  |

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
| Voice chat | ✅ |
| Text chat | ✅ |
| Launcher / client | ✅ |
| Server browser | ✅ |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Ships prebuilt binaries and a launcher that updates itself.
- Feature and progress figures are self-reported; the launcher pictures on the website use made-up servers and players.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-24** · release · v0.1.439-rc2 on the project's own Git server. ([source](https://git.revive.mp/ReVIved/ReVIved-MP/releases))
- **2026-12-22** · removed · GitHub blocked ReVIvedMP/ReVIved-MP and its forks after a Take-Two DMCA notice (HTTP 451); the source moved to git.revive.mp the same day. ([source](https://github.com/github/dmca/blob/master/2026/12/2026-12-22-take-two.md))
- **2026-12-16** · release · v0.1.173-l4.1.22 released (several releases per day). ([source](https://github.com/ReVIvedMP/ReVIved-MP/releases))
- **2026-12-16** · other · Predecessor DerpyLeader/SixM and its account return 404 (last Wayback capture 2026-12-12). ([source](https://web.archive.org/web/20261212141635/https://github.com/DerpyLeader/SixM))

## Notes

Two derivatives are listed separately, SixM by smacket-dev (based on 0.0.91, credited) and SenchMP.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/revivedmp.yml`](../data/projects/revivedmp.yml) · [`data/history/revivedmp.csv`](../data/history/revivedmp.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+revivedmp&project=revivedmp).</sub>
