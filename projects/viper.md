# VIper Framework

> Open-source GTA VI mod loader, in-memory runtime and no_std Rust mod SDK for the Xbox-build PC ports, with a separate GUI mod manager and mod marketplace.

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

VIper loads mods through ASI or proxy DLLs (viper_asi.dll, xinput1_4.dll, version.dll) into viper_core.dll, which finds the game in memory, hosts mods with hot reload and can coexist with VISE. Mods are no_std Rust crates that cross-compile without MSVC.
The VIper Mod Manager (separate repository) adds a desktop app, in-game overlay, profiles and a marketplace on viper-mods.com. It targets build 1.0.2.1 across many compatibility layers.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Many tagged releases (v0.3.12 on 2026-12-15) with documented SDK, hot reload and a mod marketplace (the Mod Manager README claims 216+ mods); still pre-1.0 with frequent beta tags. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Rust |
| Repo | <https://github.com/viper-community/viper> |
| Website | <https://viper-mods.com> |
| VIper Mod Manager | <https://github.com/viper-community/viper-mod-manager> |
| Mod template | <https://github.com/viper-mods/mod-template> |
| Discord (temporary invite, expires 2026-12-27) | <https://discord.gg/4hbkVNgXy> |
| Created | 2026-11-25 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search / web search))</sub> |
| Last sign of activity | 2026-12-17 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 68 stars · 🍴 16 forks · 👀 1 watchers · 3 open issues · state `ok` · latest release `v0.3.12` (2026-12-15)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/viper-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 68 | 16 | 1 |  |  |  |  |  |
| 2026-12-21 | 64 | 16 | 1 |  |  |  |  |  |
| 2026-12-17 | 61 | 16 | 1 |  |  |  |  |  |
| 2026-12-16 | 60 | 16 | 1 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| ASI / plugin loading | ✅ |
| Plugin / SDK API | ✅ |
| Hot reload | ✅ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- The install script downloads DLLs at install time (SHA-256 verified) instead of shipping them in the zip.
- Marketplace distributes third-party binary mods.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-17** · commit · README rewritten with runtime matrix, FAQ and five translated READMEs. ([source](https://github.com/viper-community/viper/commits/main))
- **2026-12-16** · release · VIper Mod Manager v0.3.12, first release from its own repository. ([source](https://github.com/viper-community/viper-mod-manager/releases/tag/v0.3.12))
- **2026-12-15** · release · v0.3.12 released. ([source](https://github.com/viper-community/viper/releases/tag/v0.3.12))
- **2026-12-15** · other · VIper Mod Manager repository created. ([source](https://github.com/viper-community/viper-mod-manager))
- **2026-11-27** · discord · Community Discord server created (1,174 members on 2026-12-16). ([source](https://viper-mods.com))

## Notes

The only Discord invite found (on viper-mods.com and the README, still valid on 2026-12-18) expires on 2026-12-27, so it is not set as links.discord.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/viper.yml`](../data/projects/viper.yml) · [`data/history/viper.csv`](../data/history/viper.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+viper&project=viper).</sub>
