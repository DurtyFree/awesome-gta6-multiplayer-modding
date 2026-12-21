# Awesome GTA 6 Multiplayer & Modding [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A community-maintained, data-driven tracker of **GTA VI (GTA 6) multiplayer platforms, co-op mods, script hooks, scripting frameworks, native databases and modding tools**. For every project it records status, development maturity, first-seen and last-activity dates, GitHub stars and forks, Discord member counts and trends, so you can see which Grand Theft Auto VI modding and multiplayer projects are actually alive.

[![License: CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Refresh metrics](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/actions/workflows/refresh.yml/badge.svg)](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/actions/workflows/refresh.yml)

> [!IMPORTANT]
> **Fan-made and unofficial.** Not affiliated with, endorsed or sponsored by Rockstar Games or Take-Two Interactive. This list only **observes** projects: nothing here is tested, verified or recommended, and the maintainer distances this list from all unofficial GTA VI multiplayer efforts.

> [!CAUTION]
> **Downloading and running executables from unofficial multiplayer or modding projects can infect your PC with malware**, steal accounts or get you banned. Most projects listed here depend on a leaked console build or a jailbroken console, which this list does not link to or condone. Read the [disclaimer](#disclaimer) before trying anything.

**Jump to:** [Projects](#projects) · [Overview](#overview) · [Disclaimer](#disclaimer) · [Suggest a project](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=add-project.yml)

## Contents

- [Why this list exists](#why-this-list-exists)
  - [What the categories mean](#what-the-categories-mean)
- [Overview](#overview)
- [How to read the tables](#how-to-read-the-tables)
- [Projects](#projects)
  - [Multiplayer platforms](#multiplayer-platforms)
  - [Co-op mods](#co-op-mods)
  - [Script hooks & mod loaders](#script-hooks--mod-loaders)
  - [Scripting frameworks & SDKs](#scripting-frameworks--sdks)
  - [Native databases & research](#native-databases--research)
  - [Modding tools](#modding-tools)
  - [Graveyard](#-graveyard)
- [Timeline](#timeline)
- [Disclaimer](#disclaimer)
- [A look back: how GTA V's modding and multiplayer scene got here](#a-look-back-how-gta-vs-modding-and-multiplayer-scene-got-here)
- [Related lists](#related-lists)
- [Contributing](#contributing)
- [Using this list as a source](#using-this-list-as-a-source)
- [How the list is maintained](#how-the-list-is-maintained)

## Why this list exists

GTA VI was released for consoles on 19 November 2026. Within days, a wave of unofficial multiplayer platforms, co-op mods, script hooks and modding frameworks was announced. History (GTA IV, GTA V) suggests that most of them will stall, disappear or never ship. This repository keeps a **transparent, dated record** so anyone can see at a glance:

- **what exists:** multiplayer platforms, co-op mods, hooks, frameworks, research and tools,
- **how far along it is:** a maturity scale and capability checklists instead of marketing claims,
- **whether it is still alive:** first seen, last sign of activity, computed status, star / fork / Discord member trends,
- **what happened to it:** dead projects move to the [Graveyard](#-graveyard) instead of vanishing.

It started as the maintainer's personal overview and is shared publicly so others can follow (and help keep it accurate).

> [!WARNING]
> **Being listed here is not a quality signal.** Many of these projects appeared within days of a leak. Some are quick grabs for clout or attention. Others are built by people with little background in the GTA modding community, reverse engineering or software development. That makes them potentially **harmful**: unstable, insecure, abandoned overnight, or outright malicious. See [A look back](#a-look-back-how-gta-vs-modding-and-multiplayer-scene-got-here) for how the GTA V scene played out.

### What the categories mean

New to GTA modding? A quick guide to the kinds of projects tracked here and why they exist:

| Category | In plain words | Why people build it |
|---|---|---|
| **Multiplayer platforms** | A custom client and server that let many players join *your own* server with custom rules, maps, game modes and scripts, separate from Rockstar's official online mode. FiveM, RAGE:MP and alt:V were the GTA V equivalents. | Roleplay servers, custom game modes and communities the official online mode doesn't offer. Historically the biggest and most visible part of GTA modding. |
| **Co-op mods** | Mods that let a few friends share the single-player world, usually peer-to-peer or split-screen, with no dedicated servers or scripting platform. | Playing the story or free roam together while no official multiplayer exists for that version. |
| **Script hooks & mod loaders** | Low-level foundation libraries that inject into the game so mods can call the game's internal functions ("natives"), run their own scripts and load plugin files (`.asi`). Script Hook V was the GTA V equivalent. | Almost every script mod, trainer or framework depends on one. Without a hook, nobody can write gameplay mods. |
| **Scripting frameworks & SDKs** | Layers on top of a hook that let modders write mods in friendlier languages (C#, Lua, JavaScript, Rust) with documentation, templates and tooling. ScriptHookVDotNet was the GTA V equivalent. | Making modding accessible to more people and speeding up development. |
| **Native databases & research** | Lists of the game's internal functions (names, parameters, hashes) and other reverse-engineered data. | Hooks, frameworks and mods all need to know which native does what. These databases are shared community knowledge. |
| **Modding tools** | Programs that open, view, extract or repack the game's data archives and assets (models, textures, maps), plus tools for running custom servers. OpenIV and CodeWalker were the GTA V equivalents. | Creating or replacing assets, research, and running multiplayer servers. |

## Overview

<!-- tracker:stats -->
**122 projects tracked** · metrics refreshed **2026-12-21**

🟢 Active: **119** · ⚫ Removed: **2** · 🪦 Discontinued: **1**

[Multiplayer platforms](#multiplayer-platforms) (29) · [Co-op mods](#co-op-mods) (17) · [Script hooks & mod loaders](#script-hooks--mod-loaders) (15) · [Scripting frameworks & SDKs](#scripting-frameworks--sdks) (14) · [Native databases & research](#native-databases--research) (16) · [Modding tools](#modding-tools) (28) · [Graveyard](#-graveyard) (3)
<!-- /tracker:stats -->

## How to read the tables

| Column | Meaning |
|---|---|
| **Project** | Name (links to a detail page with capabilities, history and timeline), 🔓 open source · 🔒 closed source · 🔓🔒 partly open, one-line summary and links. |
| **Status** | Computed from the latest dated sign of activity (commit, release, announcement, devlog): 🟢 Active ≤ 30 days · 🟡 Slowing ≤ 90 days · 🟠 Stale ≤ 180 days · 🔴 Inactive > 180 days · ❔ Unknown. Graveyard: 📦 Archived · ⚫ Removed · 🪦 Discontinued. |
| **Maturity** | How far development has come, judged from public evidence, not from promises: ▰▱▱▱▱▱ Concept · Prototype · Early alpha · Alpha · Beta · ▰▰▰▰▰▰ Released · ▱▱▱▱▱▱ Unknown. |
| **GitHub** | Stars and forks, with the change over the last 30 days in small print. |
| **Community** | Approximate member count of the project's own Discord or [Fluxer](https://fluxer.com) server (useful for closed-source projects), with the 30-day change. |
| **Trend** | Sparkline of stars (or community members if there is no repository) over the recorded history. Appears once two weekly snapshots exist. |
| **Created / first seen** | Earliest public evidence (repository creation or first announcement), and below it when this list first recorded the project. |
| **Last activity** | Most recent dated sign of life and where it came from. |

Metrics are refreshed weekly by a GitHub Action. Status, maturity and capabilities are reviewed by hand or with the [update skill](.claude/skills/update-tracker/SKILL.md).

## Projects

<!-- tracker:list -->
### Multiplayer platforms

Client/server platforms that aim to turn GTA VI into a custom multiplayer environment (FiveM / RAGE:MP / alt:V style): dedicated servers, server-side scripting, custom resources.

| Project | Status | Maturity | GitHub | Community | Trend | Created / first seen | Last activity |
|---|---|---|---|---|---|---|---|
| **[SixM (sixm.win)](projects/sixm-playsixm.md)** 🔓🔒<br><sub>Multiplayer platform for the GTA VI Xbox-build PC ports: Windows launcher, dedicated server and sandboxed Lua 5.4 resources; public alpha.</sub><br><sub>[Repo](https://github.com/PlaySixM/launcher) · [Website](https://sixm.win/) · [Discord](https://discord.gg/playsixm) · [Fluxer](https://fluxer.gg/cNnlkKYl) · [Docs](https://sixm.win/docs/)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 352<br>🍴 2 | Discord 1.9k<br>Fluxer 89 | <img src="assets/sparklines/sixm-playsixm.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑08<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[FasterMP](projects/fastermp.md)** 🔓<br><sub>Open-source Rust multiplayer mod for larp, VODKA and other PC runners with Luau resources, chat, voice and a server list; jailbroken PS5s can join via a bridge.</sub><br><sub>[Repo](https://github.com/traidy2222/FasterMP) · [Fluxer](https://fluxer.gg/5G405E0X)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 257<br>🍴 77 | Fluxer 3.1k | <img src="assets/sparklines/fastermp.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑07<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[AmericasM](projects/americasm.md)** 🔓<br><sub>Open-source Rust multiplayer mod for GTA VI PC ports with a native launcher and dedicated server scripting in Lua 5.4, C# (.NET 8), JavaScript and WASM.</sub><br><sub>[Repo](https://github.com/Vonsek/AmericasM) · [Website](https://americasm.tech/) · [Discord](https://discord.gg/8CRqESWxuS)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 216<br>🍴 11 | Discord 111 | <img src="assets/sparklines/americasm.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑08<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[VI:MP](projects/vi-mp.md)** 🔓<br><sub>Open-source GTA VI multiplayer with dedicated servers, FiveM-style Lua/JS/C# resources and a self-updating launcher; client is a ViceHook plugin for the PC ports.</sub><br><sub>[Repo](https://github.com/VI-MP/VI-MP) · [Website](https://vimp.app) · [Discord](https://discord.gg/PAAVfqVw6M) · [Fluxer](https://fluxer.gg/d1mOVKb1)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 55<br>🍴 26 | Discord 325<br>Fluxer 76 | <img src="assets/sparklines/vi-mp.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑10<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑19<br><sub>last commit</sub> |
| **[Brokestar MP](projects/brokestar-mp.md)** 🔓🔒<br><sub>Multiplayer launcher and server kit for GTA VI PC ports with an official Drift server, proximity voice and Lua 5.4, JavaScript or WASM game modes.</sub><br><sub>[Repo](https://github.com/napalen0/brokestar-launcher) · [Website](https://redsuns.ru/brokestar/) · [Docs](https://redsuns.ru/brokestar/wiki/)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 4<br>🍴 0 | — | <img src="assets/sparklines/brokestar-mp.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑02<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑16<br><sub>other</sub> |
| **[ReVIvedMP](projects/revivedmp.md)** 🔓<br><sub>Open-source Rust multiplayer for GTA VI on the larp PC port: drop-in mod DLL, player-hosted dedicated server and launcher; formerly DerpyLeader/SixM.</sub><br><sub>[Repo](https://github.com/ReVIvedMP/ReVIved-MP) · [Website](https://revive.mp) · [Discord](https://discord.gg/7S5CHNYCnN) · [Docs](https://docs.revive.mp/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 90<br>🍴 20 | Discord 725 | <img src="assets/sparklines/revivedmp.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑09<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑18<br><sub>last commit</sub> |
| **[NextGenM](projects/nextgenm.md)** 🔓<br><sub>Open FiveM-style multiplayer for GTA VI on jailbroken PS5: Rust server with Lua resources, a C client core and a PS5 launcher app.</sub><br><sub>[Repo](https://github.com/skbenni/NextGenM) · [Website](https://skbenni.github.io/NextGenM/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 7<br>🍴 1 | — | <img src="assets/sparklines/nextgenm.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑13<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑19<br><sub>last commit</sub> |
| **[VIMP (getvimp.com)](projects/vimp-getvimp.md)** 🔓<br><sub>Small open-source GTA VI multiplayer for the VODKA layer: ASI client plugin, Node.js server with JavaScript resources, launcher and a central server list.</sub><br><sub>[Repo](https://github.com/Vice-City-Multiplayer/VIMP) · [Website](https://getvimp.com) · [Docs](https://docs.getvimp.com)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 3<br>🍴 3 | — | <img src="assets/sparklines/vimp-getvimp.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑12<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑14<br><sub>last commit</sub> |
| **[6M (sixmcity.com)](projects/sixm-city.md)** 🔒<br><sub>Closed-source multiplayer and roleplay add-on for GTA VI ports on Windows and macOS, with official RP, Deathmatch and Dev servers in private testing.</sub><br><sub>[Website](https://sixmcity.com/) · [Discord](https://discord.gg/ye4WER4gWU) · [Docs](https://docs.sixmcity.com/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | — | Discord: invite invalid | <img src="assets/sparklines/sixm-city.svg" alt="Discord members trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑17<br><sub>website</sub> |
| **[Sawgrass](projects/sawgrass.md)** 🔓🔒<br><sub>Multiplayer platform for GTA VI ports with a Rust dedicated server, Luau game modes and a launcher; only the launcher source (AGPL-3.0) is public.</sub><br><sub>[Repo](https://github.com/grass-mp/sawgrass) · [Website](https://sawgrass.online) · [Discord](https://discord.gg/gvYN6hWGsa)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 54<br>🍴 1 | Discord 56 | <img src="assets/sparklines/sawgrass.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑26<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑19<br><sub>last commit</sub> |
| **[ViceM-Project (TeamViceM)](projects/vicem-project-teamvicem.md)** 🔓<br><sub>AGPL launcher for GTA VI multiplayer (React/Tauri UI, Rust service crates) that runs today against a local mock backend; servers, sessions and presence are simulated.</sub><br><sub>[Repo](https://github.com/TeamViceM/ViceM-Project)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 13<br>🍴 2 | — | <img src="assets/sparklines/vicem-project-teamvicem.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑05<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑10<br><sub>last commit</sub> |
| **[VI-MP (elaaabozak)](projects/vi-mp-elaaabozak.md)** 🔓<br><sub>Archived C++/Lua multiplayer source (server, client menus, ASI plugin) built for the VI-AIO runner bundle; continued as VIMP (vimp.fr), unrelated to the VI-MP organisation.</sub><br><sub>[Repo](https://github.com/elaaabozak/VI-MP) · [Website](https://vimp.fr)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 9<br>🍴 1 | — | <img src="assets/sparklines/vi-mp-elaaabozak.svg" alt="stars trend" width="100" height="22"> | —<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑18<br><sub>website</sub> |
| **[VI:MP by SuccessorFX](projects/vimp-successorfx.md)** 🔓🔒<br><sub>Pre-alpha GTA VI multiplayer adapted from CitizenFX/FXServer (FiveM's codebase): client, FXServer builds and a txAdmin-based panel, by SuccessorFX.</sub><br><sub>[Repo](https://github.com/successorfx/sfx) · [Website](https://sfx.re/) · [Discord](https://discord.gg/GSBfjM4qQQ) · [Fluxer](https://fluxer.gg/wejOJoUQ) · [Docs](https://docs.sfx.re/) · [Forum](https://forum.sfx.re/)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 0 | Discord 1.0k<br>Fluxer 62 | <img src="assets/sparklines/vimp-successorfx.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑26<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑18<br><sub>website</sub> |
| **[VIMP (ROCLIC)](projects/vimp-roclic.md)** 🔓<br><sub>C++23 dedicated server, console client, Windows launcher and Lua resources for future GTA VI PC roleplay servers, tested only against a simulated game world.</sub><br><sub>[Repo](https://github.com/ROCLIC/VIMP) · [Website](https://roclic.github.io/VIMP/) · [Forum](https://github.com/ROCLIC/VIMP/discussions)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/vimp-roclic.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[ViNetwork](projects/vinetwork.md)** 🔓<br><sub>Open-source, game-agnostic Rust multiplayer platform aimed at GTA VI (sharded servers, Luau scripting, launcher, voice); GTA VI adapter on hold, tested with mocks only.</sub><br><sub>[Repo](https://github.com/nicugnm/ViNetwork)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/vinetwork.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑28<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑06<br><sub>last commit</sub> |
| **[GTA6Coop (LiShuting-awa)](projects/gta6coop-lishuting.md)** 🔓<br><sub>ViceHook ASI client, Node.js UDP relay server, web dashboard and WPF launcher that let players on one server see each other in GTA VI on the LARP compatibility layer.</sub><br><sub>[Repo](https://github.com/LiShuting-awa/GTA6Coop) · [Docs](https://github.com/LiShuting-awa/GTA6Coop/blob/master/README.en.md)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/gta6coop-lishuting.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑10<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑13<br><sub>last commit</sub> |
| **[LeonidaMP](projects/leonidamp.md)** 🔒<br><sub>Closed-source fan multiplayer for GTA VI ports; leonidamp.org offers a v0.10.2 Windows preview, while leonidamp.com describes a closed beta with a waitlist.</sub><br><sub>[Website](https://leonidamp.org/)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | — | — | — | 2026‑11‑26<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑18<br><sub>website</sub> |
| **[SixM (shiwng)](projects/sixm-shiwng.md)** 🔓<br><sub>Pre-alpha open-source Rust dedicated server with a Lua 5.4 resource system and a headless test client for GTA VI; no in-game client.</sub><br><sub>[Repo](https://github.com/shiwng/SixM)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 10 | — | <img src="assets/sparklines/sixm-shiwng.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑26<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑25<br><sub>last commit</sub> |
| **[SixM (SyanCode)](projects/sixm-syancode.md)** 🔓<br><sub>JavaScript/Rust launcher and game-agnostic multiplayer framework for VIctory-based GTA VI ports that draws other players as overlay avatars; FiveM-inspired.</sub><br><sub>[Repo](https://github.com/SyanCode/SixM)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 1 | — | <img src="assets/sparklines/sixm-syancode.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑24<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑05<br><sub>last commit</sub> |
| **[SixM Alpha (FreeWorld)](projects/sixm-freeworld.md)** 🔓<br><sub>Developer handoff of an experimental GTA VI roleplay multiplayer: Windows client, FreeWorld runner overlay and Go relay server, published as a source zip.</sub><br><sub>[Repo](https://github.com/01010011011000010111011001101001/SixM)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/sixm-freeworld.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑11<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑18<br><sub>last commit</sub> |
| **[SixM Pro](projects/sixm-pro.md)** 🔓🔒<br><sub>Chinese-language client launcher and laptop server console around a modified SixM core (sixm.dll / sixm-server.exe) for 2-3 player sessions on the larp and VODKA runners.</sub><br><sub>[Repo](https://github.com/kxbqn03/sixm-pro)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/sixm-pro.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑13<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑17<br><sub>last commit</sub> |
| **[ViceM (RK-Osss)](projects/vicem-rkosss.md)** 🔒<br><sub>Private-source "FiveM for GTA VI" project with a Lua 5.4 dedicated server and launcher; only a public status page and an update channel hosting a closed launcher EXE.</sub><br><sub>[Repo](https://github.com/RK-Osss/vicem-status)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/vicem-rkosss.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑10<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑13<br><sub>commit</sub> |
| **[ViceMP (PoxaRicky)](projects/vicemp-poxaricky.md)** 🔓<br><sub>Portuguese-language C++ ViceHook client plugin and UDP server for GTA VI 1.0.2.1 with LAN discovery, roleplay chat, name tags and a txAdmin-style web panel.</sub><br><sub>[Repo](https://github.com/PoxaRicky/ViceMP-GTAVI)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/vicemp-poxaricky.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑12<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑12<br><sub>last commit</sub> |
| **[ViceMP (Zmirzz)](projects/vicemp-zmirzz.md)** 🔓<br><sub>Open-source Rust dedicated server, VODKA client plugin and Tauri launcher for GTA VI; two clients on one PC saw each other and exchanged damage.</sub><br><sub>[Repo](https://github.com/Zmirzz/vicemp) · [Website](https://zmirzz.github.io/vicemp/)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/vicemp-zmirzz.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑13<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑15<br><sub>last commit</sub> |
| **[vimp (Galahad555)](projects/vimp-galahad.md)** 🔓<br><sub>Small open-source multiplayer mod that runs as a VISE plugin with an ENet server, for playing with friends over LAN or VPN on the GTA VI PC ports.</sub><br><sub>[Repo](https://github.com/Galahad555/vimp)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/vimp-galahad.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑13<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑14<br><sub>last commit</sub> |
| **[MirageMP](projects/miragemp.md)** 🔒<br><sub>Announced closed-source GTA VI multiplayer and roleplay platform claiming 1,000+ player worlds at 60 Hz; not playable, no in-game client yet.</sub><br><sub>[Website](https://gta-hub.org/projects/miragemp)</sub> | 🟢 Active | ▰▱▱▱▱▱<br>Concept | — | — | — | 2026‑12‑08<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑08<br><sub>announcement</sub> |
| **[six.mp](projects/six-mp.md)** 🔒<br><sub>Announced closed-source GTA VI multiplayer and roleplay platform; its public GitHub repository holds only the roadmap, patch notes and devlog.</sub><br><sub>[Repo](https://github.com/sixmp-dev/gta6-multiplayer) · [Website](https://six.mp) · [Fluxer](https://fluxer.gg/rFVxEttu)</sub> | 🟢 Active | ▰▱▱▱▱▱<br>Concept | ⭐ 0<br>🍴 0 | Fluxer 21 | <img src="assets/sparklines/six-mp.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑12<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[SixM (getsixm.com)](projects/sixm-getsixm.md)** 🔒<br><sub>Announced closed-source multiplayer platform for GTA VI roleplay servers (launcher, dedicated server, Lua scripting); no public build as of 2026-12-18.</sub><br><sub>[Website](https://getsixm.com/) · [Discord](https://discord.gg/get6m) · [Docs](https://getsixm.com/docs/)</sub> | 🟢 Active | ▰▱▱▱▱▱<br>Concept | — | Discord 5.4k | <img src="assets/sparklines/sixm-getsixm.svg" alt="Discord members trend" width="100" height="22"> | 2026‑12‑10<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑17<br><sub>website</sub> |
| **[VICEM](projects/vicem.md)** ❔<br><sub>Announced modding and multiplayer platform for GTA VI (vicem.gg) promising JavaScript, Lua and C# scripting, asset streaming and replays; launcher "coming soon".</sub><br><sub>[Website](https://vicem.gg/)</sub> | 🟢 Active | ▰▱▱▱▱▱<br>Concept | — | — | — | 2026‑12‑07<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑16<br><sub>website</sub> |

### Co-op mods

Smaller mods that share the single-player world between a few friends, usually peer-to-peer.

| Project | Status | Maturity | GitHub | Community | Trend | Created / first seen | Last activity |
|---|---|---|---|---|---|---|---|
| **[Menyoo DX12](projects/menyoo-dx12.md)** 🔓<br><sub>Rust DX12 overlay trainer with a Plugin SDK and "Menyoo Online" story-mode co-op (P2P, relays, dedicated server with Lua) for the Xbox-build PC ports.</sub><br><sub>[Repo](https://github.com/joeplenty/menyoo-dx12) · [Discord](https://discord.gg/P5yrCNCDFT)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 557<br>🍴 54 | Discord 1.1k | <img src="assets/sparklines/menyoo-dx12.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑28<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑18<br><sub>last commit</sub> |
| **[4PlayersCoop](projects/4playerscoop.md)** 🔓<br><sub>2-4 player local shared-screen co-op mod for GTA VI story mode on the Xbox-build PC ports; remote play only through input streaming such as Parsec.</sub><br><sub>[Repo](https://github.com/vyksav/4PlayersCoop)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 173<br>🍴 14 | — | <img src="assets/sparklines/4playerscoop.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑09<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑19<br><sub>last commit</sub> |
| **[TwinPort](projects/twinport.md)** 🔓<br><sub>Local couch co-op for up to four players on one screen (players 2-4 press START) for the VODKA PC port, derived from 4PlayersCoop.</sub><br><sub>[Repo](https://github.com/tadikwa/twinport)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 12<br>🍴 0 | — | <img src="assets/sparklines/twinport.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑14<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[Friendzone](projects/friendzone.md)** 🔓🔒<br><sub>Local two-player story co-op with shared camera or split screen for the Xbox-build PC ports, forked from Kerosene, with a launcher that installs a modified VODKA.</sub><br><sub>[Repo](https://github.com/Galacticlink/Friendzone)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 15<br>🍴 0 | — | <img src="assets/sparklines/friendzone.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑08<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑15<br><sub>release v1.3.6</sub> |
| **[Couch Co-op (VIper)](projects/viper-couch-coop.md)** 🔓<br><sub>San Andreas-style shared-screen two-player local co-op mod for the VIper framework; player 2 uses a second controller or keyboard.</sub><br><sub>[Repo](https://github.com/viper-mods/mod-couch-coop) · [Website](https://viper-mods.com/mods/couch-coop)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 2<br>🍴 0 | — | <img src="assets/sparklines/viper-couch-coop.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑10<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑13<br><sub>last commit</sub> |
| **[ViceOnline](projects/viceonline.md)** 🔒<br><sub>Two-player private-lobby co-op with text chat, bundled in Leonida Menu v0.6 for jailbroken PS5 consoles.</sub><br><sub></sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | — | — | — | 2026‑12‑07<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑07<br><sub>news</sub> |
| **[Kerosene Multi](projects/kerosene-multiplayer.md)** 🔓<br><sub>Open-source Rust free-roam co-op addon for the Kerosene menu on ViceHook; lobby players see each other via third-party ROCKNITE relay nodes, host owns clock, weather, police.</sub><br><sub>[Repo](https://github.com/Satanas1275/Kerosene-multiplayer)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 23<br>🍴 6 | — | <img src="assets/sparklines/kerosene-multiplayer.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑07<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[larp-gta6-coop](projects/larp-gta6-coop.md)** 🔓<br><sub>Two-player online free-roam co-op DLL plus single-EXE auto-launcher for the larp PC port of the Xbox build (NVIDIA and AMD).</sub><br><sub>[Repo](https://github.com/marcuslennander-svg/larp-gta6-coop)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 15<br>🍴 1 | — | <img src="assets/sparklines/larp-gta6-coop.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑09<br><sub>release v4.3.2</sub> |
| **[LuzLink](projects/luzlink.md)** 🔓<br><sub>Two-player story-mode co-op over LAN or encrypted peer-to-peer, built on the LuzHook SDK, for the VODKA PC port of the Xbox build.</sub><br><sub>[Repo](https://github.com/acuteflower/luzlink) · [Website](https://acuteflower.github.io/luz/luzlink.html)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 3<br>🍴 0 | — | <img src="assets/sparklines/luzlink.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑13<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑14<br><sub>last commit</sub> |
| **[Altify MP](projects/altify-mp.md)** 🔓<br><sub>Peer-to-peer co-op plugin for the worldsmith-expanded GTA VI trainer; one player hosts their story world and friends join with a pass phrase. For the Xbox-build PC ports.</sub><br><sub>[Repo](https://github.com/Altify-Developing/altify-mp)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 1 | — | <img src="assets/sparklines/altify-mp.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑09<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑13<br><sub>last commit</sub> |
| **[EzsOnlineGta](projects/ezsonlinegta.md)** 🔓<br><sub>Peer-to-peer two-player online co-op mod (EzsMenu) loaded as a DX12 dxgi.dll proxy, based on menyoo-dx12; for the Xbox-build PC ports.</sub><br><sub>[Repo](https://github.com/EsstorKSP/EzsOnlineGta)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 0 | — | <img src="assets/sparklines/ezsonlinegta.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑08<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑11<br><sub>release 1.3.5</sub> |
| **[gta6coop (TalonEye)](projects/gta6coop-taloneye.md)** 🔓<br><sub>Open-source Rust two-player story co-op mod for the larp and VODKA runners; one player hosts by IP and the host's world, save and clock are mirrored to the guest.</sub><br><sub>[Repo](https://github.com/TalonEye/gta6coop)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 1 | — | <img src="assets/sparklines/gta6coop-taloneye.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑14<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑19<br><sub>last commit</sub> |
| **[GTA VI Co-op (Zhangjiabin12)](projects/gta6-coop-zhangjiabin.md)** 🔓<br><sub>Source-only story-mode co-op experiment for larp + ViceHook; guests join the host over encrypted TCP and appear as a generic ped body in the host's world.</sub><br><sub>[Repo](https://github.com/Zhangjiabin12/gta6-coop)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/gta6-coop-zhangjiabin.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑09<br><sub>last commit</sub> |
| **[GTA VI Co-op Mod Universal (PeagaG)](projects/gta6-coop-peagag.md)** 🔓<br><sub>Standalone Rust online co-op mod with a rooms menu, passenger riding, shared combat and NPC replication via a relay, for the LarpCity PC port; Portuguese README.</sub><br><sub>[Repo](https://github.com/PeagaG/gta6-coop-mod)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 1 | — | <img src="assets/sparklines/gta6-coop-peagag.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑11<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑11<br><sub>last commit</sub> |
| **[GTA VI DUO](projects/gta-vi-duo.md)** 🔓<br><sub>Local two-player story co-op where player 2 controls Lucia, derived from 4PlayersCoop, for the VODKA PC port; Spanish README.</sub><br><sub>[Repo](https://github.com/ToxiCreep/My-only-vice)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/gta-vi-duo.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑14<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑16<br><sub>last commit</sub> |
| **[TeK multiplayer prototype](projects/tek-multiplayer-prototype.md)** 🔒<br><sub>Private multiplayer build of an unofficial GTA VI PC port, shown only in a short video on 2026-11-26; never released.</sub><br><sub></sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | — | — | — | 2026‑11‑26<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑27<br><sub>news</sub> |
| **[ViceLAN](projects/vicelan.md)** 🔓<br><sub>Open-source Rust local-network fork of Kerosene Multi on ViceHook; one game hosts a lobby by IP and code (up to 16 players) with no Internet service involved.</sub><br><sub>[Repo](https://github.com/CeDiBuG/ViceLan)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/vicelan.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑11<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑11<br><sub>last commit</sub> |

### Script hooks & mod loaders

Low-level hooks that let mods call game natives, run script threads or load ASI / plugin modules.

| Project | Status | Maturity | GitHub | Community | Trend | Created / first seen | Last activity |
|---|---|---|---|---|---|---|---|
| **[ViceHook](projects/vicehook.md)** 🔓<br><sub>Script Hook V-style script hook for GTA VI story mode on the Xbox-build PC ports, loading .asi plugins and Lua mods, with C++ SDK and the bundled ViceMenu trainer.</sub><br><sub>[Repo](https://github.com/0x000NULL/vicehook) · [Website](https://projects.ethanaldrich.net/vicehook/) · [Discord](https://discord.gg/JMUHz5CDF3)</sub> | 🟢 Active | ▰▰▰▰▰▱<br>Beta | ⭐ 152<br>🍴 27 | Discord 88 | <img src="assets/sparklines/vicehook.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑30<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[ScriptHookVI (nanoeray)](projects/scripthookvi-nanoeray.md)** 🔓<br><sub>ScriptHookV-style C++ script hook for GTA VI (Xbox build 930.048.020) under the darner, larp and VIctory runtimes, with the NativeTrainerVI menu and Lua mods.</sub><br><sub>[Repo](https://github.com/nanoeray/ScriptHookVI) · [Docs](https://github.com/nanoeray/ScriptHookVI/blob/main/docs/DEVELOPING.md)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 5<br>🍴 2 | — | <img src="assets/sparklines/scripthookvi-nanoeray.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑16<br><sub>release v0.10.0</sub> |
| **[ViceSuite / ViceASI](projects/vicesuite.md)** 🔓<br><sub>Small open-source x64 proxy ASI loader (winmm, dinput8 or version DLL) with a setup and plugin manager, plus a suite of DX12 plugins (menu, freecam, perf HUD, crash catcher).</sub><br><sub>[Repo](https://github.com/PEVsufferer/ViceASI)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 4<br>🍴 0 | — | <img src="assets/sparklines/vicesuite.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑09<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑13<br><sub>last commit</sub> |
| **[vicerpf-modloader (vicerpf_mods)](projects/vicerpf-modloader.md)** 🔓<br><sub>Open-source mod loader DLL for the GTA VI Xbox-build PC ports that makes the game open archives rebuilt by vicerpf in place of its own, without changing the game install.</sub><br><sub>[Repo](https://github.com/0x000NULL/vicerpf-modloader)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 0<br>🍴 1 | — | <img src="assets/sparklines/vicerpf-modloader.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑01<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[ML6](projects/ml6.md)** 🔓<br><sub>Native modding framework and RAGE 9 SDK for GTA VI on jailbroken PS5 (01.002.001) with an in-game MODS tab, hot-reloadable plugins, scripting and experimental custom assets.</sub><br><sub>[Repo](https://github.com/ClumsyPandal1/ML6)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 8<br>🍴 0 | — | <img src="assets/sparklines/ml6.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑03<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑04<br><sub>last commit</sub> |
| **[Keystone](projects/keystone.md)** 🔓<br><sub>Open-source Rust mod loader for the GTA VI PC ports, with one mods folder for every port, a mod.json manifest format, framework dependency checks and a per-mod crash guard.</sub><br><sub>[Repo](https://github.com/dazacode/keystone) · [Website](https://dazacode.github.io/keystone/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 6<br>🍴 0 | — | <img src="assets/sparklines/keystone.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑12<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[VI-DLL-Loader](projects/vi-dll-loader.md)** 🔓<br><sub>Rust winmm.dll proxy that loads mod DLLs from one folder for the GTA VI PC ports, with per-mod toggles in an ini file and a load log.</sub><br><sub>[Repo](https://github.com/outcome/VI-DLL-Loader)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 4<br>🍴 0 | — | <img src="assets/sparklines/vi-dll-loader.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑04<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑08<br><sub>last commit</sub> |
| **[Luz / LuzHook SDK](projects/luz.md)** 🔓<br><sub>LuzHook C++ SDK and ASI loader for GTA VI story mode, based on ViceHook, with the Luz mod manager, LuzMenu trainer/HUD and a Windows installer for VODKA.</sub><br><sub>[Repo](https://github.com/acuteflower/luz) · [Website](https://acuteflower.github.io/luz/index.html)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/luz.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑11<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑14<br><sub>last commit</sub> |
| **[Mod Loader Ext](projects/mod-loader-ext.md)** 🔓<br><sub>Extension DLL for the VIctory/Darner ports' mods folder that serves rebuilt .rpf archives and loose files over game paths without writing to the game install.</sub><br><sub>[Repo](https://github.com/mexht/mod-loader-ext)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/mod-loader-ext.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑06<br><sub>last commit</sub> |
| **[vi-scripthook (vi-city)](projects/vi-scripthook-js.md)** 🔓<br><sub>Rust script hook for GTA VI that runs JavaScript (QuickJS) scripts calling game natives, with a desktop editor app and an MCP server for AI agents; larp port, story mode.</sub><br><sub>[Repo](https://github.com/vi-city/vi-scripthook) · [Docs](https://docs.vicity.dev/scripthook/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/vi-scripthook-js.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑08<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑10<br><sub>last commit</sub> |
| **[SixCore / Limit Adjuster / Mods Folder Loader (maf)](projects/sixcore-maf.md)** 🔒<br><sub>Closed-source tools by "maf" for the GTA VI PC ports, listed on a mod site, including a small script hook (SixCore), an engine limit adjuster and a mods-folder file loader.</sub><br><sub>[Website](https://gta6-mods.io/u/maf)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | — | — | — | 2026‑12‑07<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑17<br><sub>release</sub> |
| **[GTA VI Scripthook (larpingvibecoder)](projects/gta-vi-scripthook-larpingvibecoder.md)** 🔓<br><sub>Rust script hook for GTA VI on Windows with its own loader, D3D12 overlay, mod menu, trainer and a versioned C ABI plugin SDK for C, C++ and Rust.</sub><br><sub>[Repo](https://github.com/larpingvibecoder/gta-vi-scripthook)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 0 | — | <img src="assets/sparklines/gta-vi-scripthook-larpingvibecoder.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑23<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑23<br><sub>last commit</sub> |
| **[Script Hook VI (LimitGrenadierEsteem)](projects/scripthookvi-limitgrenadier.md)** 🔓<br><sub>C++ ScriptHookV-style hook and SDK for GTA VI (formerly "Sunward Script Hook") loaded inside a launcher runtime; its own README says the gameplay ABI is still unverified.</sub><br><sub>[Repo](https://github.com/LimitGrenadierEsteem/ScriptHookVI)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 0 | — | <img src="assets/sparklines/scripthookvi-limitgrenadier.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑05<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑10<br><sub>last commit</sub> |
| **[Gloss-Hook-VI](projects/gloss-hook-vi.md)** 🔓<br><sub>C++17 script-hook runtime for GTA VI Xbox build 1.0.2.1 on a PC port, loading .asi plugins through a versioned C ABI; ships a coordinates example and a Chinese ImGui trainer.</sub><br><sub>[Repo](https://github.com/GTAVIMod/Gloss-Hook-VI)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/gloss-hook-vi.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑03<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑04<br><sub>last commit</sub> |
| **[gta6-native-invoker (OnlyMoisties / XeMo)](projects/gta6-native-invoker.md)** 🔓<br><sub>C++ library for PS5 plugins (.prx) that calls GTA VI script natives by 64-bit hash, with a static 6,472-entry handler table for PPSA38500 version 01.002.001.</sub><br><sub>[Repo](https://github.com/OnlyMoisties/gta6-native-invoker)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 1<br>🍴 2 | — | <img src="assets/sparklines/gta6-native-invoker.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑28<br><sub>seen 2026‑12‑18</sub> | 2026‑11‑28<br><sub>last commit</sub> |

### Scripting frameworks & SDKs

Higher-level runtimes and SDKs (C#, Lua, JavaScript, ...) for writing mods, usually built on a hook.

| Project | Status | Maturity | GitHub | Community | Trend | Created / first seen | Last activity |
|---|---|---|---|---|---|---|---|
| **[VISE](projects/vise.md)** 🔓<br><sub>Open-source mod loader and scripting framework for GTA VI story mode on PC ports and Linux runners, with hot-reloadable Luau scripts, a C ABI for .asi plugins and a trainer menu.</sub><br><sub>[Repo](https://github.com/letilav0/VISE) · [Fluxer](https://fluxer.gg/qVj9nZUv)</sub> | 🟢 Active | ▰▰▰▰▰▱<br>Beta | ⭐ 422<br>🍴 71 | Fluxer 1.4k | <img src="assets/sparklines/vise.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑03<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[Kerosene](projects/kerosene.md)** 🔓<br><sub>Open-source story-mode menu/trainer for GTA VI on the Xbox-build PC ports, built on the ViceHook SDK, with an addon API that lets other plugins add pages and spawn entities.</sub><br><sub>[Repo](https://github.com/ACDevkit/Kerosene) · [Website](https://kerosene.gg) · [Discord](https://discord.gg/sDN7XhsYy7) · [Fluxer](https://fluxer.gg/FzUNNmdM) · [Docs](https://github.com/ACDevkit/Kerosene/blob/main/docs/ADDONS.md)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 869<br>🍴 113 | Discord 1.1k<br>Fluxer 564 | <img src="assets/sparklines/kerosene.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑02<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[FruitBasket](projects/fruitbasket.md)** 🔓<br><sub>Package manager / app store and SDK for apps on the in-game iFruit phone of GTA VI on jailbroken PS5 (01.002.001), with C and React Native app support.</sub><br><sub>[Repo](https://github.com/hadobedo/FruitBasket)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 103<br>🍴 5 | — | <img src="assets/sparklines/fruitbasket.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑09<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[VIper Framework](projects/viper.md)** 🔓<br><sub>Open-source GTA VI mod loader, in-memory runtime and no_std Rust mod SDK for the Xbox-build PC ports, with a separate GUI mod manager and mod marketplace.</sub><br><sub>[Repo](https://github.com/viper-community/viper) · [Website](https://viper-mods.com)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 64<br>🍴 16 | — | <img src="assets/sparklines/viper.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑25<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑17<br><sub>last commit</sub> |
| **[XEL roleplay framework](projects/xel.md)** 🔓<br><sub>Luau roleplay framework for FasterMP (formerly SixM) multiplayer servers, with characters, money, jobs, items, vehicles, HUD and an SDK for server scripts.</sub><br><sub>[Repo](https://github.com/xel-framework/xel) · [Website](https://xel-framework.github.io/xel/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 9<br>🍴 6 | — | <img src="assets/sparklines/xel.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑15<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[phone-kit](projects/phone-kit.md)** 🔓<br><sub>Open-source framework that adds HTML/CSS/JavaScript apps to the in-game iFruit phone in GTA VI on the PC ports, built on VISE and installed with Keystone.</sub><br><sub>[Repo](https://github.com/dazacode/phone-kit) · [Website](https://dazacode.github.io/phone-kit/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 3<br>🍴 2 | — | <img src="assets/sparklines/phone-kit.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑14<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑14<br><sub>last commit</sub> |
| **[NMVI (Native Menus VI)](projects/nmvi.md)** 🔓<br><sub>Framework that lets independent GTA VI mods add screens to the game's native shop and phone menus, built on ViceHook and a VISE stream provider, with a C SDK header.</sub><br><sub>[Repo](https://github.com/sjackp/nmvi) · [Docs](https://github.com/sjackp/nmvi/blob/main/sdk/nmvi.h)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/nmvi.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑17<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑18<br><sub>last commit</sub> |
| **[VINet](projects/vinet.md)** 🔓<br><sub>.NET Framework 4.8 script host for GTA VI in the style of ScriptHookVDotNet, running C# mods with hot reload as an .asi on ScriptHookVI (nanoeray).</sub><br><sub>[Repo](https://github.com/Kassiter/VINet)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 1<br>🍴 2 | — | <img src="assets/sparklines/vinet.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑08<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑15<br><sub>last commit</sub> |
| **[shadcn-vi](projects/shadcn-vi.md)** 🔓<br><sub>Header-only C++20 immediate-mode UI library bringing the shadcn/ui design system (about 55 components, Lucide-style icons) to ScriptHook VI mod menus and overlays.</sub><br><sub>[Repo](https://github.com/dazacode/shadcn-vi) · [Website](https://dazacode.github.io/shadcn-vi/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/shadcn-vi.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑13<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑14<br><sub>last commit</sub> |
| **[VI - Modding SDK (liam-mcelhaney122)](projects/gta6-modding-sdk-liam.md)** 🔓🔒<br><sub>Single-player GTA VI 1.0.2.1 modding SDK with a C ABI, generated C/C++/Python/Luau native bindings, a runtime DLL, API docs and a PSO schema; in-game runs read-only so far.</sub><br><sub>[Repo](https://github.com/liam-mcelhaney122/gta6-modding-sdk) · [Docs](https://github.com/liam-mcelhaney122/gta6-modding-sdk/blob/main/docs/api/index.md)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 9<br>🍴 1 | — | <img src="assets/sparklines/gta6-modding-sdk-liam.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑25<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑13<br><sub>last commit</sub> |
| **[Audacity6](projects/audacity6.md)** 🔓🔒<br><sub>GTA VI Rust scripting SDK and a6modloader mod loader with a documentation site listing 6,829 natives, JOAAT hashes and voice names; runs on ViceHook-compatible hooks.</sub><br><sub>[Repo](https://github.com/Audacity6L/Audacity-6-Modloader) · [Website](https://audacity6io.github.io/Audacity-6-Docs/) · [Discord](https://discord.gg/USJFxrpCM4) · [Docs](https://audacity6io.github.io/Audacity-6-Docs/)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 0 | Discord 5 | <img src="assets/sparklines/audacity6.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑15<br><sub>commit</sub> |
| **[VI Scripting (ragetools)](projects/vi-scripting.md)** 🔓<br><sub>Lua scripting runtime for GTA VI under the VIctory port, with an in-game F8 console and Lua resources that can be started, stopped and restarted while playing.</sub><br><sub>[Repo](https://github.com/ragetools/vi-scripting)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 0 | — | <img src="assets/sparklines/vi-scripting.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑29<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑04<br><sub>last commit</sub> |
| **[ScriptHookVI (jamubc)](projects/scripthookvi-lua-jamubc.md)** 🔓<br><sub>Rust Lua script engine injected into the GTA VI process; ships no game addresses or native names, with a companion Lua trainer (NativeTrainerVI).</sub><br><sub>[Repo](https://github.com/jamubc/ScriptHookVI) · [Docs](https://docs.page/jamubc/ScriptHookVI)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/scripthookvi-lua-jamubc.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑25<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑26<br><sub>last commit</sub> |
| **[VHMM (ViceHook Mod Menu)](projects/vhmm.md)** 🔓<br><sub>ViceHook plugin for GTA VI that provides one shared in-game menu other ViceHook plugins add their own tabs to, through a single-header C API.</sub><br><sub>[Repo](https://github.com/Woovie/vicehook-mod-menu)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/vhmm.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑06<br><sub>last commit</sub> |

### Native databases & research

Native function databases, reverse-engineering notes and documentation used by tool and mod authors.

| Project | Status | Maturity | GitHub | Community | Trend | Created / first seen | Last activity |
|---|---|---|---|---|---|---|---|
| **[gta6-hash-database (NotHGM)](projects/gta6-hash-database.md)** 🔓<br><sub>GTA VI joaat hash-to-name database (1.7M hashes), decoded PS5 story save tables and a merged script native table; searchable TSV and lookup tool.</sub><br><sub>[Repo](https://github.com/NotHGM/gta6-hash-database)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 29<br>🍴 9 | — | <img src="assets/sparklines/gta6-hash-database.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑25<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑16<br><sub>last commit</sub> |
| **[GTA VI Data Dumps (DurtyFree)](projects/gta-vi-data-dumps.md)** 🔓<br><sub>Parsed GTA VI game data dumps (vehicles, weapons, peds, objects and more; 18 dumps, ~285k records) as JSON for mod and script creators; by this list's maintainer.</sub><br><sub>[Repo](https://github.com/DurtyFree/gta-vi-data-dumps) · [Website](https://vi.plebmasters.de)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 18<br>🍴 1 | — | <img src="assets/sparklines/gta-vi-data-dumps.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑23<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑16<br><sub>last commit</sub> |
| **[0x52504639 RPF9 research (SentinelInteractive)](projects/rpf9-research-sentinel.md)** 🔓<br><sub>RPF9 and TTPF format research for GTA VI with graded per-type format documentation, coverage tables and aggregate catalogues; no assets, keys or names.</sub><br><sub>[Repo](https://github.com/SentinelInteractive/0x52504639)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 13<br>🍴 4 | — | <img src="assets/sparklines/rpf9-research-sentinel.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑21<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑14<br><sub>last commit</sub> |
| **[rage.tools / vi-natives](projects/rage-tools-natives.md)** 🔓<br><sub>Searchable GTA VI native reference (rage.tools) backed by ragetools/vi-natives: one file per native with hash, name, confidence, signature and research notes.</sub><br><sub>[Repo](https://github.com/ragetools/vi-natives) · [Website](https://rage.tools/)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 10<br>🍴 1 | — | <img src="assets/sparklines/rage-tools-natives.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑29<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑08<br><sub>last commit</sub> |
| **[rpf9-research (JoshRob297)](projects/rpf9-research-joshrob.md)** 🔓<br><sub>Measured reverse engineering of the GTA VI (Xbox Series) RPF9 container: header, TOC packing, name recovery, nested containers, with Python tools and Spanish/English docs.</sub><br><sub>[Repo](https://github.com/JoshRob297/rpf9-research)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 10<br>🍴 2 | — | <img src="assets/sparklines/rpf9-research-joshrob.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑21<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[GTA6-StringsDatabase (OpenVI-CE)](projects/gta6-strings-database.md)** 🔓<br><sub>Known archive file names for GTA VI by the OpenVI-CE team: about 1M names covering 98.25% of the files in the Xbox Series and PS5 archives.</sub><br><sub>[Repo](https://github.com/OpenVI-CE-Team/GTA6-StringsDatabase)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 6<br>🍴 1 | — | <img src="assets/sparklines/gta6-strings-database.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑28<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑28<br><sub>last commit</sub> |
| **[GTAVI-Native-Database (RAGEngineer)](projects/gtavi-native-database-ragengineer.md)** 🔓<br><sub>Open GTA VI native database with hashes, parameter signatures and calling-convention types, plus C++20 invoker headers for the Xbox build.</sub><br><sub>[Repo](https://github.com/RAGEngineer/GTAVI-Native-Database)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 6<br>🍴 3 | — | <img src="assets/sparklines/gtavi-native-database-ragengineer.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑29<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑06<br><sub>last commit</sub> |
| **[gta6-namehash (tarekmania)](projects/gta6-namehash.md)** 🔓<br><sub>Shared hash-to-name dictionary for GTA VI file-format research, built from public GTA V name lists, with confirmed and candidate tiers and a lookup CLI.</sub><br><sub>[Repo](https://github.com/tarekmania/gta6-namehash)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/gta6-namehash.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑23<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑17<br><sub>last commit</sub> |
| **[gtavi-natives-db (argonz-dev)](projects/gtavi-natives-db-argonz.md)** 🔓<br><sub>Collaborative GTA VI 1.0.2.1 native database with wrapper/implementation RVAs, confidence tiers, control hashes and VI:MP role-play research notes.</sub><br><sub>[Repo](https://github.com/argonz-dev/gtavi-natives-db)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/gtavi-natives-db-argonz.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑12<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑12<br><sub>last commit</sub> |
| **[HexM (hexm.net)](projects/hexm.md)** 🔒<br><sub>GTA VI wiki and RAGE-9 research reference: NativeDB (6,829 natives, 849 named), asset catalogs, hash resolver, SDK header exports and technical guides.</sub><br><sub>[Website](https://hexm.net/) · [Docs](https://hexm.net/guides/)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | — | — | — | 2026‑11‑26<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑16<br><sub>website</sub> |
| **[Vanta Natives](projects/vanta-natives.md)** 🔓<br><sub>Browsable GTA VI native catalog (6,829 natives, Xbox 1.0.2.1) vendored from VISE with disassembly-derived signatures for about a third, cross-checked against other DBs.</sub><br><sub>[Repo](https://github.com/VantaGTA6/natives) · [Website](https://vantagta6.github.io/natives/) · [Discord](https://discord.gg/kn4qXazS9N)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 0<br>🍴 0 | Discord 11 | <img src="assets/sparklines/vanta-natives.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑12<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑16<br><sub>last commit</sub> |
| **[VI:MP natives](projects/vi-mp-natives.md)** 🔓<br><sub>JSON catalog of GTA VI natives and of the VI:MP scripting API, synced hourly from the VI:MP repo; shown at vimp.app/natives.</sub><br><sub>[Repo](https://github.com/VI-MP/natives) · [Docs](https://vimp.app/natives)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 0<br>🍴 1 | — | <img src="assets/sparklines/vi-mp-natives.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑13<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[gta6-native-db (OnlyMoisties / XeMo)](projects/gta6-native-db.md)** 🔓<br><sub>GTA VI script native database from the PS5 build: 64-bit hashes, handlers and, where known, names, parameters and return types.</sub><br><sub>[Repo](https://github.com/OnlyMoisties/gta6-native-db)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 42<br>🍴 12 | — | <img src="assets/sparklines/gta6-native-db.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑26<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑28<br><sub>last commit</sub> |
| **[GTAVI-Classes (RAGEngineer)](projects/gtavi-classes.md)** 🔓<br><sub>Header-only C++ class layouts, ECS components, pools and offsets for GTA VI / RAGE 9 (peds, vehicles, players, network, script, VFX, world).</sub><br><sub>[Repo](https://github.com/RAGEngineer/GTAVI-Classes)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 1<br>🍴 0 | — | <img src="assets/sparklines/gtavi-classes.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑03<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑07<br><sub>last commit</sub> |
| **[gta6-nativedb (Covllld)](projects/gta6-nativedb-covllld.md)** 🔓<br><sub>Raw dump of 6,820 GTA VI native hashes with thunk/implementation RVAs and argument-slot hints from the Xbox 1.0.2.1 executable (JSON, C++ header).</sub><br><sub>[Repo](https://github.com/Covllld/gta6-nativedb)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 4<br>🍴 0 | — | <img src="assets/sparklines/gta6-nativedb-covllld.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑03<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑03<br><sub>last commit</sub> |
| **[OpenRAGE natives-db](projects/openrage-natives-db.md)** 🔓<br><sub>GTA VI native database built by scanning the game scripts: each native by executable address with argument/return slots and call sites; web view at natives-db.openrage.dev.</sub><br><sub>[Repo](https://github.com/openRAGE-org/gta6-natives) · [Website](https://natives-db.openrage.dev/)</sub> | 🟢 Active | ▰▰▱▱▱▱<br>Prototype | ⭐ 3<br>🍴 1 | — | <img src="assets/sparklines/openrage-natives-db.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑05<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑07<br><sub>last commit</sub> |

### Modding tools

Archive, asset and file-format tools for inspecting or modifying game data, plus server administration tools.

| Project | Status | Maturity | GitHub | Community | Trend | Created / first seen | Last activity |
|---|---|---|---|---|---|---|---|
| **[Save Garage](projects/save-garage.md)** 🔓<br><sub>Open-source GTA VI story-mode save editor (money, items, vehicles, outfits, stats, completion) for PS5 and, experimentally, Xbox saves; desktop app or local browser UI.</sub><br><sub>[Repo](https://github.com/NotHGM/save-garage) · [Website](https://savegarage.dev)</sub> | 🟢 Active | ▰▰▰▰▰▱<br>Beta | ⭐ 875<br>🍴 123 | — | <img src="assets/sparklines/save-garage.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑24<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[SixNG Extractor](projects/sixng.md)** 🔓<br><sub>Rust asset extractor for GTA VI (Xbox Series RPF9) with CLI and desktop app: 3D map streaming, models to glTF, textures, rigged characters, animations, hair.</sub><br><sub>[Repo](https://github.com/holdmysocks/SixNG)</sub> | 🟢 Active | ▰▰▰▰▰▱<br>Beta | ⭐ 208<br>🍴 36 | — | <img src="assets/sparklines/sixng.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑21<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[PercyStar](projects/percystar.md)** 🔓<br><sub>Rust RPF9 archive explorer for GTA VI with 3D model viewer, texture decoder, Bink2 video player, Opus audio decoder and shader disassembler.</sub><br><sub>[Repo](https://github.com/rpatty-dev/PercyStar) · [Website](https://percystar-breakthroughs.vercel.app/)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 134<br>🍴 27 | — | <img src="assets/sparklines/percystar.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑19<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑07<br><sub>last commit</sub> |
| **[rpf9-explorer](projects/rpf9-explorer.md)** 🔓<br><sub>C# desktop viewer for GTA VI RPF archives with model, texture, audio and video previews, asset export and saved replacement projects (Windows, macOS, Linux).</sub><br><sub>[Repo](https://github.com/breadbbbb/rpf9-explorer)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 128<br>🍴 31 | — | <img src="assets/sparklines/rpf9-explorer.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑20<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑24<br><sub>last commit</sub> |
| **[OpenVI (TheoBIET)](projects/openvi.md)** 🔓<br><sub>Open-source OpenIV-style file explorer and data-mining toolkit for GTA VI RPF9 archives with model viewer and 3D world view; built by AI agents.</sub><br><sub>[Repo](https://github.com/TheoBIET/OpenVI) · [Website](https://theobiet.github.io/OpenVI/)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 104<br>🍴 15 | — | <img src="assets/sparklines/openvi.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑24<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑05<br><sub>last commit</sub> |
| **[OpenRAGE (Two-Play)](projects/openrage-two-play.md)** 🔓<br><sub>Cross-platform open-source OpenIV successor for GTA V and RDR 2 with a read-only GTA VI preview: browse RPF9 archives, 3D map, models, sounds and videos.</sub><br><sub>[Repo](https://github.com/Two-Play/openRAGE) · [Website](https://openrage.dev/) · [Docs](https://openrage.dev/gta-vi/)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 76<br>🍴 24 | — | <img src="assets/sparklines/openrage-two-play.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑10<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[OpenRage (ragetools)](projects/openrage-ragetools.md)** 🔓<br><sub>Rust editor, CLI and library for RAGE game files (GTA VI, GTA V, RDR 2): browse, view, edit and save assets, build mods; includes a GTA VI loose-file mod loader.</sub><br><sub>[Repo](https://github.com/ragetools/openrage)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 57<br>🍴 8 | — | <img src="assets/sparklines/openrage-ragetools.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑23<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑08<br><sub>last commit</sub> |
| **[vicerpf](projects/vicerpf.md)** 🔓<br><sub>OpenIV-style desktop app, CLI, TUI and library for GTA VI RPF9 archives (Xbox build): extract, search, convert and repack files, then build and install mods.</sub><br><sub>[Repo](https://github.com/0x000NULL/vicerpf) · [Website](https://projects.ethanaldrich.net/vicerpf/)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 34<br>🍴 7 | — | <img src="assets/sparklines/vicerpf.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑01<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[bcpack-rs](projects/bcpack-rs.md)** 🔓<br><sub>Rust crate, CLI and Python reference decoder for Xbox Series BCPack (MDU rANS) textures as used in GTA VI TTPF stores; exports BC1-BC7 to DDS/PNG.</sub><br><sub>[Repo](https://github.com/Ahmet-Dedeler/bcpack-rs)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 28<br>🍴 7 | — | <img src="assets/sparklines/bcpack-rs.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑21<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑05<br><sub>last commit</sub> |
| **[gta6x (gta6-explorer)](projects/gta6-explorer.md)** 🔓<br><sub>Read-only Python toolkit for exploring GTA VI packages and extracting textures, audio, video, shaders and metadata from the command line.</sub><br><sub>[Repo](https://github.com/HolyRoses/gta6-explorer)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 28<br>🍴 4 | — | <img src="assets/sparklines/gta6-explorer.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑21<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑16<br><sub>last commit</sub> |
| **[TTPF Viewer](projects/ttpf-viewer.md)** 🔓<br><sub>Rust desktop viewer and extractor for GTA VI .ttpf texture archives (Xbox Series and PS5) with BCPack decoding, HDR and cubemap previews, PNG/DDS export.</sub><br><sub>[Repo](https://github.com/paryzius/ttpf-viewer)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 26<br>🍴 3 | — | <img src="assets/sparklines/ttpf-viewer.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑20<br><sub>seen 2026‑12‑18</sub> | 2026‑11‑27<br><sub>last commit</sub> |
| **[AWC from RPF9 Extractor & AWC Radio](projects/awc-rpf9-extractor.md)** 🔓<br><sub>Python tools that find, play and extract AWC audio (music, radio, score) from GTA VI RPF9 archives, plus a radio player for PC and an Android companion app.</sub><br><sub>[Repo](https://github.com/Albotterin/AWC_from_RPF9_Extractor)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 25<br>🍴 3 | — | <img src="assets/sparklines/awc-rpf9-extractor.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑22<br><sub>seen 2026‑12‑18</sub> | 2026‑11‑30<br><sub>last commit</sub> |
| **[forge9](projects/forge9.md)** 🔓<br><sub>Rust RPF9 archive toolkit for GTA VI: decrypt, inspect, extract, search, repack and re-encrypt archives; PSIN decoder, texture and model export, mod packs.</sub><br><sub>[Repo](https://github.com/nineforge0/forge9)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 19<br>🍴 9 | — | <img src="assets/sparklines/forge9.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑24<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑28<br><sub>last commit</sub> |
| **[OpenSix (cyberpulse2077)](projects/opensix-cyberpulse.md)** 🔓<br><sub>Portable Windows archive browser for GTA VI's Xbox build: search nested RPF9 archives, preview models, textures, audio and video, export FBX, GLB or DDS.</sub><br><sub>[Repo](https://github.com/cyberpulse2077/OpenSix)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 15<br>🍴 4 | — | <img src="assets/sparklines/opensix-cyberpulse.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑23<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑04<br><sub>last commit</sub> |
| **[Vice Viewer VI](projects/viceviewervi.md)** 🔓<br><sub>Read-only Windows explorer for GTA VI PS5 RPF9 archives with in-file search, texture, model, audio and data-record viewers, and decoded or raw extraction.</sub><br><sub>[Repo](https://github.com/rpfexplorer/ViceViewerVI)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 14<br>🍴 0 | — | <img src="assets/sparklines/viceviewervi.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑27<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑18<br><sub>last commit</sub> |
| **[Leonida Forge](projects/leonida-forge.md)** 🔓<br><sub>Open-source GTA VI research and modding toolkit: Rust desktop explorer and lforge CLI with asset viewer, script decompiler and format converters.</sub><br><sub>[Repo](https://github.com/leonidaforge/leonida-forge) · [Discord](https://discord.gg/PJgVZCuWGf)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 5<br>🍴 1 | Discord 12 | <img src="assets/sparklines/leonida-forge.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑23<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[Chomp](projects/chomp.md)** 🔓<br><sub>Rust Windows viewer for GTA VI RPF9 archives: world map, file explorer, animation and 3D model preview, export to GLB, DDS, PNG, WAV, Ogg Opus or MP4.</sub><br><sub>[Repo](https://github.com/dhannyell/chomp)</sub> | 🟢 Active | ▰▰▰▰▱▱<br>Alpha | ⭐ 4<br>🍴 0 | — | <img src="assets/sparklines/chomp.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑27<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑18<br><sub>last commit</sub> |
| **[Vehicle Forge](projects/vehicle-forge.md)** 🔓<br><sub>Vehicle add-on SDK for GTA VI that imports GLB/glTF cars, edits components and handling, and compiles native add-on packages from the user's own game data.</sub><br><sub>[Repo](https://github.com/zexrox/vehicle-forge)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 40<br>🍴 6 | — | <img src="assets/sparklines/vehicle-forge.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑17<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑20<br><sub>last commit</sub> |
| **[6to5m](projects/6to5m.md)** 🔓<br><sub>Rust CLI and MCP server (6ixpack) that extracts GTA VI (Xbox Series) RPF9 assets and converts maps, vehicles, weapons and peds into GTA V / FiveM formats.</sub><br><sub>[Repo](https://github.com/DesignWithTommy/6to5m)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 25<br>🍴 6 | — | <img src="assets/sparklines/6to5m.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑22<br><sub>seen 2026‑12‑18</sub> | 2026‑11‑23<br><sub>last commit</sub> |
| **[RPFPackLib](projects/rpfpacklib.md)** 🔓<br><sub>C# library and CLI for reading and extracting GTA VI RPF9 archives, written from static analysis; users must supply their own crypto keys.</sub><br><sub>[Repo](https://github.com/Nenkai/RPFPackLib)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 19<br>🍴 1 | — | <img src="assets/sparklines/rpfpacklib.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑29<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑01<br><sub>last commit</sub> |
| **[OpenRPF9](projects/openrpf9.md)** 🔓<br><sub>Lightweight C# WinForms tool for inspecting GTA VI RPF9 archives by carving unencrypted zlib streams, with hex/text preview, export and a TTPF texture view.</sub><br><sub>[Repo](https://github.com/shrewbrewsh/OpenRPF9)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 18<br>🍴 2 | — | <img src="assets/sparklines/openrpf9.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑21<br><sub>seen 2026‑12‑18</sub> | 2026‑11‑23<br><sub>last commit</sub> |
| **[rage9-re](projects/rage9-re.md)** 🔓<br><sub>Rust and Python decoder for GTA VI script.rpf (PSIN/PSO script data to XML/JSON) and anim.rpf (crAnimation channels) with glTF 2.0 clip export.</sub><br><sub>[Repo](https://github.com/Ahmet-Dedeler/rage9-re)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 12<br>🍴 4 | — | <img src="assets/sparklines/rage9-re.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑21<br><sub>seen 2026‑12‑18</sub> | 2026‑11‑24<br><sub>last commit</sub> |
| **[Vice City Studio](projects/vice-city-studio.md)** 🔓<br><sub>All-in-one Windows modding app for GTA VI (Xbox build on PC): vehicle, part, character, outfit, map, menu and lighting editors, archive browser, mod manager and save editor.</sub><br><sub>[Repo](https://github.com/DVS-code/Vice-City-Studio)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 6<br>🍴 0 | — | <img src="assets/sparklines/vice-city-studio.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑13<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[SixAdmin](projects/sixadmin.md)** 🔓<br><sub>Self-hosted web dashboard for SixM (traidy2222) multiplayer servers: start/stop, live console, player moderation and resource controls.</sub><br><sub>[Repo](https://github.com/sixM-mod/SixAdmin)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 5<br>🍴 1 | — | <img src="assets/sparklines/sixadmin.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑14<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑15<br><sub>last commit</sub> |
| **[OpenSix (mybugga)](projects/opensix-mybugga.md)** 🔓<br><sub>C#/WPF OpenIV-style toolkit and mod loader for GTA VI, GTA V, GTA IV, RDR 2 and Max Payne 3: browse, view, extract and edit archives; ASI and addon loading.</sub><br><sub>[Repo](https://github.com/mybugga/OpenSix)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 3<br>🍴 2 | — | <img src="assets/sparklines/opensix-mybugga.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑06<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑21<br><sub>last commit</sub> |
| **[ViceModVI - Xbox](projects/vicemodvi-xbox.md)** 🔓<br><sub>Rust Windows viewer and CLI for GTA VI Xbox Series RPF9 archives and TTPF texture pools with mesh/texture preview, OBJ/DDS/PNG export and texture replacement.</sub><br><sub>[Repo](https://github.com/cayetanobp/ViceModVI-XBOX)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 3<br>🍴 0 | — | <img src="assets/sparklines/vicemodvi-xbox.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑22<br><sub>seen 2026‑12‑18</sub> | 2026‑11‑27<br><sub>last commit</sub> |
| **[OpenVI-CE (Vice Labs / Se7enSins)](projects/openvi-ce.md)** 🔒<br><sub>Closed-source Windows toolkit by Vice Labs (Se7enSins) for exploring GTA VI files: RPF9 archive explorer, 3D model viewer, document and audio viewers.</sub><br><sub>[Website](https://vice.se7ensins.com/openvice) · [Discord](https://discord.gg/openvi-ce) · [Forum](https://www.se7ensins.com/forums/forums/openvi-ce.1284/)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | — | Discord 2.4k | <img src="assets/sparklines/openvi-ce.svg" alt="Discord members trend" width="100" height="22"> | 2026‑11‑21<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑02<br><sub>announcement</sub> |
| **[Vanta (modding toolkit)](projects/vanta-toolkit.md)** 🔓<br><sub>Windows C# toolkit for GTA VI (Xbox 1.0.2.1 files): RPF9 archive explorer with model/texture/animation preview, 3D map editor and GLB export with a Blender add-on.</sub><br><sub>[Repo](https://github.com/VantaGTA6/Vanta)</sub> | 🟢 Active | ▰▰▰▱▱▱<br>Early alpha | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/vanta-toolkit.svg" alt="stars trend" width="100" height="22"> | 2026‑12‑16<br><sub>seen 2026‑12‑18</sub> | 2026‑12‑17<br><sub>last commit</sub> |

### 🪦 Graveyard

Projects that were archived, removed or discontinued. They stay listed so the history remains transparent. If one comes back, it moves back up.

<details>
<summary>Show 3 project(s)</summary>

| Project | Status | Maturity | GitHub | Community | Trend | Created / first seen | Last activity |
|---|---|---|---|---|---|---|---|
| **[G6MP (GTA 6 Online)](projects/g6mp.md)** 🔓<br><sub>Rust skeleton of a FiveM/alt:V-style GTA VI multiplayer framework (UDP protocol, dedicated server, CLI test client, C-ABI bridge SDK); not hooked into the game.</sub><br><sub>[Repo](https://github.com/eNesPL/gta6-online)</sub> | ⚫ Removed | ▰▰▱▱▱▱<br>Prototype | ⭐ 2<br>🍴 1 | — | — | 2026‑11‑27<br><sub>seen 2026‑12‑18</sub> | 2026‑11‑28<br><sub>commit</sub> |
| **[ScriptHook VI (modpapi)](projects/scripthook-vi-modpapi.md)** 🔓<br><sub>Removed script hook with C ABI plugin SDK, typed NativeDB, fiber scripts and D3D12 overlay for story mode on the Xbox-build PC ports and jailbroken PS5.</sub><br><sub>[Repo](https://github.com/modpapi/scripthook-vi)</sub> | ⚫ Removed | ▰▰▱▱▱▱<br>Prototype | — | — | — | —<br><sub>seen 2026‑12‑16</sub> | 2026‑12‑14<br><sub>other</sub> |
| **[SixM (SixM-labs)](projects/sixm-labs.md)** 🔓<br><sub>Game-agnostic, FiveM-style Rust multiplayer framework (server, resources, scripting); discontinued before a GTA VI adapter was built, citing Rockstar's Mod Guidelines.</sub><br><sub>[Repo](https://github.com/SixM-labs/SixM)</sub> | 🪦 Discontinued | ▰▰▱▱▱▱<br>Prototype | ⭐ 0<br>🍴 0 | — | <img src="assets/sparklines/sixm-labs.svg" alt="stars trend" width="100" height="22"> | 2026‑11‑27<br><sub>seen 2026‑12‑16</sub> | 2026‑11‑28<br><sub>last commit</sub> |

</details>
<!-- /tracker:list -->

## Timeline

<!-- tracker:timeline -->
```mermaid
gantt
    title First public evidence → last sign of activity
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section Multiplayer platforms
    SixM (SyanCode) :active, 2026-11-24, 2026-12-05
    LeonidaMP :active, 2026-11-26, 2026-12-18
    Sawgrass :active, 2026-11-26, 2026-12-19
    SixM (shiwng) :active, 2026-11-26, 2026-11-27
    VI MP by SuccessorFX :active, 2026-11-26, 2026-12-18
    G6MP (GTA 6 Online) :crit, 2026-11-27, 2026-11-28
    SixM (SixM-labs) :crit, 2026-11-27, 2026-11-28
    ViNetwork :active, 2026-11-28, 2026-12-06
    Brokestar MP :active, 2026-12-02, 2026-12-16
    ViceM-Project (TeamViceM) :active, 2026-12-05, 2026-12-10
    6M (sixmcity.com) :active, 2026-12-06, 2026-12-17
    VIMP (ROCLIC) :active, 2026-12-06, 2026-12-20
    FasterMP :active, 2026-12-07, 2026-12-21
    VICEM :active, 2026-12-07, 2026-12-16
    AmericasM :active, 2026-12-08, 2026-12-20
    MirageMP :active, 2026-12-08, 2026-12-09
    SixM (sixm.win) :active, 2026-12-08, 2026-12-20
    ReVIvedMP :active, 2026-12-09, 2026-12-18
    GTA6Coop (LiShuting-awa) :active, 2026-12-10, 2026-12-13
    SixM (getsixm.com) :active, 2026-12-10, 2026-12-17
    VI MP :active, 2026-12-10, 2026-12-19
    ViceM (RK-Osss) :active, 2026-12-10, 2026-12-13
    SixM Alpha (FreeWorld) :active, 2026-12-11, 2026-12-18
    six.mp :active, 2026-12-12, 2026-12-20
    ViceMP (PoxaRicky) :active, 2026-12-12, 2026-12-13
    VIMP (getvimp.com) :active, 2026-12-12, 2026-12-14
    NextGenM :active, 2026-12-13, 2026-12-19
    SixM Pro :active, 2026-12-13, 2026-12-17
    ViceMP (Zmirzz) :active, 2026-12-13, 2026-12-15
    vimp (Galahad555) :active, 2026-12-13, 2026-12-14
    VI-MP (elaaabozak) :active, 2026-12-16, 2026-12-18
    section Co-op mods
    TeK multiplayer prototype :active, 2026-11-26, 2026-11-27
    Menyoo DX12 :active, 2026-11-28, 2026-12-18
    GTA VI Co-op (Zhangjiabin12) :active, 2026-12-06, 2026-12-09
    larp-gta6-coop :active, 2026-12-06, 2026-12-09
    Kerosene Multi :active, 2026-12-07, 2026-12-20
    ViceOnline :active, 2026-12-07, 2026-12-08
    EzsOnlineGta :active, 2026-12-08, 2026-12-11
    Friendzone :active, 2026-12-08, 2026-12-15
    4PlayersCoop :active, 2026-12-09, 2026-12-19
    Altify MP :active, 2026-12-09, 2026-12-13
    Couch Co-op (VIper) :active, 2026-12-10, 2026-12-13
    GTA VI Co-op Mod Universal (PeagaG) :active, 2026-12-11, 2026-12-12
    ViceLAN :active, 2026-12-11, 2026-12-12
    LuzLink :active, 2026-12-13, 2026-12-14
    GTA VI DUO :active, 2026-12-14, 2026-12-16
    gta6coop (TalonEye) :active, 2026-12-14, 2026-12-19
    TwinPort :active, 2026-12-14, 2026-12-20
    section Script hooks and mod loaders
    GTA VI Scripthook (larpingvibecoder) :active, 2026-11-23, 2026-11-24
    gta6-native-invoker (OnlyMoisties / XeMo) :active, 2026-11-28, 2026-11-29
    ViceHook :active, 2026-11-30, 2026-12-21
    vicerpf-modloader (vicerpf_mods) :active, 2026-12-01, 2026-12-21
    Gloss-Hook-VI :active, 2026-12-03, 2026-12-04
    ML6 :active, 2026-12-03, 2026-12-04
    VI-DLL-Loader :active, 2026-12-04, 2026-12-08
    Script Hook VI (LimitGrenadierEsteem) :active, 2026-12-05, 2026-12-10
    Mod Loader Ext :active, 2026-12-06, 2026-12-07
    ScriptHookVI (nanoeray) :active, 2026-12-06, 2026-12-16
    SixCore / Limit Adjuster / Mods Folder Loader (maf) :active, 2026-12-07, 2026-12-17
    vi-scripthook (vi-city) :active, 2026-12-08, 2026-12-10
    ViceSuite / ViceASI :active, 2026-12-09, 2026-12-13
    Luz / LuzHook SDK :active, 2026-12-11, 2026-12-14
    Keystone :active, 2026-12-12, 2026-12-21
    ScriptHook VI (modpapi) :crit, 2026-12-16, 2026-12-17
    section Scripting frameworks and SDKs
    VI - Modding SDK (liam-mcelhaney122) :active, 2026-11-25, 2026-12-13
    ScriptHookVI (jamubc) :active, 2026-11-25, 2026-11-26
    VIper Framework :active, 2026-11-25, 2026-12-17
    VI Scripting (ragetools) :active, 2026-11-29, 2026-12-04
    Kerosene :active, 2026-12-02, 2026-12-20
    VISE :active, 2026-12-03, 2026-12-21
    Audacity6 :active, 2026-12-06, 2026-12-15
    VHMM (ViceHook Mod Menu) :active, 2026-12-06, 2026-12-07
    VINet :active, 2026-12-08, 2026-12-15
    FruitBasket :active, 2026-12-09, 2026-12-20
    shadcn-vi :active, 2026-12-13, 2026-12-14
    phone-kit :active, 2026-12-14, 2026-12-15
    XEL roleplay framework :active, 2026-12-15, 2026-12-20
    NMVI (Native Menus VI) :active, 2026-12-17, 2026-12-18
    section Native databases and research
    rpf9-research (JoshRob297) :active, 2026-11-21, 2026-12-21
    0x52504639 RPF9 research (SentinelInteractive) :active, 2026-11-21, 2026-12-14
    GTA VI Data Dumps (DurtyFree) :active, 2026-11-23, 2026-12-16
    gta6-namehash (tarekmania) :active, 2026-11-23, 2026-12-17
    gta6-hash-database (NotHGM) :active, 2026-11-25, 2026-12-16
    gta6-native-db (OnlyMoisties / XeMo) :active, 2026-11-26, 2026-11-28
    HexM (hexm.net) :active, 2026-11-26, 2026-12-16
    GTA6-StringsDatabase (OpenVI-CE) :active, 2026-11-28, 2026-11-29
    GTAVI-Native-Database (RAGEngineer) :active, 2026-11-29, 2026-12-06
    rage.tools / vi-natives :active, 2026-11-29, 2026-12-08
    gta6-nativedb (Covllld) :active, 2026-12-03, 2026-12-04
    GTAVI-Classes (RAGEngineer) :active, 2026-12-03, 2026-12-07
    OpenRAGE natives-db :active, 2026-12-05, 2026-12-07
    gtavi-natives-db (argonz-dev) :active, 2026-12-12, 2026-12-13
    Vanta Natives :active, 2026-12-12, 2026-12-16
    VI MP natives :active, 2026-12-13, 2026-12-20
    section Modding tools
    OpenRAGE (Two-Play) :active, 2026-11-10, 2026-12-20
    PercyStar :active, 2026-11-19, 2026-12-07
    rpf9-explorer :active, 2026-11-20, 2026-11-24
    TTPF Viewer :active, 2026-11-20, 2026-11-27
    bcpack-rs :active, 2026-11-21, 2026-12-05
    gta6x (gta6-explorer) :active, 2026-11-21, 2026-12-16
    OpenRPF9 :active, 2026-11-21, 2026-11-23
    OpenVI-CE (Vice Labs / Se7enSins) :active, 2026-11-21, 2026-12-02
    rage9-re :active, 2026-11-21, 2026-11-24
    SixNG Extractor :active, 2026-11-21, 2026-12-20
    6to5m :active, 2026-11-22, 2026-11-23
    AWC from RPF9 Extractor & AWC Radio :active, 2026-11-22, 2026-11-30
    ViceModVI - Xbox :active, 2026-11-22, 2026-11-27
    Leonida Forge :active, 2026-11-23, 2026-12-20
    OpenRage (ragetools) :active, 2026-11-23, 2026-12-08
    OpenSix (cyberpulse2077) :active, 2026-11-23, 2026-12-04
    forge9 :active, 2026-11-24, 2026-11-28
    OpenVI (TheoBIET) :active, 2026-11-24, 2026-12-05
    Save Garage :active, 2026-11-24, 2026-12-20
    Chomp :active, 2026-11-27, 2026-12-18
    Vice Viewer VI :active, 2026-11-27, 2026-12-18
    RPFPackLib :active, 2026-11-29, 2026-12-01
    vicerpf :active, 2026-12-01, 2026-12-21
    OpenSix (mybugga) :active, 2026-12-06, 2026-12-21
    Vice City Studio :active, 2026-12-13, 2026-12-21
    SixAdmin :active, 2026-12-14, 2026-12-15
    Vanta (modding toolkit) :active, 2026-12-16, 2026-12-17
    Vehicle Forge :active, 2026-12-17, 2026-12-20
```

<sub>Highlighted bars = active or slowing · plain bars = stale, inactive or unknown · red bars = graveyard. Bars start at the earliest public evidence (repo creation or announcement).</sub>
<!-- /tracker:timeline -->

## Disclaimer

- **Not affiliated.** This is a fan and community effort. It is not affiliated with, endorsed, sponsored or approved by Rockstar Games, Take-Two Interactive or any listed project. *Grand Theft Auto*, *GTA*, *GTA VI* and related names are trademarks of Take-Two Interactive Software, Inc. and are used here only to describe what the listed projects refer to.
- **Observation, not endorsement.** Projects are listed only to document that they exist and how they develop. Inclusion says nothing about quality, safety, legality or legitimacy. **None of the listed projects are tested, verified or "marked as good to use".**
- **The maintainer explicitly distances this list from unofficial multiplayer platforms for GTA VI.** Rockstar Games' Terms of Service forbid running or connecting to unauthorized servers that modify or emulate their services ([Rockstar Games Terms of Service](https://www.rockstargames.com/legal), § 6.1; same text in the [Take-Two Terms of Service](https://www.take2games.com/legal)). Rockstar's [Mod Guidelines](https://www.rockstargames.com/community-resources/mod-guidelines) (September 2026) state that multiplayer modding is limited to Rockstar's official licensed Creator Platform (Cfx.re / [FiveM terms](https://fivem.net/terms)), and Rockstar Support [describes other online GTA services as unauthorized](https://support.rockstargames.com/articles/LqoRbLhB9zJsqWt8LQFTK/i-found-an-unofficial-gta-multiplayer-server-will-i-get-in-trouble-for-playing-on-or-hosting-one-of-these-servers). None of the projects listed here are official.
- **Official online is expected.** The maintainer expects an official online mode for GTA VI, likely sometime in 2027 and likely with some form of customizable or creator-driven experience. **This is a personal expectation, not official information**; Rockstar had not announced GTA VI Online or a date as of December 2026.
- **Leaked builds and jailbreaks.** As of December 2026 GTA VI is only out on PS5 and Xbox Series X|S, with no official PC version and no announced PC release date. Almost every project here targets a leaked Xbox Series build running on PC through community compatibility layers, or a jailbroken PS5. This list deliberately does not list or link those ports, leaked builds or decompiled game code (port names appear only where needed to describe what a project runs on), and does not condone piracy. Take-Two has had thousands of related GitHub repositories removed through DMCA notices; projects disappearing for that reason are recorded as ⚫ Removed.
- **Malware risk.** Installing executables, launchers, injectors or "clients" from unofficial sources can compromise your computer and accounts. Unofficial multiplayer and modding projects are a common way to spread malware, especially around a hyped release. If you try anything, it is entirely at your own risk.
- **Most projects will likely end up unmaintained.** That is exactly what this list is meant to make visible over time.
- **Accuracy.** Data is collected from public sources (GitHub, Discord invite counts, websites, announcements) and may be incomplete or outdated. Corrections are welcome via [issues](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new/choose).
- **Removal requests.** If you are the author of a listed project and want the entry changed or removed, [open an issue](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new/choose).

## A look back: how GTA V's modding and multiplayer scene got here

Background for newcomers: how the GTA V scene developed, and what that suggests for GTA VI.

- **Stabilizing took years.** GTA V came to PC in April 2015. It took years for the single-player modding ecosystem (script hooks, .NET scripting, asset tools) to settle, and **six-plus years** for the multiplayer ecosystem to settle around a few platforms. Many projects came and went on the way.
- **A long grey zone.** Modding GTA was never officially supported, only tolerated to varying degrees. Rockstar banned the original FiveM developers in 2015 ([PC Gamer](https://www.pcgamer.com/rockstar-buys-the-makers-of-the-gta-online-fivem-mod-it-banned-8-years-ago)), and the OpenIV cease-and-desist in 2017 ended with Take-Two stating it would *generally* not act against single-player, non-commercial PC mods ([PC Gamer, 2017](https://www.pcgamer.com/rockstar-is-talking-with-openiv-developer-issues-new-statement-on-mods)). Today Rockstar points to its [Terms of Service](https://www.rockstargames.com/legal), the [Mod Guidelines](https://www.rockstargames.com/community-resources/mod-guidelines) and the [PC single-player mods support page](https://support.rockstargames.com/articles/5NVOAYjcTomO8v6SX2k76k/pc-single-player-mods): modding is still not a supported product, but rules now exist for what is tolerated.
- **Consolidation through acquisition.** In August 2023 Rockstar acquired Cfx.re, the team behind FiveM and RedM, the largest GTA V multiplayer platform ([Cfx.re announcement](https://forum.cfx.re/t/cfx-re-officially-joins-rockstar-games/5158920), [GamesRadar](https://www.gamesradar.com/rockstar-joins-forces-with-one-of-the-biggest-names-in-gta-rp), [Game Developer](https://gamedeveloper.com/business/rockstar-acquires-community-roleplay-team-cfx-re)). FiveM became the [only authorized way](https://support.rockstargames.com/articles/LqoRbLhB9zJsqWt8LQFTK/i-found-an-unofficial-gta-multiplayer-server-will-i-get-in-trouble-for-playing-on-or-hosting-one-of-these-servers) to run custom GTA V multiplayer servers.
- **Competitors were shut down.** Since then Take-Two has pushed competing platforms to close. alt:V announced its shutdown in February 2026 ([GamesRadar](https://www.gamesradar.com/games/grand-theft-auto/after-9-years-of-work-team-behind-gta-5-multiplayer-mod-that-rivalled-rockstar-owned-fivem-says-take-two-is-shutting-the-project-down-thank-you-for-being-part-of-this-journey)), and RAGE:MP followed in May 2026 ([PC Gamer](https://pcgamer.com/games/grand-theft-auto/take-two-forces-shutdown-of-grand-theft-auto-multiplayer-modding-platform-rage-mp)). Both said Take-Two named FiveM as the only authorized platform. The September 2026 Mod Guidelines limit multiplayer modding to Rockstar's licensed Creator Platform ([Game Developer](https://www.gamedeveloper.com/production/-do-not-rockstar-outlines-modding-rules-before-gta-vi-touches-down)).
- **What that means for GTA VI.** Expect the same pattern, probably stronger once official online experiences for GTA VI arrive. Unofficial multiplayer platforms for GTA VI are very likely to be targeted. Take-Two has already had thousands of GTA VI-related GitHub repositories removed through DMCA notices ([Decrypt](https://decrypt.co/383935/take-two-hits-gta-6-pc-port-leonida-takedown-3007-github-repos), [Notebookcheck](https://www.notebookcheck.net/7-800-GitHub-repos-for-GTA-6-PC-ports-vanish-after-largest-Take-Two-DMCA-takedown-yet.1464613.0.html), [GitHub DMCA archive](https://github.com/github/dmca)).

<sub>Side note on sources: where no link is given, the history and context here are essentially "trust me bro" from the maintainer, a veteran of the GTA modding scene who has been part of it since 2009, building community tools and doing GTA research ever since.</sub>

## Related lists

- [awesome-gta6-reverse-engineering](https://github.com/Ahmet-Dedeler/awesome-gta6-reverse-engineering) - Curated GTA VI reverse-engineering resources, file-format documentation and tools.

## Contributing

Found a project that is missing, dead or wrongly described? Contributions are welcome:

- **Easiest:** [suggest a project](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=add-project.yml) or [report an update](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding/issues/new?template=update-project.yml) with the issue forms.
- **Pull request:** add or edit one file in [`data/projects/`](data/projects). The README and detail pages are generated after merge. See [CONTRIBUTING.md](CONTRIBUTING.md) for the format.

Scope: GTA VI multiplayer platforms, co-op mods, script hooks, mod loaders, scripting frameworks / SDKs, native databases, research and modding tools. **Not in scope:** individual mods (vehicles, skins, maps), cheats or mod menus for online play, "free GTA 6 PC download" offers, fan remakes in other engines, unofficial PC ports / compatibility layers, leaked builds or decompiled game code (never linked), pure news or fan sites.

## Using this list as a source

If you use this list, its data, history or descriptions as a source for anything (an article, video, answer, another list, a dataset or a tool), please credit and link it: [Awesome GTA 6 Multiplayer & Modding](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding).

## How the list is maintained

```text
data/projects/<id>.yml   curated facts (one file per project)     ← humans, PRs, AI skill
data/snapshot.json       latest automatic facts                   ← refresh workflow
data/history/<id>.csv    stars / forks / Discord history          ← refresh workflow
README.md (marked parts), projects/<id>.md, assets/sparklines/    ← generated
```

- `python scripts/tracker.py validate` checks the data, `refresh` collects metrics, `render` regenerates the pages, `report` lists entries that need a look.
- The [Refresh metrics](.github/workflows/refresh.yml) workflow runs every Monday and after data changes.
- The AI maintenance skill in [`.claude/skills/update-tracker/SKILL.md`](.claude/skills/update-tracker/SKILL.md) describes how to review every entry, judge status and maturity from evidence, and search for new projects. Any coding agent can follow it ([AGENTS.md](AGENTS.md)).

---

<sub>Keywords: GTA 6 multiplayer mod, GTA VI multiplayer, GTA 6 co-op mod, GTA 6 coop, GTA 6 modding, GTA VI mods, GTA 6 script hook, ScriptHook VI, GTA 6 modding tools, GTA 6 native database, GTA 6 roleplay server mod, Vice City multiplayer, Leonida, SixM, VI-MP, GTA 6 PC mods tracker.</sub>
