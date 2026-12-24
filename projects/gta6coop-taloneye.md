# Wanted Together (TalonEye)

> Open-source Rust two-player story co-op mod for the larp and VODKA runners; one player hosts by IP and the host's world, save and clock are mirrored to the guest.

[← Back to the list](../README.md#co-op-mods) · Category: **Co-op mods**

Wanted Together (gta6coop until 2026-12) pairs a Jason and a Lucia player over UDP (host/join by address, optional session code, hole punching). The README lists a stand-in for the partner that walks, drives, aims and fires, shared rides, revive, shared wanted level, time/weather sync, and copies of the host's nearby peds and traffic on the guest. Missions are not shared; each game runs its own story script.
It is built from SixM's code (traidy2222/sixm, now FasterMP), credited in ATTRIBUTION.md, and runs standalone without a SixM server. A co-op menu is also offered as a phone app through VISE.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Four releases (v0.1.0 to v0.2.1) on 2026-12-17 with a long feature list, but the README lists many natives as "not yet tried in the game"; no footage or independent test reports found. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Rust |
| Also known as | gta6coop |
| Repo | <https://github.com/TalonEye/Wanted-Together> |
| Created | 2026-12-14 <sub>(GitHub repository creation date)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta6 coop"))</sub> |
| Last sign of activity | 2026-12-23 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 7 stars · 🍴 1 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.5.0` (2026-12-23)

### Stars over time

<img src="../assets/sparklines/gta6coop-taloneye-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 7 | 1 | 0 |  |  |  |  |  |
| 2026-12-21 | 2 | 1 | 0 |  |  |  |  |  |
| 2026-12-18 | 0 | 0 | 0 |  |  |  |  |  |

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
| Text chat | 🟨 |
| Launcher / client | ❌ |
| Publicly playable build | 🟨 |

## ⚠️ Things to be careful about

- Release zips ship prebuilt mod DLL/ASI binaries.
- Includes an experimental "probe" mode that the README says may crash the game.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-23** · release · v0.5.0 under the new name Wanted Together. ([source](https://github.com/TalonEye/Wanted-Together/releases))
- **2026-12-17** · commit · Co-op menu as a VISE phone app, controller support, mission script detection. ([source](https://github.com/TalonEye/gta6coop/commits/main))
- **2026-12-17** · release · v0.2.1 (fixes doubled street on the guest, smoother partner car); v0.1.0 to v0.2.0 the same day. ([source](https://github.com/TalonEye/gta6coop/releases/tag/v0.2.1))
- **2026-12-14** · created · Repository created. ([source](https://github.com/TalonEye/gta6coop))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/gta6coop-taloneye.yml`](../data/projects/gta6coop-taloneye.yml) · [`data/history/gta6coop-taloneye.csv`](../data/history/gta6coop-taloneye.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+gta6coop-taloneye&project=gta6coop-taloneye).</sub>
