# VI:MP

> Open-source GTA VI multiplayer with dedicated servers, FiveM-style Lua/JS/C# resources and a self-updating launcher; client is a ViceHook plugin for the PC ports.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

VI:MP (vimp.app) is a community multiplayer for GTA VI "in the spirit of FiveM and alt:V": dedicated servers load FiveM-shaped resources (fxmanifest.lua, server.cfg, events, exports, state bags) in Lua, JavaScript or C#, and a launcher lists public, saved and local servers.
The in-game client is vimp.asi, a plugin for the project's ViceHook fork. It is tested on larp and also works with other runners (VIctory forks, Darner).
It is a different project from "VI:MP by SuccessorFX" (sfx.re), VIMP (getvimp.com) and elaaabozak/VI-MP.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | README 'What works today': other players walk, drive, aim and shoot; shared NPCs near each player; name tags, player list, text and voice chat; passengers and PvP rules; Lua/JS/C# resources with ACE permissions, kick and ban; launcher with self-update. Most FiveM natives and resources are not supported yet. Several releases per day. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | C++, Rust, Lua, C#, JavaScript |
| Also known as | VIMP (vimp.app) |
| Repo | <https://github.com/VI-MP/VI-MP> |
| Website | <https://vimp.app> |
| Discord | <https://discord.gg/PAAVfqVw6M> |
| Fluxer | <https://fluxer.gg/d1mOVKb1> |
| Resource hub | <https://resources.vimp.app> |
| Server master list | <https://masterlist.vimp.app> |
| Example server data | <https://github.com/VI-MP/server-data> |
| ViceHook fork used by the client | <https://github.com/VI-MP/hook> |
| Created | 2026-12-10 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(maintainer starter list)</sub> |
| Last sign of activity | 2026-12-24 <sub>(release)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 71 stars · 🍴 38 forks · 👀 1 watchers · 55 open issues · state `ok` · latest release `v0.3.8` (2026-12-23)
- Discord: 538 members, 163 online (server “VI:MP • Multiplayer”, server created 2026-12-12)
- Fluxer: 95 members, 19 online (server “VI:MP - VI Multiplayer”)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/vi-mp-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 71 | 38 | 1 | 538 | 163 | 95 | 19 |  |
| 2026-12-21 | 55 | 26 | 1 | 325 | 99 | 76 | 7 |  |
| 2026-12-17 | 49 | 21 | 0 | 217 | 82 | 64 | 10 |  |
| 2026-12-16 | 44 | 18 | 0 | 179 | 69 | 56 | 11 |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | ✅ |
| Vehicle sync | ✅ |
| NPC / ped sync | 🟨 |
| Weapon & combat sync | ✅ |
| Dedicated server | ✅ |
| Server-side scripting API | ✅ |
| Voice chat | ✅ |
| Text chat | ✅ |
| Launcher / client | ✅ |
| Server browser | ✅ |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Unsigned installer exe (the README explains antivirus warnings).
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-24** · release · v0.3.9-beta.1 (stable v0.3.8 on 2026-12-23); the sync status page gives an average score of 70% over 162 situations, 50 of them marked done. ([source](https://vimp.app/status))
- **2026-12-17** · release · v0.3.5-beta.2 to beta.6 published (beta channel): custom map files and streamed files for resources. ([source](https://github.com/VI-MP/VI-MP/releases/tag/v0.3.5-beta.6))
- **2026-12-16** · release · v0.3.4 stable and v0.3.5-beta.1 published the same day. ([source](https://github.com/VI-MP/VI-MP/releases))
- **2026-12-12** · discord · Discord server 'VI:MP Multiplayer Mod' created. ([source](https://discord.gg/PAAVfqVw6M))

## Notes

README credits a community of contributors (led by bcortezf, launcher and website by Atomik0) and says VI:MP builds on ViceHook, CfxLua, the GTA VI NativeDB, FiveM, SixM, gecko-vimp, ReVIved-MP, viper and Kerosene. Earlier releases were MIT, current code is GPL-3.0. bcortezf/VI-MP redirects here.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vi-mp.yml`](../data/projects/vi-mp.yml) · [`data/history/vi-mp.csv`](../data/history/vi-mp.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vi-mp&project=vi-mp).</sub>
