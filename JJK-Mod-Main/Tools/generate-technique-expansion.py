"""Author the ten-technique wave. Run from the repository root; stdlib only."""
from pathlib import Path
from copy import deepcopy
import xml.etree.ElementTree as E

ROOT=Path(__file__).resolve().parents[1]
out=E.Element('Defs')
def add(parent,tag,text=None,**attrs):
    node=E.SubElement(parent,tag,attrs)
    if text is not None: node.text=str(text)
    return node
def values(parent,tag,data):
    node=add(parent,tag)
    for k,v in data.items(): add(node,k,v)
    return node
def lis(parent,tag,items,**attrs):
    node=add(parent,tag,**attrs)
    for x in items: add(node,'li',x)
    return node
def write(node,path):
    E.indent(node,space='  ')
    E.ElementTree(node).write(ROOT/path,encoding='utf-8',xml_declaration=True)

trees=[
('Construction','construction','Mai and Yorozu’s inefficient matter creation. Creates a physical bullet or blade once per day; advanced users shape liquid metal, wear insect armor and form a delayed Perfect Sphere. Created objects persist. Sphere damage is bounded for gameplay.','CT_StarRage',.6),
('SkyManipulation','sky manipulation','Uro’s manipulation of the sky as a surface. Redirect hostile projectiles, distort an enemy’s aim and strike with Thin Ice Breaker. Guarding costs additional cursed energy per interception.','CT_Limitless',.65),
('SoloForbiddenArea','solo forbidden area','Utahime’s support ritual. Stand still to amplify nearby allied sorcerers. Five uninterrupted seconds strengthens the bonus. Moving, damage, stun, suppression or exhausted energy ends the channel.','CT_CursedSpeech',.7),
('ContractualRecreation','contractual re-creation','Reggie’s contract technique. Burn physical receipts for flying knives, a falling weight or restored stamina. Receipts come from completed trades on a colony map, limited to one per negotiator per day, and rare quest rewards.','CT_SpiritManipulation',.7),
('Inverse','inverse','Awasaka’s bounded reversal of attack strength: heavy blows weaken, light blows become dangerous. Hits above 100 damage overwhelm this adaptation; disease and self-inflicted damage are unaffected.','CT_Ratio',.7),
('LoveRendezvous','love rendezvous','Kirara’s star marks. Touch a cursed-energy user to assign the selected Southern Cross star. Marked targets must visit successive stars before approaching higher stars; matching marks attract. The pathing rules are a five-star RimWorld adaptation.','CT_BoogieWoogie',.65),
('Antigravity','antigravity system','Kaori’s technique, later used by Kenjaku. Its base application improves mobility and resists this technique’s gravity crush. Learning Reverse Cursed Technique permits the short-range gravity reversal that pins enemies and grounds projectiles.','CT_StarRage',.5),
('Pachinko','pachinko: private pure love train','Hakari’s train-themed technique. Sliding doors restrain enemies. Idle Death Gamble uses six saved spins at 20% each, an adaptation of the more complicated canon machine. A jackpot grants 4 minutes 11 seconds of exceptional energy and automatic healing; destruction of vital organs can still kill.','CT_Projection',.25),
('Copy','copy','Yuta’s rare technique. Manifest Rika for five minutes, once per day. Rika consumes an arm or hand from a downed hostile sorcerer or non-allied corpse to store one of their innate techniques. Three stored imprints, three casts each, one borrowed tree active. Regrowing a living donor’s consumed part invalidates that imprint. Borrowed domains and recursive Copy are excluded. Original innate genes are never transferred permanently.','CT_TenShadows',.12),
('Extinguishment','technique extinguishment','Angel’s rare nullification technique. Temporarily seal hostile techniques, dismantle a sufficiently weaker hostile domain, or unleash Jacob’s Ladder. This adaptation suppresses vessels’ techniques without deleting their genes or forcibly removing an incarnated being.','CT_Limitless',.12),
]
for idx,(key,label,desc,icon,weight) in enumerate(trees):
    tree=add(out,'TaranMagicFramework.AbilityTreeDef');add(tree,'defName','JJK_CT_'+key);add(tree,'label',label);add(tree,'unlockedByDefault','false')
    gene=add(out,'GeneDef',ParentName='JJK_CTGeneBase');add(gene,'defName','JJK_CT_Gene_'+key);add(gene,'label',label);add(gene,'description',desc)
    add(gene,'iconPath','UI/Icons/Genes/'+icon);add(gene,'displayOrderInCategory',220+idx*10)
    ext=add(gene,'modExtensions');a=add(ext,'li',Class='TaranMagicFramework.AbilityExtension');lis(a,'abilityTrees',['JJK_CT_'+key]);add(a,'countAsActive','true');add(add(ext,'li',Class='JJKMod.TechniqueRarity'),'weight',weight)

# key, move, label, grade, CE, cooldown, cast, range (0=self), mastery, description
moves=[
('Construction','Bullet','construct bullet',0,100,600,60,0,0,'Create one physical cursed bullet. Shares a one-day production limit with Construct Blade. Fire Constructed Bullet consumes it. The item can be carried or traded.'),
('Construction','Blade','construct blade',1,160,600,120,0,0,'Create a persistent steel blade. Shares a one-day production limit with Construct Bullet. A physical weapon, not a temporary buff.'),
('Construction','FireBullet','fire constructed bullet',0,5,180,10,25,0,'Consume one constructed bullet from inventory or an adjacent accessible stack and fire a 36-damage projectile at a hostile pawn.'),
('Construction','Metal','liquid metal',1,35,300,20,15,0,'Cut one hostile pawn for 45 base damage scaled by output and slow them for two seconds.'),
('Construction','Armor','insect armor',2,60,1800,30,0,500,'Create a twenty-second armor shell that improves sharp/blunt protection and movement. Requires 500 Construction mastery.'),
('Construction','Sphere','perfect sphere',4,180,6000,60,18,2000,'Form a three-tile sphere at the selected location. After a three-second warning it deals 220 base armor-piercing damage, scaled by output, to every pawn in sight inside, including allies and the caster. Bounded damage replaces canon’s infinite pressure. Requires 2000 mastery.'),
('SkyManipulation','SkyGuard','fold the sky',0,20,900,8,0,0,'For twelve seconds, redirect hostile projectiles within three tiles back toward their launcher. Costs 2 CE per second plus 5 per interception. Each projectile may be redirected once. Melee and domain sure-hits are not stopped.'),
('SkyManipulation','SkyDistort','sky distortion',1,25,360,10,14,0,'Distort one hostile pawn’s view, reducing sight for six seconds and impairing aimed attacks.'),
('SkyManipulation','ThinIce','thin ice breaker',2,40,300,8,3,500,'Shatter the sky against one close hostile pawn for 55 base blunt damage scaled by output, with high armor penetration and a short push.'),
('SoloForbiddenArea','Ritual','solo forbidden area',0,25,300,60,0,0,'Channel for up to thirty seconds while stationary. Same-faction sorcerers within eight tiles and line of sight gain +20% technique output and +20 maximum CE. After five uninterrupted seconds this becomes +40% output and +40 maximum CE. Costs 4 CE per second. Damage, movement, stun or suppression ends it. Bonuses do not multiply with additional ritual casters.'),
('ContractualRecreation','ReceiptKnives','receipt: flying knives',0,15,180,10,22,0,'Burn one knife receipt from inventory or an adjacent stack to launch three 12-damage knives. The receipt is consumed; no resellable knives are created.'),
('ContractualRecreation','ReceiptWeight','receipt: falling weight',1,35,600,20,18,0,'Burn a heavy-goods receipt to drop a crushing load after a two-second warning. Three-tile explosion deals 50 base damage scaled by output. Can hit allies and damage buildings.'),
('ContractualRecreation','ReceiptRest','receipt: recuperation',0,20,900,30,0,0,'Burn a recuperation receipt to restore 60% rest. Does not heal wounds or refill cursed energy.'),
('Inverse','Inverse','inverse',0,20,960,8,0,0,'For fifteen seconds external hits up to 100 damage are transformed by 60 divided by incoming damage, bounded between 2 and 25. Weak hits become dangerous. Larger hits bypass the reversal. Costs 2 CE per second.'),
('LoveRendezvous','StarCycle','choose next star',0,0,1,1,0,0,'Cycle Imai, Acrux, Mimosa, Ginan and Gacrux. The selected star is shown in the status message. Assign Star applies it on touch.'),
('LoveRendezvous','StarMark','assign star',0,10,30,5,3,0,'Touch a pawn with cursed energy to assign the selected star for thirty seconds. Their bonded shikigami share the mark for approach restrictions. Visit the next star within three tiles to advance your route. Unvisited higher stars prevent approaching within six tiles. Equal stars pull the lower-reserve pawn within twelve tiles. Walls and domain barriers prevent the pull.'),
('LoveRendezvous','StarClear','release star marks',0,0,1,1,0,0,'Remove all of your current star marks immediately.'),
('Antigravity','Antigravity','antigravity',0,25,1200,10,0,0,'For fifteen seconds gain +0.6 movement speed and +20 carrying capacity. Clears and resists gravity crush from this technique. This movement bonus adapts the less fully described base application.'),
('Antigravity','Gravity','reversal: gravity',2,60,900,15,0,500,'Requires the normal RCT trait and 500 mastery. Slam hostile pawns within four tiles and line of sight for 25 base blunt damage; briefly stun them and greatly slow them for six seconds. Antigravity protects against this crush. During those six seconds, ground hostile projectiles within four tiles for 5 CE each plus 4 CE per second upkeep.'),
('Pachinko','Doors','train doors',0,15,180,8,12,0,'Conjure sliding train doors around one hostile pawn: 18 base blunt damage scaled by output and a 1.5-second stun.'),
('Copy','Rika','manifest rika',0,80,600,30,0,0,'Manifest an allied Rika for five minutes, once per day. She fights nearby hostiles and follows when idle. Stored techniques can be selected while she is active. Death, suppression, burnout or separation ends manifestation and revokes borrowed powers.'),
('Copy','DismissRika','dismiss rika',0,0,1,1,0,0,'Dismiss Rika and revoke the borrowed technique. Does not reset the daily manifestation cooldown.'),
('Copy','ConsumeCopy','rika: consume sample',0,15,120,10,8,0,'Choose an innate technique from a downed hostile human or non-allied human corpse. Rika must be within five tiles. Consumes an actual arm or hand. Stores up to three different techniques with three casts each; excludes Copy. A living donor regrowing that part invalidates the sample. A selection window confirms the technique before consumption.'),
('Copy','ChooseCopy','rika: stored techniques',0,0,1,1,0,0,'Select one stored technique or forget an imprint. Its grade-eligible abilities are available only during Rika’s manifestation, with their normal costs, cooldowns and mastery requirements. Borrowed domains are blocked. Three casts exhaust each imprint.'),
('Extinguishment','Extinguish','extinguish technique',0,35,600,15,12,0,'Seal one hostile pawn’s cursed techniques for ten seconds, end their innate toggles. Their active domain requires the separate Extinguish Barrier ability. Does not delete genes.'),
('Extinguishment','Ladder','maximum output: jacob’s ladder',3,120,2400,60,20,1200,'A four-tile area of purifying light seals hostile techniques for fifteen seconds and deals 100 base burn damage to cursed spirits or 35 to other enemies, scaled by output. Allies are spared. Requires 1200 mastery. Does not forcibly extract incarnated beings.'),
('Extinguishment','BreakBarrier','extinguish barrier',2,80,1200,30,18,800,'Target inside a hostile domain to collapse it. Requires 800 mastery and at least 75% of its caster’s effective mastery. Only hostile jujutsu domains are affected; ordinary buildings are untouched.'),
]
icons={key:icon for key,_,_,icon,_ in trees}
counts={}
for key,move,label,grade,ce,cd,cast,range_,mastery,desc in moves:
    name='JJK_X_'+move
    n=counts.get(key,0);counts[key]=n+1
    a=add(out,'TaranMagicFramework.AbilityDef',ParentName='JJK_AbilityBase');add(a,'defName',name);add(a,'label',label);add(a,'description',desc)
    add(a,'abilityClass','JJKMod.Ability_ExpansionMove');add(a,'uiSkillIcon','UI/Icons/Genes/'+icons[key]);add(a,'uiPosition',f'({.2+(n%3)*.3:.1f}, {.2+(n//3)*.3:.1f})')
    lis(a,'abilityTrees',['JJK_CT_'+key]);lis(a,'abilityTiers',[name+'_Tier'])
    x=add(add(a,'modExtensions'),'li',Class='JJKMod.ExpansionMoveExtension');add(x,'move',move);add(x,'mastery',mastery)
    t=add(out,'TaranMagicFramework.AbilityTierDef',ParentName='JJK_AbilityTierBase');add(t,'defName',name+'_Tier');add(t,'label',label)
    req=add(t,'acquireRequirement');add(req,'minLevel',grade);lis(req,'requiredGenes',['JJK_CT_Gene_'+key])
    add(t,'energyCost',ce);add(t,'cooldownTicks',cd);add(t,'castDurationTicks',cast)
    if range_:
        add(t,'effectRadius',range_);add(t,'requireLineOfSight','true')
        values(t,'targetingParameters',{'canTargetPawns':'true','canTargetBuildings':'false','canTargetLocations':str(move in ['Sphere','ReceiptWeight','Ladder','BreakBarrier']).lower(),'canTargetItems':str(move=='ConsumeCopy').lower(),'canTargetCorpses':str(move=='ConsumeCopy').lower()})
    if move in ['FireBullet','Metal','ThinIce','SkyDistort','Doors','Extinguish','Ladder','SkyGuard','Inverse','Antigravity','Gravity','Rika','Armor']:
        add(t,'aiAbilityWorker','TaranMagicFramework.AIAbilityWorker_TargetHostile')

for key,name,label,gamble,grade,mastery in [('Pachinko','JJK_Domain_IdleDeathGamble','idle death gamble',True,2,500),('Construction','JJK_Domain_ThreefoldAffliction','threefold affliction',False,4,2000)]:
    a=add(out,'TaranMagicFramework.AbilityDef',ParentName='JJK_AbilityBase');add(a,'defName',name);add(a,'label',label)
    add(a,'description','A closed gambling domain. Six spins at 20% chance each, one every three seconds. The saved sequence cannot reroll on reload. Winning ends the domain and grants 251 seconds of enormous cursed-energy reserves and automatic healing. Losing all six spins collapses it with burnout. Cannot reopen during a jackpot. Probabilities are a gameplay adaptation.' if gamble else 'Yorozu’s closed domain. Constructed matter strikes hostile occupants for 18 base cutting damage every 90 ticks, scaled by output and mastery. Requires Special Grade and 2000 Construction mastery. Perfect Sphere remains a separate delayed attack; its damage is bounded for gameplay.')
    add(a,'abilityClass','JJKMod.Ability_GambleDomain' if gamble else 'JJKMod.Ability_DomainExpansion');add(a,'uiSkillIcon','UI/Icons/Genes/'+icons[key]);add(a,'uiPosition','(0.8, 0.9)');lis(a,'abilityTrees',['JJK_CT_'+key]);lis(a,'abilityTiers',[name+'_Tier'])
    d=add(add(a,'modExtensions'),'li',Class='JJKMod.DomainExtension')
    for k,v in {'gambling':str(gamble).lower(),'radius':12,'closed':'true','upkeepPerTick':.015 if gamble else .06,'masteryToOpen':mastery,'minMaxCE':160,'activeHediff':'JJK_PachinkoActive' if gamble else 'JJK_DomainActive','burnoutTicksVoluntary':0 if gamble else 15000,'burnoutTicksInvoluntary':3600 if gamble else 60000,'pulseAmount':0 if gamble else 18,'sureHitStrain':0 if gamble else 12,'barrierColor':'(0.9,0.3,0.6)'}.items():add(d,k,v)
    if not gamble:add(d,'pulseDamage','Cut')
    t=add(out,'TaranMagicFramework.AbilityTierDef',ParentName='JJK_AbilityTierBase');add(t,'defName',name+'_Tier');add(t,'label',label)
    req=add(t,'acquireRequirement');add(req,'minLevel',grade);lis(req,'requiredGenes',['JJK_CT_Gene_'+key]);add(t,'energyCost',100 if gamble else 180);add(t,'cooldownTicks',900 if gamble else 6000);add(t,'castDurationTicks',10 if gamble else 90)
    lis(t,'cannotBeActiveWithHediffs',['JJK_DomainActive','JJK_PachinkoActive','JJK_DomainBurnout','JJK_Jackpot'] if gamble else ['JJK_DomainActive','JJK_PachinkoActive','JJK_DomainBurnout'])

write(out,'1.6/Defs/Misc/TechniqueExpansion.xml')

# Biological loan genes are excluded from the random technique pool by class.
loans=E.Element('Defs')
for file in (ROOT/'1.6/Defs').rglob('*.xml'):
    if file.name=='CopyLoanGenes.xml':continue
    for g in E.parse(file).getroot().findall('GeneDef'):
        name=g.findtext('defName') or ''
        if not name.startswith('JJK_CT_Gene_') or name=='JJK_CT_Gene_Copy':continue
        gene=add(loans,'GeneDef',ParentName='JJK_CTGeneBase');add(gene,'defName','JJK_CopyLoan_'+name);add(gene,'label','borrowed: '+g.findtext('label'));add(gene,'description','Temporary Copy manifestation. Removed when Rika departs or the imprint is exhausted. Cannot be acquired through random technique rolls.')
        add(gene,'geneClass','JJKMod.Gene_CopiedTechnique');add(gene,'iconPath',g.findtext('iconPath'));add(gene,'canGenerateInGeneSet','false')
        ext=add(gene,'modExtensions');a=add(ext,'li',Class='TaranMagicFramework.AbilityExtension');lis(a,'abilityTrees',[e.text for e in g.findall('./modExtensions/li/abilityTrees/li')]);add(a,'countAsActive','true')
write(loans,'1.6/Defs/GeneDefs/CopyLoanGenes.xml')

base=ROOT/'1.6/Defs/AbilityDefs/Abilities_Base.xml'
text=base.read_text(encoding='utf-8-sig')
anchor='      <li>JJK_CT_PuppetManipulation</li>'
for key,*_ in trees:
    line='      <li>JJK_CT_'+key+'</li>'
    if line not in text:text=text.replace(anchor,anchor+'\n'+line)
base.write_text(text,encoding='utf-8')
print(f'Wrote {len(trees)} techniques, {len(moves)} moves, 2 domains and {len(loans)} loan genes.')



