# VI - Modding SDK (liam-mcelhaney122)

> Single-player GTA VI 1.0.2.1 modding SDK with a C ABI, generated C/C++/Python/Luau native bindings, a runtime DLL, API docs and a PSO schema; in-game runs read-only so far.

[← Back to the list](../README.md#scripting-frameworks--sdks) · Category: **Scripting frameworks & SDKs**

The SDK has a size-versioned C ABI, typed wrappers for 6,829 native handlers (1,909 named), 426 engine anchors, 89 engine types, a PSO schema (19,662 structures), a mock runtime for offline testing, a Luau host, an optional embedded Python host with hot reload and an ImGui overlay. The generated files come from a private evidence database that is not published.
Per the README, the runtime DLL was loaded in game under a VIctory fork and read player data through natives; nothing that writes game state, the overlay or the Python host has run in game yet.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▱▱▱▱ **Prototype** — Proof of concept or early code; core features not working end-to-end. |
| Maturity notes | README (2026-12-13): built and self-tested offline (571/571 runtime checks against the exe); first in-game runs read-only (identity, anchors, script-thread tick, read natives). No releases. |
| Source | 🔓/🔒 Partly open |
| Languages | C++, Python, Luau |
| Repo | <https://github.com/liam-mcelhaney122/gta6-modding-sdk> |
| Docs | <https://github.com/liam-mcelhaney122/gta6-modding-sdk/blob/main/docs/api/index.md> |
| Created | 2026-11-25 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-18 <sub>(discovery sweep 2026-12-18 (gh search "gta6 sdk"))</sub> |
| Last sign of activity | 2026-12-13 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 11 stars · 🍴 1 forks · 👀 0 watchers · 1 open issues · state `ok`

### Stars over time

<img src="../assets/sparklines/gta6-modding-sdk-liam-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 11 | 1 | 0 |  |  |  |  |  |
| 2026-12-21 | 9 | 1 | 0 |  |  |  |  |  |
| 2026-12-18 | 8 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | 🟨 |
| Script threads / fibers | 🟨 |
| Plugin / SDK API | 🟨 |
| Hot reload | 🟨 |
| Bundled native names / DB | ✅ |
| Documentation | ✅ |
| Public binary release | ❌ |

## ⚠️ Things to be careful about

- No license file (README: license not yet chosen).
- Generated data comes from a private database and tooling that are not published.
- Includes an injector tool that loads the runtime DLL into a running host process.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-13** · commit · README updated with first read-only in-game runs. ([source](https://github.com/liam-mcelhaney122/gta6-modding-sdk/commit/9a8a74a2ae65a51f612f82274a5fe2a2739e2587))
- **2026-12-10** · commit · Custom assets, script programs, datastore, control bindings and struct-pointer natives. ([source](https://github.com/liam-mcelhaney122/gta6-modding-sdk/commit/af6df1fcc5fad5337420d99a6b8b7c6aed605268))
- **2026-12-09** · commit · Host API 0.10 (inventory and UI apps, race tools, keyboard mod). ([source](https://github.com/liam-mcelhaney122/gta6-modding-sdk/commit/70a9e21877f81ba85a65fb364bd547aa6e90351e))
- **2026-11-25** · created · Initial public release of the SDK source. ([source](https://github.com/liam-mcelhaney122/gta6-modding-sdk/commit/22db2c281ee7d611793a41bd2cd9654cbbb19c72))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/gta6-modding-sdk-liam.yml`](../data/projects/gta6-modding-sdk-liam.yml) · [`data/history/gta6-modding-sdk-liam.csv`](../data/history/gta6-modding-sdk-liam.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+gta6-modding-sdk-liam&project=gta6-modding-sdk-liam).</sub>
