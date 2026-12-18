# G6MP (GTA 6 Online)

> Rust skeleton of a FiveM/alt:V-style GTA VI multiplayer framework (UDP protocol, dedicated server, CLI test client, C-ABI bridge SDK); not hooked into the game.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

G6MP (repository eNesPL/gta6-online, README in Polish) has a binary UDP protocol, a 30 Hz dedicated server with area-of-interest filtering, chat and commands, a CLI client with bot mode, and a C-ABI bridge SDK meant to connect to a compatibility layer. The docs folder holds native database dumps and sync plans that reference SixM. Interpolation, scripting and game integration are roadmap items.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Server, protocol and test client code with integration tests, but no game integration; inactive since 2026-11-28. |
| Source | 🔓 Open source |
| Languages | Rust, Python |
| Also known as | gta6-online |
| Repo | <https://github.com/eNesPL/gta6-online> |
| Created | 2026-11-27 <sub>(GitHub repository creation date)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta6 multiplayer"))</sub> |
| Last sign of activity | 2026-11-28 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-18 |

## Latest metrics

Checked 2026-12-18.

- GitHub: ⭐ 2 stars · 🍴 1 forks · 👀 0 watchers · 0 open issues · state `ok`

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online |
|---|---|---|---|---|---|---|---|
| 2026-12-18 | 2 | 1 | 0 |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | ❌ |
| Vehicle sync | ❌ |
| Dedicated server | 🟨 |
| Server-side scripting API | 🗓️ |
| Text chat | 🟨 |

## ⚠️ Things to be careful about

- No license file.
- Repository includes large dumps of game-derived native and asset name data (docs/).

## Timeline

- **2026-11-28** · commit · Last push (bridge SDK and docs). ([source](https://github.com/eNesPL/gta6-online/commits/main))
- **2026-11-27** · created · Initial G6MP framework commit. ([source](https://github.com/eNesPL/gta6-online))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/g6mp.yml`](../data/projects/g6mp.yml) · [`data/history/g6mp.csv`](../data/history/g6mp.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+g6mp&project=g6mp).</sub>
