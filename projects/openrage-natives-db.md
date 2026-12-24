# OpenRAGE natives-db

> GTA VI native database built by scanning the game scripts: each native by executable address with argument/return slots and call sites; web view at natives-db.openrage.dev.

[← Back to the list](../README.md#native-databases--research) · Category: **Native databases & research**

Identifies natives by the RVA used in the scripts' call_native instruction instead of a hash, stored per build. Script reading comes from the OpenRAGE explorer (Two-Play/openRAGE). Names, parameters and notes are meant to be added by hand.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | First round per README: addresses, call counts and slot shapes generated from 745 scripts (Xbox 1.0.2.1); no native had a name yet when last pushed (2026-12-07). |
| Source | 🔓 Open source |
| Languages | Python |
| Repo | <https://github.com/openRAGE-org/gta6-natives> |
| Website | <https://natives-db.openrage.dev/> |
| Created | 2026-12-05 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-07 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 3 stars · 🍴 1 forks · 👀 0 watchers · 0 open issues · state `ok`
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/openrage-natives-db-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 3 | 1 | 0 |  |  |  |  |  |
| 2026-12-21 | 3 | 1 | 0 |  |  |  |  |  |
| 2026-12-17 | 3 | 1 | 0 |  |  |  |  |  |
| 2026-12-16 | 3 | 1 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native names / hashes | ❌ |
| Parameter & return types | 🟨 |
| Descriptions / documentation | 🟨 |
| Searchable web UI | ✅ |
| Machine-readable export (JSON, headers) | ✅ |

## ⚠️ Things to be careful about

- No license file on purpose (README: name, owner and licence not decided yet).

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/openrage-natives-db.yml`](../data/projects/openrage-natives-db.yml) · [`data/history/openrage-natives-db.csv`](../data/history/openrage-natives-db.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+openrage-natives-db&project=openrage-natives-db).</sub>
