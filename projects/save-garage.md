# Save Garage

> Open-source GTA VI story-mode save editor (money, items, vehicles, outfits, stats, completion) for PS5 and, experimentally, Xbox saves; desktop app or local browser UI.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

Python app with a browser front end, in 16 languages. PS5 saves move through the console's own Data Transfer and are decrypted and re-signed by the third-party GarlicSaves service; Xbox cloud saves (experimental) go through the Xbox app on Windows. Does not include save keys: it reads them on request from a third-party repository file. Backs up the original save before changes. Signed releases since 1.30.0.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▰▱ **Beta** — Feature-complete for its scope; public testing, known bugs. |
| Maturity notes | Very frequent releases (v1.0.0 on 2026-11-24 to v1.64.0 on 2026-12-17, 2,200+ commits, over 500,000 release asset downloads); PS5 path is the main one, Xbox and other platforms are marked experimental. |
| Source | 🔓 Open source (GPL-3.0) |
| Languages | Python, JavaScript |
| Repo | <https://github.com/NotHGM/save-garage> |
| Website | <https://savegarage.dev> |
| Created | 2026-11-24 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (linked from gta6-hash-database))</sub> |
| Last sign of activity | 2026-12-22 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 964 stars · 🍴 132 forks · 👀 4 watchers · 355 open issues · state `ok` · latest release `v1.68.0` (2026-12-22)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/save-garage-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 964 | 132 | 4 |  |  |  |  |  |
| 2026-12-21 | 875 | 123 | 3 |  |  |  |  |  |
| 2026-12-18 | 746 | 107 | 1 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | ❌ |
| Write / repack archives | ❌ |
| View assets | ❌ |
| Export assets | ❌ |
| Import / replace assets | ❌ |
| Public release | ✅ |

## ⚠️ Things to be careful about

- PS5 saves, including the PSN account ID stored in them, are sent to a third-party online service (GarlicSaves) for decryption and re-signing; requires a GarlicSaves account.
- Save keys are downloaded on request from a third-party repository, not shipped.
- Releases also include a PS5 payload (ELF) for jailbroken consoles that join a community decryption pool.

## Timeline

- **2026-12-22** · release · v1.68.0. ([source](https://github.com/NotHGM/save-garage/releases))
- **2026-12-17** · release · v1.64.0: optional colour themes and named body-shape controls (community pull requests). ([source](https://github.com/NotHGM/save-garage/releases/tag/v1.64.0))
- **2026-12-15** · release · v1.63.1. ([source](https://github.com/NotHGM/save-garage/releases/tag/v1.63.1))
- **2026-11-24** · release · v1.0.0: first release. ([source](https://github.com/NotHGM/save-garage/releases/tag/v1.0.0))

## Notes

Listed as a modding tool even though it is a save editor rather than an asset or archive tool.

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/save-garage.yml`](../data/projects/save-garage.yml) · [`data/history/save-garage.csv`](../data/history/save-garage.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+save-garage&project=save-garage).</sub>
