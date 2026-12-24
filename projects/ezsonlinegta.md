# EzsOnlineGta

> Peer-to-peer two-player online co-op mod (EzsMenu) loaded as a DX12 dxgi.dll proxy, based on menyoo-dx12; for the Xbox-build PC ports.

[← Back to the list](../README.md#co-op-mods) · Category: **Co-op mods**

EzsOnlineGta (in game EzsMenu) connects two players directly over UDP; each keeps their own save and sees the other moving, driving, aiming and shooting. An optional host mode shares NPCs, traffic and police; missions and story progress are not shared. The README suggests a virtual LAN such as Radmin VPN for internet play.
Overlay, renderer and engine hooks started from menyoo-dx12 by joeplenty (credited).

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Code with a detailed sync list and a solo replay test mode; README labels it experimental and no footage or test reports were found. Last push 2026-12-11. |
| Source | 🔓 Open source (MIT) |
| Languages | Rust |
| Also known as | EzsMenu |
| Repo | <https://github.com/EsstorKSP/EzsOnlineGta> |
| Based on menyoo-dx12 | <https://github.com/joeplenty/menyoo-dx12> |
| Created | 2026-12-08 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search))</sub> |
| Last sign of activity | 2026-12-11 <sub>(release 1.3.5)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 2 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `1.3.5` (2026-12-11)

### Stars over time

<img src="../assets/sparklines/ezsonlinegta-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 2 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 2 | 0 | 0 |  |  |  |  |  |
| 2026-12-17 | 2 | 0 | 0 |  |  |  |  |  |
| 2026-12-16 | 2 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | 🟨 |
| Vehicle sync | 🟨 |
| NPC / ped sync | 🟨 |
| Weapon & combat sync | 🟨 |
| World state sync (time, weather, objects) | 🟨 |
| Dedicated server | ❌ |
| Publicly playable build | 🟨 |

## ⚠️ Things to be careful about

- Distributed as a prebuilt dxgi.dll proxy; host must open UDP port 7788.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-11** · release · Release 1.3.5. ([source](https://github.com/EsstorKSP/EzsOnlineGta/releases))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/ezsonlinegta.yml`](../data/projects/ezsonlinegta.yml) · [`data/history/ezsonlinegta.csv`](../data/history/ezsonlinegta.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+ezsonlinegta&project=ezsonlinegta).</sub>
