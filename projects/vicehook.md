# ViceHook

> Script Hook V-style script hook for GTA VI story mode on the Xbox-build PC ports, loading .asi plugins and Lua mods, with C++ SDK and the bundled ViceMenu trainer.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

ViceHook loads .asi plugins and sandboxed Lua 5.4 mods (since v0.9.0) into offline story mode of the Xbox Series build 1.0.2.1 running under a PC compatibility layer. It ships a C++ plugin SDK, a native console, a native call tracer and the ViceMenu trainer.
It is used as a base by other projects, including the VI:MP client, the Kerosene menu and the VHMM shared menu, and ScriptHookVI (nanoeray) adopted its SDK in v0.10.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▰▱ **Beta** — Feature-complete for its scope; public testing, known bugs. |
| Maturity notes | 19 tagged releases in 18 days (v0.1.0 on 2026-11-30 to v0.14.2 on 2026-12-17), a documented C++ SDK, Lua mods and an in-game self-test (85 checks reported passing under VIctory and larp); other projects build on it. Pre-1.0, tied to one game build (1.0.2.1), offline story mode only. |
| Source | 🔓 Open source (MIT) |
| Languages | C++, Lua |
| Also known as | ViceMenu |
| Repo | <https://github.com/0x000NULL/vicehook> |
| Website | <https://vicehook.com/> |
| Discord | <https://discord.gg/JMUHz5CDF3> |
| Lua mod template | <https://github.com/0x000NULL/vicehook-lua-template> |
| Plugin template | <https://github.com/0x000NULL/vicehook-plugin-template> |
| Created | 2026-11-30 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(maintainer starter list)</sub> |
| Last sign of activity | 2026-12-24 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 191 stars · 🍴 30 forks · 👀 6 watchers · 16 open issues · state `ok` · latest release `v0.31.0` (2026-12-23)
- Discord: 122 members, 36 online (server “ViceHook”, server created 2026-12-16)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/vicehook-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 191 | 30 | 6 | 122 | 36 |  |  |  |
| 2026-12-21 | 152 | 27 | 4 | 88 | 20 |  |  |  |
| 2026-12-17 | 117 | 25 | 3 | 28 | 10 |  |  |  |
| 2026-12-16 | 103 | 21 | 3 | 9 | 4 |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ✅ |
| ASI / plugin loading | ✅ |
| Plugin / SDK API | ✅ |
| Hot reload | ✅ |
| Bundled native names / DB | ✅ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Unsigned DLL that hooks game code; the README explains antivirus warnings and publishes SHA-256 files for each release.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-23** · release · v0.31.0; new website vicehook.com with wiki, API and natives reference. ([source](https://github.com/0x000NULL/vicehook/releases))
- **2026-12-17** · release · v0.14.2 fixes stutter with ViceMenu loaded. ([source](https://github.com/0x000NULL/vicehook/releases/tag/v0.14.2))
- **2026-12-17** · release · v0.14.0 adds plugin APIs for audio, the game HUD, map markers and world entity lists. ([source](https://github.com/0x000NULL/vicehook/releases/tag/v0.14.0))
- **2026-12-17** · release · v0.13.0 bundles vicerpf for in-game data mods and loads VISE and ScriptHook VI .asi plugins. ([source](https://github.com/0x000NULL/vicehook/releases/tag/v0.13.0))
- **2026-12-17** · release · v0.12.0 adds a ViceMenu mods page, profiles, hotkeys and 13 languages. ([source](https://github.com/0x000NULL/vicehook/releases/tag/v0.12.0))
- **2026-12-16** · release · v0.11.0 released (third release in two days). ([source](https://github.com/0x000NULL/vicehook/releases/tag/v0.11.0))
- **2026-12-16** · discord · Project Discord server created (9 members on 2026-12-16). ([source](https://discord.gg/JMUHz5CDF3))
- **2026-12-12** · release · v0.9.0 adds Lua 5.4 mods to ViceMenu. ([source](https://github.com/0x000NULL/vicehook/releases/tag/v0.9.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vicehook.yml`](../data/projects/vicehook.yml) · [`data/history/vicehook.csv`](../data/history/vicehook.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vicehook&project=vicehook).</sub>
