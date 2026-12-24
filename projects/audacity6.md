# Audacity6

> GTA VI Rust scripting SDK and a6modloader mod loader with a documentation site listing 6,829 natives, JOAAT hashes and voice names; runs on ViceHook-compatible hooks.

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

The documentation site covers a Rust SDK (audacity6-sdk) for .asi plugins and a6modloader packages (mod.toml manifests, hot reload on Insert, fault isolation), a searchable native reference (6,829 natives in 55 namespaces), a JOAAT hash dictionary, voice identifiers, offsets for Xbox Series build 1.0.2.1, and llms.txt files for AI coding agents. The loader and SDK crates are in the separate Audacity-6-Modloader repository (GPL-3.0-or-later; v1.0.0 on 2026-12-11).
The docs also describe FiveM-style "OneSync" multiplayer server scripting; the networking crate it names (audacity6-net) is not in the public repositories. The same group publishes a launcher that installs a port build (not linked).

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Mod loader v1.0.0 (2026-12-11) is labelled "Phase 1": implemented but not yet verified in game across builds. Docs repo has three commits (2026-12-14 to 2026-12-15). Multiplayer features are documented only; no public server code. |
| Source | 🔓/🔒 Partly open (MIT) |
| Languages | Rust |
| Repo | <https://github.com/Audacity6L/Audacity-6-Modloader> |
| Website | <https://audacity6io.github.io/Audacity-6-Docs/> |
| Discord | <https://discord.gg/USJFxrpCM4> |
| Docs | <https://audacity6io.github.io/Audacity-6-Docs/> |
| Documentation repository | <https://github.com/Audacity6io/Audacity-6-Docs> |
| Created | 2026-12-06 <sub>(Discord server creation date (guild id snowflake of discord.gg/USJFxrpCM4))</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta6 natives"))</sub> |
| Last sign of activity | 2026-12-23 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 2 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v1.0.1` (2026-12-23)
- Discord: 5 members, 0 online (server “Audacity 6”, server created 2026-12-06)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/audacity6-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 2 | 0 | 0 | 5 | 0 |  |  |  |
| 2026-12-21 | 2 | 0 | 0 | 5 | 0 |  |  |  |
| 2026-12-18 | 2 | 0 | 0 | 4 | 0 |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | 🟨 |
| ASI / plugin loading | 🟨 |
| Plugin / SDK API | 🟨 |
| Hot reload | 🟨 |
| Bundled native names / DB | ✅ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- The project's launcher downloads and installs a port build of the game (not linked here).
- Documented multiplayer server crates are not in the public repositories.
- Prebuilt unsigned loader DLL in the mod loader release.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-23** · release · v1.0.1; also mirrored on git.gtahub.st. ([source](https://github.com/Audacity6L/Audacity-6-Modloader/releases))
- **2026-12-15** · commit · Docs add about 96,000 carved hashes and RPF name-carving tools. ([source](https://github.com/Audacity6io/Audacity-6-Docs/commit/68880b2f62e783f628c095730ebdcd3f84ce67c2))
- **2026-12-14** · website · Documentation site published (v1.0.0 of the docs repository). ([source](https://github.com/Audacity6io/Audacity-6-Docs/releases/tag/v1.0.0))
- **2026-12-11** · release · a6modloader v1.0.0 with a hello_mod example package. ([source](https://github.com/Audacity6L/Audacity-6-Modloader/releases/tag/v1.0.0))
- **2026-12-06** · discord · Audacity 6 Discord server created (4 members on 2026-12-18). ([source](https://discord.gg/USJFxrpCM4))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/audacity6.yml`](../data/projects/audacity6.yml) · [`data/history/audacity6.csv`](../data/history/audacity6.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+audacity6&project=audacity6).</sub>
