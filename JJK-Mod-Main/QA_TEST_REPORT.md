# Rim-Kaisen QA Test Report

## 2026-09-15 — deeper sorcery follow-up

Verified all six requested mechanics were already integrated. Fixed protection
breaches on absorbed hits, shortened suppression after confrontation victories,
rapid recast residual loss, stale trail ordering and development-panel overflow.
Release: 0 warnings/errors; 70 sorcery and 20 combat checks pass; 14/14 old-save
state assertions pass. Panel reviewed, runtime error journal empty, DLL deployed
and hashes verified. RimWorld stopped. [Evidence and limits](QA/SorceryDevelopment/Followup/REPORT.md).

## 2026-09-15 — expanded main-menu mod settings

Added 11 options (19 total), four scrollable sections, tooltips, conditional controls,
numeric bounds and reset-to-defaults. Release build: 0 warnings/errors. Live checks
confirmed main-menu access, all 19 nondefault values across a restart and reload,
all 19 values restored by native reset and saved by native Close, 11 numeric bounds,
and stable scrolling after conditional rows reappear. Fixed a Listing_Standard
column-wrap bug and a stale static settings reference found during these checks.
Final runtime error journal empty; original settings restored; RimWorld stopped.
Installed DLL and keyed XML hashes match the tested workspace. Nondefault combat
balance was not playtested. [Details and screenshots](QA/Settings/REPORT.md).

## 2026-09-15 — Mahoraga phenomenon adaptation

Lore-first adaptation now separates cursed phenomena from conventional weapons.
Full regeneration on every spin and first-spin death protection against basic
physical damage are retained. Complex techniques remain lethal until fully adapted.
Release build is clean. Verification: 85 Mahoraga checks (50 catalog +35 behavior),
47 legacy, 20 combat and 48 technique-expansion checks pass; nine actual save/load
checks and an old-format migration fixture also pass. The wheel details panel was
visually reviewed. Final runtime log has no errors; RimWorld termination verified.
See [implementation and evidence](QA/Mahoraga/IMPLEMENTATION.md). Balance is unmeasured.

## 2026-09-15 — performance fixes deployed

Cached domain rendering and boss discovery, indexed star movement targets, reduced
blast/snapshot work, and fixed the Grade 4 melee fallback and combat QA arena setup.
Release build: **0 warnings/errors**. **132 distinct runtime checks passed**;
actual native save/load and all six combat scenarios completed. Final error query
empty. Measured domain Update 94% cheaper, boss Update 98%, star movement 53%,
empty blast queue 96%; final colony sample about 359 TPS at 3×. Damage pulses and
barrier destruction still produce occasional spikes. Settings restored, tested
DLL/XML deployed and hash-verified, RimWorld stopped and verified.
See [fixes report](QA/Performance/Fixes/REPORT.md) for evidence and limitations.

## 2026-09-15 — live Dubs performance profiling

Colony, domain/puppet and six native combat scenarios sustained approximately
359–360 TPS at 3× speed. No sustained slowdown was observed in these fixtures.
Measured domain pulse/collapse spikes and avoidable overlay work; also recorded
one Grade 4 curse melee error and a QA arena-placement failure. No gameplay code
was changed. Original settings restored; RimWorld stopped and verified.
See [performance report](QA/Performance/REPORT.md) for timings, source locations,
raw evidence, recommended optimizations, and measurement limits.

## 2026-09-14 — campaign and presentation expansion

Implemented and deployed multi-stage school operations, additional Culling rules
and rival reactions, sealing operations, persistent mission/sorcerer records, and
technique presentation improvements. Release build: **0 warnings, 0 errors**.
Final runtime suites: **216 passed, 0 failed** (83 new, 50 expedition, 47 Culling,
36 presentation). Actual sealing ritual save/load, captured-pawn persistence,
live targeting-command behavior, and visual screenshots were also verified.
See [full report](QA/CampaignPresentation/REPORT.md) and
[final game log](QA/CampaignPresentation/Player-final.log). Long campaign balance
and exhaustive mod combinations remain unmeasured. RimWorld was shut down through
GABS and termination verified.

# SESSION 17 — 2026-09-14: colony life and world content

Implemented and deployed all eight colony/world additions. Release build:
**0 warnings, 0 errors**. Final in-game checks: **87 colony-life checks and 50 existing
expedition checks passed**, with zero failures. Actual lessons and seal maintenance
completed through pawn jobs; investigation, offering delivery, walking/carrying
evacuation, a ritual resumed across saving/loading, and stored rival identity were
also verified. See [full report](QA/ColonyLife/REPORT.md) and
[evidence](QA/ColonyLife/evidence.json) for scope, fixes and balance limits.
RimWorld was stopped through GABS and its termination verified.

# SESSION 16 — 2026-09-14: campaign balance screening

Full methods, findings, changes, evidence and limits:
[`QA/CampaignBalance/REPORT.md`](QA/CampaignBalance/REPORT.md).

- Fixed unlimited cast progression, friendly-kill mastery farming, excessive CE
  refill time, communication/Absolute shell values and sash construction costs.
  Dossier displays the saved 40-cast practice allowance and reset time.
- **512 passed, 0 failed** on final build: 491 existing checks across 12 suites,
  20 targeted balance checks and one actual native save/reload allowance check.
- Runtime export: 126 abilities at three grades, 62 items, 31 recipes, 13 marked
  spirit kinds, 16 shikigami, 14 domains and 24 reserve/grade pairs.
- Two four-native-day cohorts, god mode off. Exposed Six Eyes utility-XP grinding;
  both runs had survival/mental-break confounds, including a fire spree. Do not
  use their survival counts as a controlled before/after balance result.
- Six staged native fights: early 2 wins, middle 2 wins, late 2 losses to Jogo and
  escorts. Late teams lacked domain counters and advanced gear/moves; only two
  samples per phase. This is not a campaign win-rate estimate.
- Final source: 114 C# files; all 78 definition/keyed XMLs parse. Build 0 warnings,
  0 errors. Final DLL SHA256:
  `81313789A20D3F62517CA9C518F726C197B9DF6DABC0E437A9E50627A7984A74`.
- All final suites and fights in `QA/CampaignBalance/Final-Player.log`; no final
  runtime/configuration errors. Earlier fixture-only vanilla LongSword casing
  typo corrected and retested, with failed-run evidence retained separately.
- Native dossier UI and exhausted allowance after reload visually verified.
  Logs, CSVs and screenshots preserved; explicit deployment manifest backed up
  and hash-verified the installed textured copy without replacing its artwork.
- Remaining: equipped late-game comparisons, a full quadrum of natural threats,
  actual trading/production, 45-day core maturation and long-term ideology/ritual
  economics. This pass does not establish whole-campaign balance.
- **RimWorld shut down; GABS verified PID 40992 was gone.**

# SESSION 15 — 2026-09-14: optional Jujutsu ideologies

- Added six philosophy memes/presets, six required philosophy precepts, six native
  festival variants, charity indifference, five history events and native mood/social
  thoughts. **46 optional definitions**, 111 C# files, 69 definition XMLs total.
- Release build: **0 warnings, 0 errors**. Tested/deployed assembly SHA256:
  `7F9AB04DB016A183AC3E6966CE1886F3FFE6DBB1176B146C112FB6D99930E72D`.
- Final GABS integration suite: **61 passed, 0 failed**. Covers all six native preset
  generations; required precepts and rituals; no competing JJK memes; conversion with
  no gene grants; native capped memories; ordinary-person/sorcerer classification;
  protective/supremacist colony thoughts; social prejudice; junior/senior clan leaders;
  real hostile curse death; actual failed/successful mentored training; actual research
  completion and duplicate-completion rejection; strong standing kills vs downed kills;
  physical heavenly restriction treated differently by strength and sorcerer membership.
- UI: opened the actual vanilla preset page and scrolled to **Jujutsu paths**. All six
  choices visible with existing vanilla icons. Inspected the Guardian ideology detail
  UI, including required precepts and the Vigil for the living native gathering.
- Save/load: created six disposable follower pawns, one per path, saved as
  `JJK-Ideology-QA`, reloaded through GABS, selected the Guardian follower and opened
  Ideoligions. All six saved paths remained visible; existing Unified Commune and other
  colony/faction beliefs remained present. No automatic conversions in production code.
- Bugs caught and fixed: selectionWeight=0 silently prevented generating required custom
  precepts; changed to positive weights plus requiredMemes. Missing vanilla Charity_None
  avoided with a gated no-obligation precept. Research_Fast accurately described as +25%.
  Presets default to a secular structure. Narrative grammar uses short in-universe clauses
  and single-use rules, avoiding repeated external character explanations. Synthetic test
  cleanup recalculates faction ideology membership before removing temporary ideologies.
- Final runtime log has no Config error, XML error, missing-reference or exception lines.
  Evidence: `QA/Ideology/Presets.png`, `Guardian.png`, `First-pass-Player.log`,
  `Final-Player.log`. The first-pass log records the initial failures, not release state.
- Limits: no long campaign balance pass; no complete multi-pawn festival played through;
  no separate runtime with Ideology disabled (optional-DLC guards and MayRequire audited).
  Standard leader/moral-guide roles and native festival mechanics are reused; no bespoke
  ritual powers or ideology-driven NPC faction assignments in this release.
- RimWorld shut down through GABS after preserving evidence; termination verified.

# SESSION 14 — 2026-09-14: ten new techniques and two domains

- Delivered Construction, Sky Manipulation, Solo Forbidden Area, Contractual
  Re-Creation, Inverse, Love Rendezvous, Antigravity System, Pachinko, Copy and
  Technique Extinguishment: **10 innate genes/trees, 27 moves and 2 domains**.
  Added weighted rarity; overall sorcerer/technique roll rates unchanged. Copy,
  Angel and Pachinko are additionally in the high-grade flagship pool. No new
  guaranteed innate-gene acquisition items. Rika uses existing spirit artwork.
- Final Release build: **0 warnings, 0 errors**. 109 C# files, 68 definition XMLs,
  nine English key files. Tested/deployed assembly SHA256:
  `BBFA28ABA675DD04F84DD262EF52B3C4E8F56EC0687178AF6B666A78108E7118`.
- Final GABS run: **48 technique +63 expansion +20 combat +24 progression
  +47 study/encounter =202 passed, 0 failed**. New checks cover persistent material
  production, shared limits, ammo consumption, armor, delayed sphere state, actual
  projectile redirection/grounding, upkeep, ritual strength/interruption, receipt
  consumption/rest, real Inverse damage, star approach/pull/release, RCT requirement,
  Antigravity immunity, seals, both new domains, barrier breaking, real consumed limbs,
  temporary ability grants, donor regrowth, three-use exhaustion, queued-cast rejection,
  retained cooldowns, Rika bonding/dismissal, win/failure burnout and downed jackpot healing.
- Def-loading fixes found during initial launch: TMF AI worker must be type-name
  text rather than an instantiated Class element; added required hediff descriptions;
  replaced an unavailable steel texture with an existing bullet graphic.
- Runtime fixes: explicit Copy learning/removal avoids TMF's same-frame auto-gain
  throttle. Preserve cooldowns through switching; block borrowed domains and casts
  after the loan ends. Damage reversal moved to Thing.TakeDamage, before damage
  handling. Zero-tick burnout now adds no hediff. Gambling pre-roll occurs at Open,
  before the first tick/save. Jackpot recovery remains active while downed.
- Test setup fixes: synthetic-pawn setup clears random JJK genes and resets only
  that test pawn's TMF refresh throttle. A projectile initially entered the adjacent
  Sky Guard before Gravity; the gravity case now isolates its field. An older Dagon
  hit assertion intermittently failed; its fixture now removes random apparel and
  recognizes destroyed body parts as well as retained injury hediffs. Failure-only
  hit-area diagnostics remain. No boss damage or targeting logic was changed.
- Saved `JJK-Technique-Expansion-QA` with Rika, usable borrowed Cursed Speech, donor
  limb reference, three remaining uses, Kirara mark, a pending sphere and a forced
  second-spin QA outcome. Reload verification passed, including on the final DLL.
  Actual borrowed combat gizmos remained available after reload.
- Native player flow: activated **Rika: stored techniques**, advanced the cast job,
  inspected the real modal, clicked **Borrow Cursed speech**, then dismissed Rika
  through its ability. All four borrowed speech gizmos disappeared, while Copy's
  controls remained. Reviewed `QA/TechniqueExpansion/Copy-window.png` and `Playtest.png`.
- Advanced 410 real game ticks after final reload, then saved
  `JJK-Technique-Jackpot-Final-QA`. Save XML retained the same Rika/borrowed gene and
  recorded `gambleSpin=2`, `gambleWin=2`, `jackpotUntil=16890`. The preselected outcome
  survived reload and awarded the intended jackpot, with no duplicate manifestation.
- Final startup/runtime scan found no configuration, XML, missing-texture or exception
  errors. Evidence: `QA/TechniqueExpansion/Final-Player.log`; the earlier successful
  UI/regression pass is preserved as `First-pass-Player.log`.
  **RimWorld stopped through GABS; process 41100 termination verified.**
- Limits: targeted runtime and UI/save-load testing, not a multi-season balance run.
  Every possible copied-technique combination, trade frequency/economic tuning,
  advanced enemy tactics and complex multi-caster star layouts are not exhaustively
  tested. Infinite pressure, pachinko probabilities and Rika's daily/three-use limits
  are explicit gameplay adaptations. Rika/technique icons reuse existing art.

# SESSION 13 — 2026-09-14: manuals, promotion trials and curse encounters

- Added rare grade/mastery manuals with saved use limits, a real study job and shared
  three-day cooldown. No new innate genes or rerolls. Tier-three school rewards now
  contain manuals/tools instead of predictable specific-gene remnants; boss drops unchanged.
- Added candidate-specific promotion trials to headquarters, with distinct-enemy
  participation, candidate-only XP, equipment/reputation, pass limits and attempt cooldowns.
- Added warned ambushes, escort-sensitive stalkers, and destructible miasma sources.
  Saved formation/expiry times and manifested flag prevent hazard duplication on reload.
- Release build: **0 warnings, 0 errors**. Runtime checks through GABS:
  **47 study/encounter +63 expansion +24 progression +20 combat =154 passed, 0 failed.**
  65 definition XML files and all eight English key files parse. 103 C# sources.
  Tested assembly SHA256: `B2BBCB21DB28D8A1175551DAD79887C0E87A45C5021388658A49A99BCBEA1448`.
  Covers real damage participation, duplicate claims, exactly one weapon at tier one,
  failed/downed candidates, manual limits/cancellation, stalking attack/retreat/capture,
  miasma radius/line of sight/immunities, destruction and ambush spawning/cooldowns.
- Initial test found that `Job.GetCachedDriver` loses the chosen technique when the
  engine creates its real driver. Fixed by saving selection on the reserved book and
  transferring it in `Notify_Starting`; the real driver's tree is independently scribed.
  Also fixed a QA-only attempt to forbid a non-forbiddable nexus. Final restart is clean.
- Actual player flow: right-clicked mastery manual at (142,175), selected **Cursed
  speech +250**, advanced 600 ticks and saved `JJK-Manual-MidStudy-QA`. Reload preserved
  `JJK_StudyManual` and its Cursed Speech tree with zero early XP/use. After another
  1,250 ticks it completed: **250 mastery XP, one use, cooldown tick 183261**. Saved
  `JJK-Manual-Completed-QA`; subsequent reloads retained those values without duplication.
- Actual HQ UI: opened Promotion trials, reviewed rewards/rules, selected Manual Reader QA,
  confirmed and generated a five-curse trial. Saved candidate reference, required count=2,
  reward and threat references verified in `JJK-Trial-Miasma-Active-QA` save XML.
- Pending miasma was saved/reloaded before formation, then appeared after 610 ticks.
  Active source **JJK_CursedNexus106010** retained its identity on another reload; the
  save contains `manifested=True`, next pulse and lifetime. Live screenshots reviewed:
  `QA/2026-09-14-promotion-trials.png`, `QA/2026-09-14-miasma-warning.png`, and
  `QA/2026-09-14-miasma-active.png`.
- Applied 300 damage to the nexus, saved `JJK-Miasma-Destroyed-QA`, reloaded and
  advanced 240 ticks: encounter/source remained absent. GABS's expected missing-target
  response when querying the destroyed ID confirms removal; it is not a mod exception.
- Final log: `QA/2026-09-14-study-encounters.log`; no mod runtime, configuration or
  missing-texture errors found. **RimWorld stopped through GABS and termination verified.**
- Scope: deterministic runtime checks and focused UI/save-load playtests. Multi-season
  incident/drop frequency, high-grade trial difficulty, and long stalking paths through
  complex bases still need ordinary campaign balancing. Earlier unrelated suites were
  not all rerun; the relevant 154 checks above passed on the deployed assembly.

# SESSION 12 — 2026-09-14: vanilla animal cursed-corpse graphics

- Replaced generated animal sprites with actual adult vanilla PawnKindDef graphics.
  Panda/Gorilla use Odyssey species; safe core fallbacks without Odyssey. Sister uses
  rhinoceros. Mechanical puppet artwork unchanged.
- Ordinary doll has a saved cosmetic Animal appearance selector: grizzly/polar bear,
  red/arctic/fennec fox and installed panda. Stats/charge/injuries remain unchanged.
- Build 0 warnings/0 errors. **36 presentation +33 advanced puppet +22 companion
  =91 passed, 0 failed**. Checks load real species textures, exercise form overrides,
  reject invalid choices and preserve charge.
- Live UI: selected ordinary doll `JJK_CursedCorpseDoll97018`, opened Animal appearance,
  clicked Red fox, saved and reloaded `JJK-Vanilla-Animal-Corpses-QA`. Saved XML contains
  `<shellAnimal>Fox_Red</shellAnimal>`. Visually verified vanilla fox and panda after
  reload in `QA/2026-09-14-vanilla-animal-corpses.png`.
- Final log `QA/2026-09-14-vanilla-animal-corpses.log`: no runtime, config or missing
  texture errors observed. **RimWorld stopped through GABS; stopped status verified.**
- Odyssey-disabled fallback selected through definition lookup, not a separate live
  run with that DLC disabled. Generated animal image files are retained only as unused
  provenance; future work must follow the user's vanilla-species art preference.

# SESSION 11 — 2026-09-14: combat presentation

## Delivered

- Thirteen original synthesized sound cues for technique families, domain transitions,
  boss patterns and puppet attacks. Eight-tick per-cue map throttle, three simultaneous
  voices per SoundDef, fog/current-map guards and saved sound preference. Boogie Woogie
  remains effect-free. Audio synthesis script and asset provenance checked in.
- Hatched pending-blast danger envelope/countdown/friendly-fire notice; named boss
  wind-up timers and recovery openings. Mahito's displayed reach matches melee logic.
- Actual flood-filled domain outlines for closed/open domains, sealed/open labels and
  Simple Domain integrity. Saved overlay setting, no flashing; labels omitted at farthest zoom.
- Five transparent single-view puppet sprites: doll, Mechamaru, Panda, Absolute and
  communication puppet. Panda's form-rendering override updated as well as its XML.

## Verification

- Release build: **0 warnings, 0 errors**. **63 Def XMLs**, all English key files parse;
  **98 C# files**. Source/deployed/tested DLL SHA256:
  `1717211B075031D171C18873B8ABB8CD17333D1DE21BCC9269553CF8215E4C0F`.
- Final GABS checks: **28 presentation +20 combat +63 expansion +40 basic puppet
  +33 advanced puppet +22 companion =206 passed, 0 failed**. Relevant subset of prior
  suites; expedition/Culling/progression suites were not rerun for these presentation changes.
- All 13 SoundDefs resolved actual clips. All 13 playback requests accepted after the
  throttle interval. Two same-tick duplicates were correctly suppressed in the first
  playback attempt (Warning/Healing had already played during setup).
- All five sprites load as Graphic_Single; inspected alpha (transparent + opaque pixels)
  and visibly verified real pawn rendering. Found/fixed stale Absolute texture reference
  and Panda's old bear override during this process. No runtime errors in final log.
- Real Jogo `Begin(target)`: 2.0s hatched Eruption warning; after 120 ticks the attack
  hit and a green 2.0s OPENING marker replaced the danger footprint. Screenshots reviewed:
  `QA/2026-09-14-boss-warning.png`, `QA/2026-09-14-boss-recovery.png`.
- Real Blood and Bond domain shows sealed boundary/label:
  `QA/2026-09-14-closed-domain.png`. Simple Domain and all five base puppet sprites:
  `QA/2026-09-14-presentation-clean.png` (clean fixture, not regression debris).
- Saved/reloaded presentation fixture kept the same blast trigger (2045), radius 4.5,
  running countdown, Simple Domain integrity 48 and all five graphics. Advancing beyond
  the fuse detonated the blast and cleared pending count to zero. `JJK-Presentation-Final-QA`
  was saved before detonation for repeatable inspection. QA uses a ten-second fuse for
  screenshots; the normal Collapse ability still uses its existing four-second fuse.
- Evidence: `QA/2026-09-14-presentation-player.log`,
  `QA/2026-09-14-presentation-evidence.json`. Corrected a QA-only humanlike graphic report
  error before the final run. Earlier screenshots/logs are intermediate evidence.
- Deployed with package validation, backups and hashes; preserved installed artwork.
  Only stale descriptive placeholder wording changed after the last runtime test.
  **RimWorld shut down through GABS and status verified stopped.**

## Limits

- Audio loading/playback verified; subjective listening and mix balance still need review.
  Cues are synthesized effects, not show dialogue. Scripted ordinary boss projectiles
  and individual projectile impacts still use their existing audio behavior.
- Sprites are single-view; Gorilla/Sister forms, directional sheets and shell/item
  icons remain future artwork. Large groups may produce overlapping text labels.
- Explosion hatching marks the potential radius; vanilla obstacles still affect damage.
- Does not change AI dodging, damage, targeting or durations. Custom abilities which
  reject after calling TMF's base Start can emit a cast cue without applying their effect.

# SESSION 10 — 2026-09-14: deeper independent companions

## Delivered

- Mature Panda-type constructs gain a named identity, preferred friend, persistent trust,
  temperament, grief, social comfort and colonist mourning. The friend is independent of
  the creator/control link. New bonds preserve cooldowns and unresolved grief.
- Companion/Hauler/Rescuer/Guard routines; real vanilla storage hauling and bed rescue;
  self-repair uses one actual repair kit. Existing bodies, injuries, forms, maturation,
  charge and permanent core loss remain authoritative. Manual holds/standby take priority.
- Independent companion gizmo/panel, role selection, rename and preferred-friend controls.
  Explicitly described gameplay adaptations; no conversion into humanlike colonists.

## Verification

- Release **0 warnings /0 errors**, **62** Def XMLs parse, **96** C# source files.
  Tested/source/deployed DLL SHA256:
  `2D6317F3CA0FF763F8D8022B45068A9400719C9B7293E7D2945BDA80055B0BAF`.
- GABS gameplay checks: **22 companion +33 advanced puppet +40 basic puppet +63 expansion
  +20 combat +24 progression +50 expedition +47 Culling =299 passed, 0 failed**.
- New checks cover maturity gates, preserved creator identity/bond, independence after
  controller removal, social benefits and cooldown, trust cap, nonstacking trusted memory,
  standby/manual hold, role switch, core-loss grief and single-application handling,
  comfort priority/recovery, friend death, replacement friendship and one mourning memory.
- Live fixture (no jobs manually assigned):
  - `JJK_PandaConstruct97025` selected HaulToCell and moved **Steel97026, count 13**, from
    (146,175) into the critical stockpile at (140,181).
  - `JJK_PandaConstruct97031` rescued **Human97027** from (141,172) to medical
    **Bed97030** at (141,168); patient was lying in that bed afterward.
  - `JJK_PandaConstruct97032` selected JJK_CompanionSelfRepair, healed its 10-severity
    Crack injury and consumed **JJK_PuppetRepairKit97033**. Exact kit absent from save;
    construct no longer damaged.
  - `JJK_PandaConstruct97024` selected JJK_CompanionVisit and completed a visit to
    **Human97021**, increasing trust **20 ->26**. Follow behavior continued afterward.
- `JJK-Independent-Companions-QA` reloaded with the same constructs, friends, temperaments,
  trust, roles and completed job outcomes. Opened actual Independent companion gizmo,
  clicked Guard, and saved that role in `JJK-Independent-Companions-UI-QA`.
- UI screenshot visually reviewed: `QA/2026-09-14-companion-ui.png`; panel is readable
  and scrolls through the friend list. Final wording changes describe Guard as watch/repair.
- Log/evidence: `QA/2026-09-14-companions-player.log`,
  `QA/2026-09-14-companions-persistence.json`. No runtime exceptions, missing references,
  configuration or texture errors observed. Latest changes after testing were descriptive
  XML/header text only, parsed and deployed while the game was stopped.
- **RimWorld shut down through GABS, stopped state verified.** Installed artwork preserved.

## Limits

QA matures constructs directly, rather than waiting 45 days. This verifies behavior and
persistence, not multi-season balance. Companions use custom emotions and selected work
routines; they do not have a full humanlike Work tab, social-interaction history or vanilla
mental-break simulation. No new art or additional companion species were added.

# SESSION 9 — 2026-09-14: Culling Game endgame

## Delivered

- Kogane campaign interface in Jujutsu headquarters and on enrolled colonists/world sites.
  Day-60 / Special-grade eligibility; automatic Kenjaku invitation, manual start with any
  storyteller, one campaign per save. Requires an existing hostile Curse Users faction.
- Three persistent caravan sites with four waves of five authored sorcerers each. Break
  each anchor through a 600-tick adjacent job, then clear the final site's three waves.
- Individual scores, guarded 100-point rule purchases, point transfers, free-passage rule,
  retreat score forfeiture and capped pressure, 19-day nonlethal technique seal/recovery.
- Three home-map campaign attacks, five days apart, scaled by attack stage and retreats.
  Reinforcements are unregistered; they cannot supply Culling points.
- Final ritual victory, return-home gate, one chosen Special participant's Calamity unlock,
  permanent abandonment, and cleanup that respects player-occupied maps.
- UI explicitly explains the adaptations from canon's confinement and lethal technique
  removal. This does not portray an accomplished canon merger or generate a named Kenjaku.

## Verification

- Release **0 warnings /0 errors**; **61** definition XMLs parsed. Final installed/source
  DLL SHA256: `93D636B075A39A22C4AAC91AEFA090D644C6EB240E39713509756E2A650DAD4B`.
- Gameplay regression run: **47 Culling +50 expeditions +33 advanced puppets +40 basic
  puppets +63 expansion +20 combat +24 progression =277 passed, 0 failed**.
  Evidence: `QA/2026-09-14-culling-regressions.log`. These checks preceded the final
  picker-only UI revision; the final revision received the live checks described below.
- New checks use engine Site generation and caravan arrival for all four maps, real
  Pawn.Kill hooks, exact scoring, environmental/duplicate/unregistered death guards,
  purchase/transfer validation and conservation, timer/penalty recovery, finite waves,
  anchor/finale gates, home return, one-time Calamity reward, abandonment and safe cleanup.
- Fixed two issues found by the tests: a QA-only assumption that all maps have a large
  empty clearing; and postmortem hostility suppressing valid kill credit. Kill hostility
  is now captured before death, with the actual-death and duplicate checks afterward.
- **Live travel:** `Culling Adept QA` (`Human129969`) traveled by normal caravan path to
  site 151, tile 111123. Fast Caravans shortened travel and was switched back off. Arrival
  generated Map_12, five defenders, and anchor `JJK_CullingAnchor153733` at (100,100).
- **Onsite reload:** `JJK-Culling-Onsite-QA` preserved the same site, anchor, five rivals
  and player enrollment. New waves did not regenerate on loading.
- **Actual rule UI:** dev clearing used the real death hook for all 20 defenders, yielding
  exactly 100 points. A hover-dependent FloatMenu did not stay open via GABS injection;
  replaced it with `Window_CullingChoice`. Clicked Add Free Passage, then the payer.
  Kogane displayed Free Passage enabled and the participant at **0 points**.
- **Actual anchor job:** selected the pawn, undrafted, right-clicked the anchor, selected
  Disrupt barrier anchor, and advanced 3,000 ticks for travel plus the job. Anchor 151
  became disrupted and the campaign anchor count became 1. No remote completion helper
  was used for this live job.
- **Rule/anchor reload:** `JJK-Culling-Anchor-QA` retained `freePassage=True`, one broken
  anchor, wave 4/4, no remaining defenders, zero points, and the original inactivity tick.
- **Escalation/cap:** made four *separate* copies of that QA save, set the next attack due
  immediately, and set previous attack counts to 0/1/2/3 with maximum retreat pressure.
  After 120 real ticks each, home-map rival counts were **4/5/6/0**, and attack counters
  **1/2/3/3**. The ledger remained at 21 entries in all four cases. Production timing was
  unchanged. Evidence: `QA/2026-09-14-culling-escalation.json` and the corresponding
  `JJK-Culling-Escalation-{0..3}-Result-QA` saves.
- Final runtime log: no configuration, missing-texture, unresolved-reference or runtime
  exception errors (`QA/2026-09-14-culling-live.log`). Normal Mono fallback-library noise
  is unrelated to the mod.
- Kogane screenshot visually reviewed: `QA/2026-09-14-culling-kogane.png`. Text, score,
  rule states and buttons are readable. Source/deployment hashes match; artwork preserved.
- **RimWorld shut down through GABS; stopped state verified.**

## Limits

Wave kills were dev-assisted to exercise progression; this is not a combat-balance or
fifteen-day survival benchmark. Eligibility's day gate was bypassed only in QA setup.
Anchors reuse vanilla artwork. Sites implement barrier rules rather than physical border
walls. The final ritual is a deliberate Rim-Kaisen adaptation. Normal storyteller raids
continue separately from the campaign's three capped attacks.

# SESSION 8 — 2026-09-14: world-map exorcism missions

## Delivered

- Three expedition offers in Jujutsu headquarters: haunted-settlement exorcism, sorcerer
  rescue and sealed-object recovery. Sites spawn 2–8 tiles from the commissioning home.
- Vanilla Site/caravan integration, generated ruined dwellings and graded curse defenders.
  Twenty-day limit includes return/claim; retreat preserves the generated encounter.
- Protected rescue refuge, release/recruit action and live-survivor return requirement.
- Unique nontradeable objective item; return the specific object in caravan inventory and
  hand it over on claim. Return at least one actual expedition colonist for every mission.
- Existing school tiers, rewards, reputation and cooldowns reused; local contracts preserved.

## Verification

- Release **0 warnings /0 errors**, **60** definition XMLs parsed. Deployed DLL hash matches
  source: `CF7F22D9EF43748D43AF9810A382E200C6AA18C65C8BA792A7A1528CC9BF39D3`.
- Final GABS checks: **50 expeditions +33 advanced puppets +40 basic puppets +63 expansion
  +20 combat +24 progression =230 passed, 0 failed**. Final runtime log contains no mod
  configuration, texture, reference-resolution or runtime exception errors.
- Expedition checks generate each mission map with the engine and enter via vanilla arrival
  actions. Cover unvisited state, one-school limit, valid outbound/return paths, party tracking,
  one-shot generation, retreat persistence, guarded rescue release, inventory transport,
  home-return gates, reward/reputation accounting, duplicate claims, handover and expiry.
- **Live travel:** the courier caravan resumed from `JJK-Expedition-Enroute-QA` and traveled
  from tile 17019 to 88850. Arrival generated Map_4 with three curses and objective
  `JJK_SealedMissionObject68574`. Used vanilla Fast Caravans to shorten both journeys;
  restored it off after each. The step tool yielded when normal arrival queued map generation.
- **Onsite reload:** `JJK-Expedition-Onsite-QA` retained site 126, Map_4, three threats,
  the same objective Thing and participant Human53649. No duplicate encounter generation.
- **Return reload:** dev setup neutralized defenders and loaded the actual object, then
  started the normal homeward path. `JJK-Expedition-Returning-QA` retained the cleared flag,
  participant, moving caravan and object in Pawn_InventoryTracker. The caravan traveled
  home, and the mission became Ready. The dev setup is not a combat-balance benchmark.
- **Actual claim UI:** clicked headquarters' Claim payment. State changed to Completed;
  the objective was removed from inventory. Courier remained the same pawn at home.
  After normal ticks, site 126 was absent from `JJK-Expedition-Completed-QA`.
- Headquarters screenshot reviewed for readable labels/layout:
  `QA/2026-09-14-expedition-ready.png`. Full evidence log:
  `QA/2026-09-14-expeditions-player.log`.
- RimWorld shut down through GABS after testing; stopped state verified.

## Fixes and limits

- Corrected the component-item graphic class and refuge's vanilla texture path.
- Corrected QA cleanup timing: removing a newly generated map before its deferred graphics
  initialization raised MapDrawer errors. Cleanup now runs after the long event completes.
  All three mission checks were rerun successfully on the corrected helper.
- The 50-check suite uses accelerated setup/combat resolution, generated test pawns and real
  engine caravan entry. The separate live path check also accelerates travel. A full
  20-day campaign, extreme-terrain balance and other-mod compatibility matrix were not tested.
- Missions are managed in headquarters, not the vanilla Quest tab. No persistent completed
  history, custom art, or new canon techniques are claimed by this feature.

# SESSION 7 — 2026-09-13: remaining cursed corpse / Mechamaru features

## Delivered

- Independent three-core companions, saved 45-day maturation, three forms, core damage/loss,
  automatic fallback and Gorilla's armor-ignoring Drumming Beat.
- Real-pilot Mode: Absolute cockpit, continued pilot needs/health ticks, emergency ejection,
  2,400 stored energy, One-year charge, Miracle Cannon and five-bolt Pigeon Viola.
- Four physical Simple Domain cartridges, actual sure-hit ward and melee injection.
- Communication relays, recorded posthumous message, contact warnings, separate ownership cap.
- School/curse-user operators with two supplied escorts, saved provisioning and retreat cleanup.
- New research and materials-bench recipes. Runtime deployed with existing artwork preserved.

## Measured verification

- Final Release build: **0 warnings, 0 errors**.
- Final GABS run: **33 advanced +40 basic puppet +63 expansion +20 combat +24 progression
  =180 passed, 0 failed**. Final game log has no mod loading errors or runtime exceptions.
- The new checks exercise core availability/destruction, persistent injuries, mature slot
  exemption, form cost/cooldown, cockpit holder traversal, real pilot boarding, capacity limits,
  deposit accounting, all giant attack costs, five projectile creation, actual domain shield
  predicate, ejection on death, relay scanning, NPC provisioning and retreat cleanup.
- **Normal UI jobs:** selected the pilot and used real right-click options. Boarding worked;
  cartridge hauling increased 3 ->4 tubes and consumed the item; a 500-tick deposit job increased
  reservoir 600 ->650. An earlier 300-tick attempt was interrupted before completion; this
  was not counted as a completed transfer. Exit and reboarding retained Human43736.
- **Real Pigeon cast:** used the actual targeting gizmo at a curse with a movement order.
  Reservoir fell 1,200 ->600; all five bolts resolved within 90 ticks and the target was gone.
  This confirms live flight/termination, not a quantitative tracking accuracy benchmark.
- **Held pilot:** after 690 ticks, food fell 0.8 ->0.7039998 while the pilot remained in the
  cockpit. Normal pawn ticking continues; no health/needs tick exception was logged.
- **Three cores:** standby mature Gorilla charge rose 50 ->54 over the live 690-tick interval.
  Normal Sister-core gizmo changed the inspect status and spent five charge (66 ->61).
- **Relay:** after the test creator died, the powered relay's saved delivered flag became true;
  charge continued to fall. The flag stayed true across reload and further ticks.
- **Save/load:** `JJK-Advanced-Puppets-QA` preserved pilot Human43736, reservoir 720, three
  cartridges, Gorilla form, maturation deadline 0 and message text. A second save,
  `JJK-Advanced-Puppets-Final-QA`, preserved the occupied cockpit with reservoir 600, four
  cartridges and the delivered-message flag. Normal exit after reload restored the same pilot.
- Final image reviewed: `QA/2026-09-13-advanced-puppets.png`. Full current game log:
  `QA/2026-09-13-advanced-puppet-player.log`. Structured suite outputs:
  `QA/2026-09-13-advanced-puppet-checks.json`.

## Fixes found during testing

- New test helper requested radius 85 beyond RimWorld's radial table maximum; reduced to 75.
- Existing combat/expansion/progression helpers could spawn inside mountain terrain on this
  map. One combat fixture stopped at 17 checks; region warnings were emitted by the others.
  Changed these fixtures to find verified clear ground, then reran all suites cleanly.
- Added normal container ticking so the cockpit cannot freeze hunger or injuries.
- Rebinding a communication relay now enforces the manipulation gene and separate cap too.

## Scope limits

- Art is vanilla silhouettes, including bear/megasloth/rhino for the three forms. Sister's
  defensive combat role, maturation time and stored-energy costs are explicit adaptations.
- Three-core companions are commandable constructs; full colonist work/social AI is not added.
- No national-range remote control, world-map surveillance or special Heavenly Restriction.
- Core loss, domain ward and NPC provisioning use dev checks against real engine objects;
  a full campaign raid, 45-day maturation campaign and multi-mod compatibility run were not
  performed. Crafting definitions load, but every long crafting bill was not played to completion.

# SESSION 6 — 2026-09-13: cursed corpses / Mechamaru (roadmap 8.7)

## Delivered

- Cursed Corpse Construction research; ordinary doll shells, Mechamaru shells and repair
  kits crafted at the existing materials bench. Shell activation consumes 30 CE and creates
  one physical construct with a finite core, persistent damage and a controller reference.
- Puppet Manipulation gene/tree, remote orders and direct puppet controls. Ultra Cannon,
  Ultra Spin, Ultra Shield, Boost On, Ultimate Cannon, remote recharge, auto-fire, standby,
  following and movement to a chosen cell. Same-map control permits physically immobile
  but conscious controllers; sealing, burnout and Amplification interrupt it.
- Ordinary dolls operate autonomously on stored charge. Nonorganic construct body/flesh,
  no biological needs, no natural/tended healing, no CSM absorption or mech bandwidth.
- Grade-based ownership limits, actual repair/recharge jobs, saved core/cooldown/order data.
- Read the supplied wiki export's Cursed Corpse, Puppet Manipulation, Ultimate Mechamaru,
  Kokichi Muta and Masamichi Yaga pages. Numeric tuning and same-map range are adaptations.
  Panda's independent cores, Mode: Absolute and communication puppets were not implemented.

## Verification

- Final Release build: **0 warnings / 0 errors**; all 58 definition XML files parsed.
- Final GABS run on the deployed build: **40/40 puppet checks +63/63 expansion +20/20 combat
  +24/24 progression =147 passed, 0 failed**. New checks cover shell/CE consumption, age-zero
  genderless creation, caps, classification/needs, all weapon costs/cooldowns, range rejection,
  ownership, TMF remote recharge, control loss, an immobile conscious controller, repair pool,
  missing-part repair, movement job choice and three recipe registrations.
- **Actual repair job:** selected the controller, opened the real right-click menu, chose
  repair, advanced 450 ticks. Injury severity fell from 8 to 0 after carrying/using the kit.
- **Actual recharge job:** used the same real menu, advanced 300 ticks. Charge rose 47 ->107.
- **Actual movement:** toggled standby off and targeted Move puppet. After 160 ticks the
  puppet had moved from (133,128) to (136,128) and resumed guarding; charge was 106.5.
- **Actual auto-fire:** enabled Auto-fire against a dev-spawned carapace curse. After 120
  ticks, charge was 100.5 and the target's real Health tab displayed Burn injuries.
- **Actual final save/reload:** `JJK_QA_Puppets_Final_20260913`; construct
  `JJK_MechamaruPuppet26491`, controller `Human26488`, charge 47, standby True,
  nextUltimate 1516, injury severity 8 matched before/after loading. UI showed age 0 hours
  without a biological sex. Ordinary Wait job initialization after load is expected.
- Final log scan found no exceptions, XML/configuration errors, missing textures or
  unresolved save references. Mono fallback library probe lines are unrelated startup noise.
- Deployment retained the installed artwork and backed up runtime files. Final source and
  installed DLL SHA-256: `7F779E0EC2AE65A754CAC7E61CC4F0835946B539452DC766498BC8AAB105811B`.

Evidence: `QA/2026-09-13-puppet-checks.log`, `QA/2026-09-13-puppet-evidence.json`,
`QA/JJK_Puppet_Inspect_20260913.png`. Detailed mechanics: AI_CONTEXT.md section 6.9.

## Corrections and limits

Corrected the item graphic class to use the component texture's stack folder, removed
dead/destroyed registry references before saving, and fixed fresh shell activation to
create age-zero genderless constructs. The GABS colonist-only selection tool cannot select
these nonhuman constructs; map clicks correctly select them. That tool mismatch was
acknowledged and recovered without changing mod logic.

Repair/recharge/movement/combat were exercised before the final creation-default adjustment;
the finished build reran all 147 checks and the save/reload scenario. Most individual edge
checks invoke mod methods inside the loaded engine, not full UI cast jobs. No complete
crafting bill or long campaign was played. Cross-map/caravan behavior and sustained balance
need further coverage. NPCs can roll the gene but are not automatically equipped with
puppets for raids. Vanilla silhouettes are reused; no new character artwork is included.

# SESSION 5 — 2026-09-13: six-system expansion through GABS

## Delivered

1. Tokyo/Kyoto school contracts: infestation, rescue, recovery and boss encounters;
   saved reputation, tier gates, explicit acceptance/rewards, expiry and repeat cooldowns.
2. Bottom-bar Jujutsu headquarters and sorcerer dossier: mastery, domain requirements,
   healing progression, vows and controls for training, vessels and curse storage.
3. Individual cursed-spirit storage: preserves pawn identity/injuries, selected release,
   selective Uzumaki, deployed combat orders and escape on controller loss.
4. Sukuna possession, temporary Shrine, voluntary power bargains, persistent possession
   debt and a craftable suppression talisman. Existing finger berserk risk retained.
5. Scheduled practice at a new training post, supervised mentorship, learned-skill lessons,
   energy costs, diminishing returns and a daily progress cap.
6. Distinct boss windups, visible danger areas, evasion and recovery openings for
   Jogo, Hanami, Dagon and Mahito; soul-aware resistance to Mahito's contact attack.

Implementation and tuning details: AI_CONTEXT.md section 6.8. Runtime files were deployed
to `D:\Games\steamapps\common\RimWorld\Mods\JJK-Mod-Textured`, the active package confirmed
through GABS. Existing artwork was preserved; replaced runtime files were backed up by
`Tools/Deploy-Playtest.ps1` under `QA/DeploymentBackups`.

## Verification

- Release build: **0 warnings, 0 errors**. Parsed all 57 definition XML files; 496 named
  definitions checked for duplicates within their respective definition types.
- Final loaded-engine checks: **63/63 expansion, 20/20 combat, 24/24 progression** —
  **107 passed, 0 failed**, using GABS to invoke the mod's development checks.
- Expansion coverage includes individual capture/release/recall, preserved injuries,
  actual combat jobs for released curses, selective sacrifice, legacy roster migration,
  all four contract flows, repeated-payment rejection, expiry, training eligibility/caps,
  lesson learning, vessel debt/suppression/temporary-gene cleanup, and boss impact/evasion.
- Real UI inspection: headquarters, dossier and curse roster rendered; a real claim-button
  click changed Tokyo reputation from 0 to 10 and marked the contract Completed. Visible
  reward and cooldown state updated. The QA fixture had already neutralized the threats.
- Real supervised practice job: after 1,200 ticks no XP; after completing the session,
  30 mastery. The next session started; drafting the mentor interrupted it without granting
  further mastery. This tested job execution, not only the completion helper.
- Actual save/reload preserved pupil `Human46571`, mentor `Human46574`, stored curse
  `JJK_Curse_GradeFour46578` with injury severity 2, release selection, active contract,
  training plan/lesson progress 37, borrowed-Shrine state and pending boss telegraph.
  Releasing after reload preserved identity and injury; expiring borrowed power removed the
  temporary Shrine gene and ended possession. Final separate QA save:
  `JJK_QA_Expansion_Verified_20260913` (saved again after the real reputation claim).
- Final startup/play/save/load log scan found no exceptions, XML/configuration errors,
  unresolved definitions or missing saved references.
- Source and active DLL SHA-256 match:
  `607C5191B08A15B39AFEEAC6E045821CC0E1FD28017C70766BC464BCF2ED590A`.

Evidence: `QA/2026-09-13-expansion-final-checks.log` contains the final three suite results;
`QA/2026-09-13-expansion-evidence.json` contains GABS results, loaded-state checks and actual
claim UI state. Earlier UI screenshots (`QA/JJK_Headquarters_panel.png`,
`QA/JJK_Dossier_panel.png`, `QA/JJK_Roster_panel.png`) document layout inspection before final
label/estimate fixes; the final JSON UI state and current code supersede those old labels.

## Bugs corrected during testing

- Captured curses retain real pawns; releases now receive actual combat jobs despite the
  curse races lacking vanilla animal training. Boss windups block these ordinary orders.
- Temporary Shrine cleanup preserves a pre-existing gene and survives save/load.
- Roster damage preview now shows zero when no curses are selected for sacrifice.
- School UI identifies Tokyo/Kyoto alongside generated faction names.
- Avoided redundant SetFaction calls; controlled womb evolution updates the deployed roster.
- A zero-length Dagon aim falls back to facing direction for a valid forward sweep.

## Limits

This was a controlled in-engine playtest, not a full campaign or balance study. Contract
fixtures spawned real actors and exercised state transitions, but did not play out every
fight, rescue escort or hauling job. Boss timing/telegraphs were inspected and saved;
damage, movement evasion and counters were checked with controlled engine calls rather
than a complete manual battle. Old kind-only storage migration used constructed legacy
data, not an archived campaign save. No-map/caravan controller loss remains an edge case
requiring further coverage. Suppression item effect/recipe registration were covered;
a complete crafting bill was not played through.

Contracts currently occur on home maps and do not appear as caravan sites or vanilla
Quest-tab chains. Completed contract history is pruned on saving. Vessel mechanics are
implemented, but authored story chapters are future work. Existing unrelated gaps such
as missing workspace art, ability sounds and the unused gizmo-size setting remain.

One GABS UI attempt constructed a MainTabWindow directly without its required vanilla
definition; this produced a tool-driven window error. Closing it and using `open_main_tab`
resolved the issue. Final verification used a fresh game process and the correct tab API.

# SESSION 4 — 2026-09-12: roadmap progression additions

## Delivered

- **Near-death RCT awakening:** player sorcerers downed by a hostile pawn at <=40%
  summary health receive one saved opportunity. Recovery within ten days has a 5% chance
  to grant RCT, or 10% if RCT research was complete at downing. Death ends the opportunity;
  repeated downing and reloading cannot reroll it. No instant healing or CE refill.
- **Scroll transcription:** 1800-point research after Sorcerer Training. Four recipes at
  the Cursed Materials Bench produce the existing New Shadow Style, Simple Domain,
  Falling Blossom Emotion, and Domain Amplification scrolls. Cloth/residue costs, skill
  gates, and additional barrier research are documented in AI_CONTEXT.md section 6.7.
- **Overtime:** Nanami-inspired single-slot vow, 0.8 output during 08:00–18:00 local time,
  1.2 otherwise. Local-clock hours and numerical tuning are a mod adaptation. Source:
  the supplied local JJK wiki export's Binding Vow/Nanami material.
- **Progression repair:** upgrading RCT to soul mender continues to satisfy RCT ability
  prerequisites, while other gene and grade requirements remain enforced.
- Updated player descriptions, trait/conditional-vow comments, README, and AI_CONTEXT.

## Verification

- Release build: **0 warnings / 0 errors**. All 56 definition XML files parsed.
- GABS launched a fresh, paused debug colony using the installed textured copy.
  Runtime files deployed with backups and matching hashes; existing artwork preserved.
- **24/24 progression checks passed in the loaded engine.** Includes the patched
  MakeDowned path, non-damage/self-inflicted exclusion, repeat-opportunity rejection,
  deferred awakening, immediate RCT tree unlock, soul-mender prerequisite substitution
  with missing-gene rejection, Overtime boundaries/current-stage initialization, and
  four recipe registrations plus actual scroll learning/consumption effects.
- **20/20 existing combat regression checks passed** on the same build.
- **Actual save/reload:** `JJK_QA_Progression_20260912`, pawn Human18451:
  `downed=True, resolved=False, roll=0.7252758, chance=0.05` both before and after.
  The opportunity was not rerolled. QA save is separate from the user's campaign.
- Evidence: `QA/2026-09-12-progression-checks.log` and
  `QA/2026-09-12-progression-evidence.json`.

## Limits and test corrections

The first fixture injured every body part, including conceptual Waist, and died before
the recovery check. The fixture was corrected to use tended torso/limb injuries below
vanilla's lethal injury total. The final pass has no such errors. Awakening's success
branch uses a forced successful roll in the dev test; this is not a statistical rarity
test. Loaded recipe registration and scroll consumption were checked, but a worker's
complete bill-production job was not simulated. Overtime boundaries were checked directly;
a full day/night campaign was not simulated. Long-term balance remains unmeasured.

The startup/save/load log contained no JJK exceptions, unresolved definitions, or dangling
save-reference errors. A vanilla cave-debris scatter warning appeared during quick-test
map generation; it is unrelated to these features.

# SESSION 3 — 2026-09-12: GABS combat, save/load, and lore pass

## Delivered

New **RCT: Exorcise** for soul menders: hostile cursed spirits only, touch range 1.9,
80 CE, 30 base cast ticks, 600 base cooldown ticks, 60 base armor-ignoring burn damage
scaled by CT output. Lore source: the supplied MediaWiki export, **Reverse Cursed
Technique** page (positive energy destroys cursed-energy bodies; projecting RCT is rare).
Outward Mend now rejects cursed spirit bodies.

Domain Amplification now enforces its documented canon drawback: no simultaneous
innate-technique casting, and active innate toggles end. Learned barrier techniques
and RCT remain available; previously expanded domains continue. Lore source:
**Domain Amplification**, including its distinction between innate use and a
technique already imbued in an expanded domain. Numerical tuning remains a mod adaptation.

| Fix | Evidence |
|---|---|
| Cursed Speech read a nonexistent Talking StatDef and always fell back to 1.0 | Uses Talking capacity; tongue injury reduces its measured multiplier in-game |
| Cancelled targeting granted XP and hurt the caster | Hook moved from TMF Cast to RegisterCast; cancelled selector gives neither |
| Tiny speech strain could round away; vanilla Tongue has zero bleedRate | Exact fractional vocal cut with its own slight bleed rate; 0.5 severity / 0.01 bleed per day verified; tending stops it |
| Speech damage chunks rounded total damage up/down | Final chunk uses remaining damage; current cast snapshots Talking before its own strain |
| Boogie Woogie checked surviving arms instead of hands | Missing-hand test rejects clapping, replacement-arm test restores it; existing cooldown formula preserved |
| Amplification allowed innate casting and Infinity stacking | Blocks innate casts and ends Infinity; ending Amplification restores access |
| Equipped Inverted Spear did not fully suppress Infinity | Immediate damage protection check and next-tick upkeep termination verified |
| Collapse disappeared on save/reload | Pending blast remains after reload, resolves after 240 remaining ticks |
| Destroyed pawns remained as progression dictionary keys | Before-save cleanup added; clean test save/reload has no dangling references |
| Two cursed fabric resources referenced nonexistent StuffAppearanceDef Fabric | Use valid Smooth appearance; Fabric stuff category retained; no startup cross-reference errors |

## Verification against the deployed game

- **Build:** Release, 0 warnings / 0 errors.
- **GABS:** launched and controlled RimWorld through RimBridge 2.1.1.
- **Active mod:** `D:\Games\steamapps\common\RimWorld\Mods\JJK-Mod-Textured`.
  The old handoff path was obsolete. Initial DLL and all existing Def files matched
  the workspace. Deployed only changed runtime files; preserved the textured copy's art.
- **Final DLL SHA-256:** `8BE44DC39F78FCAA51862E5B905FF194B88B905B12591350626964CBE29CA4DF`.
- **20/20 regression checks passed** in the loaded engine. Checks cover hand loss,
  bionics, speech scaling/cancellation/strain/tending, amplification, suppression,
  hostile-curse targeting, and actual positive-energy damage.
- **Actual player-control path:** exorcise gizmo -> target cell click -> `TMF_CastAbility`
  -> completed attack. Final observed activation at tick 491, caster CE 260 -> 180.1056
  (80 spent plus regeneration), curse acquired Burn injuries. Earlier attempts in
  active melee did not complete; a later retry did. Combat interruptions and stat
  modifiers can affect completion; the direct regression checks isolate the effect.
- **Save/load:** armed fuse count 1 -> save `JJK_QA_20260912_CleanFuse` -> reload count 1
  -> advance 240 ticks -> count 0. Disposable-pawn records did not produce null-key or
  unsaved-reference errors after cleanup. Final save: **JJK_QA_20260912_Verified**, paused.
- **Final startup/save/load scan:** zero exception, XML-error, unresolved-reference,
  null-key, or not-deep-saved problem lines. The only non-startup-timing bridge warning
  was vanilla adding a missing hidden funeral ritual precept during quick-test setup.
- Raw evidence: `QA/2026-09-12-evidence.json`, `QA/2026-09-12-runtime-checks.log`.

## Test environment notes and remaining scope

Use `readiness: visual` and pause explicitly before testing. `currentMap` readiness can
return before initialization finishes and the game subsequently unpauses. Use the live
Actions children for debug paths; global debug search hung and entry-scene enumeration
triggered a vanilla RitualSiege null reference. These are tooling issues, not mod bugs.
A failed GABS runtime-state write once prevented a restart; after verifying no RimWorld
process existed, GABS's own `games repair rimworld --forget-runtime` cleared its stale claim.

The new dev helpers create fresh pawns with relation generation disabled. An earlier
helper version generated relatives, causing an unsaved-reference warning in an interim
QA save; that helper was corrected and the final verification used a fresh colony.
Use the **Verified** or **CleanFuse** save above, not the interim Practice save.

This was a focused combat/integration pass, not a full campaign or every-technique test.
Remaining code-review candidates include Soul Mender's compatibility with Red/Purple's
RCT-only trait requirement, Cursed Spirit Manipulation's free fallback release and
kind-only storage, and more nuanced Amplification/Falling Blossom behavior. Existing
movement/cooldown formulas were retained; Boogie Woogie's inverse-Manipulation cooldown
was inspected but not separately timed in this pass. Old saves with already-broken
references may still warn once before being resaved. No texture generation or art
replacement was performed.

---

---

# SESSION 2 — 2026-09-09 (playtest + fixes applied)

**Tooling:** RimBridge automation bridge (via GABS), fresh debug colonies. This bridge
exposes `execute_debug_action`, `click_cell` and in-game log capture, which removed both
blockers from Session 1 (targeted ability casting and the debug-actions menu).

## ‼️ Root-cause finding that invalidates most of Session 1
**RimWorld was loading a ~2-month-stale copy of the mod.** The game loads
`D:\Games\steamapps\common\RimWorld\Mods\JJK-Mod-Main`, a *separate copy* of the dev repo,
and it had drifted badly:

| | game copy | dev repo |
|---|---|---|
| `JJKMod.dll` | 2026-06-20, 103 KB | 2026-08-23, 126 KB |
| def XML files | 39 | 47 |
| C# sources | 57 | 66 |

Missing from the running game entirely: `Races_DisasterCurses.xml` (all boss curses),
`Items_TechniqueRemnants.xml`, `Items_Talismans.xml`, `Races_CursedSpirits_Wave2.xml`,
and four ability waves. Two "mysteries" resolved to this single cause — the
`Awaken soul mender` debug action and the `JJK_DisasterCurseAssault` incident were both
absent because that build predates them.

**Session 1's findings were therefore measured against the June build.** They were
re-validated against current source this session before fixing; all were still real, and
the cursed-tool exploit was *larger* than reported (17 weapons, not 7).

**Fixed** by backing up the stale copy (`JJK-Mod-Main.stale-backup-20260909-201324`) and
re-deploying. Deploy step + verification are now documented in `AI_CONTEXT.md` §1.

## Fixes applied and verified in-game
All verified by restarting RimWorld and re-reading the startup log (before → after):

| # | Bug | Severity | Evidence |
|---|---|---|---|
| 1 | Stale mod copy — game ran June build | **Critical** | md5 match after re-deploy; 39→47 def files |
| 2 | All 3 JJK factions generated no leader | **High** (error-level) | `Faction leader for X is null` ×3 → **0** on new world |
| 3 | 17 named cursed tools free-craftable at any Smithy | **High** | `recipeMaker but no costList` ×14 → **0** |
| 4 | `JJK_RoundDeer` had no working melee attack | Medium | config error ×2 → **0**; confirmed live in S1 combat |
| 5 | Exorcism drops forfeited when body is obliterated | Medium | code fix; corpse path verified live (residue ×2) |
| 6 | `JJK_CursedBioFerrite` burns forever | Medium | config error ×2 → **0** |
| 7 | Invalid `Cloth_Drop`/`Leather_Drop` SoundDefs (3 defs) | Low | cross-ref errors ×6 → **0** |
| 8 | `JJK_Sorcerer` dead `canGenerateOnPawnGeneration` field | Low | XML error ×1 → **0** |
| 9 | `JJK_SorcererApprentice` could spawn unarmed | Low | config error ×1 → **0** |
| 10 | Research mislabeled "new shadow style: simple domain" | Low | label corrected |
| 11 | Collapse-domain tooltip wrong for Simple Domain | Low | dedicated keyed string added |

Build: **0 warnings, 0 errors**. **Zero `JJKMod.*` exceptions** across the entire session.

## Confirmed working (live, this session)
- **Targeted ability casting end-to-end** — `execute_gizmo` → `click_cell` drives the real
  Targeter; Teleport moved the pawn to the clicked cell. (Session 1 could not do this.)
- **Grade progression** Grade 4 → Calamity via the mod's debug action, with correct
  promotion messages, unlocking Mahoraga, all 7 domains and every tier-2/3 move (49 gizmos).
- **Runtime gene grant** → `RecheckAbilities` → TMF auto-gain (1 → 11 abilities over ~240
  ticks; the initial single-gizmo state is just auto-gain pacing, not a bug).
- **Disaster Curse incident** — Jogo and Cursed Womb spawned with escorts, correct letters,
  no exceptions over ~16k ticks of boss AI ticking.
- **Exorcism** — corpse destroyed and **cursed residue ×2** dropped from a killed curse.

## Remaining known issues (not fixed)
- **`JJK_Curse_GradeN` defNames end in digits** (4 races + 8 generated `Meat_`/`Corpse_`
  defs) — 16 startup warnings. Deferred: renaming breaks save compat and touches
  pawnkinds/factions/C#; wants a dedicated pass.
- **No textures** (36 runtime errors this session, gap #1). The **Six Eyes eye graphic** is
  the worst offender — it throws a hard *error* every time such a pawn is created, not just
  a load-time warning.
- **`Awaken soul mender` debug action** now registers correctly post-deploy.

---

# SESSION 1 — original report (measured against the stale June build)

**Tester:** Claude (AI QA agent) via RimMolt MCP
**Session start:** 2026-09-09
**Save used:** loaded `JJK_QA_Base2`; stabilized and saved as `JJK_QA_Base3` mid-session (before God Mode was enabled). After God Mode was turned on, testing continued and the final state was saved as **`JJK_QA_GodMode1`** — colony renamed "Hinler"/"Pumpkin Mire" by a routine vanilla event, 2 colonists (Val, Cattleya — Cattleya now holds every cursed technique via the debug "Learn all abilities" gizmo), a free-built Smithy and Binding Vow Altar on the map, mood/food stable, Chivalsky buried. **Load `JJK_QA_GodMode1` next time** to continue with God Mode already on and a ready-made all-techniques test pawn.
**Mod version under test:** build referenced in `AI_CONTEXT.md`, last updated 2026-09-09, 0 warnings/0 errors.

## How to read this report
Each entry: Feature | Steps | Expected | Actual | Repro | Log errors | Severity.
Severity scale: **Critical** (crash/save corruption/unplayable), **High** (major mechanic broken or exploitable), **Medium** (wrong behavior, bad balance, incorrect description), **Low** (cosmetic/text), **Note** (observation, not a bug).

---

## Process log

### 2026-09-09 — Session start / colony stabilization
- Loaded `JJK_QA_Base2`. This save contains a pre-built QA roster: **Chivalsky** ("JJK QA Kit A" — Six Eyes gene + Ten Shadows shikigami roster + Disaster Flames/Tides/Roots + Shrine Dismantle + Limitless (Infinity/Lapse Blue/Teleport)), **Cattleya Ferguson** (xenotype "JJK QA Kit B" — Deep Reserves, Cursed Speech, Straw Doll, Ratio, Boogie Woogie, Idle Transfiguration), and **Val Solo** (Average Reserves + Ratio technique only).
- **Incident:** On load, the colony was already mid-crisis (vanilla, not mod-related): 0 food in storage, Chivalsky downed & unconscious with extreme malnutrition (0.97 severity) plus an old unhealed gunshot wound. While I was investigating tools/placing a rescue bed, real time continued to pass (game was not yet paused) and **Chivalsky died of malnutrition before rescue completed**. This is a process failure on my part (should have paused immediately on load), not a mod bug — but it cost the single most valuable test pawn (the only one with Six Eyes, Ten Shadows, and Limitless). Noted so a future session can recreate an equivalent kit via genes if needed.
- Game is now kept **paused by default** between actions to prevent further accidental time loss; only unpaused deliberately in short bursts to observe results.
- Stabilized the remaining colony (Val, Cattleya): un-forbade 7 packaged-survival-meal stacks found on the map so they could eat; mood recovered out of critical range. Vanilla survival needs (beds, defense, meals) are otherwise left as-is since they are not the subject of this QA pass.
- Dev Mode is active (debug log window open) but **God Mode does not appear to be enabled** — no `+mastery` / instant-build / extra debug gizmos are showing on pawns or in `build`. Testing proceeds without it; will note anywhere this limits coverage (e.g. can't easily force domain mastery thresholds or free-build test structures).

---

## Findings

### F1. Seven named "quest/drop-only" cursed tools are actually free-craftable at any vanilla Smithy — no research, no cost
**Feature:** Cursed tools — `JJK_BlackSword`, `JJK_SlaughterDemon`, `JJK_PlayfulCloud`, `JJK_SwordOfExtermination`, `JJK_InvertedSpearOfHeaven`, `JJK_SplitSoulKatana`, `JJK_Hiten` ([Weapons_CursedTools.xml](1.6/Defs/ThingDefs/Weapons_CursedTools.xml))
**Steps:** Static trace of the ThingDef inheritance chain, cross-checked against the game's own startup log.
**Expected:** Per the file's own header comment (line 6): *"every named tool is drop/quest-only (no recipeMaker) and can be spawned for testing via the dev tools."* Only `JJK_StandardCursedBlade`/`Spear`/`Axe` should be player-craftable.
**Actual:** These 7 named tools `ParentName="JJK_CursedToolBase"` → `BaseMeleeWeapon_Sharp` (vanilla) → `BaseMeleeWeapon` (vanilla). `BaseMeleeWeapon` sets a full `<recipeMaker>` (recipeUsers: ElectricSmithy/FueledSmithy, workSkill Crafting, unfinishedThingDef, **no research prerequisite**) which XML-inherits down; `BaseMeleeWeapon_Sharp` merges in a `defaultIngredientFilter`. None of `JJK_CursedToolBase` or the 7 named tools set `costList`/`costStuffCount` or `Inherit="False"` to strip the inherited `recipeMaker`. Result: all 7 generate a live, unresearched "Make X" bill at a plain Smithy with **zero material cost** — unlimited free copies of what are meant to be unique canon-named legendary weapons (Inverted Spear of Heaven, Sukuna's/Nanami's iconic tools, etc.), several of which also carry powerful unique on-hit hooks (technique-sealing, CE suppression, armor-ignoring soul damage, energy-on-kill). This directly contradicts the design intent stated in the file's own comment.
**Repro:** Build/use any Electric or Fueled Smithy, open its bill list — `JJK_BlackSword` etc. appear as makeable recipes with no ingredients required and no research gate.
**LIVE-CONFIRMED (god mode session):** built a plain vanilla `ElectricSmithy` (direct-spawned via `build`, no research/materials needed for the building itself) and called `list_recipes` on it. Its bill list includes **all 7** named tools — `Make_JJK_BlackSword`, `Make_JJK_SlaughterDemon`, `Make_JJK_PlayfulCloud`, `Make_JJK_SwordOfExtermination`, `Make_JJK_InvertedSpearOfHeaven`, `Make_JJK_SplitSoulKatana`, `Make_JJK_Hiten` — right alongside vanilla club/knife/bow/pila recipes. Added `Make_JJK_InvertedSpearOfHeaven` as a bill: it accepted immediately, no missing-research block, no ingredient requirement beyond the generic "any stuff" filter inherited from the recipe's `defaultIngredientFilter` (1287 allowed stuff defs, but **zero required count of any of them** — `costList`/`costStuffCount` are genuinely absent, exactly as the engine's config error says). Any colonist with Crafting work enabled at a bare Smithy could turn out unlimited free Inverted Spears of Heaven (or any of the other 6) today.
**Log evidence:** `Player.log` startup, one line per def (each appears twice — engine's normal double validation pass, not a mod issue): `Config error in JJK_BlackSword: has a recipeMaker but no costList or costStuffCount.` (same for SlaughterDemon, PlayfulCloud, SwordOfExtermination, InvertedSpearOfHeaven, SplitSoulKatana, Hiten).
**Fix sketch:** Add `<recipeMaker Inherit="False" />`-style removal (or simplest: give each named tool `<recipeMaker><li Inherit="False"/></recipeMaker>` is not valid XML-inherit syntax for clearing a whole node — the clean fix is to add an explicit empty/absent recipe by setting `<recipeMaker Inherit="False" />` is unsupported on this node type in RimWorld's XML inheritance for non-list nodes; the reliable fix is to NOT parent through `BaseMeleeWeapon`'s recipeMaker at all — i.e. give `JJK_CursedToolBase` (or each named tool) `<recipeMaker Inherit="False"/>`, which the RimWorld XML loader *does* support on arbitrary nodes to blank an inherited value) — or equivalently confirm in-engine that `<recipeMaker Inherit="False" />` clears it, then re-verify the startup log is clean.
**Severity: High** (balance-breaking: free unlimited legendary weapons with no counterplay/progression gate).

### F2. `JJK_RoundDeer`'s only melee attack tool is linked to a body-part group that doesn't exist on its body
**Feature:** Ten Shadows / shared shikigami — Round Deer support-healer summon ([Races_Shikigami.xml:293-322](1.6/Defs/ThingDefs/Races_Shikigami.xml))
**Steps:** Static trace: `JJK_RoundDeer` inherits `<body>QuadrupedAnimalWithPawsAndTail</body>` from `JJK_ShikigamiRaceBase` (shared by the wolf/dog-shaped shikigami) and does not override it. Its one melee tool is labeled "hooves" with `linkedBodyPartsGroup>FrontLeftLeg</linkedBodyPartsGroup>`.
**Expected:** A functioning melee attack tool (even a weak one — the deer is described as "a poor fighter").
**Actual:** `FrontLeftLeg` is a body-part group that only exists on the vanilla **hooved** quadruped body defs (`QuadrupedAnimalWithHooves` and its variants) — not on `QuadrupedAnimalWithPawsAndTail` (paw-based; the group there is `FrontLeftPaw`, not a leg). The deer's body/tool mismatch is corroborated by the game's own startup log. A tool that can't resolve its linked body part is at best always-available regardless of injury (defeats the point of linking it) and at worst never contributes a valid attack option.
**Log evidence:** `Config error in JJK_RoundDeer: has tool with linkedBodyPartsGroup FrontLeftLeg but body QuadrupedAnimalWithPawsAndTail has no parts with that group.` (x2, startup)
**LIVE-CONFIRMED (god mode session):** summoned a wild Round Deer (`Round deer` gizmo, first-cast-is-hostile) and set an unarmed colonist to fight it via Auto-attack for ~35 real seconds (2000+ game ticks) of continuous adjacent melee. Combat log (`get_pawn tab=log`) shows the deer's only actions were **"kicked dirt in Cattleya's eyes"/"tried to kick dirt in Cattleya's eyes, but missed"** — a cosmetic filth-only effect (confirmed 0 HP damage taken by the colonist throughout) — it **never once landed the "hooves" attack** or dealt any real damage. Meanwhile the unarmed colonist's fists alone wore the deer down to death over the same window (health log: 7 separate leg bruises, down to 54% HP/55% pain before dying). This is a live, decisive confirmation: the deer's intended attack tool is functionally dead, exactly as the static trace predicted — it is not just "a poor fighter," it is completely unable to deal combat damage.
**Fix sketch:** Since the def is thematically a deer and the tool is literally labeled "hooves", override `<body>QuadrupedAnimalWithHooves</body>` in `JJK_RoundDeer`'s own `<race>` block (it already overrides `baseBodySize`/`baseHealthScale` there) rather than changing the tool's group.
**Severity: Medium** (confirmed: one summon's only attack is completely non-functional; it's a support/healer unit so the practical combat impact is small, but it cannot contribute anything in a fight at all, not even minor chip damage).

**Also confirmed working correctly in the same test:** the wild→tamed shikigami lifecycle. Killing the hostile "taming instance" (not "downing" it — `HandleShikigamiDeath` in [HarmonyPatches.cs:174-218](1.6/Source/JJKMod/HarmonyPatches.cs) triggers on death) correctly fired `"Cattleya has tamed the Round deer. It can now be summoned as an ally."`, destroyed the corpse with a smoke fleck ("returns to the shadows" flavor, no lingering body), and the technique's roster state flipped from Untamed to Available. Re-casting **Round deer** immediately afterward spawned a friendly, player-faction instance with the "Recall to the shadows" dismiss gizmo present and correctly worded, matching AI_CONTEXT §5.4 exactly.

### F3. `JJK_CursedBioFerrite` is flammable but indestructible — burns forever once ignited
**Feature:** Materials — Cursed Bio-Ferrite resource ([Resources.xml:48-71](1.6/Defs/ThingDefs/Resources.xml))
**Steps:** Static read: `<useHitPoints>false</useHitPoints>` (line 59) alongside `<Flammability>0.2</Flammability>` (line 64, nonzero).
**Expected:** Either non-flammable (consistent with other `useHitPoints=false` stack resources like vanilla Silver/Steel-adjacent stacks), or flammable-and-destructible so a fire can actually consume the stack.
**Actual:** A stack that catches fire (raid firefight, short circuit, solar flare + fine electronics, etc.) will burn indefinitely, since a `useHitPoints=false` item can never take the damage that would extinguish/destroy it by being consumed. In practice this means a stockpile fire involving cursed bio-ferrite could become a permanent, non-extinguishing hazard near storage.
**Log evidence:** `Config error in JJK_CursedBioFerrite: flammable but has no hitpoints (will burn indefinitely)` (x2, startup)
**Fix sketch:** Set `<Flammability>0</Flammability>` (simplest, matches "indestructible mineral-like material" framing) or set `<useHitPoints>true</useHitPoints>` with a reasonable stack HP if the intent is that fire should be able to destroy stored bio-ferrite.
**Severity: Medium** (not save-breaking, but a genuine "perpetual fire" hazard/bug once triggered).

### F4. `JJK_Sorcerer` trait's "never randomly generated" safeguard is a no-op field
**Feature:** Core keystone trait ([Traits.xml:11-14](1.6/Defs/TraitDefs/Traits.xml))
**Steps:** Static read. `<canGenerateOnPawnGeneration>false</canGenerateOnPawnGeneration>` is not a real `TraitDef` field name in this RimWorld version.
**Expected:** The comment above the def states intent clearly: *"It is hidden from the normal trait UI / random generation."*
**Actual:** That specific tag is silently ignored by the XML loader (logged as a config error every startup) and does nothing. In practice `commonality = 0` (the line right above it) is what actually prevents random rolling, so the trait is very likely still safe today — but the dead tag creates a false sense of an extra safety net that isn't real, and is pure log noise on every launch.
**Log evidence:** `XML error: <canGenerateOnPawnGeneration>false</canGenerateOnPawnGeneration> doesn't correspond to any field in type TraitDef.` (startup)
**Fix sketch:** Delete the dead tag (commonality 0 already does the job), or replace it with whatever the intended mechanism was if there's a reason to believe commonality 0 alone isn't sufficient.
**Severity: Low** (cosmetic/log-noise; the real safeguard — commonality 0 — appears intact).

### F5. `JJK_SorcererApprentice`'s weapon budget can't afford its own weapon tag
**Feature:** NPC sorcerer pawnkind tiering ([PawnKinds.xml:27-46](1.6/Defs/FactionDefs/PawnKinds.xml))
**Steps:** Static read: `<weaponMoney>120~400</weaponMoney>` with `<weaponTags><li>MedievalMeleeAdvanced</li></weaponTags>`.
**Expected:** The low end of the money range should afford at least the cheapest tagged weapon.
**Actual:** The engine reports the cheapest `MedievalMeleeAdvanced` weapon costs 164.25, above the 120 floor — so a fraction of apprentice spawn rolls will leave the pawn with no weapon at all (falling back to fists + cursed techniques only). This may be harmless/thematic for a Grade-4 apprentice, but it wasn't clearly an intentional "sometimes unarmed" design per the log's own framing as a config error.
**Log evidence:** `Config error in JJK_SorcererApprentice: Cheapest weapon with one of my weaponTags costs 164.25 but weaponMoney min is 120, so could end up weaponless.` (startup)
**Fix sketch:** Raise `weaponMoney` floor to ≥165, or accept as intentional and leave as-is (call out the intent in a comment so it doesn't look like drift).
**Severity: Low** (balance nit, self-flagged by the engine, likely low real-world impact).

### F6. Cursed spirit race defNames end in a digit — disallowed by RimWorld, cascades to their auto-generated meat/corpse defs (12 flagged names total)
**Feature:** Cursed spirit races — Grade 4/3/2/1 ([Races_CursedSpirits.xml:52,84,125,166](1.6/Defs/ThingDefs/Races_CursedSpirits.xml))
**Steps:** Static read + log cross-check.
**Expected:** No RimWorld def should end its `defName` in a bare digit — this is a documented engine restriction (digit suffixes collide with RimWorld's internal stack/uniquification numbering).
**Actual:** `JJK_Curse_Grade4`, `JJK_Curse_Grade3`, `JJK_Curse_Grade2`, `JJK_Curse_Grade1` all end in a digit, and the engine auto-derives `Meat_JJK_Curse_Grade{1-4}` and `Corpse_JJK_Curse_Grade{1-4}` from them, inheriting the same problem — 12 distinct flagged defNames total, logged on every single startup.
**Log evidence:** `Config error in JJK_Curse_Grade4: ends with a numerical digit, which is not allowed on ThingDefs.` (and identically for Grade3/2/1, and for the 8 derived `Meat_`/`Corpse_` defs).
**Fix sketch:** Rename to a non-digit-terminal scheme, e.g. `JJK_Curse_Grade4Curse`/`JJK_CurseGradeIV`/`JJK_Curse_Grade4Spirit` — any suffix after the digit clears the check. Mechanically low-risk (values referencing the race, e.g. `PawnKindDef.race`, `CursedSpiritExtension`, incident spawn pools, would need the rename propagated).
**Severity: Low** (soft engine warning, not a confirmed hard failure in this session, but consistent 12-line startup log noise and a documented anti-pattern worth clearing).

### F7. `JJK_SimpleDomain` research project is mislabeled with an unrelated technique's name
**Feature:** Jujutsu research tree ([Research_DarkStudy.xml:71-83](1.6/Defs/ResearchProjectDefs/Research_DarkStudy.xml))
**Steps:** `get_research list=unfinished tab=JJK_Jujutsu` in-game, cross-checked against the def's own `<description>` and against `JJK_NewShadowStyleScroll` ([Items_Scrolls.xml:53-65](1.6/Defs/ThingDefs/Items_Scrolls.xml)).
**Expected:** Per project's own `<description>`, this project is entirely about Simple Domain ("A defensive counter-domain that neutralizes incoming sure-hit techniques within a small radius..."). New Shadow Style is a completely unrelated technique (Kusakabe's melee style, gene-free, learned from its own separate `JJK_NewShadowStyleScroll` per AI_CONTEXT.md §5.2/§5.3) with no mechanical connection to this project.
**Actual:** The project's `<label>` reads **"new shadow style: simple domain"**, splicing in New Shadow Style's name for no apparent reason — misleading in the research tab UI (a player would reasonably expect this project to unlock/relate to New Shadow Style; it doesn't). This is exactly the "description/label must match mechanics" drift the mod's own conventions (AI_CONTEXT.md §4) say was already audited once — this instance seems to have been missed, or is a fresh regression.
**Repro:** Open Research tab → Jujutsu → the 4000-cost project between "reverse cursed technique training" and "advanced cursed materials" shows the composite label.
**Fix sketch:** Rename `<label>` to just "simple domain" (or "domain theory: simple domain" if a thematic prefix is wanted) — no functional/prerequisite changes needed.
**Severity: Low** (label-only, no mechanical impact, but directly the kind of drift the project's own standards call out).

### F8. "Collapse domain" gizmo's burnout warning is wrong for Simple Domain — it never actually applies
**Feature:** Domain Expansion — the universal "Collapse domain" gizmo ([HediffComp_DomainActive.cs:30-36](1.6/Source/JJKMod/HediffComp_DomainActive.cs), text in [JJK_Keys.xml:51](Languages/English/Keyed/JJK_Keys.xml)), specifically as it applies to Simple Domain ([MapComponent_DomainManager.cs:442-447](1.6/Source/JJKMod/MapComponent_DomainManager.cs))
**Steps (live, god mode):** Drafted Cattleya (all techniques granted via `DEV: Learn all abilities`, CE filled via `DEV: Fill`), cast **Simple domain** while stationary — confirmed the `JJK_SimpleDomainActive` hediff ("holding simple domain", `IncomingDamageFactor` 0.85) applies and persists correctly while she stays inside its radius. Then clicked the **Collapse domain** gizmo, whose tooltip reads: *"A voluntary collapse leaves a much shorter burnout (6 hours) than letting the domain run dry or break (24 hours)."*
**Expected:** Given that warning, a `JJK_DomainBurnout` hediff should appear after collapsing.
**Actual:** No burnout hediff appears — `get_pawn tab=health` immediately after shows only her pre-existing scar and trivial malnutrition, nothing domain-related. This matches the source: `Collapse()` explicitly skips `ApplyBurnout()` whenever `props.isSimpleDomain` is true (comment: *"Simple Domain is a basic defensive skill: no post-domain burnout"*) — correct design — but the **gizmo's description text is shared code with every other domain type** and unconditionally warns about a burnout that Simple Domain never incurs.
**Repro:** Learn Simple Domain (scroll or debug), cast it, open its "Collapse domain" gizmo tooltip, collapse it, check health tab — no burnout hediff, contradicting the tooltip.
**Fix sketch:** In `HediffComp_DomainActive.CompGetGizmos()`, branch the `defaultDesc` when `Manager?.DomainFor(Pawn)?.Props?.isSimpleDomain == true` to a Simple-Domain-specific string ("no burnout — dismiss freely") instead of the shared `JJK_CollapseDomainDesc`.
**Severity: Low** (cosmetic/UI text only — the actual mechanic, confirmed working correctly and even more forgiving than advertised, is not at risk).

### Confirmed working correctly (live testing, continued)
- **Reverse Cursed Technique (self-heal)**: cast cleanly (untargeted), consumed a full pre-existing **permanent** "Scratch scar (itchy)" hediff entirely (scar removed from the hediff list, not just reduced) — matches the `RCTHealUtil.HealInjuries` code path, which pulls from `hediffSet.hediffs.OfType<Hediff_Injury>().Where(h => h.Severity > 0 && (h.def.tendable || h.Bleeding))`, a set that does include permanent scars. This looks like an intentional, powerful, canon-appropriate mechanic (RCT reversing old damage), not a bug — flagging only as a confirmed-working note in case the "injuries" wording in the ability's own description was meant to exclude permanent scars. (Her concurrent trivial malnutrition also cleared in the same window, but that is very likely just ordinary recovery from eating over the session's elapsed time, not something `HealInjuries` — which never touches non-`Hediff_Injury` hediffs — could have done; not attributing that to RCT.)

### Confirmed working correctly (live testing — real raid combat)
A genuine pirate raid (Garbage Organization, 1 "Drifter") arrived mid-session. Cattleya (unarmed, drafted, `Auto attack (AI)` targeting the raider) fought and downed him in melee with **zero HP damage taken**, and the fight produced a **`Black flash surge (1d)`** hediff — confirming `Patch_BlackFlash` (AI_CONTEXT §5.8: 6% chance per player-sorcerer melee hit, boosted at low mood, for bonus damage + instant CE refill + the output buff) actually procs in real combat, not just in theory.

### Confirmed working correctly (live testing — Binding Vows)
- Built the **Binding Vow Altar** (god mode direct-spawn) and swore vows via `order_pawn` (a normal right-click float menu — all 6 vows listed correctly: Sacrificial Oath, Unbreakable Body, Overflow, Desperation, Lone Sorcerer, Nightstalker). The job (`JobDriver_SwearBindingVow`) takes real time (~2000 ticks, well over a minute of game-time) before the hediff is granted and the letter fires — this is not instant.
- Tested the **Lone Sorcerer** conditional vow end-to-end: swearing it while near an ally applied `Binding vow: lone sorcerer` at the **"among allies"** (inactive) stage; drafting the pawn and walking him out past the ally-detection range flipped it live to the **"standing alone"** (active) stage. The conditional re-evaluation (`HediffComp_BindingVowConditional`) is working correctly.
- Note: while chasing the revert direction of this test, the pawn's inspect string got stuck reporting **"Watching for targets"** and a subsequent `order_pawn` "Go here" move order silently failed to actually relocate him (position unchanged after a full real-time wait). This looks like a lingering side effect of the unresolved ability-Targeter session from earlier testing (see the tooling-limitation note) rather than a fresh bug — flagging it as a possible interaction worth a human spot-check (does a real player's queued move order actually get silently swallowed while a Targeter is stuck open?), but not asserting it as a confirmed mod bug since it may be purely a RimMolt-side artifact from driving the pawn through an API that can open a Targeter but never close one.

### Confirmed working correctly (live testing)
- **Simple Domain** end-to-end: instant self-cast (no manual targeting needed, consistent with the `Ability_DomainExpansion` "instant self-cast" design), applies `JJK_SimpleDomainActive` with the documented 0.85 `IncomingDamageFactor`, and **correctly collapses involuntarily if the caster leaves its small (radius 3) area** — confirmed by casting it on an undrafted pawn, who wandered out within ~5 seconds and lost the buff, versus a drafted (stationary) pawn who held it indefinitely. This matches `MapComponentTick()`'s "stepping out of the domain collapses it" rule exactly. Worth knowing for players: Simple Domain is useless on an idle/wandering colonist — it only reliably holds while drafted.
- **`DEV: Learn all abilities` / `DEV: Fill` / `DEV: reset all cooldowns` / `+mastery` debug gizmos**: all work as documented, no errors in `Player.log` from granting every technique on one pawn simultaneously or from casting Simple Domain — clean Harmony/C# behavior under a stress condition (one pawn holding all ~20 technique trees at once, which is not how the mod is normally played).
- **Untargeted/self abilities generally**: confirmed `do_thing_action` (no `targetId` needed) works correctly for any ability that doesn't require picking an external target — this includes every Domain Expansion, Reverse Cursed Technique (self-heal), Body Reconstruction, Consume Soul, and toggles like Infinity/Flowing Red Scale. The tooling limitation below applies specifically to abilities requiring an external target.

### F9. Custom cursed-energy stats trigger an "Unhandled case" engine warning for every Human pawn
**Feature:** Cursed energy stat block — `JJK_MaxCursedEnergy`, `JJK_CursedEnergyRegenRateMultiplier`, `JJK_CursedEnergyUsageMultiplier`, `JJK_CTOutput`, `JJK_CTCastTimeMultiplier`, `JJK_CTCooldownMultiplier` ([Stats_CursedEnergy.xml](1.6/Defs/StatDefs/Stats_CursedEnergy.xml)), all grouped under the custom `JJK_CursedEnergy` `StatCategoryDef` (same file, lines 10-14).
**Log evidence (missed in the first log pass — doesn't contain "error"/"exception"):** immediately on loading the save, six consecutive lines:
```
Unhandled case: JJK_MaxCursedEnergy, Human
Unhandled case: JJK_CursedEnergyRegenRateMultiplier, Human
Unhandled case: JJK_CursedEnergyUsageMultiplier, Human
Unhandled case: JJK_CTOutput, Human
Unhandled case: JJK_CTCastTimeMultiplier, Human
Unhandled case: JJK_CTCooldownMultiplier, Human
```
(`JJK_DomainSureHitResist`, the 7th stat in the same file, was not flagged — worth comparing what's different about it, e.g. it lacks `displayPriorityInCategory`.)
**Expected/Actual:** The `StatCategoryDef` itself (`JJK_CursedEnergy`) is a completely standard, correctly-formed custom category (defName/label/displayOrder — the normal pattern any mod uses to add a stat group). This message's `"{statDefName}, {raceLabel}"` format matches a vanilla hardcoded switch-over-known-categories pattern (most likely in Biotech-era pawn/gene stat-display code, since it fires at pawn/save load rather than during any specific menu I opened) that doesn't have a case for a modded `StatCategoryDef` and logs a fallback warning instead of erroring. **I could not pin down the exact call site or confirm whether any stat actually fails to display anywhere** because of it — this needs a human to check, in a normal (non-god-mode) game, whether these 6 stats render correctly and in the right place on a sorcerer's Character/Stats tab and in Biotech's gene-implant/xenotype-creation UI (the most likely place a "known category" switch like this lives).
**Repro:** Load any save with the mod active, check `Player.log` for `"Unhandled case: JJK_"` near the top (right after the mod list loads).
**Fix sketch:** Would need decompiling/checking which vanilla method throws this specific `"Unhandled case: {0}, {1}"` string to know what case list it wants `JJK_CursedEnergy` added to (or whether it's safe to ignore). Flagging primarily so it's tracked rather than silently recurring on every launch.
**Severity: Low** (very likely log noise / minor display-grouping fallback rather than a functional break — none of these stats appeared to be missing anywhere I looked this session — but unverified, so not marked "confirmed harmless").

**Related observation, not a confirmed bug:** the same load produced `Faction leader for Maus is null.` / `Faction leader for Southeastern Butler is null.` / `Faction leader for The Dark Beasts is null.` — i.e. all three JJK factions (Tokyo High, Kyoto High, Curse Users) have no generated leader pawn, despite each `FactionDef` explicitly declaring a `leaderTitle` ("principal", "principal", "cult leader" — [Factions.xml:34,105,163](1.6/Defs/FactionDefs/Factions.xml)), which implies a leader was intended to exist. Vanilla permanent-enemy/hidden factions (mechanoids, etc.) legitimately have no leader and no `leaderTitle` either, so a def that bothers to set a `leaderTitle` but never gets a leader looks like an unintended gap rather than a deliberate "no leader" faction — but I did not have a tool to inspect the in-game Factions tab directly to confirm user-visible impact (a blank/error leader name, a broken "written to the leader" quest interaction, etc.), so this is noted for a human to verify rather than logged as a numbered finding.

---

## Testing-tool limitation encountered (process note, not a mod bug)
1. **Targeted ability casts are unreachable.** RimMolt's `do_thing_action` cannot complete a **targeted** ability cast: activating a targeted cursed-technique gizmo (e.g. "Ratio technique") correctly puts the pawn into RimWorld's normal "Watching for targets" state, but there is no exposed way to feed a confirming click (by thing-ID or by cell) back into that pending Targeter — `do_thing_action`'s `targetId`/`targetX`/`targetZ` are explicitly rejected for this gizmo kind ("This action does not support a separate target"), and `order_pawn` issues a fresh right-click float menu, which is vanilla-equivalent to *cancelling* the targeter rather than confirming it. `world_target` only completes world-map/gravship/pod targeting, not in-map ability targeting. Screen automation (computer-use) was tried as a fallback but the RimWorld process isn't reachable under that name from this environment.
   **Practical effect:** single-target/AoE-target cursed techniques (Ratio, Cursed Speech, Nail Volley, Boogie Woogie, Soul Distortion, Disaster techniques, etc.) cannot be live-cast and observed end-to-end through MCP tooling alone. Untargeted/self/toggle abilities (all Domain Expansions, RCT, Body Reconstruction, Consume Soul, Infinity, shikigami summons) **are** fully testable this way, and melee weapon attacks/animal combat route through a different, working path (`order_pawn` attack orders, or the RimMolt-extra "Auto attack (AI)" `targetGizmo`, confirmed working — see the Round Deer test above).
2. **The vanilla Debug Actions Menu (the "bug" icon / F9 panel) is not reachable either**, only the per-pawn debug *gizmos* added by `Comp_Abilities`'s `CompGetGizmos` (visible via `inspect_thing`) are. This mod registers several genuinely useful `[DebugAction]` entries under a "Rim-Kaisen" category in `JJK_DebugActions.cs` that live in that separate menu, not as pawn gizmos: **"Force open Domain Expansion"**, **"Increase/Decrease sorcerer grade"**, **"Awaken soul mender"**, **"Clear binding vows"**, **"Refill cursed energy (all colonists)"**. None of these were reachable this session. In particular, **"Increase sorcerer grade (+1)"** would have unblocked testing every grade-gated domain and ability (see below) without the slow grind of organic grade XP.
3. **Consequence discovered this session:** the per-pawn `Cursed technique - DEV: Learn all abilities` gizmo (which *is* reachable) grants every ability's *unlock*, but does **not** raise the pawn's sorcerer grade — and TMF's own `acquireRequirement.minLevel` cast-time gate still applies underneath it. Concretely: granting Cattleya (a fresh Grade-4 colonist) every technique and then casting **Malevolent Shrine** (requires `minLevel 4` = Special grade) silently no-ops twice in a row — no hediff, no barrier, no message, no log entry — even after also maxing her Shrine mastery XP to 504 via `DEV: +mastery`, which is a *different* gate (`masteryToOpen`, mostly unused — only Deadly Sentencing sets it per AI_CONTEXT) and not the one actually blocking this. **This is very likely correct engine behavior, not a JJK bug** (the grade gate is doing its job even against a debug bypass) — but it means grade-gated techniques (most domains above Grade 3, Mahoraga, Hollow Purple, Deadly Sentencing's verdicts, etc.) could not be exercised live this session without the inaccessible "Increase sorcerer grade" debug action.

---

## Process incident: loss of the primary test pawn (Chivalsky)
See the Process Log above. Chivalsky ("JJK QA Kit A": Six Eyes + full Ten Shadows roster + Disaster Flames/Tides/Roots + Shrine Dismantle + Limitless) died of pre-existing extreme malnutrition shortly after this session loaded the save, before rescue completed. **No technique from that kit (Six Eyes, all shikigami, Disaster techniques, Shrine, Infinity/Lapse Blue/Reversal Red/Hollow Purple/Teleport) has been tested this session as a result.** Recommend either loading an earlier `JJK_QA_*` save that still has an equivalent kit pawn alive, or rebuilding an equivalent test pawn via genes in a future session.

---

## Runtime stability (whole session)
Zero `JJKMod.*` exceptions, zero Harmony patch failures, and zero new `Player.log` errors/warnings beyond the ones already captured as F1-F9 above, across the entire session: gene grants, `DEV: Learn all abilities` (every technique on one pawn simultaneously — not a normal play configuration), every Domain Expansion attempt (successful and grade-blocked), a full wild-summon → combat → death → tame → dismiss → resummon shikigami lifecycle, Binding Vow altar construction + swearing + a live conditional-trigger flip, a real pirate raid with a `Black flash` proc, god-mode direct-building, and 6+ in-game days of simulation. The mod's C# side held up cleanly under stress conditions well outside normal play.

## Static checks that came back clean
- **Faction setup**: `JJK_TokyoHigh` ("Maus"), `JJK_KyotoHigh` ("Southeastern Butler"), `JJK_CurseUsers` ("The Dark Beasts", Hostile/-100 goodwill as designed) all present and generated correctly on the world map.
- **Runtime/Harmony health**: no `JJKMod.*` exceptions and no Harmony patch-failure lines anywhere in `Player.log` for this session — the C# side is loading and patching cleanly (consistent with AI_CONTEXT's "0 warnings, 0 errors" build state).
- Scanned the **entire** `Player.log` for every line mentioning "JJK" (65 lines total) — the 7 findings above (F1-F7) are the complete set; nothing else was flagged by the engine.

## Features tested so far

*(checklist maintained below)*
- [x] Startup def-loading integrity — full pass via Player.log (F1, F2, F3, F4, F5, F6 found)
- [x] Jujutsu research tree structure/labels — full pass (F7 found; prerequisite chain itself — CursedMaterialsRefinement → CursedToolForging/SorcererTraining → ReverseCursedTechnique → SimpleDomain → DomainExpansionTheory, plus the parallel AdvancedCursedMaterials branch — is internally consistent)
- [x] Faction generation (Tokyo High / Kyoto High / Curse Users) — clean
- [x] Cursed tools — crafting/recipe gating: **F1 LIVE-CONFIRMED** (god mode: built a Smithy, all 7 named tools listed as free/unresearched recipes, one added as a bill with no cost)
- [x] Round Deer shikigami combat: **F2 LIVE-CONFIRMED** (god mode: summoned wild, fought it ~35s, it never landed a real attack; confirmed the tame→dismiss→resummon lifecycle works correctly)
- [x] Simple Domain (cast, persistence-while-stationary, involuntary collapse-on-leaving, voluntary Collapse gizmo): confirmed working; **F8 found** (Collapse gizmo's burnout warning is wrong for this domain type)
- [x] Reverse Cursed Technique (self-heal): confirmed working, including clearing a permanent scar
- [x] Binding Vows (altar build, swearing UI, the Lone Sorcerer conditional trigger): confirmed working
- [ ] Cursed Bio-Ferrite flammability (F3 found via static+log analysis; live confirmation still needs a stack + an ignition source — not attempted this round)
- [ ] Targeted cursed techniques (Ratio, Cursed Speech, Nail Volley, Boogie Woogie, Soul Distortion, etc.) — **blocked**, see tooling-limitation note above
- [ ] Grade-gated content (Malevolent Shrine and other Grade-1+/Special domains, Mahoraga, Hollow Purple, Deadly Sentencing) — **blocked**: both test pawns are Grade 4 (lowest) and the "Increase sorcerer grade" debug action isn't reachable (see tooling-limitation note #2/#3)
- [ ] Six Eyes, Ten Shadows shikigami roster beyond Round Deer, Limitless abilities beyond the domain, cursed spirit incidents, apparel effects (Six Eyes cover, cursed helmet), soul mender awakening, mod settings — not yet reached

## Recommendations for the next session
1. Load a save with a geared-up, **higher-grade** test pawn (or find/expose a way to reach the "Increase sorcerer grade" and "Force open Domain Expansion" debug actions — they're real `[DebugAction]` entries in `JJK_DebugActions.cs`, registered under a "Rim-Kaisen" category in RimWorld's Debug Actions Menu, but that menu isn't reachable through any RimMolt tool found this session). This is now the single biggest unlock: it would open every grade-gated domain/ability (Malevolent Shrine, Mahoraga, Hollow Purple, Deadly Sentencing, etc.) for live testing.
2. Targeted cursed-technique casting still cannot be completed through RimMolt alone (see the tooling-limitation note above) — a human driving the actual target click, or a RimMolt tooling improvement (a way to confirm a pending map-cell/thing Targeter, analogous to `world_target` but for the local map), would unblock Ratio/Cursed Speech/Nail Volley/Boogie Woogie/Soul Distortion/etc.
3. **Always pause immediately (`set_speed action=pause`) right after `load_game` finishes**, before doing anything else — real time keeps passing during tool calls otherwise, which is what cost the earlier part of this session its best test pawn (Chivalsky).
4. Remaining high-value untested areas per `AI_CONTEXT.md` §5: Six Eyes + blindfold apparel interaction, the rest of the Ten Shadows roster (especially Mahoraga's damage-adaptation and near-unkillable-until-one-shot rule), domain clash between two hostile domains, cursed spirit incidents/corpse-spawner, soul mender awakening (`Patch_MenderInsight`), and the Sukuna's Finger influence stacking (currently "a loaded gun with no trigger" per AI_CONTEXT §7.2).
