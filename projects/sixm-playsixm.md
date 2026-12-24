# SixM (sixm.win)

> Multiplayer platform for the GTA VI Xbox-build PC ports: Windows launcher, dedicated server and sandboxed Lua 5.4 resources; public alpha.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

SixM (sixm.win, GitHub organisation PlaySixM) runs an official shared free-roam world called SixM Online plus community servers, with Lua 5.4 resources and HTML/CSS/JS interfaces.
Public repositories hold the launcher installer/updater source (MPL-2.0), the SDK (LuaLS annotations, offline test kit), docs, example resources and server packaging (including a Pterodactyl egg); the desktop client and multiplayer runtime are binary-only.
It needs the LarpCity or VODKA compatibility layers and a SixM account. It is a different project from getsixm.com and the other projects that use the SixM name.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Public alpha launcher (v0.2.42 on the website, v0.2.41 on GitHub) with a live server directory and a downloadable community server. The site lists free roam, proximity voice, text chat, name tags, races and a character creator, and marks some features as still in testing. The runtime is closed, so these claims were not checked independently. |
| Source | 🔓/🔒 Partly open (MPL-2.0) |
| Languages | C#, Lua |
| Also known as | PlaySixM, SixM Online |
| Repo | <https://github.com/PlaySixM/launcher> |
| Website | <https://sixm.win/> |
| Discord | <https://discord.gg/playsixm> |
| Fluxer | <https://fluxer.gg/cNnlkKYl> |
| Docs | <https://sixm.win/docs/> |
| SDK repository | <https://github.com/PlaySixM/sdk> |
| Docs repository | <https://github.com/PlaySixM/docs> |
| Server packaging repository | <https://github.com/PlaySixM/server> |
| Example resources | <https://github.com/PlaySixM/resources> |
| Changelog | <https://sixm.win/changelog/> |
| X / Twitter | <https://x.com/PlaySixM> |
| Created | 2026-12-08 <sub>(sixm.win domain registration (RDAP); Discord server created 2026-12-09)</sub> |
| First seen by this list | 2026-12-16 <sub>(maintainer starter list)</sub> |
| Last sign of activity | 2026-12-24 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 358 stars · 🍴 2 forks · 👀 2 watchers · 5 open issues · state `ok` · latest release `v0.2.46.1` (2026-12-24)
- Discord: 2483 members, 734 online (server “SixM Community”, server created 2026-12-09)
- Fluxer: 119 members, 16 online (server “SixM”)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/sixm-playsixm-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 358 | 2 | 2 | 2483 | 734 | 119 | 16 |  |
| 2026-12-21 | 352 | 2 | 1 | 1914 | 651 | 89 | 9 |  |
| 2026-12-17 | 330 | 3 | 1 | 508 | 190 | 50 | 11 |  |
| 2026-12-16 | 195 | 1 | 1 | 273 | 105 | 43 | 12 |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | ✅ |
| Vehicle sync | 🟨 |
| Dedicated server | ✅ |
| Server-side scripting API | ✅ |
| Client-side scripting API | 🟨 |
| Voice chat | ✅ |
| Text chat | ✅ |
| Launcher / client | ✅ |
| Server browser | ✅ |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Desktop client and multiplayer runtime are closed-source binaries; the installer exe is unsigned.
- Playing requires an online account with the project.
- 195 stars but 1 fork three days after the repository was created.
- Same name as several unrelated 'SixM' projects (getsixm.com, sixmcity.com, others).
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-24** · release · v0.2.46.1. ([source](https://github.com/PlaySixM/launcher/releases))
- **2026-12-17** · other · Launcher, SDK and server repositories opened to community contributions. ([source](https://github.com/PlaySixM/launcher))
- **2026-12-16** · website · Changelog lists launcher v0.2.42. ([source](https://sixm.win/changelog/))
- **2026-12-09** · discord · Discord server 'SixM Community' created. ([source](https://discord.gg/playsixm))

## Notes

The MPL-2.0 license covers only the launcher installer/updater source in PlaySixM/launcher; the other PlaySixM repositories have no detected license.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/sixm-playsixm.yml`](../data/projects/sixm-playsixm.yml) · [`data/history/sixm-playsixm.csv`](../data/history/sixm-playsixm.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+sixm-playsixm&project=sixm-playsixm).</sub>
