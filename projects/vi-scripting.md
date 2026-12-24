# VI Scripting (ragetools)

> Lua scripting runtime for GTA VI under the VIctory port, with an in-game F8 console and Lua resources that can be started, stopped and restarted while playing.

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

The runtime ships as a launcher executable plus a folder with Lua, Dear ImGui and a built-in natives table. Resources are folders with an optional manifest.lua, exports and events; a Resources window profiles script time, Lua memory and native calls per resource.
It needs a VIctory build that loads host DLLs through VICTORY_LOAD_DLLS. The same organisation publishes rage.tools / vi-natives and OpenRage (listed separately).

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | Detailed README and example resources, but no releases and no license; no activity since 2026-12-04. Its target port network was hit by a DMCA takedown around 2026-12-01. |
| Source | 🔓 Open source |
| Languages | Rust, Lua |
| Repo | <https://github.com/ragetools/vi-scripting> |
| API reference | <https://github.com/ragetools/vi-scripting/blob/main/API.md> |
| Created | 2026-11-29 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-04 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 2 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/vi-scripting-large.svg" alt="stars over time" width="480" height="120">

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
| Native invocation | ✅ |
| Script threads / fibers | ✅ |
| Hot reload | ✅ |
| Bundled native names / DB | ✅ |
| Documentation | 🟨 |
| Public binary release | ❌ |

## ⚠️ Things to be careful about

- No license file.
- Requires an unofficial PC port (VIctory) of a leaked console build.

## Timeline

- **2026-12-04** · commit · Last push. ([source](https://github.com/ragetools/vi-scripting))
- **2026-12-01** · other · Take-Two DMCA notice covering its target port network. ([source](https://github.com/github/dmca/blob/master/2026/12/2026-12-01-take-two-6.md))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vi-scripting.yml`](../data/projects/vi-scripting.yml) · [`data/history/vi-scripting.csv`](../data/history/vi-scripting.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vi-scripting&project=vi-scripting).</sub>
