# Discovery catalog

Reference for step 4 of the update sweep. Run every query family, note which ones found something new, and add productive new queries here at the end of the sweep (and move dead ones to "Low yield").

Scene context (as of 2026-12): GTA VI is console-only (PS5, Xbox Series). Almost every mod project targets the leaked Xbox Series build 1.0.2.1 running on PC through community compatibility layers, or jailbroken PS5 (01.002.001). Take-Two files DMCA takedowns against GitHub repos in waves, so repos vanish often. Many communities use **Fluxer** (fluxer.gg) instead of Discord. Names collide constantly (at least six "SixM" and four "VI:MP"/"VIMP" projects): identify projects by `owner/repo` or domain, never by name.

## 1. GitHub

Run with `--sort updated` and again with `--sort stars`, `--limit 100`, and focus on repos created or pushed since the last sweep (`gh search repos ... --updated ">=YYYY-MM-DD"`).

```sh
gh search repos "<q>" --sort updated --limit 100 --json fullName,description,createdAt,pushedAt,stargazersCount,forksCount,url
```

- **Core terms:** `gta6`, `gtavi`, `gta-vi`, `"gta vi"`, `"gta 6"`, `gta6 mod`, `gta6 modding`, `gta6 multiplayer`, `gta6 coop` (also `--sort stars`), `"gta vi co-op"`, `gta6 server`, `gta6 framework`, `gta vi multiplayer`, `gta vi roleplay`, `gta vi online mod`.
- **Hooks / frameworks:** `scripthook vi`, `scripthookvi`, `gta6 scripthook`, `"scripthook vi plugin"`, `gta6 hook`, `gta6 sdk`, `gta6 lua`, `gta6 mod loader`, `gta vi mod loader`, `"vise plugin"`, `"vicehook plugin"`, `"viper mod"`.
- **Research / tools:** `gta6 native`, `gta6 natives`, `gta vi natives`, `gta6 rpf`, `rpf9`, `rage 9`, `gta6 menu base`.
- **Multiplayer names:** `"alt:VI"`, `vicem`, `sixm`, `"sixm server"`, `fastermp`, `revivedmp`, `VI-MP`, `vimp`, `"vimp resource"`, `vicemp`, `vice-mp`, `"vice city multiplayer"`, `leonida`, `"leonida rp"`, `leonidamp`.
- **Topics:** `gh api "search/repositories?q=topic:<t>&sort=updated&per_page=100"` for `gta6`, `gtavi`, `gta-vi`, `gta-6`, `gta6-mod`, `gta6-mods`, `gta6-modding`, `gta6-multiplayer`, `gta6-pc`, `scripthook`, `vice-city`, `leonida`.
- **Code search** (low yield, 10 requests/min): `gh search code "vise_plugin"`, `"sixm resource"`, `"VI:MP"`.
- **Owner siblings:** for every tracked owner, `gh api "users/<owner>/repos?sort=updated&per_page=50"` — new SDKs, servers and docs repos appear here first.
- **Forks of tracked repos:** `gh api "repos/<owner>/<repo>/forks?sort=stargazers&per_page=100"` — finds take-overs of dead projects and derivatives.
- **Cross-reference list:** `gh api repos/Ahmet-Dedeler/awesome-gta6-reverse-engineering/readme -H "Accept: application/vnd.github.raw"` — updated almost daily, also records takedowns. Diff its github.com links against `data/projects/`.
- **Credits sections** in READMEs of tracked projects (e.g. VI:MP credits other multiplayer efforts).

## 2. Web

Use web search (extended mode for niche terms), then fetch the pages.

- `GTA 6 multiplayer mod platform <Month Year>`, `GTA 6 co-op mod <Month Year>`, `GTA 6 PS5 co-op mod jailbreak`, `GTA VI script hook ASI loader native invoker`, `GTA VI natives database nativedb RAGE 9`, `GTA 6 modding tools RPF9`.
- Names: `"LeonidaMP" OR "Leonida MP" OR "ViceMP" GTA 6`, `SixM FasterMP ReVIvedMP GTA VI multiplayer`, plus the name of every multiplayer project to catch renames and shutdown news.
- Press: PC Gamer, Kotaku, Dexerto, VideoCardz, Notebookcheck, 80.lv, Game Developer — search `site:<domain> GTA 6 mod multiplayer`.
- Catalog sites (read only, never download): `https://gta-hub.org/multiplayer` and `/projects/*` (announcements), `https://www.libertycity.net/files/gta-6`, `https://portwatchvi.com/mods` (versions and dates; JS-rendered, may need a browser), `https://allgta6mods.com/category/tools/`, gta6-mods.fr.
- Forums: `site:reddit.com GTA 6 multiplayer mod`, `site:gtaforums.com GTA VI modding`, `site:se7ensins.com GTA 6`.
- Context checks each sweep: Rockstar announcements about GTA VI PC, GTA VI Online, creator tools; Take-Two DMCA waves (`Take-Two DMCA GTA 6 GitHub`, github/dmca repository). Update the README disclaimer dates if the official situation changes.

## 3. Communities

- Grep project sites and READMEs for `discord.gg`, `discord.com/invite`, `fluxer.gg`, `t.me`, `x.com` links.
- Member counts are fetched by `tracker.py refresh` (Discord: `discord.com/api/v10/invites/<code>?with_counts=true`; Fluxer: `api.fluxer.app/v1/invites/<code>?with_counts=true`). Only store a project's **own permanent** invite.
- The Discord guild creation date (shown on detail pages) is a useful "created" hint, but servers are often renamed or repurposed: check before using it as `dates.created`.

## 4. Inclusion and exclusion

Add: multiplayer platforms, co-op mods, script hooks and mod loaders, scripting frameworks and SDKs (including server-side frameworks for a multiplayer platform), native databases and research data, modding and server tools. Add projects with real code, a working site, or a dated public announcement. Already-dead projects go in too (Graveyard).

Reject, and name the reason in the sweep summary:

- **Ports and leaked builds:** PC compatibility layers (VODKA, larp/LarpCity, VIctory, Darner, Foxhound, Leonida port, …), port launchers and their forks (including launchers or "mod hubs" that install port runtimes, e.g. Project Shades), ports that ship their own multiplayer layer (e.g. CYB VI), decompiled game code or scripts. Never link these, not even in notes.
- **Malware bait:** "GTA 6 PC download / free / apk / crack / repack / unlock", zip-only or installer-only repos, password-protected archives, fake launcher campaigns (e.g. "Cyberleek"), dozens of repos sharing one identical description.
- **Fake popularity:** > 50 stars with 0 forks on a repo younger than two weeks, owner names like `<name><digits>-ctrl/-png/-art/-sys`. Mention suspected fake stars as a red flag if the project is otherwise in scope.
- **Cheats:** mod menus marketed as cheats or for online advantage.
- **Individual mods:** gameplay mods, vehicles, characters, save editors, single trainers without a plugin API (the number of plugins per framework is still a useful health signal for that framework's entry).
- **Off-topic noise:** clip/stream tooling, AI-agent skills, fan sites, HUD recreations, fan games in other engines, unrelated `sixm*` hits (poker "six-max", SixMusic, …).
- **Placeholders:** README-only repos with no code and no dated announcement — note them; add once something real appears.
- **Re-uploads:** copies of another project without credit — note as a red flag on the original only if relevant, do not add separately.

## Low yield (skip unless the scene changes)

`gta6 netcode`, `onesync gta6`, `gtavi server`, `gta6 voice chat`, `vi online`, `gta6 rp`, `fivem gta6`, `ragemp gta6`, `altv gta6`.
