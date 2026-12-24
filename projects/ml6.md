# ML6

> Native modding framework and RAGE 9 SDK for GTA VI on jailbroken PS5 (01.002.001) with an in-game MODS tab, hot-reloadable plugins, scripting and experimental custom assets.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

ML6 is a PS5 payload (ML6.elf) that loads up to 16 .g6mod C plugins, verified .g6patch binary patches, plain-text .g6s scripts and experimental .g6mesh assets, and adds a MODS tab to the pause-menu settings. Plugins can be hot-pushed from a PC over the LAN.
The SDK includes headers, RAGE 9 databases, Python CLI tools and 16 plugin sources. Most files are MIT; one loader file ported from ps5debug-NG is GPL-3.0.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | v0.1-alpha with preloaded example mods; the README reports long live test sessions on PS5 firmware 11.60. All activity happened on 2026-12-03 and 2026-12-04. |
| Source | 🔓 Open source (MIT AND GPL-3.0-only) |
| Languages | C, Python |
| Repo | <https://github.com/ClumsyPandal1/ML6> |
| Created | 2026-12-03 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-04 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 9 stars · 🍴 0 forks · 👀 1 watchers · 2 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/ml6-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 9 | 0 | 1 |  |  |  |  |  |
| 2026-12-21 | 8 | 0 | 1 |  |  |  |  |  |
| 2026-12-17 | 8 | 0 | 1 |  |  |  |  |  |
| 2026-12-16 | 8 | 0 | 1 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Script threads / fibers | ✅ |
| Plugin / SDK API | ✅ |
| Hot reload | ✅ |
| Bundled native names / DB | 🟨 |
| Documentation | 🟨 |
| Public binary release | 🟨 |

## ⚠️ Things to be careful about

- Kernel-level payload for jailbroken PS5 consoles.

## Timeline

- **2026-12-03** · release · v0.1-alpha pre-release. ([source](https://github.com/ClumsyPandal1/ML6/releases/tag/v0.1-alpha))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/ml6.yml`](../data/projects/ml6.yml) · [`data/history/ml6.csv`](../data/history/ml6.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+ml6&project=ml6).</sub>
