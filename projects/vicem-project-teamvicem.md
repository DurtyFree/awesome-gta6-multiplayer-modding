# ViceM-Project (TeamViceM)

> AGPL launcher for GTA VI multiplayer (React/Tauri UI, Rust service crates) that runs today against a local mock backend; servers, sessions and presence are simulated.

[← Back to the list](../README.md#-graveyard) · Category: **Multiplayer platforms**

ViceM-Project is the "frontend side of the launcher project": a Tauri 2 + React launcher with server list, news, creator program and runtime manager, backed by Rust crates (vicem-core mock service, vicem-host, vicem-masterlist, vicem-runtime for the compatibility layer, vicem-sixm in-game plugin stub with a loopback pipe and no network). The README documents the HTTP contract a real backend must implement. A YouTube showcase ("Vicem Showcase V2 1 4", 2026-12-05) predates the repository.
sfx.re (VI:MP by SuccessorFX) credits TeamViceM. The TeamViceM account also holds forks of SixM, traidy2222's SixM, VI-MP, ReVIved-MP and AmericasM. No relation found to RK-Osss's ViceM or to vicem.gg (tracked as vicem).

## At a glance

| | |
|---|---|
| Status | ⚫ **Removed** — Repository, website or invite no longer exists. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Launcher interface works against a local mock; masterlist, sessions and presence are simulated and the in-game plugin has no networking yet. Three commits on 2026-12-10 only. |
| Source | 🔓 Open source (AGPL-3.0) |
| Languages | TypeScript, Rust |
| Repo | <https://github.com/TeamViceM/ViceM-Project> |
| Showcase video | <https://www.youtube.com/watch?v=I1jo9uPKFog> |
| YouTube channel | <https://www.youtube.com/@TeamViceM> |
| Created | 2026-12-05 <sub>(YouTube showcase upload date (repository created 2026-12-10))</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (credited on sfx.re))</sub> |
| Last sign of activity | 2026-12-10 <sub>(commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: repository state `dmca` (HTTP 451)

### Stars over time

<img src="../assets/sparklines/vicem-project-teamvicem-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | 13 | 2 | 0 |  |  |  |  |  |
| 2026-12-18 | 13 | 2 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Player sync | ❌ |
| Launcher / client | 🟨 |
| Server browser | 🟨 |
| Publicly playable build | ❌ |

## ⚠️ Things to be careful about

- Ko-fi funding link before any working backend.
- Same name as the unrelated VICEM (vicem.gg), RK-Osss's ViceM and several ViceMP projects.

## Timeline

- **2026-12-22** · removed · Named in Take-Two's DMCA notice of 2026-12-22, which describes it as a multiplayer launcher. ([source](https://github.com/github/dmca/blob/master/2026/12/2026-12-22-take-two.md))
- **2026-12-10** · commit · Frontend first push, showcase link and Ko-fi funding link. ([source](https://github.com/TeamViceM/ViceM-Project/commits/main))
- **2026-12-05** · video · "Vicem Showcase V2 1 4" uploaded (about 540 views by 2026-12-18). ([source](https://www.youtube.com/watch?v=I1jo9uPKFog))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vicem-project-teamvicem.yml`](../data/projects/vicem-project-teamvicem.yml) · [`data/history/vicem-project-teamvicem.csv`](../data/history/vicem-project-teamvicem.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vicem-project-teamvicem&project=vicem-project-teamvicem).</sub>
