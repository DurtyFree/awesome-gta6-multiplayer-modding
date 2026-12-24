# SixM Pro

> Chinese-language client launcher and laptop server console around a modified SixM core (sixm.dll / sixm-server.exe) for 2-3 player sessions on the larp and VODKA runners.

[← Back to the list](../README.md#multiplayer-platforms) · Category: **Multiplayer platforms**

SixM Pro (kxbqn03, commits as zzqwudi) has two Rust apps: a client that injects the core, isolates online saves from single-player saves and discovers rooms over LAN/EasyTier, and a server console for hosting on a laptop (player management, weather/time/police sync, frpc tunnelling, "green" server pack export). The README describes changes to the core: vehicle handover fixes, long teleports, wider sync range and police sync.
Release notes say v1.5.0 is based on upstream SixM build 191 (p11.196). That build and protocol numbering matches traidy2222/sixm (now FasterMP), but the repository does not name its upstream.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Frequent releases (v1.3.3 to v1.5.1, 2026-12-13 to 2026-12-17) with single-digit download counts; no footage or test reports. Gameplay depends on the modified SixM core. |
| Source | 🔓/🔒 Partly open |
| Languages | Rust |
| Repo | <https://github.com/kxbqn03/sixm-pro> |
| Created | 2026-12-13 <sub>(GitHub repository creation date)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "sixm"))</sub> |
| Last sign of activity | 2026-12-17 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 0 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v1.5.1` (2026-12-17)

### Stars over time

<img src="../assets/sparklines/sixm-pro-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 0 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 0 | 0 | 0 |  |  |  |  |  |
| 2026-12-18 | 0 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | ❔ |
| Vehicle sync | ❔ |
| World state sync (time, weather, objects) | 🟨 |
| Dedicated server | ✅ |
| Launcher / client | ✅ |
| Server browser | 🟨 |

## ⚠️ Things to be careful about

- The modified sixm.dll and sixm-server.exe ship only as release binaries; their source is not in the repository, although the likely upstream (FasterMP) is GPL-3.0.
- No license file.
- Client and server-console executables self-update from the repository's releases.
- Same name as several unrelated 'SixM' projects.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-17** · release · v1.5.1 with smooth weather transitions. ([source](https://github.com/kxbqn03/sixm-pro/releases/tag/v1.5.1))
- **2026-12-16** · release · v1.5.0, core updated to upstream SixM build 191 (p11.196). ([source](https://github.com/kxbqn03/sixm-pro/releases/tag/v1.5.0))
- **2026-12-13** · release · v1.3.3 to v1.4.3 released on the repository's first day. ([source](https://github.com/kxbqn03/sixm-pro/releases))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/sixm-pro.yml`](../data/projects/sixm-pro.yml) · [`data/history/sixm-pro.csv`](../data/history/sixm-pro.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+sixm-pro&project=sixm-pro).</sub>
