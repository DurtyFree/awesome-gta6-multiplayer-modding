# vi-scripthook (vi-city)

> Rust script hook for GTA VI that runs JavaScript (QuickJS) scripts calling game natives, with a desktop editor app and an MCP server for AI agents; larp port, story mode.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

vi-scripthook loads through an xinput1_4.dll proxy in larp's bin folder, finds the native commands and runs .js scripts on its own script thread, reloading them on F11. Scripts can import each other's exports and draw RmlUi documents.
The desktop app edits and runs scripts with native completion; vi-mcp.exe exposes native lookup, code execution and logs to MCP clients over a local HTTP endpoint. Native names and signatures come from a decompiler and are described as leads, not guarantees.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Self-described beta with releases v0.1.0-beta.1 to v0.1.0 (2026-12-08 to 2026-12-09); single game build and port, 1 star, no activity since 2026-12-10. |
| Source | 🔓 Open source (MIT) |
| Languages | Rust, JavaScript |
| Repo | <https://github.com/vi-city/vi-scripthook> |
| Docs | <https://docs.vicity.dev/scripthook/> |
| Created | 2026-12-08 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search))</sub> |
| Last sign of activity | 2026-12-10 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 1 stars · 🍴 0 forks · 👀 0 watchers · 0 open issues · state `ok` · latest release `v0.1.0` (2026-12-09)

### Stars over time

<img src="../assets/sparklines/vi-scripthook-js-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-17 | 1 | 0 | 0 |  |  |  |  |  |
| 2026-12-16 | 1 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ✅ |
| Script threads / fibers | ✅ |
| Hot reload | ✅ |
| Bundled native names / DB | 🟨 |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Unsigned xinput1_4.dll proxy loader.
- Runs a local MCP server that can execute code in the game process.
- Requires an unofficial PC port of a leaked console build.
- Its target runtime (larp) was taken down on GitHub by a Take-Two DMCA notice dated 2026-12-15.

## Timeline

- **2026-12-09** · release · v0.1.0 released. ([source](https://github.com/vi-city/vi-scripthook/releases/tag/v0.1.0))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/vi-scripthook-js.yml`](../data/projects/vi-scripthook-js.yml) · [`data/history/vi-scripthook-js.csv`](../data/history/vi-scripthook-js.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+vi-scripthook-js&project=vi-scripthook-js).</sub>
