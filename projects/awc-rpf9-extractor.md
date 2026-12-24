# AWC from RPF9 Extractor & AWC Radio

> Python tools that find, play and extract AWC audio (music, radio, score) from GTA VI RPF9 archives, plus a radio player for PC and an Android companion app.

[← Back to the list](../README.md#modding-tools) · Category: **Modding tools**

Two programs in one repository. AWC Tool scans audio.rpf for audio containers without the table of contents, writes Opus streams 1:1 (optionally FLAC/WAV/MP3 via FFmpeg) and lists unencrypted archive contents. AWC Radio rebuilds the in-game radio stations, podcasts and score from the user's own audio config, with an Android app fed by locally generated station packs. English and German interface. No game data included.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▰▱▱ **Alpha** — Usable by testers; many features missing or unstable. |
| Maturity notes | 23 releases from v1.0.0 (2026-11-22) to v2.16.0 (2026-11-29) with Windows builds and an Android APK; audio only, read/export only. Last push 2026-11-30. |
| Source | 🔓 Open source (MIT) |
| Languages | Python, Java |
| Also known as | AWC Tool, AWC Radio |
| Repo | <https://github.com/Albotterin/AWC_from_RPF9_Extractor> |
| Created | 2026-11-22 <sub>(https://github.com/Albotterin/AWC_from_RPF9_Extractor)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (Ahmet-Dedeler/awesome-gta6-reverse-engineering))</sub> |
| Last sign of activity | 2026-11-30 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 28 stars · 🍴 3 forks · 👀 0 watchers · 7 open issues · state `ok` · latest release `v2.16.0` (2026-11-29)

### Stars over time

<img src="../assets/sparklines/awc-rpf9-extractor-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 28 | 3 | 0 |  |  |  |  |  |
| 2026-12-21 | 25 | 3 | 0 |  |  |  |  |  |
| 2026-12-18 | 25 | 2 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Read game archives | 🟨 |
| Write / repack archives | ❌ |
| View assets | ✅ |
| Export assets | ✅ |
| Import / replace assets | ❌ |
| Public release | ✅ |

## ⚠️ Things to be careful about

- Release assets are prebuilt Windows executables and an Android APK; the APK can download and install its own updates.

## Timeline

- **2026-11-30** · commit · Menu and loading screen music added to the score and a jukebox playlist (source only, app 1.22). ([source](https://github.com/Albotterin/AWC_from_RPF9_Extractor/commits/main))
- **2026-11-29** · release · v2.16.0: window for the unencrypted contents of an RPF9 archive; Android app 1.21. ([source](https://github.com/Albotterin/AWC_from_RPF9_Extractor/releases/tag/v2.16.0))
- **2026-11-22** · release · First release v1.0.0. ([source](https://github.com/Albotterin/AWC_from_RPF9_Extractor/releases/tag/v1.0.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/awc-rpf9-extractor.yml`](../data/projects/awc-rpf9-extractor.yml) · [`data/history/awc-rpf9-extractor.csv`](../data/history/awc-rpf9-extractor.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+awc-rpf9-extractor&project=awc-rpf9-extractor).</sub>
