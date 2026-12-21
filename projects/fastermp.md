# FasterMP

> Open-source Rust multiplayer mod for larp, VODKA and other PC runners with Luau resources, chat, voice and a server list; jailbroken PS5s can join via a bridge.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

FasterMP (repository renamed from traidy2222/sixm; the README still calls it SixM) loads into any runner with a mod loader. Each server's game mode is made of Luau resources sent to players, with guides for porting FiveM scripts.
Since build 194 a jailbroken PS5 can join the same servers through a bridge ELF. The community uses Fluxer instead of Discord.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Public releases (protocol p11, build p11.199 on 2026-12-16) with launcher, hosting guide and scripting docs. Players can see each other, drive, fight, chat and talk; PS5 clients cannot yet hit PC players, use voice or crouch. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Rust, Luau |
| Also known as | SixM (traidy2222) |
| Repo | <https://github.com/traidy2222/FasterMP> |
| Fluxer | <https://fluxer.gg/5G405E0X> |
| Third-party server dashboard | <https://github.com/PocketYogurt/fastermp-dashboard> |
| Created | 2026-12-07 <sub>(GitHub repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search / GitHub search))</sub> |
| Last sign of activity | 2026-12-21 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-18 |

## Latest metrics

Checked 2026-12-21.

- GitHub: ⭐ 257 stars · 🍴 77 forks · 👀 3 watchers · 122 open issues · state `ok` · latest release `p11.202` (2026-12-20)
- Fluxer: 3139 members, 244 online (server “FasterMP (Formerly SixM)”)

### Stars over time

<img src="../assets/sparklines/fastermp-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online |
|---|---|---|---|---|---|---|---|
| 2026-12-21 | 257 | 77 | 3 |  |  | 3139 | 244 |
| 2026-12-17 | 201 | 53 | 1 |  |  | 2044 | 304 |
| 2026-12-16 | 180 | 46 | 1 |  |  | 1490 | 242 |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | ✅ |
| Vehicle sync | ✅ |
| Weapon & combat sync | ✅ |
| Dedicated server | ✅ |
| Server-side scripting API | ✅ |
| Client-side scripting API | ✅ |
| Voice chat | ✅ |
| Text chat | ✅ |
| Launcher / client | ✅ |
| Server browser | ✅ |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Prebuilt launcher zip and self-updating mod DLLs.
- Ships a bridge ELF for jailbroken PS5 consoles.
- Same original name as several unrelated 'SixM' projects.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-16** · release · Build p11.199 released. ([source](https://github.com/traidy2222/FasterMP/releases))

## Notes

The XEL roleplay framework (xel-framework/xel) targets 'SixM' servers with Luau, which matches this project. Partly ported from TideOPL/GotTwoApples, credited in the README.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/fastermp.yml`](../data/projects/fastermp.yml) · [`data/history/fastermp.csv`](../data/history/fastermp.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+fastermp&project=fastermp).</sub>
