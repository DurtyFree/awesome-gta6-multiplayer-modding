# Altify MP

> Peer-to-peer co-op plugin for the worldsmith-expanded GTA VI trainer; one player hosts their story world and friends join with a pass phrase. For the Xbox-build PC ports.

[← Back to the list](../README.md#co-op-mods) · Category: **Co-op mods**

Altify MP is a Rust plugin for the wstrainer-expanded (worldsmith-expanded) trainer. One player hosts their own story world and other players join with a pass phrase; remote players appear as puppets. Connections use LAN discovery, DHT/DNS lookup, hole punching and relays, so no dedicated server is needed.
The README's status table says every live test so far ran on one PC with test bots; two real players on two PCs is listed as untested.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Host, join, kick, puppets walking/driving/emotes and host time/weather/traffic were seen live only with test bots on a single PC. Two real players on two PCs is untested; shared-car driving is not synced. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Rust |
| Repo | <https://github.com/Altify-Developing/altify-mp> |
| wstrainer-expanded (required trainer) | <https://github.com/Altify-Developing/wstrainer-expanded> |
| Altify M.A.P plugin | <https://github.com/Altify-Developing/altify-map> |
| Altify Lua plugin | <https://github.com/Altify-Developing/altify-lua> |
| Created | 2026-12-09 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(maintainer starter list)</sub> |
| Last sign of activity | 2026-12-13 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 3 stars · 🍴 1 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/altify-mp-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 3 | 1 | 0 |  |  |  |  |  |
| 2026-12-21 | 2 | 1 | 0 |  |  |  |  |  |
| 2026-12-17 | 2 | 1 | 0 |  |  |  |  |  |
| 2026-12-16 | 2 | 1 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | 🟨 |
| Vehicle sync | 🟨 |
| World state sync (time, weather, objects) | 🟨 |
| Dedicated server | ❌ |
| Text chat | ✅ |
| Launcher / client | ❌ |
| Publicly playable build | 🟨 |

## ⚠️ Things to be careful about

- Release assets are prebuilt DLLs.
- The same GitHub account hosts a remote access tool (RAT) promotion repo, Discord token checker/joiner/account generator tools and a GitHub view bot.
- README calls itself an "unofficial community build" of Altify-Developing/altify-mp although it is that repo, so provenance is confusing.
- Depends on a trainer fork whose upstream (worldsmithh/WorldSmithTrainerVI) no longer exists on GitHub.
- The same account also hosts a PC port fork (not linked).

## Timeline

- **2026-12-13** · release · v0.2.5 pre-release (raw altify_mp.dll); last push to date. ([source](https://github.com/Altify-Developing/altify-mp/releases))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/altify-mp.yml`](../data/projects/altify-mp.yml) · [`data/history/altify-mp.csv`](../data/history/altify-mp.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+altify-mp&project=altify-mp).</sub>
