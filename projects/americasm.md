# AmericasM

> Open-source Rust multiplayer mod for GTA VI PC ports with a native launcher and dedicated server scripting in Lua 5.4, C# (.NET 8), JavaScript and WASM.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

AmericasM (americasm.tech) ships a Windows launcher that detects many runner forks (larp, VODKA and others) and a dedicated server for Windows, Linux or macOS that does not need the game.
Servers read FiveM-style fxmanifest.lua and server.cfg; version 3.0 added proximity voice with radio and phone calls, synced car damage and shared parked cars, an ASX roleplay framework and about 2,100 named natives for client scripts.
Not related to the "Americas Launcher" port launcher.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Frequent public releases (v5.5.4 on 2026-12-24), server browser and hosting guides. README describes synced players, vehicles, damage, nearby pedestrians and voice; gameplay screenshots are from an earlier build. Proton/Wine play is not verified. |
| Source | 🔓 Open source (AGPL-3.0) |
| Languages | Rust, Lua, C# |
| Also known as | Vonsek/AmericasM (GitHub) |
| Repo | <https://git.gtahub.st/Vonsek/AmericasM> |
| Website | <https://americasm.tech/> |
| Discord | <https://discord.gg/8CRqESWxuS> |
| Server list | <https://americasm.tech/servers> |
| Created | 2026-12-08 <sub>(creation date of the original GitHub repository)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search / GitHub search))</sub> |
| Last sign of activity | 2026-12-24 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- git.gtahub.st: ⭐ 4 stars · 🍴 2 forks · 👀 1 watchers · 20 open issues · state `ok` · latest release `v5.5.4` (2026-12-24)
- Discord: 132 members, 56 online (server “AmericasM”, server created 2026-12-14)
- Website: `up` (HTTP 200)

### Discord members over time

<img src="../assets/sparklines/americasm-large.svg" alt="Discord members over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 4 | 2 | 1 | 132 | 56 |  |  | git.gtahub.st |
| 2026-12-21 | 216 | 11 | 0 | 111 | 42 |  |  |  |
| 2026-12-17 | 209 | 9 | 0 | 73 | 32 |  |  |  |
| 2026-12-16 | 201 | 9 | 0 | 59 | 33 |  |  |  |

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
| Client-side scripting API | ✅ |
| Voice chat | ✅ |
| Text chat | ✅ |
| Launcher / client | ✅ |
| Server browser | ✅ |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Prebuilt installer that downloads and installs client files.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-24** · release · v5.5.4 on the project's new home, git.gtahub.st; servers script in Lua, Luau, JavaScript, WASM, C# and Node. ([source](https://git.gtahub.st/Vonsek/AmericasM/releases))
- **2026-12-22** · removed · GitHub blocked Vonsek/AmericasM after a Take-Two DMCA notice (HTTP 451); the project moved the same day. ([source](https://github.com/github/dmca/blob/master/2026/12/2026-12-22-take-two.md))
- **2026-12-17** · release · v3.6.0 released (after v3.5.0 and v3.5.1 the same day): character creator, shared car lights and steering, car radio, vehicle fires, entity-delete natives for client scripts. ([source](https://github.com/Vonsek/AmericasM/releases/tag/v3.6.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/americasm.yml`](../data/projects/americasm.yml) · [`data/history/americasm.csv`](../data/history/americasm.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+americasm&project=americasm).</sub>
