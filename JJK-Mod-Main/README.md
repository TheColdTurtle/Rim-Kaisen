# Rim-Kaisen

A Jujutsu Kaisen mod for **RimWorld 1.6**, built on the **Taran Magic Framework**
(TMF). Run a jujutsu outpost, develop rare innate techniques, exorcise cursed
spirits, and take your sorcerers from Grade 4 through school missions to the
Culling Game and Calamity grade.

Sorcery uses Biotech genes and TMF abilities; cursed spirits use Anomaly's entity
systems. Features include Domain Expansions and clashes, Ten Shadows taming,
binding vows, cursed tools, puppet construction, schools, clans and expeditions.

[Installation](#requirements-and-installation) · [Getting started](#getting-started) ·
[Features](#features) · [Campaigns](#campaign-and-presentation-expansion) ·
[Known limitations](#status--known-gaps) · [Building](#building-the-assembly) ·
[Documentation](#documentation)

## Requirements and installation

| Requirement | Notes |
|---|---|
| RimWorld 1.6 | Supported game version. |
| Harmony | Required. |
| Biotech | Required for cursed-energy and innate-technique genes. |
| Anomaly | Required for cursed spirits' entity flesh and corpse systems. |
| Taran Magic Framework | Required for abilities and cursed energy. |
| Royalty, Ideology, Odyssey | Optional. Jujutsu belief paths require Ideology; some animal appearances use Odyssey with fallbacks when absent. |

1. Install the required DLC and dependency mods.
2. Place the Rim-Kaisen folder in RimWorld's `Mods/` directory. `About/`,
   `Languages/`, `Textures/`, `Sounds/` and `1.6/` should be directly inside
   that folder. Art and audio live in the shared root `Textures/` and `Sounds/`
   folders (loaded for every game version through `LoadFolders.xml`'s `/`
   entry); only version-specific `Defs/` and `Assemblies/` sit under `1.6/`.
3. Enable Rim-Kaisen after its dependencies. Relevant load order:
   **Harmony → RimWorld Core and enabled DLC → Taran Magic Framework →
   Rim-Kaisen**. Keep official DLC in the game's normal
   order; the key requirement is that all dependencies load before Rim-Kaisen.
4. Restart RimWorld after changing the active mod list.

For a source checkout, [build the assembly](#building-the-assembly) if
`1.6/Assemblies/JJKMod.dll` is absent or outdated. This workspace is not a complete
art distribution: preserve the artwork from an existing textured installation
when deploying updates. See [known limitations](#status--known-gaps).

## Getting started

To start with a full crew of sorcerers, pick the **Jujutsu Sorcerers** scenario
when you create a colony. You get a grade 2 Jujutsu High instructor with deep reserves
and three grade 4 students with average reserves. Each has one random cursed
technique and a Tokyo High uniform, and the colony starts with cursed tools,
talismans, cursed residue, and cursed materials refinement already researched.

1. Open **Options → Mod settings → Rim-Kaisen** to review natural cursed-gene
   generation, progression rates and curse incidents. Generation changes apply
   to future pawns.
2. Inspect a sorcerer's **dossier** for cursed energy, grade progress, technique
   mastery and unlock requirements. Innate techniques are random and rare;
   a reserve gene supplies cursed energy, while a technique gene supplies its tree.
3. Research in the **Jujutsu** research tab. Sorcerer Training opens practice
   and school facilities; the Cursed Materials Bench supports materials, tools,
   scrolls and construct crafting as their research unlocks.
4. Open **Jujutsu on the bottom bar** for headquarters, school contracts and
   expeditions. Complete each assignment's objectives and claim its reward there.
5. Develop existing talent through combat, scheduled practice, mentors and rare
   manuals. Scrolls teach learned skills such as Simple Domain; schooling and
   manuals do not grant or reroll innate techniques.

Use **Sorcery development** on a selected sorcerer or through their dossier for
personal domain refinements, binding-vow choices and other advanced progression.

## Features

### Mod settings

Open **Options → Mod settings → Rim-Kaisen** from the main menu or during a game.
The scrollable menu has 19 options grouped into progression, combat, cursed spirits,
and interface/effects, with explanations on hover and a reset-to-defaults button.

Controls include natural cursed gene generation and chance, grade and mastery XP,
Black Flash and near-death RCT awakening chance multipliers, manifestation and
disaster incident toggles, corpse curse chance/threshold/cooldown, ambient curse
pack strength, and exorcism residue drops. You can also adjust mood-based CE
recovery, enemy domain use, technique gizmo size, combat sounds and warning overlays.
Defaults preserve the original balance.
Settings apply across colonies; generation changes affect future pawns, and saved
RCT opportunities and corpse cooldowns retain their existing values.

See [settings verification and ranges](QA/Settings/REPORT.md).

### Jujutsu ideologies (optional Ideology DLC)

Choose **Jujutsu paths** on the starting ideoligion screen, or add one of the six
philosophy memes to a compatible custom ideoligion. These adapt JJK philosophies
to colony life rather than granting powers through belief.

| Path | Colony focus |
|---|---|
| Guardians of Humanity | Protect ordinary people; charity, school missions and exorcism. |
| The New Generation | Teach sorcerers through actual mentored practice; reject clan prejudice. |
| Clan Orthodoxy | Respect innate talent and Grade 1+ leadership; honor school duties. |
| Sorcerer Supremacy | Build a sorcerer-only community; mixed colonies create mood and social tension. |
| The Sovereign Self | Respect strength and worthy victories; accept indulgence without charitable obligations. |
| Cursed Evolution | Faster research and morale from Jujutsu discoveries; accept ruthless experimentation. |

Each path includes required precepts and a themed gathering using vanilla festival rules.
Mood rewards are capped rather than stacking with every kill or practice session.
Only one Jujutsu philosophy can be selected at a time. Existing colonies retain their
beliefs, and innate techniques remain random and rare.

### Cursed energy & sorcerer grades

- **Cursed Energy** (`JJK_CursedEnergy`) is the TMF ability resource powering every
  technique. Max pool, regen, usage efficiency, and CT output are driven by stats.
- **Sorcerer grades** (Grade 4 → Calamity) via the `JJK_SorcererGrade` hediff.
  Grade XP is tracked per pawn by `GameComponent_JJK`, earned by casting and
  hostile kills; higher grades unlock higher-tier moves and boost reserves / output.
  The first 40 paid casts per rolling game day grant 3 base grade XP and 2 mastery
  each, shared across techniques and preserved through saves. Free controls earn
  none; successful puppet orders qualify through their core costs. Combat kills,
  training and study use separate rewards. The dossier shows the remaining allowance.
- **Reserve genes** (Shallow → Bottomless) set the pool size and grant the
  sorcerer trait. **Heavenly Restriction** and the archite-tier **Six Eyes**
  (near-free technique cost) are also genes.
- Natural CE recovery starts at 96/day; deeper innate reserves gain diminishing
  recovery bonuses. At normal mood without gear, average reserves refill in about
  1.5 days and bottomless reserves in 2.6–2.8 days, depending on grade.
- Optional: low pawn mood speeds CE regen (curses are born of negative emotion).

### Cursed techniques
Innate technique genes grant ability trees. Moves can require sorcerer grade,
technique mastery or additional talents; RCT and scroll-taught skills have their
own requirements. Implemented techniques include:

- **Disaster Flames** (Jogo) — flame bolt, a piercing volcanic lance, sonic
  Ember Insects followed by a delayed explosion, and a telegraphed Maximum: Meteor.
- **Blood Manipulation** (Kamo/Choso) — piercing blood, slicing exorcism, blood edge,
  Flowing Red Scale, and Convergence: prepare one stronger Piercing Blood or a
  wider, delayed Supernova.
- **Shrine** (Sukuna) — dismantle, contact-range Cleave that adapts to toughness
  within a damage cap, dismantle: spiderweb, and Divine Flame.
- **Disaster Tides** (Dagon) — a wave that pushes and slows enemies, followed by
  a fixed hunting ground launching six volleys of visible fish. Outside the domain,
  fish can be evaded or intercepted by cover.
- **Disaster Plants** (Hanami) — delayed binding roots, a sustained root thicket,
  cursed buds that feed on paid CE casts, and flowers that disrupt enemy accuracy.

- **Ten Shadows** — summon shikigami (Divine Dogs, Nue, Toad, Great Serpent,
  Rabbit Escape, Round Deer, Max Elephant, Tiger Funeral, Piercing Ox, and the adaptive
  **Mahoraga** at Calamity). Most are tamed by first defeating them; a slain
  tamed shikigami is lost for good.
  Mahoraga fully regenerates after every wheel spin and learns cursed phenomena
  separately from bullets, blades and explosions. Basic physical damage cannot
  kill after its first adaptation; complex techniques remain lethal until fully
  adapted. Control effects and Infinity can also be learned through exposure.
  Open **Wheel adaptations** to inspect progress. See the
  [Mahoraga implementation report](QA/Mahoraga/IMPLEMENTATION.md).
- **Limitless** (Gojo) — Infinity (toggle), Lapse: Blue, Reversal: Red,
  Hollow Purple, and a spatial teleport. Red/Purple also require RCT.
- **Cursed Speech** (Inumaki) — instant spoken commands: Don't Move (stun),
  Blast Away (AoE stagger), Crush (heavy hit), and Explode. Output scales with
  actual **Talking capacity**. Completed casts leave tendable, bleeding tongue
  cuts; overuse degrades the voice and weakens future words.
- **Straw Doll Technique** (Nobara) — embed cursed nails with Nail Volley /
  Nail Scatter (a stacking, decaying counter), then **Hairpin** detonates them
  on one target for damage scaling with the nail count. The advanced
  **Hairpin: Resonance** detonates every nailed pawn on the map at once.
- **Ratio Technique** (Nanami) — mark a 7:3 weak point, strike it in melee, and
  trigger a delayed Collapse. Collapse countdowns persist through saving and loading.
- **Boogie Woogie** (Todo) — swap positions with another pawn. Requires two
  functioning hands, including replacement arms; Manipulation affects cooldown.
- **Idle Transfiguration** (Mahito) — reshape hostile human souls, store and
  redeploy transfigured servants, launch them as projectiles, and reconstruct yourself.
- **Projection Sorcery** — a speed toggle, Frame Freeze and Top Speed Punch.
- **Star Rage** (Yuki) — virtual-mass strikes and the Garuda summon.
- **Cursed Spirit Manipulation** (Geto) — absorb weakened or much lower-grade
  curses, release individuals from a persistent roster, or sacrifice selected
  curses to Maximum: Uzumaki. See [headquarters and progression](#jujutsu-headquarters--long-term-progression).
- **Ice Formation** (Uraume) — Ice Spear, Frozen and Ice Fall.
- **Mythical Beast Amber** (Kashimo) — lightning attacks and Turn Up the Volume.
- **Auspicious Beasts** (Ino) — Kaichi, Reiki, Kirin and Ryu.
- **Black Bird Manipulation** (Mei Mei) — Bird Strike and a commanded crow flock.
- **Deadly Sentencing** (Higuruma) — Judgement verdicts, confiscation and
  Executioner's Sword, with an early domain progression path.
- **Puppet Manipulation** (Mechamaru) — bind and remotely operate mechanical
  cursed corpses. See [cursed corpses and Mechamaru](#cursed-corpses--mechamaru).

The [legacy technique report](QA/LegacyTechniques/REPORT.md) documents the disaster,
blood and Shrine combos, balance values and verification. Explosive attacks can
hit allies; selective restraints and waves only affect enemies. Sustained fields
end when their caster can no longer maintain the technique; already-armed blasts
retain their countdowns.

### Learned skills and Reverse Cursed Technique

- **New Shadow Style** — scroll-taught sword techniques that scale with Melee
  skill and do not require an innate technique gene.
- **Reverse Cursed Technique** — self-healing (trait-gated), scaling with grade.
  Player sorcerers can rarely awaken RCT after recovering from a severe hostile-combat
  downing: 5% per qualifying opportunity, increased to 10% by RCT research. Recover
  within ten days; the opportunity cannot reset during that period. Awakening grants
  the talent without healing existing wounds or refilling cursed energy.
  The rare **soul mender** trait additionally unlocks **RCT: Mend**, healing
  *another* pawn at a touch — deliberately half as efficient per point of cursed
  energy as mending yourself, on a longer cooldown. A pawn is either born a soul
  mender or **awakens into one**: an ordinary RCT sorcerer who tends enough of
  other people's wounds (Medicine 8+) eventually understands a body that is not
  their own, and their trait upgrades on the spot. Soul menders also gain **RCT: Exorcise**: a short-range discharge of positive energy that burns hostile cursed spirits (80 CE, 60 base damage). Mend cannot heal a cursed spirit body.

### Domains

- **Domain Expansion** — per-technique domains that raise a barrier, amplify the
  caster's technique to sure-hit inside, and apply domain effects. Baseline power
  scales up with **technique mastery XP**.
- **Domain clash** — overlapping domains resolve by effective mastery; the loser
  collapses into burnout, near-equals shatter together.
- **Simple Domain** — a defensive counter-domain (learned from a scroll, not
  auto-granted) that shields the caster and nearby allies and is gradually worn
  down by hostile domains.
- **Domain Amplification** — scroll-taught self protection from domain sure-hits and a melee counter to Infinity. Prevents innate technique casting and ends innate toggles while active; RCT and learned barrier skills remain available.
- **Falling Blossom Emotion** — scroll-taught, single-use domain sure-hit parry.
- Enemy sorcerers open their own domains in combat (toggleable).

### Additional innate techniques
Ten more techniques join the random pool; advanced moves require grades and mastery.
Copy, Technique Extinguishment and Pachinko are especially rare and flagship-gated.
These additions do not increase the overall chance of becoming a sorcerer or add
chosen-technique scrolls.

- **Construction** — persistent bullets/blades with a shared daily production limit,
  Liquid Metal, Insect Armor, a delayed Perfect Sphere, and **Threefold Affliction**.
  Sphere damage is bounded for gameplay and can hit allies.
- **Sky Manipulation** — projectile redirection with upkeep/interception costs,
  sight distortion and Thin Ice Breaker.
- **Solo Forbidden Area** — a stationary ritual amplifies nearby allied sorcerers;
  five uninterrupted seconds strengthen the bonus. Damage or movement breaks it.
- **Contractual Re-Creation** — burn actual receipts for knives, a delayed falling
  weight or restored rest. Receipts come from successful colony-map trades and rare rewards.
- **Inverse** — weak hits become dangerous and strong hits weaken, within damage limits.
- **Love Rendezvous** — five star marks enforce an approach order and attract matching marks.
- **Antigravity System** — mobility and gravity resistance; RCT unlocks the short-range
  gravity reversal and projectile-grounding field.
- **Pachinko** — Train Doors and **Idle Death Gamble**. Six saved spins can award a
  4-minute-11-second jackpot with immense CE and automatic healing. Failure causes burnout.
- **Copy** — manifest Rika for five minutes, once per day. Consuming an actual enemy
  limb stores an imprint; borrow one of three stored techniques with three casts each.
  Regrowth invalidates a living donor's sample. Borrowed domains are blocked, and dismissal
  removes borrowed powers. Rika currently uses existing spirit artwork.
- **Technique Extinguishment** — temporary seals, mastery-dependent domain breaking
  and **Jacob's Ladder**, which is particularly damaging to cursed spirits.

See [AI_CONTEXT.md](AI_CONTEXT.md) §6.17 for exact mechanics and
[QA_TEST_REPORT.md](QA_TEST_REPORT.md) for verification and remaining balance limits.

### Cursed spirits

- Curse races by grade (Grade 4 → Special) as Anomaly-style entities, factionless
  permanent manhunters; killing one exorcises it and drops cursed residue.
- **Manifestation** incident, plus a **corpse-driven spawner**: the more corpses
  left lying on a home map, the more likely curses are to coalesce — bury or
  cremate the dead to stay safe.
- Curse Users faction fields curse spirits in its raids.

### Binding vows
Swear a singular binding vow at the **Binding Vow Altar**. Vows trade something
away for power — some permanent, some conditional (active only when alone,
outnumbered, at night, low on health, etc.).
**Overtime** trades 20% technique output during 08:00–18:00 for 20% extra output
outside those hours. It follows local time and occupies the same single-vow slot.

### Other systems

- **Research** — a dedicated **Jujutsu** research tab (normal bench research).
- **Materials** — Cursed Residue, Cursed Steel, Cursed Cloth, Cursed Bio-Ferrite,
  refined at the Cursed Materials Bench.
- **Cursed tools & apparel.**
- **Technique scrolls** — learn certain abilities (e.g. Simple Domain) by reading.
  Research **Jujutsu Scroll Transcription** to write New Shadow Style scrolls at
  the Cursed Materials Bench using cloth and cursed residue. Simple Domain and
  Falling Blossom Emotion also require Simple Domain research; Domain Amplification
  requires Domain Expansion Theory. Writing requires Intellectual 6/8/10/12 respectively.
- **Factions** — Tokyo Jujutsu High (ally), Kyoto High (rival), Curse Users (enemy),
  with pawnkinds and sorcerer xenotypes.
- **Kenjaku storyteller** — mood-driven escalation, curse-user raid scheming, and
  cursed-spirit threat budgeting.
- **Black Flash**, mood-fuelled CE, and reserve-gene rolling at pawn generation.

### Jujutsu headquarters & long-term progression
Open **Jujutsu on the bottom bar** to manage school contracts and inspect your sorcerers.
This is separate from the Jujutsu research tab.

- **School contracts:** accept infestations, rescues, recoveries, or higher-tier boss hunts
  from Tokyo and Kyoto High. Encounters appear on the current home map. Complete them
  within three days and claim payment for residue, scrolls, tools or manuals, reputation,
  goodwill and grade XP. Reputation 20/50 unlocks tiers 2/3; each school has a two-day
  wait after a completed or failed contract before offering another.
- **Rare study manuals:** grade manuals give 75/100/150/200 base grade XP at Grade
  4/3/2/1, once per grade. Mastery manuals develop an innate technique already owned,
  giving 250/125/60 mastery XP across three uses per technique. Both take 30 seconds
  to study, consume one manual on completion, and share a three-day study cooldown.
  Find them as rare quest rewards or in tier-three school rewards; they cannot be
  crafted and never grant or reroll innate techniques.
- **Promotion trials:** choose a candidate through headquarters. Defeat a grade-scaled
  curse pack while the candidate personally damages at least two assigned enemies
  (bonded shikigami count). Keep the candidate standing at home until claiming.
  Earn candidate-only grade XP, a cursed tool, school standing and goodwill. One
  successful trial per starting grade, five days between attempts, and the usual
  school standing requirements apply. Trials grant XP, not guaranteed promotions.
- **Curse encounters:** warned ambushes manifest after ten seconds. Stalking curses
  can be deterred by two nearby colonist escorts before they attack. Destructible
  miasma nexuses create six-tile fields that slow exposed creatures and cause pain;
  walls block exposure, while cursed spirits and cursed-corpse constructs are immune.
  Destroy the source or stay clear until it dissipates. These encounters share a
  two-day map cooldown and become eligible after day ten.
- **World-map expeditions:** choose an **Expedition** offer while viewing your home colony.
  A haunted settlement appears 2–8 tiles away. Form a caravan, visit the site and clear its
  assigned cursed spirits. Rescue missions also require releasing the protected sorcerer
  (who joins your colony) and bringing them home alive. Recovery missions require carrying
  the specific sealed object home; claiming payment hands it over. At least one expedition
  colonist must return to the commissioning colony. You have **20 days**, including travel
  and claiming payment. Use **Reform caravan** to return. Retreating preserves enemies and
  loot. Expeditions share school reputation, rewards, active-contract limits and cooldowns
  with local assignments.
- **Culling Game endgame:** open **Culling Game — Kogane** in headquarters after day 60,
  with a special-grade sorcerer at home and a hostile Curse Users faction. Kenjaku announces
  eligibility automatically; other storytellers can also run the campaign. Clear three
  barrier colonies and a final ritual, then bring a participating special-grade sorcerer
  home to claim one **Calamity awakening**. Kogane tracks individual points, 100-point
  rules for transfers/free passage, retreat penalties and the 19-day inactivity seal.
  Three escalating campaign attacks threaten your home. This adaptation allows retreat
  and uses nonlethal technique sealing; it does not reproduce canon's lethal removal rule.
- **Sorcerer dossier:** see grade progress, cursed energy, technique mastery, domain
  requirements, RCT progression and binding vows. Also available through a pawn gizmo.
- **Individual curse roster:** captured curses retain their identity, injuries and abilities.
  Choose which to release and which Maximum: Uzumaki consumes; all are selected by default.
  Storage holds 25. Released curses attack nearby enemies and can be recalled with Absorb.
  Stored curses escape if their controller dies. An empty roster retains the existing
  lesser-curse summon fallback.
- **Practice and mentorship:** build a jujutsu training post after Sorcerer Training.
  Choose a technique, optional mentor and daily two-hour window in the dossier; enable
  Research work for scheduled practice. Each completed session takes 1,800 ticks and
  costs 10 CE, with diminishing returns and an 80-progress daily cap. Experienced mentors
  improve practice and can teach scroll-based skills they know. Innate genes cannot be taught.
- **Sukuna vessels:** accumulating influence can trigger temporary possession, indiscriminate
  Shrine attacks and, at high influence, Malevolent Shrine. A voluntary bargain grants
  6,000 ticks of borrowed power, increases influence and incurs a later possession.
  Craft suppression talismans after RCT research to postpone possession for a day;
  suppression does not erase the debt. The finger's immediate berserk risk remains.
- **Boss encounters:** Jogo marks eruptions, Hanami marks root attacks, Dagon telegraphs a
  forward tidal sweep, and Mahito commits to close-range soul attacks. Move out of the
  warning area, then exploit the brief recovery opening for 35% extra damage.

### Cursed corpses & Mechamaru
Research **Cursed Corpse Construction**, then craft doll shells, Mechamaru shells and repair
kits at the Cursed Materials Bench. Activating a shell costs 30 CE and gives its core 60/120
charge. Any sorcerer can bind an ordinary doll; Mechamaru requires the new innate
**Puppet Manipulation** gene. Research does not grant that gene.

- Ordinary dolls guard independently on stored energy. Mechamaru requires a conscious
  controller on the same map; the controller can be physically unable to walk.
- Select a puppet for **Move puppet**, follow, standby and weapon controls. Mechamaru has
  **Ultra Cannon, Ultra Spin, Ultra Shield, Boost On and Ultimate Cannon**, plus automatic
  cannon fire. The controller also gets remote orders and Remote Recharge.
- Attacks spend core charge; active cores also drain slowly. Standby conserves energy.
  Right-click with a sorcerer to transfer 30 CE into 60 charge. Repair kits heal 30 damage
  or restore one missing part. Destroyed cores cannot be revived.
- One bound construct per ordinary sorcerer. Puppet Manipulation raises the shared limit
  to two at Grade 2 and three at Special. Damage, ownership and cooldowns survive saving.
- These are constructed objects, not absorbable cursed spirits. They use tinted vanilla
  silhouettes. The advanced research branches add the following:
- **Independent cursed corpse cores:** craft three compatible cores and a Panda-type shell.
  After 45 days, it generates its own energy and stops occupying a control slot. Switch
  between balanced Panda, offensive Gorilla and defensive Sister forms. Gorilla adds an
  armor-ignoring Drumming Beat to successful melee hits but drains more energy. Core damage
  disables its form; repairs can heal damage, but cannot replace a destroyed soul core.
  Losing all three cores kills the companion. Sister's defensive role is a gameplay adaptation.
- **Deeper independent companions:** select a mature three-core corpse and open
  **Independent companion** to name it, choose a preferred friend and assign Companion,
  Hauler, Rescuer or Guard routines. Social visits build trust, provide recreation and give
  colonists a mood benefit. Companions mourn lost friends and cores, seek comfort, and can
  form new friendships after their creator dies. They haul real items, rescue colonists
  into beds and repair themselves using physical repair kits. Manual move/hold orders and
  standby take priority. Bodies, forms, injuries and permanent core losses are preserved.
- **Advanced puppet engineering:** craft **Mode: Absolute**, then have its bound Grade 1+
  Puppet Manipulation sorcerer enter the cockpit. The real pilot remains inside, with normal
  needs and injuries, and can exit or be ejected when the frame falls. Store CE one-for-one
  in a 2,400-point reservoir: One-year charge costs 120, Miracle Cannon 240, and Pigeon Viola
  600 for five tracking bolts. The year names use gameplay energy costs, not literal years.
- Craft and load up to **four Simple Domain cartridges**. Spend one for a brief cockpit
  sure-hit ward, or inject it into a melee target for an armor-ignoring strike.
- **Communication puppets:** up to three per creator, separate from combat limits. Warn of
  visible enemies within 30 tiles and deliver a recorded message once after the creator dies,
  as long as their finite battery remains active.
- School and curse-user combat forces can field **puppet operators with two escorts**.
  Their puppets require a functioning operator and use supplied energy.

### Combat presentation

- Distinct synthesized sound cues for technique families, domain transitions, boss
  wind-ups and puppet attacks. Boogie Woogie keeps its clean, effect-free swap.
- Hatched blast warnings with countdowns and friendly-fire notices; named boss
  wind-ups and recovery openings.
- Domain boundaries and labels distinguish open areas, sealed barriers and Simple
  Domain shelters, including remaining integrity.
- Animal cursed corpses use matching vanilla animal sprites. Ordinary dolls have an
  **Animal appearance** selector for bears and foxes, plus pandas with Odyssey.
  Panda/Gorilla forms use Odyssey's animals (grizzly/megasloth fallback without it);
  Sister uses a rhinoceros. Appearance changes do not alter construct stats.
- Mechamaru, Mode: Absolute and communication puppets use matching front, side
  and rear mechanical sprites, with mirrored west views.

### Colony life and world content

Open **Jujutsu → Colony life — school, clans and rivals** for the school roster,
clan petitions and rival histories. The three new expedition types appear alongside
existing school contracts.

- **Containment vaults:** build after Sorcerer Training and haul dangerous relics,
  Sukuna fingers or sealed mission objects inside. Seals decay by 12% per object
  per day. Research workers with 20 CE maintain them below 75%; manual maintenance
  is available by right-click. Neglect brings nightmares, possession attempts and
  curse outbreaks. Loose dangerous relics attract curses every two days.
- **Player curtains:** research Simple Domain, then place aligned anchors within
  40 cells. Four corners can enclose a rectangle. Give all anchors the same channel
  and restriction, fuel them with residue and raise them. Each anchor costs 2/4/6
  residue per day to block curses/hostiles/everyone. Destroyed or empty anchors
  drop their links. Inspect for gaps around existing structures. Curtains restrict
  physical movement; teleportation and ranged techniques can cross them.
- **Investigations:** travel to a school investigation site, then right-click its
  residual-energy trail, survivor interview point and haunted scene with colonists.
  All three clues reveal an enemy with a 30% incoming-damage weakness and prevent
  an ambush. Confronting the ward early brings a stronger pack and nearby ambushers.
- **Jujutsu school:** build a school desk after Sorcerer Training. Enroll up to eight
  active students or pay 150 silver for a new colonist every ten days. Intake uses
  ordinary random talent generation. Order group classes with a Grade 2+ teacher;
  pupils receive credit once per day. Invite a school instructor for a three-day
  visit (200 silver, ten-day cooldown). Assign a field mentor and take both on an
  expedition. They must be together at the active site and both return alive.
  Five lesson days and two successful supervised expeditions allow graduation.
  Schooling develops skills and existing techniques; it never grants an innate gene.
- **Clan politics:** Gojo, Zenin and Kamo issue recruitment demands, inheritance
  disputes and leadership petitions. Accepting helps one clan and costs standing
  with its competitors; refusing or ignoring a petition costs standing. Recruitment
  permanently transfers the named pawn, while representatives remain colonists.
  Inheritance claims cost 250 silver and award a dangerous relic. Clan standing
  affects the curse support accompanying recurring rivals.
- **Civilian evacuations:** escort or carry ordinary survivors to the extraction
  beacon using right-click orders. At least two of three must leave alive; killing
  every curse is unnecessary. Reinforcements arrive while extraction is incomplete.
  Return a participating colonist home and claim the school reward.
- **Rule-bound hauntings:** investigate ruined hospitals, shrines, tunnels and schools.
  Tend the hospital survivor, return the shrine's specific stolen offering, destroy
  both tunnel keystones, or hold a school vigil with two undrafted colonists nearby.
  Complete the ward ritual to break the haunting and recover a dangerous relic.
  Killing enemies alone does not end it. Damage interrupts the ritual.
- **Recurring rivals:** after day 20, colonies with two sorcerers can face a named
  rival. Injured rivals attempt a physical retreat to the map edge. Escape preserves
  their identity, injuries and remembered opponent. After ten days they can return
  with more mastery and tactics that target an opponent, vulnerable support pawns,
  or curtain anchors. Death, capture or recruitment ends the rivalry.

This expansion uses existing and vanilla artwork. See
[colony-life test report](QA/ColonyLife/REPORT.md) for verified behavior and remaining
balance limitations.

### Deeper sorcery mechanics

The [September 15 verification and fixes](QA/SorceryDevelopment/Followup/REPORT.md)
cover the follow-up fixes to these systems. Blocked hits preserve protection vows, successful
confrontations preserve longer purchased silence, rapid casts retain their trails,
and the development panel keeps expanding choices in its scrollable column.

Select a sorcerer and open **Sorcery development** (also available from their dossier).
Choices show their benefit, cost and permanence before you commit.

- **Binding vows:** swear at the existing altar; the one-vow limit still applies.
  Close range trades 40% of targeted technique range for 30% output. Spoken
  preparation adds three seconds to every cursed-energy cast for 25% output;
  below 50% Talking, casting is blocked. Protection names another colonist and
  grants 30% output within 12 cells. Their death, departure from your faction,
  or damage inflicted by the sworn protector permanently changes that to −25%
  output and causes six days of grief. Distance merely suspends the benefit.
- **Reveal your hand:** explain your technique to a hearing hostile human within
  12 cells and line of sight. For 30 seconds, gain 20% output; that enemy takes
  30% less damage from you and deals 25% more to you. Cooldown: 100 seconds.
- **Personal domains:** at 1,000 earned mastery XP in a domain's technique, choose
  one permanent refinement. Condensed: 35% smaller radius and 35% greater sure-hit
  strength. Fortified: 25% more effective mastery in clashes, with 20% higher
  upkeep; requires a closed domain. Economical: 35% lower upkeep and 15% less
  sure-hit strength. Damage, stun duration and domain summon counts use the strength
  modifier. Simple Domains are unaffected; choices apply on the next opening.
- **Cursed-tool attunement:** a hostile melee hit begins an exclusive bond with
  that physical weapon. Three days wielded on a map and 20 practice hits unlock
  a six-damage signature strike, limited to once per ten seconds. Practice also
  counts at most once per ten seconds. Loss or unequipping causes −6 mood for five
  days; recovering the weapon clears that memory. Another living wielder cannot
  inherit the owner's progress.
- **Residual tracking:** Grade 2+ sorcerers spend 5 CE to sense hostile technique
  residue within 25 cells or investigation clues within 50. Traces last six
  in-game hours and include a short movement trail after casting. Follow them
  on foot to the source; a departed hostile can reveal a nearby camp with three
  defenders. Camp discoveries are limited to once per five days per map and
  expire after five days. Locating investigation clues does not complete them.
- **Sukuna's inner conflict:** a ten-second, 30-CE confrontation can earn resolve
  and suppress possession for half a day; failure strengthens influence and
  triggers possession. A competing, one-time bargain buys three days of silence
  for a permanent 15% maximum-CE sacrifice. Existing borrowed-power bargains remain.
  Possession starts a 100-second rescue objective: subdue the vessel or let the
  seizure end, then another sorcerer anchors their soul for five seconds and 40 CE.
  Rescue creates pawn-specific trust lasting 30 days. Possession victims remember
  their attacker, while missed rescues add influence and distress.
- **Limited shikigami inheritance:** at 500 Ten Shadows mastery XP, permanently
  lost compatible shadows can empower tamed heirs. Choices include Toad → Nue
  (limited stun), Great Serpent → Nue (melee damage), Nue → Great Serpent (limited
  stun), Round Deer → Tiger Funeral (healing and pain resistance), and Tiger Funeral
  → Piercing Ox (melee damage). Maximum two inheritances; each participant may be
  used once, with no chained inheritance. Dogs retain Totality; Mahoraga, rabbits,
  domain summons and other techniques are excluded. These combinations are gameplay
  adaptations, and never restore a lost shadow.

See [sorcery QA report](QA/SorceryDevelopment/REPORT.md) for runtime checks,
save/load coverage and remaining balance limits.

## Campaign and presentation expansion

- **Multi-stage school operations:** Tier 3 schools offer a 30-day investigation →
  rescue → pursuit → boss mission at a persistent expedition site. Full evidence,
  rescuing all civilians, and pursuit tactics change later encounters. Advance
  stages through Jujutsu headquarters; finish the boss and return home to claim.
- **Culling rules:** buy negotiated truces, bounties and protected anchor areas
  through Kogane. Truces can skip a wave for a further payment; bounties award
  kill points and provoke reinforcements; sanctuaries protect both sides. Rival
  pressure increases later waves and raids.
- **Sealing operations:** charge three anchors, hold a living overwhelming enemy
  within eight cells with two sorcerers, and complete an uninterrupted ritual.
  Defend the resulting prison onsite or transport it home and defend it there.
  The original enemy remains alive inside; destruction before securing custody
  can release it. No innate technique is awarded.
- **Mission history:** headquarters and each sorcerer's dossier open a saved
  archive of contracts, promotions, Black Flashes, lost shadows and major victories.
  Lifetime totals persist; the latest 2,000 events are retained. Recording begins
  with this update.
- **Technique presentation:** distinct domain floor patterns, targeting boundaries
  and labels, directional mechanical puppets, and stronger hit effects. Existing
  combat-overlay settings control the added effects.

See the [campaign/presentation report](QA/CampaignPresentation/REPORT.md) for exact
conditions, artwork, deployment evidence and validation limits. That recorded QA
pass built with no warnings or errors and passed 216 runtime checks, plus actual
ritual save/load and targeting-command checks.

## Status & known gaps

- **Workspace artwork is incomplete.** The installed textured build contains artwork
  absent from this source folder. Preserve that artwork when deploying; some new objects
  reuse existing or vanilla graphics. Art belongs under `Textures/...`.
- Balance is first-pass and expected to be tuned in play.
- Save/load and migration checks cover the scenarios documented in the QA reports;
  exhaustive compatibility with other mods and all existing saves is not established.
- Calamity grade is unlocked through the Culling Game's one-time campaign reward.
- Assignments include local contracts and caravan expeditions, managed in Jujutsu headquarters;
  they do not appear as vanilla Quest-tab chains.
- The latest GABS balance pass passed **512 checks**, sampled two four-day camps
  and six staged fights, and corrected progression, CE recovery and crafting
  outliers. See the [campaign balance report](QA/CampaignBalance/REPORT.md) for
  measurements and limits; full-season balance, actual trading income and equipped
  late-game comparisons still need more play. Audio mix tuning also remains.
- The [performance fixes report](QA/Performance/Fixes/REPORT.md) records reduced
  domain, boss-warning and other per-frame work, with 132 runtime checks passing.
  Domain damage pulses and barrier destruction can still cause brief spikes;
  measurements describe the tested colonies, not a performance guarantee.
- Nondefault settings were checked for persistence, reset and bounds, but their
  combat balance has not been playtested.

## Building the assembly

The C# project targets **.NET Framework 4.8** and outputs to
`1.6/Assemblies/JJKMod.dll`. Namespace: `JJKMod`; definition prefix: `JJK_`.

1. Install the .NET SDK with support for building .NET Framework 4.8 projects.
2. In [`1.6/Source/JJKMod.csproj`](1.6/Source/JJKMod.csproj), confirm the
   `TaranMagicFramework` `HintPath` matches your TMF installation. The default
   expects a sibling `Taran Magic Framework/1.6/Assemblies/TaranMagicFramework.dll`.
3. From the mod root, run:

   ```powershell
   dotnet build 1.6/Source/JJKMod.csproj -c Release
   ```

The build restores `Krafs.Rimworld.Ref`, `Lib.Harmony` and `Krafs.Publicizer` from
NuGet. Building updates the workspace assembly; a separate installed copy of the
mod must also receive the changed assembly, definitions and other required assets.

## Documentation

- [Development context](AI_CONTEXT.md) — architecture, implementation details and deployment notes.
- [QA test report](QA_TEST_REPORT.md) — recorded validation passes and their limitations.
- [Settings](QA/Settings/REPORT.md) — controls, ranges and persistence verification.
- [Campaign balance](QA/CampaignBalance/REPORT.md) — progression, cursed energy and economy measurements.
- [Mahoraga](QA/Mahoraga/IMPLEMENTATION.md) — adaptation mechanics and save migration evidence.
- [Sorcery development](QA/SorceryDevelopment/REPORT.md) and [follow-up fixes](QA/SorceryDevelopment/Followup/REPORT.md).
- [Colony life](QA/ColonyLife/REPORT.md) and [campaign presentation](QA/CampaignPresentation/REPORT.md).
- [Performance fixes](QA/Performance/Fixes/REPORT.md) — profiling, improvements and remaining spikes.
