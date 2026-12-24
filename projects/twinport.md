# TwinPort

> Couch co-op for the VODKA PC port: up to four players on a shared camera, two in split screen, or one friend streaming in from a second PC.

[← Back to the list](../README.md#co-op-mods) · Category: **Co-op mods**

TwinPort is a launcher plus co-op plugin that lets players 2 to 4 join a story-mode session on the same PC with their own controllers. It adds an in-game menu for players, cameras, co-op rules (friendly fire, ammo, revive) and three aim-assist modes. Version 1.0.0 (2026-12-22) also offers two-player split screen and an experimental Remote Play mode, which streams the host's game to player 2 on another PC in the same local network.
It credits 4PlayersCoop by vyksav, ToxiCreep's VODKA port of it and modpapi's ScriptHook VI. Launcher MIT; co-op plugin, patches and scripts GPL-3.0-or-later.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | Versioned releases with a detailed status table; most features tested in automated runs with virtual controllers, 2-player play with physical controllers confirmed by the author; four physical controllers, Parsec and Remote Play between two PCs untested. One PC runs the game, so there is no network sync. |
| Source | 🔓 Open source (MIT) |
| Languages | C++ |
| Repo | <https://github.com/tadikwa/twinport> |
| Upstream 4PlayersCoop | <https://github.com/vyksav/4PlayersCoop> |
| Created | 2026-12-14 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search))</sub> |
| Last sign of activity | 2026-12-22 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 13 stars · 🍴 0 forks · 👀 0 watchers · 1 open issues · state `ok` · latest release `v1.0.0` (2026-12-22)

### Stars over time

<img src="../assets/sparklines/twinport-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 13 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 12 | 0 | 0 |  |  |  |  |  |
| 2026-12-17 | 7 | 0 | 0 |  |  |  |  |  |
| 2026-12-16 | 6 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | ❌ |
| Weapon & combat sync | ✅ |
| Dedicated server | ❌ |
| Launcher / client | ✅ |
| Publicly playable build | ✅ |

## ⚠️ Things to be careful about

- Launcher executable is not code-signed (README tells users to bypass SmartScreen).
- Ships patches against a PC port (VODKA) and a patched co-op launch host.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-22** · release · v1.0.0, first release marked stable: up to four players on one screen, two in split screen, experimental Remote Play on a local network. ([source](https://github.com/tadikwa/twinport/releases))
- **2026-12-17** · release · v0.8.0-beta3 pre-release for VODKA 0.7.7 (split-screen detail fix, Remote client fixes); 0.7.0 stays the recommended version. ([source](https://github.com/tadikwa/twinport/releases/tag/v0.8.0-beta3))
- **2026-12-17** · release · v0.8.0-beta1 pre-release adds two-player split screen and an experimental Remote mode for player 2 on another PC. ([source](https://github.com/tadikwa/twinport/releases/tag/v0.8.0-beta1))
- **2026-12-16** · release · v0.8.0-alpha3 pre-release. ([source](https://github.com/tadikwa/twinport/releases))
- **2026-12-14** · created · Repository created. ([source](https://github.com/tadikwa/twinport))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/twinport.yml`](../data/projects/twinport.yml) · [`data/history/twinport.csv`](../data/history/twinport.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+twinport&project=twinport).</sub>
