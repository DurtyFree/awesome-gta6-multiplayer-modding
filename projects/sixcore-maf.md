# SixCore / Limit Adjuster / Mods Folder Loader (maf)

> Closed-source tools by "maf" for the GTA VI PC ports, listed on a mod site, including a small script hook (SixCore), an engine limit adjuster and a mods-folder file loader.

[← Back to the list](../README.md#script-hooks--mod-loaders) · Category: **Script hooks & mod loaders**

SixCore is described as a small script hook that gives other mods access to natives, with an F8 native call trace, and that runs alongside ViceHook. Limit Adjuster raises engine pool limits and needs Mods Folder Loader, which makes the game read replacement files (modified RPF archives) from a separate folder via a winhttp.dll proxy.
No source repository or project page was found; the only public information is the mod-site listings.

## At a glance

| | |
|---|---|
| Status | 🟢 **Active** — Sign of activity within the last 30 days. |
| Maturity | ▰▰▰▱▱▱ **Early alpha** — Core feature works in a limited way (e.g. two players see each other). |
| Maturity notes | Closed-source builds (SixCore v1.0.1 on 2026-12-17) that about ten of the author's own published mods depend on, with a few hundred downloads each for the loader and hook; no source, documentation, footage or independent reports, so not rated higher. |
| Source | 🔒 Closed source |
| Website | <https://gta6-mods.io/u/maf> |
| SixCore on GTA6-Mods.io | <https://gta6-mods.io/mods/sixcore> |
| Created | 2026-12-07 <sub>(https://allgta6mods.com/mod/mods-folder-loader-maf/)</sub> |
| First seen by this list | 2026-12-16 <sub>(initial research sweep 2026-12-16 (web search, AllGTA6Mods tools category))</sub> |
| Last sign of activity | 2026-12-17 <sub>(release)</sub> |
| Last reviewed | 2026-12-24 |

## Latest metrics

Checked 2026-12-24.

- Website: `up` (HTTP 200)

## Capabilities

Claimed or observed state. ✅ done · 🟨 partial · 🗓️ planned · ❌ no · ❔ unknown

| Capability | State |
|---|---|
| Native invocation | ❔ |
| Documentation | ❌ |
| Public binary release | ✅ |

## ⚠️ Things to be careful about

- Closed-source DLLs distributed only through third-party mod sites; no source repository found.
- Mods Folder Loader installs as a winhttp.dll proxy.
- The author is labelled "6mods team" on GTA6-Mods.io, the site that hosts the downloads and promotes its own installer app (Overshee).
- Requires an unofficial PC port of a leaked console build.

## Timeline

- **2026-12-17** · release · SixCore v1.0.1 (ticks inside game scripts fixed, pointer-argument dump in the native trace). ([source](https://gta6-mods.io/mods/sixcore))
- **2026-12-13** · website · SixCore v1.0.0 listed. ([source](https://allgta6mods.com/mod/sixcore-maf/))
- **2026-12-12** · website · Limit Adjuster v1.0.0 listed; Mods Folder Loader updated (first released 2026-12-07). ([source](https://allgta6mods.com/mod/limit-adjuster-maf/))

---

<sub>Listed for tracking purposes only. Not tested, verified or endorsed. Not affiliated with Rockstar Games or Take-Two Interactive. See the [disclaimer](../README.md#disclaimer). Data: [`data/projects/sixcore-maf.yml`](../data/projects/sixcore-maf.yml) · [`data/history/sixcore-maf.csv`](../data/history/sixcore-maf.csv). Something wrong? [Report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml&title=%5BUpdate%5D+sixcore-maf&project=sixcore-maf).</sub>
