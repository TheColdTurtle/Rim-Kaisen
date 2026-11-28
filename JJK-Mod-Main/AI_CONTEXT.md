# Rim-Kaisen — AI Context & Handoff Document

> **Purpose.** This file is written for an AI assistant picking up work on this mod
> with no prior conversation history. It describes what the mod *is*, how it is
> *built*, the non-obvious rules that will break your code if you ignore them,
> everything that is *already implemented*, what is *known broken or missing*, and
> a menu of *concrete next features* with implementation sketches.
>
> **Last updated:** 2026-09-15 (expanded mod settings). See `QA_TEST_REPORT.md` and `QA/Settings/REPORT.md` for validation and remaining limitations.
>
> **Read the deploy warning in section 1 before testing anything in-game** - the game does
> not load this folder, and a stale copy already cost one full QA pass.
>
> If you change the mod, update this file in the same pass.
>
> **Standing user preference (2026-09-14):** Shut down RimWorld after development and
> playtesting are finished. Save required QA evidence first, close the game through GABS,
> and verify that it has stopped. Do not leave a test session running unless the user
> explicitly requests it.
>
> **Standing art preference (2026-09-14):** Animal cursed corpses must use the matching
> vanilla animal graphics: panda -> panda, fox -> fox, etc. Do not replace these with
> generated sprites. Mechanical Mechamaru/Absolute/communication artwork is separate.
>
> **Mahoraga preference (2026-09-15):** Prioritize lore over balance. Keep complete
> regeneration after every wheel spin. Basic physical phenomena retain first-spin
> death protection; complex techniques currently remain lethal until fully adapted.
> This distinction is the chosen gameplay interpretation, not a verified universal canon rule.
>
> **Progression preference (2026-09-14):** Keep innate cursed techniques random and
> somewhat rare because they are powerful. Favor developing an existing sorcerer
> over adding reliable chosen-technique acquisition. Existing boss remnants are a
> deterministic exception to review, not permission to add more. No spawn/drop rates
> were changed when recording this preference.

---

### Expanded mod settings (2026-09-15)

`JJKMod.cs` now exposes 19 persistent settings in four scrollable sections with
tooltips and reset. Eleven additions control natural cursed gene chance, mastery
XP, RCT awakening chance, Black Flash chance, ambient/disaster incidents, corpse
chance/threshold/cooldown, ambient pack points and residue drops. Existing defaults
and Scribe keys are retained; numeric inputs are bounded on load and when drawing.
`RimKaisenMod.Settings` resolves the Mod-owned object through GetSettings, so native
reloads cannot leave gameplay reading a stale static copy. Reset mutates that object.
The Listing_Standard layout rect must remain taller than its measured scroll view:
otherwise revealing conditional controls starts invisible columns and collapses height.

Runtime hooks are in JJK_Utils, GameComponent_JJK.AddTechniqueXp, Patch_BlackFlash,
RCTAwakening, MapComponent_CursedSpiritSpawner and both ambient incident workers.
RCT chance is still snapshotted at downing; ongoing corpse cooldowns are unchanged.
Threat scaling applies only to ambient packs and boss escorts, not contract sites.
Localization: `Languages/English/Keyed/JJK_Settings.xml`. Deployment of this change
uses `Tools/Deploy-Settings.ps1` (DLL and new keyed file only); the broader playtest
manifest also includes the new keyed file. Installed DLL/XML hashes match the final
build. Main-menu UI, all 19 settings' persistence/reset, 11 numeric bounds and native
close/save passed; runtime error journal empty. Original settings restored and game
stopped. Gameplay outcomes at nondefault settings have not been combat-playtested.
See `QA/Settings/REPORT.md` for checks.

### Performance fixes (2026-09-15)

Implemented and deployed the low-risk recommendations from live Dubs profiling.
Release build: 0 warnings/errors; 132 distinct runtime checks passed. Actual native
save/load and six combat scenarios completed; final session error query empty.
Domain Update measured 94% cheaper, boss telegraph Update 98%, star movement 53%,
and empty blast queue 96%. Final colony sample sustained about 359 TPS at 3×.
Damage pulses and barrier destruction still spike (about 7 ms and 10–16 ms in
measured cases); their synchronous gameplay behavior was preserved.

Domain visual caches now invalidate on geometry/fog changes and release on domain,
map or game teardown. Preserve paused fog invalidation and the game-lifetime reset.
Boss telegraphs use a spawn/despawn-maintained per-map list. Star movement uses a
transient target index: production mark clearing must call `StarTechnique.Clear`
or otherwise invalidate the index. Candidate eligibility must still be checked live.
Blast queues and hostile snapshots reuse lists while preserving iteration semantics.
Combat QA now rejects missing arenas before recording a trial. Grade 4 curses have
a weak always-usable head attack so loss of teeth cannot leave them without a verb;
the deployment manifest now includes their race XML.

`JJK_DebugPerformanceChecks.cs` provides 28 regression checks and stage/verify
persistence actions. Full measurements, backups, final hashes and test limits:
`QA/Performance/Fixes/REPORT.md`. Installed DLL/XML match the tested workspace.
Settings restored; DPA cleaned up; RimWorld stopped and verified.

### Campaign and presentation expansion (2026-09-14)

All five requested campaign/presentation additions are implemented and deployed.
Player mechanics, exact conditions and evidence are documented in
`QA/CampaignPresentation/REPORT.md`. Release build: 0 warnings/errors. Final
runtime suites: 83 new, 50 expedition, 47 Culling and 36 presentation checks pass.
An actual sealing job resumed from a mid-job save; the captured pawn, anchors and
history entry survived another save/load. A live ability command and screenshots
verified targeting, four domain interiors and directional puppets. The final log
contains no startup/XML/texture/exception errors. RimWorld is stopped, verified.

New runtime files: `CampaignHistory.cs`, `SchoolCampaign.cs`, `SealingCampaign.cs`,
`CampaignPresentation.cs`, `CullingSanctuary.cs`, `JJK_DebugCampaignPresentation.cs`,
`Defs/Misc/CampaignPresentation.xml`, and `JJK_CampaignPresentation.xml` keyed
strings. `Tools/add-campaign-presentation.py` regenerates only those new XMLs.
The deploy manifest includes both; its presentation asset folder includes the
nine new directional PNGs. `Tools/Prepare-DirectionalPuppets.ps1` and
`QA/CampaignPresentation/Art/PROMPTS.md` preserve the built-in image-generation
prompts and preparation workflow. Mechanical pawnkind graphics now use
`Graphic_Multi`; animals retain vanilla artwork.

`ContractKind.Sealing` is appended (old enum values unchanged). Optional deep
`campaign` and `sealing` data live on each contract. School missions transition
the existing `kind` from Investigation to Evacuation to Infestation to Boss on
one persistent site. Snapshot evidence quality at Reveal; keep surviving enemies
when advancing; never allow intermediate `siteCleared` stages to pay.

`SealedEnemyObject` owns the actual live pawn through `ThingOwner<Pawn>` and
`IThingHolder`; do not replace it with a kind-only record or kill the captive.
Sealing objectives deliberately ignore the captive's contribution to Remaining.
Defense time is accumulated only on the selected destination map with a present
colonist; every guard must die before custody is secured. `handedOver` suppresses
escape after securing custody; Claim transfers the live pawn to world storage.

History snapshots use string pawn IDs/names and retain no pawn references. Keep
contract pruning on save; the independent ledger preserves lifetime totals and
up to 2,000 chronological events. New Culling enum values are appended; old bool
fields remain. All new rules, bounties, pressure and site truces are scribed.
Sanctuary protection is reciprocal, stops at disruption, and uses Thing.TakeDamage.

Domain interiors are transient cached meshes with no terrain mutation, clipped
to actual domain geometry and visible cells; release their meshes on collapse.
Ability command wrappers preserve original actions/hover callbacks. Custom preview
radii mirror their implemented effects, not TMF's effectRadius range field.
The generic expedition center fallback now rejects map corners and sealing clears
natural rock from its objective footprint when needed.

### Texture accuracy pass (2026-09-14)

Reviewed the 386 workspace PNGs in contact sheets and replaced six cursed-tool textures using the supplied JujutsuCraft jar and vanilla RimWorld melee art references: FesteringBlade, MeiMeiAxe, Kamutoke, Hiten, KusakabeKatana and OkkotsuKatana. Runtime PNGs remain 256x256 RGBA with their existing paths. Originals, reference notes, generated sources, prompts and visual validation are in `QA/TextureAccuracy/`; see its `REPORT.md` for scope and limitations. `Tools/Prepare-CanonTextures.ps1` recreates the prepared sprites with Windows PowerShell Desktop. The six texture paths are included in the deployment manifest. Release build passed with 0 warnings/errors using `--no-restore`. This art pass has **not been deployed or tested in-game**; the installed copy remains separate.

### Deeper sorcery expansion (2026-09-14)

Follow-up (2026-09-15): the same six requested systems were already present. Fixed
protection breach to use actual `Pawn.PostApplyDamage` damage, confrontation victory
to preserve longer suppression, rapid residual recast coalescing and stale trail
validation, and Listing_Standard column overflow in the development panel. Added six
regression assertions: final 70 sorcery +20 combat checks pass; old save retains
14/14 checked fields. UI top/bottom reviewed, no runtime errors, DLL deployed with
backup and hash verification, RimWorld stopped. Source/assembly backups, evidence,
limits and exact SHA-256: `QA/SorceryDevelopment/Followup/REPORT.md`.

All seven requested sorcery additions are implemented and deployed. Open the new
**Sorcery development** gizmo or the dossier button. See README and
`QA/SorceryDevelopment/REPORT.md` for exact costs and verified behavior.

New runtime sources: `SorceryDevelopment.cs`, `SorceryDevelopmentWindow.cs`,
`SorceryBonds.cs`, `ResidualTracking.cs`, `VesselDevelopment.cs`, and
`JJK_DebugSorceryDevelopment.cs`. Definitions and keyed strings live in
`1.6/Defs/Misc/SorceryDevelopment.xml` and
`Languages/English/Keyed/JJK_SorceryDevelopment.xml`; both are in the deploy manifest.
`Tools/add-sorcery-development.py` regenerates these XML files only.

`GameComponent_SorceryDevelopment` deep-saves per-pawn records, including reference
targets, cooldowns, resolve, rescue deadlines, per-tree exclusive domain refinements
and limited inheritance pairs. `ActiveDomain.refinement` is a saved opening snapshot;
never alter shared DomainExtension defs. Condensed geometry uses `ActiveDomain.Radius`.
Fortified barriers increase **clash mastery** by 25%, costing 20% extra upkeep:
the original domain wall def is indestructible, so physical damage reduction would
have no benefit. Economical upkeep and condensed/economical sure-hit modifiers
are applied directly in the manager. Simple Domains retain their old behavior.

Close-range and spoken vows gate targeting, activation, and all declared TMF/custom
Start methods to prevent a lost voice or moving target bypass during warmup. Spoken
preparation disables instant actions and adds 180 ticks. Protection and reveal output
use `StatPart_SorceryDevelopment`; reveal's reciprocal counterplay is scoped to the
specific caster/listener pair. Vow rituals now save their chosen def on the driver;
the protected pawn uses job target B, surviving a save during the ritual.

Weapon bonds are saved on the existing physical `Comp_CursedTool` (now partial).
Wielding accrues on loaded maps, and practice/signature hits have independent
600-tick limits. Permanent inheritance uses a fixed compatibility table and cannot
chain, stack onto one heir, or consume a donor twice. Only real allied bonded summons
receive its hediffs. Existing dog Totality is unchanged.

Residual samples save cast time separately from trail sample time so movement cannot
refresh a cast forever; storage is capped at 256 samples/map. Tracking actual jobs
can create a vanilla Site with `JJK_ResidualCamp` and a five-day timeout. Investigation
detection reveals the location of the existing clue, without granting investigation
credit. Vessel rescue deadlines persist after natural possession recovery; the
rescuer must complete the anchor job. Conscious vessels wait during the ritual.

Validation: 64 new checks, 20 combat checks, 24 progression checks and 66 existing
feature checks pass. The old feature suite now correctly expects local Accept to
reject expedition-only Investigation/Evacuation/Haunting. Fourteen state assertions
pass after save/load. Actual spoken casting, protection ritual, internal confrontation,
rescue, and multi-node trail jobs were resumed from a mid-job save; a discovered camp
generated three hostile defenders. Release build: 0 warnings/errors. Long campaign
balance and exhaustive cross-mod interactions remain unmeasured.

## 1. Identity & Environment

### Colony life expansion (2026-09-14)

All eight colony/world additions are implemented and deployed: see
QA/ColonyLife/REPORT.md and the README's Colony life and world content section.
New runtime files: ColonyBarriers.cs, ColonyMissions.cs, ColonySchool.cs,
RivalSorcerers.cs, JJK_DebugColonyLifeChecks.cs, Defs/Misc/ColonyLife.xml,
and Languages/English/Keyed/JJK_ColonyLife.xml.

Integration changes are in JujutsuContracts.cs, ExorcismExpeditions.cs, and
JujutsuWindows.cs. ContractKind values 0–3 are unchanged; Investigation,
Evacuation and Haunting were appended and are expedition-only. ColonyMissionData
is deep-saved on the contract. Objective completion for these kinds is deliberately
independent of the old unconditional Remaining==0 gate: concealed curses cannot
auto-complete; evacuations can finish with enemies alive; hauntings require the
condition-breaking ritual. Preserve these branches when editing contract evaluation.

GameComponent_ColonyLife owns school records, Gojo/Zenin/Kamo standings, visiting
instructor state, and deep-owned returning rival pawns. Supervising mentors are
recorded alongside students on each contract; both must return home for credit.
Rivals physically reach the map edge before entering storage; never regenerate
them from their pawnkind on return. Their injuries, identity and mastery persist.
Rival pawnkind selection does not alter the ordinary colony talent-generation rate.

Vaults use normal storage, filtered to dangerous relics, Sukuna fingers and sealed
mission objects. Research work below 75% seal integrity costs 20 CE. Curtain fuel
is consumed explicitly; its refuel comp must have consumeFuelOnlyWhenUsed=true.
Barrier doors enforce restrictions at movement time as well as PawnCanOpen, so an
allowed pawn opening a door does not let blocked pawns follow through.

Verification: Release build 0 warnings/errors; 87 colony-life checks and 50 existing
expedition checks passed, plus actual class, maintenance, investigation, offering,
evacuation and ritual jobs. Mid-class and mid-ritual save/load and held-rival identity
were tested. Full-season balance remains unmeasured. Deployment manifest includes
the new XML and language file. The game was closed after testing.

| Field | Value |
|---|---|
| Mod name | **Rim-Kaisen** (a Jujutsu Kaisen total conversion) |
| Project root | `D:\Modding\Rimworld\JJK-Mod-Main` |
| packageId | `JJKMod.RimKaisen` |
| C# namespace | `JJKMod` |
| Def prefix | `JJK_` (every single def) |
| Mod class | `RimKaisenMod` (deliberately NOT `JJKMod` — namespace/class name collision) |
| RimWorld version | **1.6 only** (`LoadFolders.xml` maps everything under `1.6/`) |
| Output assembly | `1.6/Assemblies/JJKMod.dll` |
| Source inventory | 69 definition XML files; 111 C# files (2026-09-14) |

### Hard dependencies
`brrainz.harmony`, `Ludeon.RimWorld.Biotech`, `Ludeon.RimWorld.Anomaly`,
`Taranchuk.TaranMagicFramework`. Royalty is optional according to About/About.xml.
Research uses normal benches on the **Jujutsu** tab, not Dark Study. Ideology is optional:
six Jujutsu memes/presets/precepts/gatherings load only when that DLC is active.

### Build
```bash
cd "D:/Modding/Rimworld/JJK-Mod-Main/1.6/Source" && dotnet build -c Release
```

### Deploy and verify the actual active mod
As verified through GABS `list_mods` on 2026-09-13, the active copy is
**`D:\Games\steamapps\common\RimWorld\Mods\JJK-Mod-Textured`**.
The former `Mods/JJK-Mod-Main` directory no longer exists. Never assume a saved
path is still active: query the loaded package `jjkmod.rimkaisen` first.

The textured copy initially had an identical DLL and all matching Def files,
but has artwork absent from this workspace. **Preserve that artwork.**
`Tools/Deploy-Playtest.ps1` deploys the explicit runtime files changed in this
combat, progression and six-system expansion passes, checks the target package ID, requires the game to be stopped,
backs up replaced files under this workspace's `QA/DeploymentBackups`, and verifies
SHA-256 hashes. Extend its file manifest when adding more runtime files; it is
not a general full-mod synchronizer. Do not leave backup mods inside `Mods/`.

- References TMF at `D:\Modding\Rimworld\Taran Magic Framework\1.6\Assemblies\TaranMagicFramework.dll`
  (hard-coded `HintPath` in `JJKMod.csproj` — change it if TMF moves).
- RimWorld/Unity refs come from NuGet (`Krafs.Rimworld.Ref`), plus `Krafs.Publicizer`
  publicizing both `Assembly-CSharp` and `TaranMagicFramework`.
- **Always build before reporting done.** Target is 0 warnings / 0 errors.

### Reference material (outside the repo)
- `D:\Modding\Rimworld\Docs\design_doc_full.txt` — the v2.0 design doc the mod follows.
- `D:\Modding\Rimworld\Docs\Rim-Kaisen_Cursed_{Techniques,Items,Spirits}_Canon_Comparison.docx`
  — canon-vs-mod comparison docs; source of several implemented punch-list items.
- `D:\Modding\Rimworld\Naruto-Mod-main (1)` — the reference TMF mod this one is modeled on.
  **When unsure how to use TMF, read the Naruto mod.**
- `.docx` extraction trick (no pandoc available): Python `zipfile` → read `word/document.xml`
  → strip tags with regex → **write output to a file with `encoding='utf8'`**
  (printing to stdout throws `UnicodeEncodeError` under cp1252).

---

## 2. TaranMagicFramework (TMF) Architecture

Everything ability-shaped runs on TMF. The hierarchy:

```
AbilityResourceDef   = the energy pool          -> JJK_CursedEnergy
AbilityClassDef      = the discipline           -> JJK_CursedTechniques  (holds all trees)
AbilityTreeDef       = one cursed technique     -> JJK_CT_Shrine, JJK_CT_Limitless, ...
AbilityDef           = one move (= one gizmo)   -> JJK_Cleave
AbilityTierDef       = that move's stats/gating -> JJK_Cleave_Tier1
```

- **Custom behavior** = a C# subclass of `TaranMagicFramework.Ability` (or `Ability_Toggleable`),
  named in the AbilityDef's `<abilityClass>`.
- **Pure-XML moves** use `abilityClass = TaranMagicFramework.Ability` plus a
  `VerbPropertiesAbility` / `Verb_ShootAbility` that fires a projectile. Most damage
  moves are pure XML; only special mechanics need C#.
- **Granting**: a GeneDef or TraitDef carries a `TaranMagicFramework.AbilityExtension`
  modExtension with `abilityClasses` (grants the meter/discipline) and/or `abilityTrees`
  (grants one technique), plus `countAsActive`.
- `AbilityResource` exposes `.energy` and `.MaxEnergy`.
- Access the pawn's class: `pawn.GetComp<CompAbilities>().GetAbilityClass(JJK_DefOf.JJK_CursedTechniques)`.

### Required C# aliases
`TaranMagicFramework.Ability` and `AbilityDef` collide with RimWorld's own types. Every
file that touches them needs:
```csharp
using Ability = TaranMagicFramework.Ability;
using AbilityDef = TaranMagicFramework.AbilityDef;
```

### AbilityTierDef fields used in this mod
`energyCost`, `cooldownTicks`, `castDurationTicks`, `effectRadius` (**doubles as *range* for
custom non-projectile abilities**), `requireLineOfSight`, `targetingParameters`,
`verbProperties` (+ `burstShotCount`, `ticksBetweenBurstShots`), `maxEnergyOffset`
(reserve held by a toggle), `autoGain`, `acquireRequirement`
(`minLevel` / `requiredGenes` / `requiredTraits`), `cannotBeActiveWithHediffs`,
`aiAbilityWorker` (`TaranMagicFramework.AIAbilityWorker_TargetHostile` makes NPCs cast it).

### Ability class level == sorcerer grade
`Patch_AbilityClass_Init` binds the `JJK_CursedTechniques` class level to the pawn's grade,
so `acquireRequirement > minLevel` gates moves by grade:

| minLevel | Grade |
|---|---|
| 0 | Grade 4 |
| 1 | Grade 3 |
| 2 | Grade 2 |
| 3 | Grade 1 |
| 4 | Special |
| 5 | Calamity |

Player pawns use tracked grade XP; **non-player pawns use their pawnkind's authored grade**
(`PawnKindSorcererExtension.grade`), falling back to a `combatPower/80` estimate.

---

## 3. CRITICAL GOTCHAS (read before writing code)

These have each cost real debugging time. Violating them causes compile errors,
silent no-ops, or wrong behavior.

1. **`Impact` on projectiles must be `public override`, not `protected`.**
   In this setup (publicized assemblies) `Bullet.Impact(Thing, bool)` and
   `Projectile_Explosive.Impact` are public. Writing `protected override` = **CS0507**.
   Same is true for `JobDriver.MakeNewToils` and `IncidentWorker.CanFireNowSub`.

2. **`AdjustedCooldown` is not virtual and not accessible.** To change a cooldown at
   runtime, read the base from `def.abilityTiers[0].cooldownTicks` and call the instance
   method **`SetCooldown(int)`** after the cast. (See `Ability_BoogieWoogie`.)

3. **`CompProperties_UseEffect` subclasses need `new` on the `Props` property**
   (`public new CompProperties_Foo Props => ...`) or you get **CS0108**.

4. **Solid body parts never bleed.** RimWorld gives bony parts (Jaw, skull) only "crack"
   injuries regardless of damage def. Cursed Speech originally damaged the *jaw* and
   never bled. The **Tongue** is fleshy but vanilla ALSO sets its bleedRate to zero. It governs Talking capacity (not a StatDef),
   so strain feeds back into the technique's own power. Use the dedicated vocal-strain injury for bleeding.

5. **Biotech genes are humanlike-only.** Animal-intelligence boss curses *cannot* use
   gene-granted TMF abilities. That is why bosses cast through a scripted comp
   (`CompBossCurse`) and open domains by calling
   `MapComponent_DomainManager.Open(Pawn, AbilityDef)` directly.

6. **Adding a gene or trait at runtime does NOT make TMF rescan ability sources.**
   You must call `pawn.GetComp<CompAbilities>()?.RecheckAbilities()` afterwards or the
   gizmos never appear. (`Gene_CursedTechnique` and `MenderInsightUtil.Awaken` both do this.)

7. **Projectile-based abilities can be dodged; "instant" effects cannot.** Cursed Speech
   was originally projectiles and could never hit a moving target — it was converted to
   custom instant `Ability` subclasses. If an effect is *supposed* to be unmissable,
   do not use a projectile.

8. **Default cast time is 120 ticks.** Anything meant to feel fast must set
   `castDurationTicks` explicitly (fast moves in this mod use 8–20).

9. **`Stun` damage def: the damage amount is stun TICKS, not HP.**

10. **`requiredTraits` AND/OR semantics are unverified.** Never list more than one trait in
    an `acquireRequirement`. Gate on a single trait, or gate via the *tree* unlock instead
    (a tree with `unlockedByDefault=false` is already trait/gene-gated, so a redundant
    per-ability trait gate can lock out legitimate holders — this exact bug bit the
    soul mender vs. self-heal interaction).

11. **`<comps>` lists APPEND across `ParentName` inheritance.** Never put a tunable comp on
    an abstract weapon base — every child would stack a duplicate. `JJK_CursedToolBase`
    deliberately declares no `Comp_CursedTool`; each weapon declares its own.

12. **Apparel does not reliably fire `ThingComp.Notify_Equipped`.** `Comp_EquippedHediff`
    therefore *also* Harmony-patches `Pawn_ApparelTracker.Notify_ApparelAdded/Removed`.
    Both paths are idempotent.

13. **Harmony binds postfix parameters by NAME.** `Patch_TendUtility_MenderInsight` relies on
    `TendUtility.DoTend(Pawn doctor, Pawn patient, Medicine medicine)`. Do not rename those.

14. **Scribe pattern for per-pawn dictionaries** (used ~6× in `GameComponent_JJK`):
    `Scribe_Collections.Look(ref dict, "name", LookMode.Reference, LookMode.Value, ref keysWorking, ref valuesWorking)`
    plus a `PostLoadInit` block that null-initializes and then
    `dict.RemoveAll(kvp => kvp.Key == null)` to drop unresolved pawn references.

15. **Shell note.** The environment's primary shell is PowerShell but a Bash tool is
    available. `cd` inside a Bash call changes the session's working directory — use
    absolute paths.

---

## 4. Conventions

- **Comments explain *why*, not *what*.** The codebase is heavily commented in this style
  (e.g. "def `<comps>` lists APPEND across inheritance, so a shared base comp would stack
  a duplicate"). Match it. Every non-obvious constant should say why it has that value.
- **Descriptions must match mechanics.** A full audit was performed specifically to remove
  descriptions that promised behavior the code did not implement. Do not reintroduce that
  drift: if you write a description, implement it, and if you change a mechanic, update
  every description and gene blurb that mentions it.
- **Prefer generic, data-driven ability classes over one class per move.** Existing reusable
  classes: `Ability_ToggleHediff`, `Ability_SelfBuff`, `Ability_StunTarget`,
  `Ability_StrikeTarget`, `Ability_SummonShadow`, `Ability_ToggleHediff`. Most new moves
  should be **pure XML** using these plus a modExtension.
- **All user-facing strings go through Keyed XML**
  (`Languages/English/Keyed/JJK_Keys.xml`), never hard-coded.
- **Memory file**: long-term project notes live at
  `C:\Users\User\.claude\projects\D--Modding-Rimworld-JJK-Mod-Main\memory\project_jjk_mod.md`
  and are appended after each feature.

---

## 5. Implemented Systems

### 5.1 Cursed energy & sorcerer grade
- **Stats** (`Defs/StatDefs/Stats_CursedEnergy.xml`): `JJK_MaxCursedEnergy`,
  `JJK_CursedEnergyRegenRateMultiplier` (has `StatPart_MoodCEBonus` - low mood raises regen,
  "curses are born of negative emotion"), `JJK_CursedEnergyUsageMultiplier`, `JJK_CTOutput`,
  `JJK_CTCastTimeMultiplier`, `JJK_CTCooldownMultiplier`, `JJK_DomainSureHitResist`.
- **Reserve genes** (`GeneDefs_Reserves.xml`): Shallow / Average / Deep / Bottomless / Abyssal.
  A reserve gene is what makes a pawn a sorcerer - it force-adds the `JJK_Sorcerer` trait,
  which grants the `JJK_CursedTechniques` ability class (the meter).
- **Grades** (`JJK_GradeUtility.cs`): `enum SorcererGrade { Grade4=0, Grade3, Grade2, Grade1, Special, Calamity }`.
  Grade XP accrues from casting (3/cast) and kills (`combatPower * 0.1`, capped 1-500). Grade
  drives a hediff (`Hediffs_Grade.xml`) scaling max CE and CT output, and drives TMF class level.
- **State store**: `GameComponent_JJK` holds per-pawn `gradeXp`, `calamityUnlocked`, `tenShadows`,
  `techniqueMastery`, `storedSouls`, `absorbedCurses`, `menderInsight`.

### 5.2 Cursed techniques - 20 gene trees + RCT + Simple Domain
Each technique = one `AbilityTreeDef` + one `JJK_CT_Gene_*` gene that grants it.

| Tree | Canon owner | Notes |
|---|---|---|
| `JJK_CT_DisasterFlames` | Jogo | + Maximum: Meteor (grade 1) |
| `JJK_CT_DisasterTides` | Dagon | |
| `JJK_CT_DisasterPlants` | Hanami | |
| `JJK_CT_BloodManipulation` | Kamo | + Supernova, Flowing Red Scale toggle |
| `JJK_CT_Shrine` | Sukuna | Dismantle / Cleave / Spiderweb / Divine Flame |
| `JJK_CT_Limitless` | Gojo | Infinity, Lapse Blue, Reversal Red, Hollow Purple, teleport |
| `JJK_CT_TenShadows` | Megumi | 10 shikigami + taming system |
| `JJK_CT_CursedSpeech` | Inumaki | instant/unmissable, scales with Talking, strains the tongue |
| `JJK_CT_StrawDoll` | Nobara | nail stacking into Hairpin detonation |
| `JJK_CT_Ratio` | Nanami | Line Segment mark, melee strike, delayed Collapse |
| `JJK_CT_BoogieWoogie` | Todo | position swap, needs 2 hands, manipulation-scaled cooldown |
| `JJK_CT_IdleTransfiguration` | Mahito | transfigure, store, hurl or redeploy souls |
| `JJK_CT_Projection` | Naoya | 24-frame toggle, Frame Freeze, Top Speed Punch |
| `JJK_CT_StarRage` | Yuki | virtual mass + Garuda summon |
| `JJK_CT_SpiritManipulation` | Geto | absorb curses (cap 25), release, Maximum: Uzumaki |
| `JJK_CT_IceFormation` | Uraume | Ice Spear / Frozen / Ice Fall |
| `JJK_CT_Amber` | Kashimo | lightning + "Turn Up the Volume" trance |
| `JJK_CT_AuspiciousBeasts` | Ino | Kaichi / Reiki / Kirin / Ryu |
| `JJK_CT_BlackBird` | Mei Mei | Bird Strike burst + crow flock |
| `JJK_CT_DeadlySentencing` | Higuruma | Judgement verdicts + Executioner's Sword |
| `JJK_CT_NewShadowStyle` | Kusakabe | GENE-FREE, scroll-learned, scales with Melee skill |
| `JJK_CT_RCT` | - | trait-gated: self-heal + (soul mender) outward heal and exorcism |
| `JJK_Domain_SimpleTree` | - | Simple Domain, scroll-learned |

Notable technique mechanics:
- **Cursed Speech** scales every effect by actual Talking capacity (clamped 0-2.0), and each word
  adds a fractional `JJK_CursedSpeechCut` injury to the **Tongue** via `voiceStrain`
  (0.5 / 1 / 2 / 3 for Don't Move / Blast Away / Crush / Explode). The tongue has only 10 HP,
  and tongue damage lowers Talking, which weakens future speech - the spiral is intentional.
- **Straw Doll**: the `JJK_NailsEmbedded` hediff's *severity is the nail counter*
  (max 20, decays -8/day). Hairpin detonates one target; Hairpin: Resonance detonates every
  nailed pawn on the map. Nobara's hammer embeds nails on melee hits.
- **Idle Transfiguration**: transfigures **hostile** humanlikes only - guarded so a misclick
  cannot destroy a downed colonist - into caster-friendly `JJK_TransfiguredSoul` pawns, which
  can be banked and later hurled as living projectiles or redeployed as summons.
- **Cursed Spirit Manipulation**: absorption requires the curse be **downed** OR **2+ grades
  below** the user; previously released owned curses can be recalled without the grade contest.
  Roster cap 25. Actual individuals are stored, preserving injuries and abilities. Maximum:
  Uzumaki consumes the chosen sacrifices (default all); damage scales with summed combatPower
  and radius with consumed count. See 6.8 for persistence and combat-order details.
- **Reverse Cursed Technique**: self-heal 25 pool / 50 CE. The rare `JJK_SoulMender` trait adds
  **RCT: Mend** (heal another pawn) at 20 pool / 80 CE - deliberately **exactly half the healing
  per point of cursed energy**, longer cooldown, touch range. Keep that ratio if retuning.

### 5.3 Domain Expansion
- `Ability_DomainExpansion` + `MapComponent_DomainManager` (808 lines - the largest file).
- `DomainExtension` fields: `barrierColor`, `closed`, `radius`, `pulseDamage`, `pulseAmount`,
  `pulseIntervalTicks`, `pulseStun`, `pulseStunTicks`, `pulseIgnoresArmor`, `pulseOnlyMoving`,
  `maxLingerStunTicks`, `upkeepPerTick`, `sureHitStrain`, `masteryToOpen`, `summonKinds`,
  `summonCountEach`, `summonTamedShadows`, `isSimpleDomain`, `simpleDomainIntegrity`,
  `activeHediff`, `minMaxCE`.
- 12 domains. Standard gate at minLevel 3 (Grade 1), advanced at 4 (Special).
  **Deadly Sentencing is the deliberate exception**: minLevel 2 + `masteryToOpen 500`
  (Higuruma is a prodigy who mastered his domain absurdly early).
- Distinct pulse identities: Unlimited Void is stun-only; Time Cell Moon Palace only strikes
  pawns that are **moving**; Self-Embodiment of Perfection ignores armor; Glacial Hoarfrost
  does damage + rolling stun; Deadly Sentencing binds without wounding.
- **Simple Domain** is the universal defensive counter (scroll-learned, no grade gate): it
  neutralizes hostile sure-hit until its `simpleDomainIntegrity` is ground down by the
  attacking domain's `sureHitStrain`.
- **Domain clash** resolves on `GetEffectiveMastery` = accumulated technique XP + grade baseline
  (400/grade), so a dedicated low-grade veteran can out-clash a high-grade novice.
- Closed domains spawn real `JJK_DomainBarrier` buildings (`DomainBarrierDoor`), which needed a
  patch so they never auto-hold-open the way vanilla doors do when something sits in the cell.
- `JJK_DomainSureHitResist` scales pulse damage *and* stun down per victim (cursed helmet 15%).

### 5.4 Shikigami - Ten Shadows, and reused elsewhere
- `ShikigamiDef` is **tree-agnostic** (keyed per-def in `TenShadowsData`), so the same system
  powers Garuda (Star Rage), Kaichi and Ryu (Auspicious Beasts) and the crow flock (Black Bird)
  with `needsTaming = false`.
- Ten Shadows proper: a shadow's first summon is **hostile** and must be defeated to tame it;
  a tamed shadow that dies is **lost forever** (`losableOnDeath`, exempted for swarm types like
  rabbits and crows). Divine Dogs need no taming and merge into Totality if one is lost.
  Mahoraga has a 90,000-tick taming window.
- `Comp_MahoragaAdaptation`: the Wheel learns explicit phenomena, separate from vanilla
  damage definitions. Three spins at seven seconds each by default. Every spin heals
  all injuries, restores missing parts and removes blood loss. Basic physical phenomena
  cannot kill after one spin; complex techniques can kill through partial resistance.
  `MahoragaPhenomena.cs` and `Defs/Misc/MahoragaAdaptation.xml` author 50 groups, including
  separate Shrine slashes/Divine Flame and Blue/Red/Purple/Infinity/Unlimited Void.
  Direct casts, projectiles, delayed explosions, fields, domains and boss patterns retain
  source identity. Controls teach adaptation without damage; fully learned Infinity can
  be crossed by that Mahoraga's own contact attacks. Inspect progress and the scrollable
  **Wheel adaptations** gizmo. Save/load retains the living summon; recall resets it.
  Legacy DamageDef progress migrates to conventional categories only. Unknown damage
  retains its own fallback key, with no early death protection by default.
  XML race knobs: `fullHealOnSpin`, `basicDeathProtection`, `complexDeathProtection`,
  `maxLevel`, `adaptDelayTicks`; individual phenomenon defs override `spins`, `delayTicks`,
  and `basic`. See `QA/Mahoraga/IMPLEMENTATION.md` for tests and limitations.
- **Dismiss gizmo** (`Patch_Pawn_GetGizmos_DismissSummon`) on any player-owned bonded summon:
  removes the bond hediff, routing through `Hediff_ShikigamiBond.PostRemoved` for a clean
  return to the shadows - **not** a death, so the shadow is not lost.

### 5.5 Cursed spirits, bosses & incidents
- Graded curse races Grade4 through Special (`Races_CursedSpirits.xml`), plus Winged (fast
  fragile skirmisher), Carapace (slow armored siege-breaker), Finger Bearer (special-grade
  mini-boss).
- `CursedSpiritExtension`: `grade`, `residueOnExorcise`, `uniqueBoss`, `bossDrop`.
- Exorcism (in `Patch_Pawn_Kill`) destroys the corpse, drops **cursed residue**, and drops
  `bossDrop` when set. Finger Bearers drop a **Sukuna's Finger**.
- **Disaster Curses** (`Races_DisasterCurses.xml`): Jogo, Hanami, Cursed Womb -> Dagon, Mahito.
  - `CompBossCurse` = scripted projectile attacks on cooldown, plus opening a real Domain
    Expansion when enough hostiles are near. This exists because genes are humanlike-only,
    so animal-intelligence bosses cannot use gene-granted TMF abilities.
  - `CompPhaseShift` = HP-threshold transformation (Womb becomes Dagon at 60% HP; Mahito gains
    `JJK_InstantSpiritBody` at 35%).
  - Each **final** form drops a technique remnant (`CompUseEffect_ImplantGene`) - the main
    in-game way for a colonist to *learn* a cursed technique. Killing the Womb before it
    matures forfeits the Tides remnant: **intentional risk/reward, confirmed by the user,
    do not "fix" it.**
  - `uniqueBoss` excludes bosses from generic spawn pools (`CursedSpiritUtil.CurseKinds()`).
    Deliberate exception: Geto's absorb can still take a downed boss.
- Incidents: `JJK_CursedSpiritManifestation`, `JJK_DisasterCurseAssault` (ThreatBig, minPoints
  1600, earliest day 40, refire 25). `MapComponent_CursedSpiritSpawner` can birth curses from
  corpses (toggleable in mod settings).
- **Kenjaku storyteller** (`StorytellerComp_Kenjaku` + `Patch_KenjakuMoodEscalation`): scales
  threat points by average colonist mood - a thriving colony faces markedly bigger raids, a
  struggling one gets slack. Plus flavor letters.

### 5.6 Items & equipment
**Cursed tools (20 weapons).** All on-hit behavior is data-driven through
`CompProperties_CursedTool` (14 hooks across 18 tuning fields), applied in `Patch_CursedTool` (postfix on
`Verb_MeleeAttackDamage.ApplyMeleeDamageToTarget`). Available hooks:
`ceOutputScaling`, `spiritBonusFactor`, `sealsTechnique`/`sealTicks`, `bypassesInfinity`,
`heavenlyRestrictionSoulFactor`, `ratioMarkBonusFactor`, `nailsPerHit`,
`noTechniqueBonusFactor`, `disruptsTechnique`/`disruptTicks`, `stunOnHitTicks`,
`maxCEScalingFactor`, `knockbackCells`, `energyOnKill`/`energyOnKillMinGrade`,
`shikigamiFrenzyHediff`/`shikigamiFrenzyTicks`.
**Adding a new named tool should be pure XML** unless it needs a genuinely new hook.

Named tools and their identities:
- *Inverted Spear of Heaven* - seals the victim's technique on hit, pierces Infinity, and
  **suppresses its own wielder's** cursed energy while held.
- *Black Rope* - a deliberate **sidegrade**, not a duplicate: it degrades output and regen
  (a debuff) rather than hard-sealing, and its interference also reaches through Infinity.
- *Split Soul Katana* - armor-ignoring soul damage **only** for a heavenly-restricted wielder.
- *Hiten* - Grade 1+ wielder refunds 30 CE per kill. *Black Sword* - kills frenzy your shikigami.
- *Slaughter Demon* - knockback. *Kamutoke* - canon name (not "Supreme Martial Solution"),
  lightning stun. *Nanami's blunt sword* - bonus vs. a 7:3 marked target. *Nobara's hammer* -
  embeds nails. *Kusakabe's katana* - bonus when the wielder has **no** cursed technique.
  *Okkotsu's katana* - scales with max CE. Plus Playful Cloud, Nyoi Staff, Mei Mei's axe,
  Dragon-Bone, Festering Blade, Sword of Extermination, and 3 craftable standard tools.

**Apparel**: Tokyo/Kyoto uniforms, cursed robe/vest/coat, sorcerer cap, cursed helmet
(`JJK_DomainSureHitResist` 0.15), sorcerer's sash (endgame), and the **six eyes cover**, which
applies `JJK_Blindfolded` (-100% Sight): blinding for an ordinary pawn, nearly free for a Six
Eyes bearer whose ocular organs grant +150% sight each.

**Consumables**: cursed energy talisman (+120 CE), **Sukuna's Finger** (+400 grade XP, stacking
`JJK_SukunaInfluence`, 25% forced Berserk), 4 technique remnants, 4 scrolls (Simple Domain,
New Shadow Style, Falling Blossom Emotion, Domain Amplification). All four existing scrolls
now have research-gated writing recipes; they teach learned skills, not innate genes.

**Materials/production**: cursed residue refines into cursed steel / cloth / leather /
devilstrand / bioferrite at the Cursed Materials and Cursed Apparel benches, gated behind the
eight normal-bench research projects on the Jujutsu tab (`Research_DarkStudy.xml`; its historical filename is unchanged).

### 5.7 Binding vows
`BindingVowDef` + `CompBindingVowStation` on the `JJK_BindingVowAltar` + `JobDriver_SwearBindingVow`.
Seven vows: three permanent stat trades (Sacrificial Oath, Unbreakable Body, Overflow) and four
**conditional** vows driven by `HediffComp_BindingVowConditional` (Desperation below 40% health,
Lone Sorcerer with no ally within 12 tiles, Nightstalker at night, Overtime). Overtime
multiplies CT output by 0.8 from 08:00–18:00 local time and by 1.2 outside those hours.

### 5.8 Everything else
- **Black Flash** (`Patch_BlackFlash`): 6% on a player sorcerer's melee hit (+4% at low mood)
  for bonus damage, an instant CE refill, and the `JJK_BlackFlashSurge` output buff.
- **Infinity** (`Patch_Infinity`): nullifies incoming damage while `JJK_Infinity` is up and the
  pawn is not sealed; only `bypassesInfinity` weapons reach through.
- **Six Eyes** (`Gene_SixEyes`): installs ocular organ hediffs; 99% cost reduction
  (`JJK_CursedEnergyUsageMultiplier` x0.01) plus output/regen bonuses. Quest-only, cannot roll.
- **Heavenly Restriction**: `JJK_PhysicalPerfection` (zero CE, superhuman body) and
  `JJK_BodyFragility` (double output, frail body).
- **NPC sorcerers**: `PawnKindSorcererExtension` (`sorcererChance`, `reserve`, `grade`,
  `techniqueCount`, `allowFlagshipTechniques`, `guaranteedTechniques`). Flagship techniques
  (Limitless, Shrine, Ten Shadows, Idle Transfiguration, Spirit Manipulation) are gated so
  grunts cannot roll them. Factions: `JJK_TokyoHigh`, `JJK_KyotoHigh`, `JJK_CurseUsers`
  (permanent enemy).
- **Mod settings** (`RimKaisenMod` / `JJKModSettings`): random cursed genes on pawn gen,
  mood-scales-CE, enemy AI domains, corpse curses, grade XP factor, gizmo size factor,
  combat sound cues and combat overlays (the latter two default true and are saved).
- **Debug actions** (`JJK_DebugActions`): force-open Domain Expansion, refill cursed energy,
  awaken soul mender, and more. Plus a god-mode-only per-technique "+mastery" gizmo.

---

## 6. Recent Work Log (most recent first)

### 6.19 Campaign balance screening and fixes (2026-09-14)

User requested a campaign balance check across the mod, with dev tools permitted.
Report: `QA/CampaignBalance/REPORT.md`; full runtime/derived tables and logs are in
the same folder. **Do not describe this as a fully balanced or full-season campaign.**

Implemented:
- `CampaignBalance.cs`: saved `CastPracticeAllowance`, 40 paid activations per pawn
  per rolling 60,000 ticks, shared across all trees. Default rewards remain 3 grade
  XP/2 mastery, so 120 base grade XP/80 mastery maximum from casting per window.
  Grade-XP setting still applies. `GameComponent_JJK.castPractice` is Reference/Deep
  scribed and cleans destroyed keys. Old saves start with an unused allowance.
- `Patch_Ability_Cast` still accounts on TMF RegisterCast. Free controls earn no XP;
  successful `Ability_PuppetOrder` qualifies because its charge/CE transfer occurs
  before a zero-TMF-cost RegisterCast. Voice strain and last-cast attribution still
  run after allowance exhaustion. Kills/training/manuals/contracts are independent.
- Kill prefix captures victim hostility before death ends manhunter state. Friendly
  victims/captives no longer farm mastery or grade; actual factionless hostile curses
  retain both rewards. Existing cursed-tool on-kill effects are unchanged.
- Base CE regen `.0008` → `.0016` (48 → 96/day). `StatPart_ReserveRecovery` multiplies
  by sqrt(active reserve gene's base MaxCE offset / 140), clamped 1–sqrt(450/140).
  It does not scale from temporary MaxCE, gear or jackpot. Grade/equipment/low-mood
  factors remain; low mood x2/x3 is intentional and preserved. No sleep bonus.
  Normal-mood/no-gear refill: average ~1.5 days; deep ~2.0–2.2; bottomless ~2.6–2.8.
- Communication shell MarketValue 2500 → 400; Absolute shell 2500 → 9000 (materials
  cost 4930). Sash retains 1900 value and bonuses, now costs 75 cursed devilstrand
  plus 30 residue, WorkToMake 12000. No other item/ability damage nerfs.
- Dossier shows casting allowance/reset and explains free controls/puppet orders.
  Added localized recovery explanation and updated README. Fixed two stale comments.

Validation: 491 existing checks pass before and after; final 20 targeted balance
checks + actual saved-allowance reload check = **512 passed, 0 failed**. 114 C# files,
69 definition XMLs and 9 keyed XMLs; Release build 0 warnings/errors. Final deployed
DLL SHA256 `81313789A20D3F62517CA9C518F726C197B9DF6DABC0E437A9E50627A7984A74`.
Native dossier UI verified. Added StatDefs/Stats_CursedEnergy.xml and
ThingDefs/Apparel_Cursed.xml to the explicit safe deployment manifest; installed
art was preserved. RimWorld stopped and PID 40992 termination verified.

Measurements: all 126 abilities at three grades; 62 items, 31 recipes, 13 marked
spirit kinds, 16 shikigami, 14 domains and 24 reserve/grade combinations. Two native
four-day cohorts (10 pawns each) used real costs/jobs with god mode off. Baseline
Six Eyes ally-swap grinding reached 2442 grade XP/1628 mastery within 1.5 days;
post-fix first-day awards capped at 120/80. Both camps suffered survival/mental-break
confounds; the second also had a fire-starting spree. Their 7/10 and 9/10 survival
counts must NOT be attributed to the balance changes. No natural hostile appeared
in quarter-day snapshots; this does not validate storyteller pacing.

Six native fights: three basic-technique casters vs early/middle/late curse packs.
Early won twice (205/195 actual points); middle won twice (620/620); late lost twice
to Jogo plus escorts (1620/1610). Late players had no anti-domain skills, advanced
moves, mastery or defensive cursed gear, and were downed with much CE left. Sample
size/tactics/terrain prevent a general win-rate or boss-balance conclusion.

Opt-in debug-only instruments: `JJK_DebugCampaignBalance.cs` / `MapComponent_CampaignBalance`
and `JJK_DebugCampaignCombat.cs` / `MapComponent_CampaignCombat`. Actions: Export
campaign balance audit; Start four-day campaign balance cohort; Report campaign
balance cohort; Run campaign balance checks; Check campaign allowance after reload;
Start campaign combat samples. These create/destroy fixtures and alter terrain;
use only disposable saves. CSV path is the absolute project QA/CampaignBalance folder.
Cohort timing is saved; combat samples are transient, not resumable mid-fight.
`Tools/summarize-campaign-balance.py` rebuilds TABLES.md from exports. A test-fixture
Longsword/LongSword capitalization error was corrected; final run was clean.

Remaining priorities are measurements, not duplicate features: equipped/counter-ready
late teams, quadrum-long Kenjaku threat overlap, actual crafting/trading chains,
Round Deer sustained healing (currently no standing/LoS gate), companion maturation,
rituals and full caravan travel. Innate rarity, Six Eyes efficiency, fast Boogie
Woogie and low-mood risk/reward were deliberately preserved.

### 6.18 Optional Jujutsu ideologies (2026-09-14)

**Implemented:** six mutually exclusive philosophy memes, six selectable presets under
**Jujutsu paths**, six required philosophy precepts, six themed native festival rituals,
one charity-indifference precept, five native history events and corresponding mood/social
thoughts. Presets include Structure_Ideological; players can customize compatible memes.
These are adaptations of characters' philosophies, not canon organized religions.

| Path | Practical differences |
|---|---|
| Guardians of Humanity | Nanami/Yuji's protective ideal. Charity important, innocent execution condemned, slavery abhorrent, organ harvesting condemned. +2 mood with another ordinary free colonist on the map; +4/3 days when a school contract is paid; +3/2 days for personally exorcising a hostile curse. |
| The New Generation | Gojo's teaching/reform ideal. Charity worthwhile, humane executions/slavery precepts, normal research. An actual successful mentored practice grants pupil and mentor +4/3 days; failed/solo practice does not. No JJK social prejudice against ordinary or HR people. |
| Clan Orthodoxy | Conservative clans/higher-ups, not all sorcerers. Assigned ideology leader: Grade 1+ sorcerer +3 mood, otherwise -3; absent role uses vanilla handling only. +8 opinion for innate-technique sorcerers, -4 otherwise. Paid contract +3/3 days. Assignment is not grade-locked. |
| Sorcerer Supremacy | Adult Geto, distinct from his youthful protective ideal. At least two free colonists: mixed sorcerer/non-sorcerer map -5, all sorcerers +3 mood. +10 opinion of known sorcerers, -15 ordinary people including zero-CE HR. Hostile exorcism +3/2 days. No automatic harm or conversion. |
| The Sovereign Self | Sukuna's appetite and recognition of strength. Standing hostile kill with pawnkind combatPower >=100 and >= killer kind's power gives +5/3 days; downed/prisoner victims excluded. +10 opinion of Grade 1+ sorcerers, zero-CE HR, or Melee >=12. Charity no obligation; cannibalism accepted, not required. |
| Cursed Evolution | Kenjaku's experimentation, distinct from Geto's proposed world. Required Research_Fast = 1.25 research speed. +5/4 days for completing a JJK research project, to believers on player home maps. Organ use accepted, execution indifferent, charity no obligation. |

All custom event memories have stackLimit=1; different event types can coexist. Ordinary
RimWorld precepts still apply. Membership requires an ACTIVE reserve gene plus positive
maximum CE; borrowed energy is insufficient. Bonded shikigami kills credit the owner.
No genes, CE, grade XP or random-technique rates are changed by belief. Existing pawns
and faction ideologies are never converted/replaced automatically; meme randomization
weight is zero, so these paths are opt-in. Native conversion/reformation handles changes.

Files: `JujutsuIdeology.cs`, `JJK_DebugIdeologyChecks.cs`, generated
`Defs/Misc/JujutsuIdeology.xml`, source balance table `Tools/generate-jujutsu-ideology.py`.
All 46 XML definitions have `MayRequire="Ludeon.RimWorld.Ideology"`; code paths guard
`ModsConfig.IdeologyActive`, no hard Ideology dependency. About loadAfter includes DLC.
Native ThoughtWorker_Precept and history event comps handle belief filtering and save data.
No custom persisted ideology component. Required precept selectionWeight MUST be positive;
zero silently prevented generating the custom precepts in the first runtime test.
Publicized compilation references require PUBLIC ShouldHaveThought overrides.

QA: 61/61 GABS checks (all six generated presets, required precepts/rituals, native mood and
opinion stages, rank change, conversion/no free genes, event stack limits, actual exorcism,
mentoring, research and standing-vs-downed kills). Six-pawn preview saved/reloaded as
`JJK-Ideology-QA`; all six paths visible after reload. Native preset and detail UI inspected.
Evidence `QA/Ideology/`; limitations: no long campaign balance pass, no full multi-pawn
ritual completion, and no separate runtime with Ideology disabled. Rituals inherit vanilla
FestivalBase/CelebrationPartyChat with no custom ritual rewards. Standard leader/moral-guide
roles are reused. Debug preview actions are disposable-QA-only and create temporary followers;
the preset-page preview is an actual vanilla creation page, so reload afterward.

### 6.17 Ten-technique expansion (2026-09-14)

**Implemented, not a future checklist:** Construction, Sky Manipulation, Solo Forbidden
Area, Contractual Re-Creation, Inverse, Love Rendezvous, Antigravity System, Pachinko,
Copy and Technique Extinguishment. 10 innate genes/trees, 27 moves, two domains.
Do not implement duplicate versions. These join the existing 21 innate techniques.

| Technique | Implemented mechanics and constraints |
|---|---|
| Construction | One persistent bullet (100 CE) or steel blade (160 CE) per shared 60,000-tick production cooldown. Fire Bullet consumes actual ammo. Liquid Metal cuts/slows; Insect Armor lasts 20s. Perfect Sphere requires Special/2000 mastery, costs 180 CE, warns for 3s, then deals bounded 220 base armor-piercing damage to every pawn in its 3-tile area, including allies/caster. Threefold Affliction is the separate closed offensive domain. |
| Sky Manipulation | 12s Fold the Sky redirects hostile projectiles within 3 tiles once per projectile; 2 CE/sec plus 5/interception. Sky Distortion reduces sight for 6s. Thin Ice Breaker is a close-range blunt strike/push. No protection against melee or domain sure-hits. |
| Solo Forbidden Area | Stationary 30s channel, 4 CE/sec, same-faction sorcerers within 8 tiles/LoS. +20 maximum CE and +0.2 output, upgrading after 5 uninterrupted seconds to +40/+0.4. Strongest ritual buff wins; does not stack across casters. Damage, moving, stun, suppression or empty CE stops it. |
| Contractual Re-Creation | Actual inventory/adjacent receipts consumed for three knives, delayed 3-tile falling-weight explosion or +60% rest. One random receipt per successful on-map trade per negotiator/day; also rare quest rewards. No healing/CE refill or resellable items from receipt attacks. |
| Inverse | 15s defense, 2 CE/sec. Incoming external damage up to 100 becomes clamp(60/damage,2,25), then ordinary defenses still apply. Hits over 100 bypass; no disease or self-damage reversal. |
| Love Rendezvous | Five Southern Cross marks; touch a CE user, 30s lifetime. Bonded shikigami use the owner's mark for approach checks. Visit next star within 3 tiles; unvisited higher stars prevent approaching within 6. Matching marks attract the lower/equal-reserve pawn within 12 tiles, without crossing walls/barriers. Cycle, assign and release controls; selected caster shows marks/routes. |
| Antigravity System | Base 15s mobility/carry-capacity buff clears/resists Gravity Crush. Reversal needs normal RCT and 500 mastery: 4-tile hostile slam/stun/slow, 6s projectile-grounding field with upkeep/interception cost. |
| Pachinko | Train Doors hit/stun; Idle Death Gamble opens at Grade 2/500 mastery/160 maximum CE. Six 20% spins every 3s; the entire sequence is rolled at opening and saved. Jackpot closes the domain without burnout and supplies +10,000 maximum CE, refill and automatic healing/regrowth for exactly 15,060 ticks (4m11s), including recovering downed survivors. Cannot reopen during jackpot. Six misses/abandonment cause burnout. Vital-organ destruction can still kill. |
| Copy | Rika manifests for 18,000 ticks (5m), once/day, as a trained bonded ally. Consume a real arm/hand from a downed hostile human or non-allied human corpse, Rika within 5 tiles/caster within 8. Three distinct stored imprints, three casts each, one borrowed tree. No Copy recursion, own-technique sampling or borrowed domains. Restoring the living donor's consumed part invalidates the imprint. Selection/removal is explicit, cooldowns survive switches, and queued casts are blocked after exhaustion/dismissal. Suppression, death, burnout, expiry or map separation revokes access. |
| Technique Extinguishment | Ten-second targeted seal ends innate toggles without deleting genes. Jacob's Ladder is a hostile-only 4-tile seal/burn burst, stronger against curses; Grade 1/1200 mastery. Separate Extinguish Barrier needs 800 mastery and >=75% of the hostile caster's effective mastery. It affects jujutsu domains, not ordinary buildings. |

**Rarity:** existing overall sorcerer/technique spawn chances remain unchanged. New genes
use `TechniqueRarity.weight` in both custom random-selection paths: 0.5–0.7 for most,
0.25 Pachinko, 0.12 Copy/Extinguishment. Those last three are additionally flagship-gated.
No new deterministic innate-gene drops or chosen-gene scrolls. Manual/grade systems unchanged.

**Code/data map:** `TechniqueExpansionState.cs` saves pawn timers, receipts/production limits,
Copy imprints/donor parts/cooldowns, Rika, marks, reflected projectile references and gambling
outcomes. `TechniqueExpansionAbilities.cs` dispatches `ExpansionMoveExtension` and saves delayed
spheres/weights in `MapComponent_ExpansionBlasts`. `CopyAndStars.cs` implements sampling UI,
temporary powers and pathing. `TechniqueExpansionPatches.cs` handles damage, projectiles,
trade receipts and scoped TMF gene requirements. `TechniqueExpansionPresentation.cs` supplies
gambling validation, cancel gizmos and labels. `JJK_DebugTechniqueExpansionChecks.cs` owns the
48-check suite and persistence fixture. Definitions are `Misc/TechniqueExpansion.xml`,
`Misc/TechniqueExpansionSupport.xml`, `GeneDefs/CopyLoanGenes.xml`; English keys are
`JJK_TechniqueExpansion.xml`. `Tools/generate-technique-expansion.py` authors the main definitions
and loan genes; edit its data before regenerating. It does not overwrite Support.xml.

**Integration gotchas:** TMF `aiAbilityWorker` XML is a type-name text value, not a Class
instance. TMF can skip auto-gain after five refreshes in one Unity frame. Copy therefore
explicitly learns eligible auto-gain abilities on selection, removes/locks its loan tree on
revocation, and retains cooldowns. Temporary `Gene_CopiedTechnique` defs are excluded from
random pools and self-remove when no active loan owns them. Only a scoped
`AcquireRequirement.RequirementSatisfied` call sees the borrowed original gene as present;
normal biological ownership/manual checks remain false. Copy refresh must not globally
spoof `HasActiveGene`. Damage reversal patches `Thing.TakeDamage`, before damage handling;
changing a by-value `PreApplyDamage` argument does not reliably change final damage.
Zero-duration domain burnout must return without adding a hediff. Gambling is pre-rolled
inside `MapComponent_DomainManager.Open`, including direct NPC opens, before a possible save.

**Validation/limits:** 202 final runtime checks (48 new +63 expansion +20 combat +24 progression
+47 study/encounter), release build 0 warnings/errors. Save/load preserved Rika, usable borrowed
speech, donor part, uses, marks, pending sphere and second-spin outcome. Native UI opened the
Copy window, selected a stored technique and dismissed Rika; borrowed gizmos disappeared.
Screenshots in `QA/TechniqueExpansion/`. Rika currently reuses existing transfigured-spirit
art; original technique icons are reused. Canon's infinite pressure and complex pachinko
probabilities are explicitly bounded gameplay adaptations. Campaign rarity/economy, advanced
NPC tactics, every possible borrowed-technique combination and long-term balance still need
ordinary playtesting. Shut RimWorld down after QA as required by the standing preference.

### 6.16 Rare manuals, promotion trials and curse encounters (2026-09-14)

**Progression constraint:** no new innate gene sources, no technique rerolls. Tier-three
school reward pools now contain named tools and training manuals instead of predictable
specific-gene remnants. Existing boss remnant drops are unchanged.

**Manuals — `StudyManuals.cs`, `SorcererProgression.xml`:** rare, noncraftable low-frequency
quest rewards, also present in tier-three school rewards. Right-click an item with an
undrafted player sorcerer. A real 1,800-tick reserved study job consumes one item only on
successful completion. Grade manuals give 75/100/150/200 base XP at Grade 4/3/2/1, respect
the grade XP setting, and are usable once per starting grade. Special/Calamity cannot use
them. Mastery manuals choose only active innate-gene trees already unlocked in TMF and
give 250, then 125, then 60 raw mastery XP per technique, maximum three uses. Both types
share a three-day per-pawn cooldown. Cancellation and invalid completion consume nothing.
`GameComponent_SorcererStudy` saves per-pawn grade-use/pass bitmasks, mastery-use dictionary
and cooldowns. Selection is saved on the reserved book until `Notify_Starting` transfers
it to the real driver's saved tree field. **Do not assign to `Job.GetCachedDriver`: the
engine creates a fresh driver through `MakeDriver` on starting the job.**

**Promotion trials — `PromotionTrials.cs`, existing contract/HQ code:** open Promotion
trials from Jujutsu headquarters; choose a local sorcerer and school. One successful trial
per starting grade, shared across schools; five days between attempts (success or failure),
plus existing school cooldown/standing gates. Grade 2 requires 20 school standing, Grade 1
50. Spawns an actual hostile pack at 180/360/650/1000 points, max 12 curses. Candidate or
their bonded shikigami must damage two distinct assigned enemies (all if fewer). A
`Pawn.PostApplyDamage` hook records unique IDs; duplicate hits and allies cannot substitute.
Candidate must stay alive, standing, Player-owned on the map through claiming. Three-day
expiry; failure costs five standing. Completed trial gives only the candidate 50/120/240/450
base grade XP, one Kusakabe katana (Grades 4/3) or Nanami blunt sword (Grades 2/1), +10*tier
standing and +5 goodwill. XP is not a guaranteed promotion. Existing contract save, claim,
reward placement and duplicate-claim safeguards are reused. Participation and candidate
references are scribed on the contract; pass/cooldown records survive history pruning.

**Curse encounters — `CurseEncounters.cs`, `CurseEncounters.xml`:** three ordinary
ThreatBig incidents, earliest day 10, min threat 150, base chance .25, individual 12-day
refire and shared two-day map cooldown. Initial location is unfogged, unroofed, outside
Home, reachable within 35 tiles of an isolated colonist and >=18 tiles from colonists.
Only one pending encounter per home map. Warning letters and existing overlay setting
explain counters. These are gameplay adaptations, not new named canon techniques.
- Ambush: ten-second marked warning, then a points-scaled pack, max eight.
- Stalker: one nonboss curse approaches neutrally, commits to manhunter after thirty
  seconds, injury, or closing within six tiles. Two calm, conscious colonist escorts
  within six tiles deter it before commitment; retreat uses an actual exit-map job.
  Captured Player curses are never forced back into hostility.
- Miasma: ten-second formation, then a destructible 180-HP hostile nexus with a small
  escort. Six-tile line-of-sight pulses every 120 ticks apply +6% pain and -15 percentage
  points Moving; exposure expires 180 ticks after last pulse. Curses and cursed-corpse
  constructs are immune. Nexus expires one day after warning or ends when destroyed.
  Saved `manifested` distinguishes a destroyed/missing source from a pending one, so
  save/load cannot respawn it. Newly occupied building cells cancel formation safely.

Release build is clean. Initial final-code runtime pass: 47 new +63 expansion +24
progression +20 combat =154 passing checks; see QA report for save/load and UI evidence.
Future tuning: campaign drop frequency, trial pack difficulty and encounter spacing.

### 6.15 Vanilla animal cursed-corpse appearances (2026-09-14)

**User correction to 6.14:** animal constructs use matching vanilla species graphics.
`AnimalCorpseAppearance.cs` resolves the real adult PawnKindDef graphic, preserving
directional textures, original tint, shader and scale. Panda/Gorilla use Odyssey's
Panda/Gorilla definitions; without Odyssey, use core grizzly/megasloth fallbacks.
Sister retains vanilla rhinoceros. `Patch_PandaFormGraphic` now delegates to this
utility rather than the generated Panda or a white bear override.

Ordinary dolls default to grizzly bear and gain an **Animal appearance** gizmo:
grizzly, polar bear, red/arctic/fennec fox, plus panda when installed. A saved
`CompAnimalCorpseAppearance.shellAnimal` reference records the choice. Cosmetic only;
does not change body parts, charge, injuries, stats, AI or social behavior. Existing
dolls need no migration. Mechanical puppet sprites remain as in 6.14. The generated
Doll/Panda files remain unused archives; no runtime code/defs reference them.

**Verified:** clean build; 36 presentation +33 advanced puppet +22 companion =91/0.
Actual gizmo -> Red fox -> save/reload; `JJK_CursedCorpseDoll97018` saved Fox_Red and
renders the vanilla red fox. Panda visibly renders the vanilla panda. Evidence:
`QA/2026-09-14-vanilla-animal-corpses.png` and `.log`; save
`JJK-Vanilla-Animal-Corpses-QA`. Game shut down and verified stopped.

### 6.14 Combat presentation (2026-09-14)

**Implemented and GABS-tested.** User's recommendation #5 was combat sounds, clearer
domain boundaries, attack warnings and dedicated puppet artwork.

- `CombatPresentation.cs`: 13 original synthesized PCM cues; `CastCue` maps technique
  trees into Energy/Speech/Nails/Fire/Ice/Healing/Slash/Spirit families. Successful
  domain open/collapse, boss-pattern wind-up/impact and puppet/Absolute moves have
  their own cues. Boogie Woogie intentionally gets NO cue/effect; puppet orders use
  the actual puppet position. `Patch_Ability_Cast` plays at TMF's accepted base Start
  hook; some custom subclasses can still reject their effect after that hook.
- `MapComponent_CombatAudio` suppresses identical cues within eight ticks on each
  map; SoundDefs cap simultaneous voices. Hidden/fogged/other-map events are silent.
  No sustained drone or pulse sound. Original audio is reproducibly generated by
  `Tools/Generate-CombatAudio.py` into `Sounds/JJK/Combat`, no borrowed samples.
- `MapComponent_DelayedBlasts`: hatched radius footprint, countdown in simulation
  seconds and friendly-fire warning replace smoke. Existing saved trigger/radius/
  damage remain authoritative; reload does not reset a fuse. Radius is a potential
  blast envelope; vanilla explosion obstruction still decides actual damage.
- `MapComponent_BossTelegraphs`: same hatching plus named wind-up countdown and green
  recovery countdown. Mahito's warning now uses the actual two-tile melee reach
  around him, with a target-only label. Damage/recovery timings unchanged.
- `MapComponent_DomainManager`: tint actual flood-filled cells for both open and
  sealed domains; label distinguishes them and Simple Domain shows current integrity.
  Rendering guards current map and fog; farthest zoom omits labels. Text and hatching
  supplement color; no flashing animation. Optional settings disable added cues and
  overlays without altering combat. Several overlapping labels can still crowd.
- Five built-in-imagegen RGBA sprites in `Textures/JJK/Presentation`: Doll,
  Mechamaru, Panda, Absolute, Communication. `Graphic_Single`, no directional sheets
  yet. Panda's Harmony form-renderer must use the new sprite too; XML alone is not
  enough. Gorilla and Sister retain prior placeholders. Shell/item icons still use
  earlier art. Asset prompts, paths and provenance: `Tools/PresentationAssets.md`.
- Deploy script copies only the new owned audio/texture folders plus explicit defs;
  installed artwork elsewhere remains untouched. No balance/stat changes except the
  communication puppet's visual draw size (0.55 -> 0.7).

**Verification:** release 0/0; 28 presentation +20 combat +63 expansion +40 basic puppet
+33 advanced puppet +22 companion = **206 passed**, relevant subset on this DLL.
Live screenshots verify all five sprites, Simple Domain, closed domain, boss warning
and recovery. Save/reload preserves blast fuse and sprites; blast expires normally.
All 13 clips resolved and playback calls succeeded; subjective audio mix not assessed.
Evidence in `QA/2026-09-14-presentation-*`, `boss-warning`, `boss-recovery`, `closed-domain`.
RimWorld stopped after testing. Remaining: directional/form art, individual projectile
impact cues, audio mix review and overlap-label decluttering. Do not re-add these systems.

### 6.13 Deeper independent cursed-corpse companions (2026-09-14)

**Implemented and tested.** User's "number 4" = deeper independent companions. Added
`CompIndependentCompanion` to `JJK_PandaConstruct` alongside the existing `CompThreeCores`.
No pawn replacement, new race conversion, free revival, altered core-loss rules or changed
maturation costs. Existing three-core corpses gain the new component from their definition.
Routines unlock at the existing **45-day maturity**. Ordinary dolls and Mechamaru remain
their existing finite-energy / remotely controlled constructs.

**Lore:** local wiki export pages `Panda` and `Cursed Corpse`: self-aware, self-sustaining
three-core beings with individual personalities. Their specific colony work roles, social
bonuses and temperament numbers are explicit gameplay adaptations. They retain construct
bodies and the existing needs-suppression patch; emotions use saved custom state rather
than a humanlike needs/mental-break simulation.

**Player controls:** select mature corpse -> **Independent companion**. Rename it, choose
a preferred colonist friend, or select one of four roles. These replace the old Follow
toggle on mature three-core companions; Move puppet, Standby and form controls remain.
- Companion follows its preferred friend and visits colonists when available.
- Hauler uses vanilla storage hauling for non-corpse items, respecting forbidden items,
  reservations and allowed areas. No crafting/research/construction work was added.
- Rescuer uses vanilla rescue jobs and bed selection for downed player colonists.
- Guard waits between combat and self-repair; a manual move destination holds a specific
  position. Selecting a role releases that hold. No wandering/social visits in Guard mode.
- All roles can collect one physical repair kit and spend 300 ticks repairing 30 injury
  severity or restoring an eligible missing part through the existing `Core.Repair()`.
  Destroyed soul cores stay lost. Kits are consumed only when repair succeeds. Vanilla
  job cleanup handles carried items if interrupted; no synthetic resources are created.
- Existing combat checks precede routine selection; no routine starts with a visible
  hostile within 20 tiles. Standby/offline handling continues to stop jobs. Manual move/
  hold destinations block routines. Map work scans are throttled to every 250 ticks.

**Relationships / emotions:**
- Saved preferred friend is separate from `Core.controller`, initially the living creator.
  Loss of the controller link does not remove the friendship or independence. Selecting a
  new friend starts trust at 20, without resetting grief or the social cooldown.
- Trust 0–100. A nearby completed 300-tick visit adds 6 trust for the preferred friend,
  or 8 for Gentle temperament. One successful visit per 30,000 ticks. No rewards if the
  target moves away, sleeps, drafts, becomes downed/hostile, leaves the map or dies.
- Company gives a one-day +3 mood memory. At trust 60+, preferred-friend visits give +5.
  Ordinary/trusted memories replace one another and have stackLimit 1, not additive buffs.
  Visits give 0.06 Social joy, or 0.10 for Cheerful temperament.
- Temperament is initialized once from pawn ID and saved: Cheerful, Gentle or Steadfast.
- Loss of the preferred friend or a newly destroyed core starts three days of grief
  (two for Steadfast). Friend death subtracts 10 trust once; repeated ticks do not restart
  grief or repeatedly reduce trust. Grieving workers prioritize available social comfort
  ahead of ordinary work; repair still comes first. Company reduces grief by 5,000 ticks.
- Construct death gives its living preferred friend one three-day -5 mourning memory.
  The saved notification flag prevents duplicate handling. Grief never disables the cores
  or forces a betrayal. Name, friend, trust, role, temperament, cooldown and grief persist.

**Files:** `IndependentCompanions.cs` (component, two JobDrivers, death hook and panel),
`JJK_DebugCompanionChecks.cs`; definitions `Defs/Misc/IndependentCompanions.xml`; keys
`Languages/English/Keyed/JJK_Companions.xml`. Existing changes in `PuppetCorpses.cs`
(routine dispatch / mature follow toggle), `CursedCorpsesAdvanced.xml` (comp + description),
`CursedCorpses.xml` (stale header), and deploy manifest. No new research or materials.

**Verified:** Release 0 warnings/errors, 62 def XMLs parse; **22 new +277 existing =299
passing checks**. Real live autonomous jobs: hauled the exact 13-steel stack to storage;
rescued the downed colonist into a medical bed; consumed one kit and repaired a 10-severity
frame injury; social visit increased trust from 20 to 26. Reload preserved identity,
friendship, temperament, roles and job outcomes. Actual panel/gizmo selection switched a
companion to Guard and that role was saved. Panel screenshot reviewed for readability.
Final runtime logs contain no configuration, texture/reference or exception errors.

Evidence: `QA/2026-09-14-companions-player.log`, `QA/2026-09-14-companions-persistence.json`,
`QA/2026-09-14-companion-ui.png`. Saves: `JJK-Independent-Companions-QA` and
`JJK-Independent-Companions-UI-QA`. Debug actions: Run companion checks, Prepare companion
jobs QA, Report companion jobs QA. Production maturity wasn't waited out; QA sets maturity
for fixtures. Long-campaign economy/personality balance remains unmeasured.
Runtime DLL SHA256 `2D6317F3CA0FF763F8D8022B45068A9400719C9B7293E7D2945BDA80055B0BAF`.
Final descriptions deployed with the game stopped. **GABS shutdown and stopped state verified.**

### 6.12 Culling Game endgame (2026-09-14)

**Implemented.** Entry point: headquarters -> Culling Game — Kogane. Unlock after day 60
with a Special-or-higher sorcerer at the selected player home and a living hostile
`JJK_CurseUsers` faction. Kenjaku automatically offers the campaign; other storytellers
can start it manually. Starting is confirmed in the UI and is limited to once per save.
There is no new vanilla Quest-tab chain or dependency on a new expansion.

**Lore source:** local `D:/Modding/Rimworld/Docs/jujutsukaisen_pages_current.xml`, pages
`Culling Game` and `Kogane`. Canon anchors used: registered players, sorcerer kills worth
5 points / ordinary humans 1, 100-point added rules, point transfers and the 19-day
stagnation condition. **Explicit adaptations:** three world-map colonies rather than ten
Japanese colonies; retreat forfeits score instead of physical border confinement; stagnation
temporarily seals techniques instead of killing the pawn. The final ritual is a finite mod
victory, not a claim that the canon merger was completed. No physical perimeter wall or
named Kenjaku pawn is required to complete this campaign.

**Gameplay:**
- Three distinct vanilla `Site` destinations, 2–12 tiles from home. Every visiting free
  colonist is enrolled; animals/constructs are not automatically enrolled as players.
- Each colony has four waves of five authored rival sorcerers. Projection and Star Rage
  Grade 1 rivals form the regular waves; a Special Ice Formation leader joins the fourth.
  NPCs use existing TMF ability and enemy-domain systems. One in-game hour (2,500 ticks)
  between cleared waves, and new waves wait while the site has no visiting colonists.
- Sites persist through retreats. All defenders must be dead/destroyed or converted to the
  player faction before the next wave. Downing alone does not clear a wave. Finite waves
  cannot be regenerated for points. Unregistered summons, friendly kills and campaign
  home reinforcements award no Culling points. Registered shikigami-owner kill attribution
  uses the existing bond owner; unregistered victims never become point sources.
- Each participant has a saved score and inactivity timestamp. Point Transfer and Free
  Passage cost **100 from one living colonist participant**; purchases do not reset the
  timer. Transfer 1 or all points through Kogane; legal transfers reset both participants'
  clocks. All actions revalidate balance, phase, faction, and recipient at execution.
- Leaving an undisrupted site without Free Passage zeroes the departing colonist's score
  and increments retreat pressure, capped at 4. Normal caravan departures and other map
  changes are tracked. Disrupted sites are free to leave even without the rule.
- After 19 days without combat/transfer score changes, CT-gene users receive
  `JJK_CullingStagnation`. `TechniqueSealUtil.IsSealed` enforces the seal through the existing
  ability/Infinity/etc. guards. Warning at 18 days; penalties don't stack. Combat points or
  a transfer remove it. Pawns without a CT gene are exempt. Ending/abandoning clears it.
- Clear all waves, right-click the invulnerable barrier anchor with a colonist, and perform
  `JJK_DisruptCullingAnchor`: walk adjacent, wait 600 ticks, disrupt. Not a remote button.
  Three disrupted anchors expose a fourth site: three waves, one Special leader per wave.
  Disrupt its anchor to win. Return a participating **Special** sorcerer to the original
  home and choose Kogane's reward to call `UnlockCalamity` once. No blanket colony promotion.
- Up to three campaign attacks on the original home, five days apart. Counts are
  `2 + previousRaids + min(2, breaches)`. Ordinary storyteller incidents continue separately.
  These reinforcements are unregistered and cannot supply farming points.
- Abandonment is confirmed, permanent and forfeits the reward. Losing the original home
  or hostile rival faction during the active campaign also abandons it. Empty ended sites
  are cleaned up; vanilla map-removal checks preserve sites occupied by player pawns.

**Code/data:** `CullingGame.cs` (GameComponent, deep `CullingData`, deep ledger entries,
Kill prefix/postfix), `CullingSites.cs` (Site/worker/anchor/job), `CullingWindow.cs`
(Kogane and ordinary modal participant picker), `JJK_DebugCullingChecks.cs`.
Definitions: `Defs/Misc/CullingGame.xml`; keys: `Languages/English/Keyed/JJK_Culling.xml`.
Existing edits: headquarters button, technique-seal gate, deploy manifest. No research cost.
Site counters/rival references/anchor and campaign home/sites/scores/rules/raid timer/
reward flag are scribed. `anchorsBroken` is saved independently of disposable site refs.

**Important bug fixes / testing notes:**
- Capture kill hostility in a Harmony prefix, before death changes hostility; award only
  in postfix if actually dead. Mark environmental deaths consumed too. Do not infer valid
  kill credit from the postmortem `HostileTo` result. Mahoraga-cancelled deaths pay nothing.
- Anchor placement checks reachability to the map edge, avoiding sealed mountain pockets.
- QA pawn placement requires one standable cell, not the unrelated puppet test's large
  clearing assumption. New map QA cleanup remains deferred until graphics initialization.
- Hover-dependent FloatMenus did not remain open via GABS's injected button path. The
  regular `Window_CullingChoice` dialog was verified through actual UI purchase actions.

**Verified:** 47 new engine checks +230 existing =277 passes /0 failures. Generated all
three colonies and final ritual, used real Pawn.Kill credit, tested purchase/transfer guards,
timers, all waves, reward/return/duplicate gates, abandonment, occupied-map retention.
Final UI build: actual caravan arrival, same anchor/rivals after reload, 100-point Free
Passage purchase via Kogane, actual path+600-tick disruption job, saved rule/anchor state.
Four isolated QA saves accelerated the attack timer: at maximum retreat pressure, stages
spawned 4/5/6 rivals, then 0 after the cap; ledger stayed at 21 entries in each. Final logs
have no configuration/reference/texture/runtime errors. Release 0 warnings/0 errors;
61 definition XMLs parse; deployed DLL matches source SHA256
`93D636B075A39A22C4AAC91AEFA090D644C6EB240E39713509756E2A650DAD4B`.

Evidence: `QA/2026-09-14-culling-regressions.log`, `QA/2026-09-14-culling-live.log`,
`QA/2026-09-14-culling-escalation.json`, `QA/2026-09-14-culling-kogane.png`.
Saves: `JJK-Culling-Enroute-QA`, `-Onsite-QA`, `-Cleared-QA`, `-Anchor-QA`, plus isolated
`JJK-Culling-Escalation-{0..3}-QA` and corresponding `-Result-QA` files.
**RimWorld was shut down through GABS and stopped state verified.** Combat balance is
not established by dev-assisted wave clearing; fixed wave composition and placeholder
anchor graphics remain candidates for later polish.

### 6.11 World-map exorcism expeditions (2026-09-14)

**Implemented:** three caravan mission types extending the existing contracts (no parallel
reputation/reward system): haunted-settlement exorcism, sorcerer rescue and sealed-object
recovery. Source `ExorcismExpeditions.cs`, `JJK_DebugExpeditionChecks.cs`; updated
`JujutsuContracts.cs`, `JujutsuWindows.cs`. Defs `Misc/ExorcismExpeditions.xml`; keys
`JJK_Expeditions.xml`, revised headquarters description in `JJK_Expansion.xml`. Deployment
manifest includes both new runtime files; installed art is preserved.

**Acceptance:** headquarters adds three Expedition buttons when viewing a player home map.
Uses the same school eligibility, selected tier, reputation gates and one-active-contract
limit as local assignments. `TileFinder.TryFindNewSiteTile` searches 2–8 tiles from that
home; inability to find a tile produces no contract. `SiteMaker.MakeSite` creates
`JJK_ExorcismSite` with `JJK_HauntedSettlement`. Twenty-day deadline includes return/claim.
Local three-day contracts and tier-3 local boss hunts remain available.

**Encounter:** `ExorcismSite : Site` supports vanilla caravan visit and reform actions.
`SitePartWorker_HauntedSettlement.PostMapGenerate` generates three ruined concrete/stone
dwellings where terrain permits and 180 × tier curse points, maximum 12 creatures. Uses
existing curse pools; no new canon creatures or boss wave. A saved generation flag prevents
duplicate enemies/loot. Active sites retain their map when empty so retreat/re-entry cannot
reroll the encounter. Terminal sites use normal safe map removal; occupied maps are not
forcibly deleted. World markers without maps are removed after failure/completion.

**State:** `JujutsuContract.map` remains the commissioning home/reward map. New saved fields:
`expedition`, `site`, `siteGenerated`, `siteCleared`, `participants`. Unvisited sites are
neither complete nor failed for absent mission subjects. Record visiting player colonists
on evaluation and caravan formation. Neutralize all assigned threats (downing alone is
insufficient; captured/player-owned or destroyed curses cease to count). Then return at
least one living participating colonist to the original home. Unrelated home colonists do
not satisfy this requirement. Deadline, lost home, hostile/defeated school and destroyed
mission subject cause failure. Claim revalidates and pays only once.

**Rescue:** `Building_SealedRefuge : Building_Casket` holds a school apprentice, protecting
them from immediate spawn-area attacks. Clear the site, then release through headquarters
or the refuge's Open action. Release requires a player colonist at the site, removes the
initial stasis anesthetic, and recruits that same pawn into the player faction. Bring the
survivor home alive alongside an expedition participant. Refuge destruction ejects its
occupant via vanilla casket behavior, exposing them to danger. This protected-refuge setup
is a gameplay adaptation, not a new canon innate technique.

**Recovery:** `JJK_SealedMissionObject` is a unique stack-one, nontradeable transport object,
not a usable remnant. Its specific Thing reference must reach home, including in inventory;
another object with the same def cannot substitute. Successful claim destroys the delivered
object after placing the reward. Vanilla art is reused for it and the refuge.

**Rewards:** existing tier reward fixed on acceptance, +10 × tier school reputation, +5
goodwill, two-day cooldown. Expedition grade XP (25 × tier) goes only to returned sorcerer
participants; local contracts retain their original home-colonist award. Failure costs five
reputation once. Completed/failed contracts are still pruned on save; no permanent mission
archive or vanilla Quest-tab integration added.

**Verified:** Release 0/0; 60 def XMLs parse. Final GABS run =50 expedition +180 existing
checks, all passing. Three generated site types, arrival, retreat/re-entry, rescue release,
object inventory, home return, duplicate claims, expiry and cleanup tested in engine.
Live caravan path traveled outward and back using vanilla Fast Caravans (restored off).
Saved/reloaded en route, on site and returning with the specific object in inventory;
normal headquarters Claim payment completed the contract. See QA report session 8 and
`QA/2026-09-14-expeditions-player.log`. Game was stopped and its stopped state verified.

**Engine gotcha:** `MapGenerator` queues graphics initialization until the end of a long
event. Dev helpers must defer removal of maps created in that same event with
`LongEventHandler.ExecuteWhenFinished`, otherwise MapDrawer.Dispose can fail. This was
fixed in the QA helper; normal caravan gameplay is not accelerated within one event.

### 6.10 Advanced cursed corpses / Mechamaru (2026-09-13)

Extends 6.9 in place. Source: `AdvancedPuppets.cs`, `AbsolutePuppet.cs`,
`JJK_DebugAdvancedPuppetChecks.cs`; definitions: `1.6/Defs/Misc/CursedCorpsesAdvanced.xml`.
Also extends `PuppetCorpses.cs`, domain sure-hit protection and faction combat/settlement
groups. Deploy manifest includes the advanced definitions and factions; preserve installed art.

**Lore reference:** local wiki export, Panda, Cursed Corpse, Puppet Manipulation and Mode:
Absolute. Canon's three-month maturation becomes 45 game days. Sister's combat abilities are
unknown: defensive Sister form is explicitly an adaptation. National-range control remains
unimplemented; ordinary manipulators do not inherit Kokichi's Heavenly Restriction.

**Three cores:** `CompThreeCores` saves maturation deadline, active form, lost-core mask and
switch cooldown. Three separately damageable body parts; a form becomes unavailable below
25% core health. Destroyed cores cannot be repaired; all three lost kills the unit. Switching
costs 5 charge, has 180-tick recovery, preserves injuries. Panda is balanced; Gorilla has
1.2 movement /1.4 melee damage and adds 12 armor-ignoring Blunt damage on a successful melee
hit for 3 charge; Sister takes 65% damage and moves at 85% speed. Active Gorilla drains an
extra 3 charge/250 ticks. At maturity, +2 charge/250 ticks, including standby, capped at 120;
it no longer uses a controller slot. These retain nonhuman construct bodies; section 6.13
adds dedicated social/work routines without converting them into humanlike colonists.
Forms use vanilla bear/megasloth/rhino art.

**Mode: Absolute:** `CompAbsolutePuppet : IThingHolder` owns the actual pilot in a deep-saved
`ThingOwner<Pawn>` exposed through Pawn.GetChildHolders. Container contents tick normally;
this is not cryptosleep. Bound same-faction Grade 1+ manipulator boards through a service job.
Pilot consciousness, seal, burnout and Amplification gate operation. Manual exit, downed
frame, death and despawn eject the same pawn. Reservoir holds 2,400; deposit jobs/gizmos
transfer 50 CE one-for-one. Auxiliary core remains finite; at <1 charge it can draw 10 from
the reservoir. No free basic-mech cannon on the giant frame.

| Attack | Cost | Effect |
|---|---:|---|
| One-year charge | 120 stored CE | 110 Bomb, radius 3 |
| Miracle Cannon | 240 stored CE | 190 Bomb, radius 4.5 |
| Pigeon Viola | 600 stored CE | Five tracking 65-Burn bolts |
| Cockpit Simple Domain | 1 cartridge | 600-tick actual domain sure-hit protection |
| Domain injection | 1 cartridge | Melee range 1.9, 65 Stab ignoring armor |

Weapons share 300-tick recovery; ranged attacks reach 40 with LoS. Explosions can harm allies.
Four physical cartridges maximum; loading carries/consumes one real item. The ward does not
negate ordinary damage. `Projectile_PigeonViola` retargets flight toward the intended pawn
while preserving normal collisions/interception. Stored energy replaces literal years.

**Communication:** separate three-per-creator cap, no combat slot. Finite ordinary core;
30-tile LoS hostile detection with 5,000-tick warning cooldown and Locate contact gizmo.
Record up to 1,000 characters. Delivers one letter after creator death while powered;
saved delivered flag prevents repetition after reload. No fog reveal or world-map scouting.

**NPC operators:** two authored kinds (schools/curse users), combatPower 740 including
their squad, Grade 1 with Puppet Manipulation, two same-faction Mechamaru escorts. Added to
Combat and Settlement groups at weight 1. Saved provisioned-operator references prevent
duplicates. NPCs recharge escorts from actual CE; retreat removes remaining escorts,
operator death leaves inactive frames.

**Acquisition:** materials bench recipes, no automatic gene grant. Independent Cores research
6,000 (Construction + RCT research) unlocks compatible cores (Crafting 10, residue 40,
components 2, cloth 10) and Panda shells (Crafting 12, three compatible cores, cloth 100,
cursed steel 40). Advanced Puppet Engineering 5,000 (Construction + Advanced Materials)
unlocks Absolute shells (Crafting 14; steel 600, plasteel 160, advanced components 8,
cursed steel 150) and communication shells (Crafting 8; steel 25, components 2, residue 15).
Cartridges need Simple Domain research, Crafting 10, residue 25 and one component. Shells
still consume 30 CE to animate. Early Panda uses a normal slot until maturity.

**Verified:** Release 0 warnings/errors; 33 advanced +40 basic puppet +63 expansion +20
combat +24 progression =180 passing checks in GABS. Actual UI boarding, exit, cartridge
hauling, CE deposit, Pigeon volley, form switching, held-pilot needs, maturation energy and
posthumous message tested. Two occupied-cockpit save/load rounds preserved identity,
reservoir, cartridges, form and relay state. Older dev fixtures now find open ground rather
than spawning inside mountains. See QA report session 7 for evidence and scope limits.

### 6.9 Cursed corpses / Mechamaru (2026-09-13)

Roadmap 8.7 is implemented as a construct-based sorcerer archetype. Source:
`PuppetCorpses.cs`, `Abilities_Puppets.cs`, `JJK_DebugPuppetChecks.cs`. Definitions are in
`1.6/Defs/Misc/CursedCorpses.xml`, keys in `Languages/English/Keyed/JJK_Puppets.xml`.
`Abilities_Base.xml` registers `JJK_CT_PuppetManipulation`. Deployment manifest includes these.

**Lore checked:** supplied local `jujutsukaisen_pages_current.xml`, pages Cursed Corpse,
Puppet Manipulation, Ultimate Mechamaru, Kokichi Muta and Masamichi Yaga. Ordinary dolls have
finite supplied CE; Mechamaru is remote-controlled and has named weapon modes. Panda's
three-core sentience and self-generated CE are distinct. Same-map control, numeric limits,
crafting requirements and ordinary-sorcerer doll activation are gameplay adaptations.
This initial pass did not include Panda or Mode: Absolute; these were added in 6.10.
Kokichi's national control range remains unimplemented. No Heavenly Restriction is granted.

**Acquisition:** research `JJK_CursedCorpseConstruction` (2400, after Cursed Materials
Refinement and Sorcerer Training). Three recipes at the existing materials bench:

| Item | Ingredients | Crafting | Work |
|---|---|---|---|
| `JJK_DollShell` | Cloth 50, Steel 30, residue 30 | 6 | 3000 |
| `JJK_MechamaruShell` | Steel 120, components 4, cursed steel 30, residue 60 | 8 | 6000 |
| `JJK_PuppetRepairKit` | Steel 15, residue 5 | 4 | 900 |

Shell activation consumes the physical shell and 30 CE only after revalidation, creates a
new age-zero, genderless construct with 60/120 charge, and binds the activating sorcerer.
Mechamaru additionally requires `JJK_CT_Gene_PuppetManipulation`; research does not grant it.
The gene participates in the existing innate-gene acquisition/random NPC pools. NPCs are not
automatically provisioned with crafted shells in raids. Ordinary sorcerers may bind one
construct; manipulators may bind 1 at Grades 4/3, 2 at Grades 2/1, 3 at Special/Calamity.
Dolls and Mechamaru share this cap, including dormant living units.

**State and behavior:** `GameComponent_Puppets.units` saves references; each pawn's
`CompCursedCorpse` saves controller, charge, standby/follow/auto-fire, destination and weapon
cooldown timestamps. Damage stays on the pawn; there is no despawn/respawn healing trick.
Charge drains 0.5/250 ticks only while operational. Ordinary dolls follow/guard independently
until their core empties, including after controller loss. Mechamaru requires the original
conscious controller on the same map/faction with an active gene; sealing, burnout and Domain
Amplification break the link. Physical immobility alone does not break control. A dead/lost
controller's construct can be rebound through a qualified allied sorcerer's right-click menu.
Move puppet orders a reachable cell and disables following; follow resumes controller escort.
Standby stops combat/movement and preserves energy. Nothing teleports or destroys the unit.

**Weapons and TMF orders:** puppet gizmos act directly; controller abilities select the
nearest eligible owned Mechamaru for an enemy target, or the explicitly targeted owned unit
for support. Range/LoS is measured from the puppet, never bypassed by controller range.
Controller tiers have zero TMF energy cost: attacks consume stored core charge; recharge
transfers CE explicitly once. Controller cast duration 10 ticks/cooldown 30 ticks; actual
weapon cooldowns are independently shared/enforced by the pawn comp.

| Move | Core charge | Effect | Puppet cooldown |
|---|---|---|---|
| Ultra Cannon | 6 | 24 Burn, range 26 | 180; shared with Spin |
| Ultra Spin | 15 | 40 Stab, range 1.9 | 180; shared with Cannon |
| Ultra Shield | 20 | incoming damage x0.55 for 600 ticks | 900; shared with Boost |
| Boost On | 12 | movement x1.4 for 600 ticks | 900; shared with Shield |
| Ultimate Cannon | 60 | 70 Bomb, radius 2.9, range 32, friendly fire; Grade 1 | 1800; delays ordinary gun 300 |
| Remote Recharge | transfers 30 caster CE | +60 core charge if currently <=60/120 | controller tier cooldown |

Auto-fire uses ordinary Ultra Cannon. Ordinary dolls use melee. Recharge is also a real
180-tick touch job available through a sorcerer's right-click menu. Repair is a real 300-tick
job: collect one kit, carry it to the allied damaged construct, consume only on successful
repair; restore one missing part OR heal a 30-damage injury pool. Cannot resurrect a dead core.
The custom nonorganic flesh/body avoids Anomaly spirit classification, CSM absorption,
mech bandwidth and biological needs. Natural and tending-based injury healing are disabled
for these constructs. `HediffUtility.CanHealNaturally/CanHealFromTending` are static extension
methods, not Hediff_Injury getters. Needs uses `Pawn_NeedsTracker.ShouldHaveNeed`.

**Art:** deliberately reuse tinted vanilla Bear/Scyther silhouettes. Component item graphics
require `Graphic_StackCount` because the texture path is a stack folder, not a single PNG.
No custom character art was added. Do not replace artwork already present in the installed mod.

**Validation:** final Release build 0 warnings/errors; 58 def XML files parse. GABS executed
40 new checks +107 existing checks =147 passing. Real right-click repair and recharge jobs,
Move puppet gizmo/pathing and automatic cannon hits were exercised. Actual save/reload
preserved unit/controller IDs, charge, standby, cooldown and an 8-point injury. Final save:
`JJK_QA_Puppets_Final_20260913`. QA report session 6 has evidence and limitations. This is
not a long-campaign balance test; full recipe production and caravan transit need more coverage.

### 6.8 Contracts, dossier, roster, vessels, training and bosses (2026-09-13)

All six proposed additions are implemented. Do not recreate them from the older roadmap.
Runtime content is in `Defs/Misc/JujutsuExpansion.xml`, localized text in
`Languages/English/Keyed/JJK_Expansion.xml`. The bottom-bar **Jujutsu** button is distinct
from the research tab. `JujutsuWindows.cs` provides headquarters, dossier and roster windows.

**School contracts — `JujutsuContracts.cs`:** saved `GameComponent_Jujutsu` owns school
standings, contracts and training plans. Tokyo/Kyoto offer infestation, rescue, recovery and
tier-3 boss missions on the current player home map. One active mission per school; hostile
schools cannot offer contracts. Three-day expiry, two-day cooldown after claim/failure,
reputation thresholds 20/50 for tiers 2/3. Claims revalidate objectives and reject repeat
payment; rewards include 60 residue at tier 1, existing scrolls at tier 2, and named
tools/manuals at tier 3 (updated in 6.16), plus reputation, goodwill and grade XP. Reward is fixed on acceptance
and displayed before confirmation. Rescue requires the living recovered pawn in Home Area;
recovery requires the marked item there and not consumed. Captured curses count as neutralized.
Abandonment leaves threats alive. Finished/failed contracts are pruned on saving: active state
and reputation persist, but a permanent mission history is not implemented. The initial
local contracts were extended with world sites in 6.11; `QuestScriptDef` chains remain absent.

**Progression UI — `JujutsuWindows.cs`:** dossier shows grade/XP, CE, raw/effective technique
mastery, domain grade/XP/reserve requirements, RCT insight/mender progression and vows.
It also exposes training, vessel bargains and the curse roster. School names show the authored
Tokyo/Kyoto identity alongside the generated faction name. Domain eligibility still depends
on live CE, cooldown and burnout. Use GABS `open_main_tab` with `main-tab:JJK_Headquarters`;
constructing this MainTabWindow through `open_window_by_type` omits its vanilla def and fails.

**Individual curses — `CurseRoster.cs`:** `AbsorbedCurseData` now implements `IThingHolder`
with deep-saved `ThingOwner<Pawn>`, owner/deployed references, selected release ID and sacrifice
IDs. Capture despawns the actual pawn; release preserves identity, injuries and comp state.
Old `List<PawnKindDef>` saves migrate lazily once, after loading. Do not destroy captured
pawns and recreate fresh ones. Use `held.InnerListForReading` for LINQ to avoid ambiguous
ThingOwner enumeration. Every 60 ticks deployed curses receive reachable nearby-hostile melee
jobs; drafted-owner following is a fallback. Boss windups block these orders. Womb evolution
updates the deployed reference. Owner death/destruction releases stored curses near the owner
or on a home map as hostile manhunters. With no map at all there is no release location;
caravan/no-home edge cases need further work. Uzumaki validates target and a nonempty selection
before consumption. Zero selection displays zero estimated damage. The empty-roster lesser
summon remains. `Abilities_Misc.cs` and `GameComponent_JJK.cs` integrate these changes.

**Sukuna vessel — `SukunaVessel.cs`:** comp on `JJK_SukunaInfluence` saves possession,
loan/suppression timers, debt and the exact temporary Shrine gene reference. The finger's
immediate 25% Berserk risk remains. At influence >=0.25, periodic rolls can cause possession;
while possessed the pawn attacks indiscriminately, and influence >=0.6 plus nearby pawns can
trigger Malevolent Shrine. Ending possession removes only this comp's borrowed gene/buff/domain
and preserves pre-existing Shrine. Once per day the player may confirm a bargain: +0.10
influence, CE refill, temporary Shrine and +25% output for 6,000 ticks, then possession debt.
The suppression talisman ends a seizure and suppresses new ones for 60,000 ticks but does
not erase unpaid debt. Craft at the materials bench after RCT research: Cloth 10, residue 40,
Crafting 8. Berserk vessels must be subdued before self-using an item. This is a mechanical
vessel arc, not an authored multistage narrative quest; it does not occupy the binding-vow slot.

**Practice — `JujutsuTraining.cs`:** saved per-pawn plan chooses unlocked tree, optional mentor,
optional existing scroll-based lesson and local two-hour schedule. Research WorkGiver uses
the training post (Sorcerer Training research; Steel 60/residue 20). Completed jobs take 1,800
ticks and 10 CE, earning base 20 or 30 with an expert mentor (200 more mastery), divided by
`1 + mastery / 250`, capped at 80 progress per global game day. Start-now ignores the window,
not energy/cap/eligibility. Mentor must physically supervise; interrupting their job cancels
the pupil's session. Learned lessons require 100 progress and a mentor who knows an existing
scroll ability. They unlock that tree/ability, never an innate gene. Daily cap resets by
`TicksGame / 60000`, whereas scheduling uses local hours.

**Bosses — `BossEncounters.cs`:** saved aim/origin/target and windup/recovery timers.
Jogo erupts in a marked circle, Hanami roots a circle, Dagon sweeps a forward lane, Mahito
commits to melee soul contact. Red danger cells remain fixed while charging. Moving away
avoids impact; downing cancels a windup. Recovery briefly applies +35% incoming damage.
Soul Observer resists Mahito's transfiguration; factionless Mahito's transformed monsters
become manhunters. `CompBossCurse` pauses ordinary scripts/domains while busy; Mahito now
also has its actual domain script. XML in `Races_DisasterCurses.xml` controls tuning.

**Validation:** Release build 0 warnings/errors, all 57 definition XML files parsed. Final
GABS run: 63/63 expansion +20/20 combat +24/24 progression checks. Actual UI claim raised
Tokyo reputation to 10 without duplicate payment; actual supervised job granted 30 mastery
only on completion, and mentor interruption granted no extra XP. Saved/reloaded individual
curse identity/injury, active contract, practice progress, vessel loan and boss telegraph.
Loaded release and temporary-gene cleanup succeeded. See QA session 5 and evidence files.
These are controlled in-engine tests, not a full campaign or balance study. Development
actions live in `JJK_DebugExpansionChecks.cs`; `Start QA supervised practice` removes threats
from the QA map and must not be used on a real campaign.

### 6.7 Earned healing, scroll production, and Overtime (2026-09-12)
- **Near-death RCT awakening implemented:** `RCTAwakening.cs` patches `Pawn_HealthTracker.MakeDowned`.
  A living player-faction humanlike sorcerer without RCT/soul mender qualifies when downed
  at <=40% summary health by positive damage from a different hostile pawn. Environmental,
  self-inflicted, friendly, and non-damage downings do not qualify. This strict condition is
  intentional; ordinary pain-shock downings are not necessarily near-death events.
- `JJK_NearDeathInsight` records a single random roll and the research state at downing.
  On recovery from downed, it resolves once: 5% base / 10% with completed RCT research.
  The marker expires ten days after downing, preventing a new opportunity until then;
  death resolves it without reward. Awakening grants JJK_RCT and rechecks TMF abilities,
  without instant healing or CE refill. This feeds the existing earned soul-mender ladder.
- **Soul-mender prerequisite fix:** `Patch_RCTRequirements` accepts soul mender wherever
  TMF requires ordinary RCT, preserving all additional grade/gene requirements (Red/Purple).
  It clones a failed AcquireRequirement instead of editing shared definitions.
- **Scroll writing:** new research `JJK_ScrollTranscription`, cost 1800 after Sorcerer Training.
  Four recipes in `Recipes_Scrolls.xml` at JJK_CursedMaterialsBench produce existing scrolls:

  | Scroll | Cloth / residue | Work | Intellectual | Extra research |
  |---|---|---|---|---|
  | New Shadow Style | 20 / 40 | 6000 | 6 | none |
  | Simple Domain | 30 / 60 | 9000 | 8 | Simple Domain |
  | Falling Blossom Emotion | 40 / 80 | 12000 | 10 | Simple Domain |
  | Domain Amplification | 60 / 120 | 18000 | 12 | Domain Expansion Theory |

  All require Scroll Transcription. The finished item must still be read; research never
  auto-grants an ability or innate gene.
- **Overtime vow:** `BindingVows_Overtime.xml`, one permanent vow slot, local-clock output
  multiplier 0.8 during 08:00–18:00 and 1.2 outside. Exact hours are a mod adaptation of
  Nanami's work-hours restriction in the supplied wiki's Binding Vow/Nanami material.
  The Overtime enum value is appended, preserving existing numeric values. Conditional
  vows now initialize their correct stage immediately and continue refreshing every 60 ticks.
- **Validation:** Release build 0/0; 24/24 progression and 20/20 combat checks passed in
  RimWorld via GABS. Awakening roll/chance/unresolved state survived an actual save/reload
  unchanged. Dev helpers live in `JJK_DebugProgressionChecks.cs`; test details and limits
  are in QA_TEST_REPORT.md, session 4. No long campaign balance test was performed.

### 6.6 GABS combat and lore pass (2026-09-12)
- Reference: local MediaWiki dump `D:\Modding\Rimworld\Docs\jujutsukaisen_pages_current.xml`, pages **Reverse Cursed Technique**, **Domain Amplification**, and **Cursed Speech**. Lore establishes that positive energy harms curses, external RCT is rare, and Amplification prevents simultaneous innate-technique use. Numerical tuning is a mod design choice.
- **NEW: reverse cursed technique: exorcise.** Soul-mender-only RCT-tree move, touch range 1.9, cost 80, 30-tick cast, 600-tick cooldown, 60 burn damage before CT output scaling, armor ignored. Targets hostile races marked with `CursedSpiritExtension`; does not classify all Anomaly entities as curses. Ordinary humans, animals and friendly curses are rejected. Outward healing now rejects cursed spirits as recipients.
- **Speech scaling fixed:** `PawnCapacityDefOf.Talking` replaces a nonexistent `StatDef` lookup which silently made every caster use 1.0. Mute casters cannot activate speech. Damage chunks respect the requested total. Each word snapshots Talking before its own strain.
- **Cast accounting fixed:** mastery, grade XP, and voice strain moved from TMF `Cast` (opens the target picker) to `RegisterCast` (actual activation). Cancelling target selection no longer injures a caster or farms XP.
- **Bleeding fixed:** vanilla Tongue has bleedRate 0. `Hediff_CursedSpeechCut` deliberately supplies slight bleeding only for this mod's vocal injuries, while respecting tending, bloodless/solid/artificial bodies and wound age. Exact fractional severity avoids rounded-away 0.5 damage. Lightest word adds 0.5 HP injury and 0.01 bleed/day on a normal human; stronger words retain 1/2/3 HP strain. Ordinary vanilla tongue wounds are unchanged.
- **Hands fixed:** Boogie Woogie counts actual hands instead of arm-core tags; installed replacement arms count as supplying hands. Requires positive Manipulation at validation and activation; the existing inverse-Manipulation cooldown and clean swap remain.
- **Amplification drawback implemented:** gene-granted innate trees are identified from `AbilityExtension`. While amplification holds, those abilities are hidden/blocked and active innate toggles end. RCT and learned barrier skills remain available. An existing expanded domain remains. Custom JJK cast completion checks also catch queued casts; enemy domain AI observes amplification/seal restrictions.
- **Suppressed Infinity fixed:** equipping the Inverted Spear immediately removes Infinity's protection and its next tick ends upkeep. Amplification also honors equipment suppression rather than only the on-hit seal.
- **Save cleanup:** before saving, progression dictionaries discard destroyed-pawn keys to prevent missing reference errors after absorption/destruction and disposable-pawn tests. Dead pawns that still exist are retained.
- **Collapse persistence:** delayed blast records now implement `IExposable` and are saved with the map, retaining cell, trigger tick, radius, damage and instigator. Invalid loaded records are removed.
- **Material references:** cursed cloth/devilstrand referenced nonexistent StuffAppearanceDef `Fabric`; now use valid `Smooth`. Their Fabric stuff category stays intact.
- Dev-only `JJK_DebugCombatChecks` adds disposable-pawn regression checks, a practice mender/curse pair, and fuse queue/report actions for save/load tests. Run them in a separate QA colony, not a normal campaign. Generated human test pawns are forced-new with family-relation generation disabled. GABS tool discovery must use the live Actions children; global debug searches can hang and entry-scene traversal can trip a vanilla RitualSiege null reference.
- Build, deployment hashes, live checks, and outstanding gaps are recorded in `QA_TEST_REPORT.md`. No entire-mod balance or campaign-completeness claim is implied.

### 6.5 Anti-domain counters + two world events; def cleanup finished (latest, 2026-09-09)
Content pass on top of 6.4. Build 0/0; **the startup log is now completely free of JJK def
errors** - the only JJK entries left are missing textures (gap #1).
- **NEW: Domain Amplification** (`JJK_DomainAmplification`, `AntiDomain.cs`). Toggle that
  wraps the caster in their own domain: immune to hostile domain sure-hit, and the canon
  counter to Infinity (`InfinityUtil.CanPierceInfinity` now also returns true for an
  attacker carrying the hediff). Drains 0.35 CE/tick before efficiency; collapses on empty
  reserve or a technique seal. Scroll-taught, no grade or gene gate.
- **NEW: Falling Blossom Emotion** (`JJK_FallingBlossomEmotion`). A one-shot parry: turns
  aside exactly ONE domain sure-hit and shatters doing it (consumed in
  `MapComponent_DomainManager.Pulse` via `TryConsumeFallingBlossom`). Pure XML - reuses the
  existing `Ability_SelfBuff` + `SelfHediffExtension`. Cheap, instant, no grade.
  This completes the three-way anti-domain kit the roadmap called for (§8.3): Simple Domain
  = area + allies + grinds down; Amplification = self + no decay + expensive + pierces
  Infinity; Falling Blossom = self + one parry + nearly free. `IsShieldedBySimpleDomain`
  was renamed `IsShieldedFromSureHit` and now covers Simple Domain + Amplification (kept
  side-effect free, because `HostilesInside` also drives summon targeting).
- **NEW EVENT: The Veil** (`JJK_VeilDescends` -> `JJK_VeilCondition`,
  `GameCondition_Veil`). A curtain drops: the sky turns bruised violet (`SkyTarget`
  override), sky-gazing joy is disabled, and one modest curse wave pushes in per in-game
  hour for 0.35-0.75 days. Uses vanilla `IncidentWorker_MakeGameCondition`, so no custom
  worker. Verified live: condition shows in the readout and the waves genuinely pressure a
  colony.
- **NEW EVENT: Sukuna's Finger Unearthed** (`JJK_SukunaFingerUnearthed`). A finger surfaces
  in reach of the colony with curses already converged on it - the main non-boss route to a
  finger, feeding the existing `CompUseEffect_SukunaFinger` / `JJK_SukunaInfluence` chain.
- **Curse race defNames renamed** off their trailing digits (RimWorld disallows them on
  ThingDefs): `JJK_Curse_Grade4/3/2/1` -> `JJK_Curse_GradeFour/Three/Two/One`. The
  `*_Kind` pawnkinds were already legal and are unchanged, and no C# referenced the races.
  **This breaks old saves containing those pawns** - fine for a mod still in development.
  16 startup warnings -> 0.
- **Obsolete `<race><wildness>` removed** from the three race bases. In 1.6 wildness is a
  StatDef (`<statBases><Wildness>`), which all three already set correctly - the old field
  was dead weight producing ~14 XML errors per launch. (Session 1 wrongly dismissed these
  as "not ours".)
- **Deploy hazard fixed:** a `JJK-Mod-Main.stale-backup-*` folder left inside RimWorld's
  `Mods/` directory registers as a **duplicate packageId** ("Tried loading mod with the
  same packageId multiple times"). Backups now live in `D:\Modding\Rimworld\_mod-backups`.
  Never park a mod backup inside `Mods/`.

### 6.4 QA playtest + def-integrity bugfix pass (2026-09-09)
Live playtest via the RimBridge automation bridge on fresh debug colonies. **The headline
finding was that the game was running a ~2-month-stale copy of the mod** (see the deploy
warning in section 1) - fixed by re-deploying, which is what made the rest of this pass
meaningful. Every startup def error the engine reported is now gone except the
digit-suffix warnings (below). Build 0/0; all fixes verified in-game after a restart.
- **Faction leaders (error-level).** All three JJK factions logged `Faction leader for X
  is null` on every world gen. Cause: no pawnkind declared `factionLeader` and no faction
  had a `Settlement` pawnGroupMaker - RimWorld's `TryGenerateNewLeader` requires *both*.
  Fixed: `JJK_Grade1Sorcerer` + `JJK_CurseUserElite` are now `factionLeader`, and all
  three factions gained a Settlement group. Verified: 3 errors -> 0 on a new world.
- **17 named cursed tools were free-craftable at any vanilla Smithy.** They inherit a
  complete `recipeMaker` from vanilla's `BaseMeleeWeapon` chain but define no cost, so the
  engine generated an unresearched, **costless** recipe for each - unlimited Inverted
  Spears of Heaven. (Last pass found 7; the other 10 only existed in the newer build.)
  Fixed with `<recipeMaker IsNull="True" />` per named tool (vanilla uses this attribute
  102x). The three Standard tools keep their real recipes.
- **`JJK_RoundDeer` had no usable melee attack**: its "hooves" tool links to `FrontLeftLeg`,
  a group that only exists on hooved bodies, while it inherited the shared *paws* body.
  Confirmed live - in ~35s of melee it never landed a real hit. Fixed by overriding
  `<body>QuadrupedAnimalWithHooves</body>`.
- **Invalid SoundDefs**: `Cloth_Drop` / `Leather_Drop` don't exist in vanilla; cursed
  cloth/leather/devilstrand now use `Standard_Drop`.
- **`JJK_CursedBioFerrite` burned forever** (flammable + `useHitPoints=false`) - Flammability -> 0.
- **`JJK_Sorcerer`** carried a dead `canGenerateOnPawnGeneration` field (not a TraitDef
  field); removed, `commonality 0` is the real safeguard.
- **`JJK_SorcererApprentice`** could roll a weapon budget below its cheapest tagged weapon
  and spawn unarmed; `weaponMoney` floor 120 -> 170.
- **Research label** "new shadow style: simple domain" -> "simple domain" (New Shadow Style
  is an unrelated, separately scroll-taught technique).
- **Collapse-domain tooltip** warned about a 6h/24h burnout that Simple Domain never
  incurs; it now shows a Simple-Domain-specific string (`JJK_CollapseSimpleDomainDesc`).
- **Exorcism drops could be silently forfeited.** `ExorciseCursedSpirit` bailed out when
  the victim left no corpse, so killing a curse with a big explosion - *including this
  mod's own AoE finishers* - dropped no residue and no boss technique remnant. It now
  falls back to `MapHeld`/`PositionHeld`.
- **Known remaining:** the 4 `JJK_Curse_GradeN` races (plus their generated `Meat_`/
  `Corpse_` defs) still end in a digit, which RimWorld disallows on ThingDefs - 16 log
  lines per launch. Deferred deliberately: renaming is a save-compat break and touches
  pawnkinds/factions/utils, so it wants its own pass.
- Verified working live: targeted ability casting end-to-end, grade progression Grade4 ->
  Calamity (unlocking Mahoraga, all 7 domains, every tier-2/3 move), the Disaster Curse
  incident + boss spawn, and cursed-residue drops on exorcism. Zero `JJKMod.*` exceptions
  across the whole session.

### 6.3 Soul mender - outward Reverse Cursed Technique
Added the ability to heal *other* pawns with RCT, as a rare trait, deliberately less efficient
than self-healing.
- `JJK_SoulMender` TraitDef (commonality 0.008 vs. RCT's 0.02). Grants the same `JJK_CT_RCT`
  tree, +0.1 CE regen, +0.1 MedicalTendQuality. **No Violent work tag** - this is the doctor
  archetype. Declared `conflictingTraits` with `JJK_RCT` on both defs.
- `Ability_ReverseCursedTechniqueOther` + `JJK_ReverseCursedTechniqueOther`: touch range
  (`effectRadius` 1.9), `canTargetSelf` false, 80 CE, cooldown 900, cast 60, pool 20 x output.
  **Efficiency rule: self = 0.5 healing per CE, outward = 0.25 per CE (exactly half).**
- **Structural fix**: the self-heal tier previously required the `JJK_RCT` trait specifically,
  which would have locked soul menders out of healing themselves. Changed to `minLevel 0` -
  the *tree* unlock is the real gate. Every `acquireRequirement` now names at most one trait.
- **Earned upgrade path** (`Patch_MenderInsight.cs`): a Harmony postfix on `TendUtility.DoTend`
  gives a player-faction RCT sorcerer with Medicine >= 8 insight equal to their Medicine level
  per tend; at 600 total (`AwakenThreshold`) their `JJK_RCT` trait is swapped for
  `JJK_SoulMender` and a letter fires. Roughly 60 tends at Medicine 10, 30 at Medicine 20.
  `Awaken()` removes the old trait first, then adds the new one, then calls `RecheckAbilities()`.
- Refactor: `RCTHealUtil.HealInjuries` now shared by both RCT abilities *and* Idle
  Transfiguration's Body Reconstruction (was three copies). Fixed a latent operator-precedence
  bug in the old filter: `Severity > 0 && tendable || Bleeding` -> `Severity > 0 && (tendable || Bleeding)`.
- Debug action "Awaken soul mender" added for testing.

### 6.2 Description-vs-mechanics audit and fixes
A full sweep comparing every description against what the code actually did, then fixing all
findings. Implemented the missing mechanics rather than deleting the promises:
- **Black Sword** now really does frenzy your shikigami on a kill (`JJK_ShikigamiFrenzy`).
- **Slaughter Demon** now really knocks targets back (`knockbackCells`).
- **Hiten** now really refunds CE on kill for Grade 1+ (`energyOnKill`).
- **Inverted Spear** now really suppresses its wielder's own cursed energy
  (`JJK_CursedEnergySuppressed` via the new `Comp_EquippedHediff`).
- **Cursed helmet** now really resists domain sure-hit (new `JJK_DomainSureHitResist` stat).
- **Six eyes cover** reworked per user spec into a pure blindfold (-100% sight, harmless to a
  Six Eyes bearer); its old +5% CT output was removed.
- **Soul Distortion** can no longer transfigure downed colonists or neutrals - hostiles only.
- Renamed `jawStrain` to `voiceStrain` and corrected all "jaw" text to "tongue".
- Corrected stale gene move-lists (CSM "up to five" -> 25 + Uzumaki, added Explode, Resonance,
  Line Segment, Divine Flame, the full Ten Shadows roster, "Turn Up the Volume").
- Finger Bearers now drop a Sukuna's Finger. Ryu (and all bonded summons) gained a Dismiss
  gizmo. Stale header comments across several files were corrected.

### 6.1 Earlier in the same arc
Canon items pass (8 named weapons + 6 new cursed-tool hooks + Sukuna's Finger), the canon
domains, the "strong new techniques" wave (Ice Formation, New Shadow Style, Amber), the
Ino/Mei Mei/Higuruma wave, signature moves for existing techniques, Disaster Curse bosses with
technique-remnant drops, and NPC sorcerer kit tiering.

---

## 7. Known Gaps & Open Issues

**Ranked by impact.**

1. **Workspace artwork is incomplete.** The actively loaded `JJK-Mod-Textured` copy has
   artwork absent from this source workspace (verified 2026-09-12). Preserve those assets
   during deployment. Audit the two copies before planning new placeholders; the historic
   claim that no art exists anywhere no longer describes the installed game.
2. **`gizmoSizeFactor` mod setting is dead.** It renders a slider and saves the value, but
   nothing ever reads it. Either wire it up or remove the control.
3. **Near-death RCT acquisition is implemented (6.7).** The healing progression ladder
   now works: qualifying combat survival -> rare RCT awakening -> medical practice -> soul
   mender. Remaining work is campaign balance, not another acquisition implementation.
4. **Technique rarity is deliberate (user preference).** Preserve random, somewhat
   rare innate techniques. Four existing remnants grant specific innate genes and
   should be reviewed against that preference before expanding acquisition routes.
   The four learned-skill scrolls are separate from innate technique generation.
5. **Combat audio implemented (6.14).** Thirteen original cues cover casts, domain
   transitions, boss patterns and puppet attacks. Individual projectile impact cues
   and subjective mix review remain; Boogie Woogie stays deliberately effect-free.
6. **School contracts and caravan expeditions are implemented (6.8, 6.11).** Future work
   could add vanilla Quest-tab integration and persistent completed-mission history.

---

## 8. Roadmap - What Can Be Built Next

Each entry lists the hooks that already exist, so an AI can judge the real cost.
Ordered roughly by value-per-effort.

### 8.1 Placeholder texture pass  *(highest value, low skill ceiling)*
Animal cursed corpses use vanilla species graphics (6.15); do not generate replacements.
Mechanical puppet sprites exist (6.14); their directional views and shell/item icons
remain. First compare the source workspace with the installed textured copy (section 1). Existing
art must be preserved; only missing paths need placeholders. Use `rg` to inventory texPath,
uiSkillIcon and iconPath references before creating assets.

### 8.2 Further Sukuna vessel story chapters
**Possession, borrowed Shrine, bargains and suppression are implemented (6.8).** Extend the
saved vessel comp for authored story events or longer-term consequences; do not add a second
possession loop. Preserve permanent Shrine genes and unpaid debt across save/load.

### 8.3 Further anti-domain refinement (all three counters already exist)
Canon has two counters beyond Simple Domain, and `DomainExtension` can already express both:
- **Falling Blossom Emotion** - a reactive shield that *shatters* an incoming sure-hit rather
  than warding it (a variant of `simpleDomainIntegrity` behavior).
- **Domain Amplification** - nullifies incoming techniques on contact; the canon counter to
  Infinity, which is already implemented and already has a `bypassesInfinity` concept to model against.
Both are already implemented (6.5); Amplification now also blocks innate abilities (6.6). Future refinement could model strength-dependent contact mitigation rather than treating every domain sure-hit as fully negated. Do not duplicate their scrolls or abilities.

### 8.4 Jujutsu High missions / exorcism contracts
**Implemented through Jujutsu headquarters (6.8, 6.11).** Local assignments plus caravan
expeditions for exorcism, rescue and cursed-object recovery reuse school rewards/reputation.
World sites, return objectives and persistence are already implemented. Future work could
add authored multi-stage missions, vanilla Quest-tab integration or completed-mission history.

### 8.5 Broader technique acquisition
**Superseded direction: preserve rare random innate techniques.** Do not add reliable
chosen-gene acquisition by default. Four learned-skill scroll recipes (6.7) and
mentorship (6.8) already exist; mentors must not grant innate genes. Possible future
items should develop existing sorcerers; the manuals in 6.16 now fill this role.
Grade-XP and owned-technique mastery manuals are now implemented in 6.16, with saved use
limits and diminishing mastery returns. Sukuna's finger still grants 400 base grade XP
with influence/berserk risks. Future work should tune acquisition frequency, not add
reliable chosen innate techniques.

### 8.6 Near-death RCT awakening
**Implemented and live-tested (6.7).** Uses a saved one-shot roll and a ten-day marker;
do not add a second downing hook. Future tuning should measure actual qualifying combat
recoveries, especially on pawns with altered pain thresholds.

### 8.7 Cursed corpses / Mechamaru
**Implemented and tested (6.9–6.10):** ordinary dolls, Mechamaru, three-core companions,
Panda/Gorilla/Sister forms and core loss, piloted Mode: Absolute with stored energy and
cartridges, communication relays and supplied NPC squads. Reuse these existing systems.
Deeper independent companion social/work behavior is implemented in 6.13. Future polish:
mechanical directional art, campaign balance and world-map communication. Animal
constructs use vanilla species art per 6.15. This is a construct system,
separate from cursed-spirit storage.

### 8.8 Culling Game endgame
**Implemented and tested (6.12):** three barrier colonies, rival sorcerer waves, Kogane
scores/rules, transfers, retreat/inactivity penalties, escalating home attacks, a final ritual
and one Calamity reward. Reuse the saved campaign rather than adding another manager.
Future extensions: more rival kits, additional authored rule choices, distinctive site art
and long-campaign balance. The nonlethal penalty and retreat rules are deliberate adaptations.

### 8.9 Smaller polish items
- Wire up or delete `gizmoSizeFactor` (gap #2).
- Refine the existing combat audio mix and individual projectile impacts (6.14).
- Shoko-style "RCT can heal others" already done; consider an RCT *revive* for fresh corpses.
- More binding vows (Overtime now implemented; the `BindingVowDef` system remains extensible).
- Additional named cursed tools - now pure XML thanks to the 14 on-hit hooks.

---

## 9. Testing Checklist

Verification combines a clean build, dev-only checks in the loaded game (`Run combat regression checks`: 20; `Run progression regression checks`: 24), real gizmo casts, and save/load checks. See the dated QA report for coverage; this is not a standalone unit-test project.

- **Build**: `cd "D:/Modding/Rimworld/JJK-Mod-Main/1.6/Source" && dotnet build -c Release`
  must report 0 warnings, 0 errors.
- **Def integrity**: launch RimWorld and check the log for red errors on load. Missing
  `texPath` files log warnings (currently: many - see gap #1).
- **Useful debug actions** (dev mode -> Rim-Kaisen category): force-open Domain Expansion,
  refill cursed energy, awaken soul mender; plus the god-mode "+mastery" gizmo per technique.
- **Spot checks worth repeating after ability changes**: cast each new ability on a dummy pawn;
  confirm gizmos appear for a freshly gene-implanted pawn (tests `RecheckAbilities`); confirm
  a save/load round-trip preserves grade XP, shikigami roster, absorbed curses, stored souls,
  and mender insight (all live in `GameComponent_JJK.ExposeData`).

---

## 10. Quick Orientation for a New AI Session

1. Read this file, then `README.md` (player-facing feature list).
2. The persistent project memory at
   `C:\Users\User\.claude\projects\D--Modding-Rimworld-JJK-Mod-Main\memory\project_jjk_mod.md`
   holds a dated, append-only log with finer implementation detail than this document.
3. Before writing C#, re-read **section 3 (gotchas)**. Most bugs in this project's history came
   from those 15 items.
4. Before writing a description, remember the standing rule from section 4: **descriptions must
   match mechanics.** An audit was already run once to clean up drift.
5. Prefer pure-XML additions using the existing generic ability classes and the cursed-tool
   hooks. Only write new C# when a genuinely new mechanic is required.
