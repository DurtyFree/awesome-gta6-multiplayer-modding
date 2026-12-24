# Keystone

> Open-source Rust mod loader for the GTA VI PC ports, with one mods folder for every port, a mod.json manifest format, framework dependency checks and a per-mod crash guard.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

Keystone is a loader layer between the ports and mod frameworks such as ScriptHook VI and VISE. Mods declare in mod.json which framework and game build they need; Keystone orders and loads them through the port's own mods hook and disables a mod that crashes.
It has a TUI and a JSON CLI for scripts. It contains no game addresses or native tables; those stay with the frameworks.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Two releases (v0.1.0, v0.2.0); a documented showcase loads ScriptHook VI and a mod menu under VODKA. Very new, little outside adoption so far, no activity since 2026-12-14. |
| Source | 🔓 Open source (Apache-2.0) |
| Languages | Rust |
| Repo | <https://github.com/dazacode/keystone> |
| Website | <https://dazacode.github.io/keystone/> |
| mod.json format | <https://github.com/dazacode/keystone/blob/main/docs/spec/mod-json.md> |
| Created | 2026-12-12 <sub>(repository creation)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (GitHub search / web search))</sub> |
| Last sign of activity | 2026-12-21 <sub>(last commit)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- GitHub: ⭐ 7 stars · 🍴 0 forks · 👀 0 watchers · 2 open issues · state `ok` · latest release `v0.3.0` (2026-12-21)
- Website: `up` (HTTP 200)

### Stars over time

<img src="../assets/sparklines/keystone-large.svg" alt="stars over time" width="480" height="120">

<details><summary>Recorded history</summary>

| Date | Stars | Forks | Watchers | Discord members | Discord online | Fluxer members | Fluxer online | Repo host |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 7 | 0 | 0 |  |  |  |  |  |
| 2026-12-21 | 6 | 0 | 0 |  |  |  |  |  |
| 2026-12-17 | 3 | 0 | 0 |  |  |  |  |  |
| 2026-12-16 | 3 | 0 | 0 |  |  |  |  |  |

</details>

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ❌ |
| ASI / plugin loading | ✅ |
| Documentation | ✅ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Prebuilt unsigned Windows binaries.
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-21** · release · v0.3.0. ([source](https://github.com/dazacode/keystone/releases))
- **2026-12-14** · release · v0.2.0 released. ([source](https://github.com/dazacode/keystone/releases/tag/v0.2.0))
- **2026-12-13** · release · v0.1.0, first release. ([source](https://github.com/dazacode/keystone/releases/tag/v0.1.0))

## Notes

Same author publishes phone-kit and shadcn-vi (listed separately) and a port launcher (not listed).

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/keystone.yml`](../data/projects/keystone.yml) · [`data/history/keystone.csv`](../data/history/keystone.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+keystone&project=keystone).</sub>
