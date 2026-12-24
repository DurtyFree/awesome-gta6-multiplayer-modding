# Kerosene

> Open-source story-mode menu/trainer for GTA VI on the Xbox-build PC ports, built on the ViceHook SDK, with an addon API that lets other plugins add pages and spawn entities.

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

Kerosene is primarily a trainer (player, weapons customization, vehicles, item spawner, world options) that runs under VIctory, foxhound, darner, larp and its forks, Ocean Drive and VODKA, built on ViceHook. It is listed here because other plugins plug into it through its addon API (a single C header; API 1.2 adds spawning through Kerosene).
The VISE installer can optionally install it, and VI:MP credits it.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Frequent alpha releases (v0.13.1-alpha on 2026-12-17), large feature set and wide use (about 700 stars); the addon API is young and the menu depends on ViceHook. |
| Source | 🔓 Open source (MIT) |
| Languages | C++ |
| Repo | <https://github.com/ACDevkit/Kerosene> |
| Website | <https://kerosene.gg> |
| Discord | <https://discord.gg/sDN7XhsYy7> |
| Fluxer | <https://fluxer.gg/FzUNNmdM> |
| Docs | <https://github.com/ACDevkit/Kerosene/blob/main/docs/ADDONS.md> |
| Created | 2026-12-02 <sub>(Discord server creation date (guild id snowflake of discord.gg/sDN7XhsYy7))</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search / web search))</sub> |
| Last sign of activity | 2026-12-24 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 996 stars · 🍴 134 forks · 👀 6 watchers · 171 open issues · state `ok` · latest release `v0.14.5-alpha` (2026-12-22)
- Discord: 1280 members, 263 online (server “Kerosene.gg”, server created 2026-12-02)
- Fluxer: 680 members, 100 online (server “Kerosene.gg”)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/kerosene-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 996 | 134 | 6 | 1280 | 263 | 680 | 100 |  |
| 2026-12-21 | 869 | 113 | 7 | 1075 | 229 | 564 | 72 |  |
| 2026-12-17 | 741 | 93 | 4 | 814 | 221 | 442 | 60 |  |
| 2026-12-16 | 698 | 92 | 4 | 733 | 187 | 397 | 67 |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Plugin / SDK API | ✅ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Unsigned DLL/ASI binaries; main download page is on kerosene.gg.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-22** · release · v0.14.5-alpha; the source is now also mirrored on git.kerosene.gg. ([source](https://github.com/ACDevkit/Kerosene/releases))
- **2026-12-17** · release · v0.13.1-alpha with character restore fixes, more supported runners and ViceHook 0.13.0. ([source](https://github.com/ACDevkit/Kerosene/releases/tag/v0.13.1-alpha))
- **2026-12-16** · release · v0.13.0-alpha with weapon customization, item spawner and menu search. ([source](https://github.com/ACDevkit/Kerosene/releases/tag/v0.13.0-alpha))
- **2026-12-15** · release · v0.12.1-alpha released. ([source](https://github.com/ACDevkit/Kerosene/releases/tag/v0.12.1-alpha))
- **2026-12-02** · discord · Kerosene.gg Discord server created (733 members on 2026-12-16; Fluxer server 397). ([source](https://discord.gg/sDN7XhsYy7))

## Notes

Borderline for this list, since it is mainly a trainer; included for its addon API.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/kerosene.yml`](../data/projects/kerosene.yml) · [`data/history/kerosene.csv`](../data/history/kerosene.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+kerosene&project=kerosene).</sub>
