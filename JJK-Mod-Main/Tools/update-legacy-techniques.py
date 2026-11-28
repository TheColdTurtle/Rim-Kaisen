"""Apply the legacy kit refresh without renaming existing save-game defs."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
FILES = [ROOT / '1.6/Defs/AbilityDefs' / name for name in ('Abilities_CT_Basic.xml', 'Abilities_CT_Moves2.xml')]
# name: move, radius, range, cast ticks, description, optional label
MOVES = {
    'LavaLaser': ('LavaLance', 0, 26, 35, 'Drive a narrow lance of volcanic heat through enemies along the line to the selected point. Stops at solid cover. Deals 28 base burn damage per enemy; line up targets to make the most of one cast.', 'volcanic lance'),
    'EmberBurst': ('EmberInsects', 3.2, 20, 35, 'Send Ember Insects to a fixed location. Their sound briefly stuns nearby enemies for half a second, then the insects explode 1.5 seconds later for 38 base flame damage in a 3.2-cell radius. The blast can hit allies and the caster; enemies can escape the marked zone.', 'ember insects'),
    'MaximumMeteor': ('Meteor', 4.8, 26, 90, 'Call down Jogo\'s Maximum: Meteor. A marked 4.8-cell blast zone gives everyone four seconds to escape before impact deals 90 base explosive damage. The meteor can damage allies, the caster and structures, and remains armed if the caster falls.', None),
    'DisasterTides': ('Torrent', 2.5, 18, 30, 'Crash a wave into a 2.5-cell area for 24 base blunt damage. Enemies are pushed up to three cells away from the caster and slowed by 25% for 2.5 seconds. Walls and occupied cells stop the push. Use the wave to peel attackers away or drive them into a waiting swarm.', 'water torrent'),
    'DeathSwarm': ('DeathSwarm', 4.5, 18, 42, 'Establish a fixed aquatic hunting ground. After 0.75 seconds, launch six volleys one second apart, each sending a visible fish at up to three nearby enemies for 7 base bite damage per fish. Fish can be evaded or intercepted by cover; this extension has no domain sure-hit. One swarm per caster; losing the technique or becoming unable to sustain it ends the swarm.', None),
    'Roots': ('Roots', 1.4, 14, 30, 'Mark the ground, then erupt cursed roots one second later. Enemies still within 1.4 cells take 24 base stab damage and suffer 55% reduced movement for three seconds. Anticipate movement to catch a fleeing enemy.', 'binding roots'),
    'HugeRoots': ('HugeRoots', 3.6, 16, 42, 'Raise a thicket of enormous roots after a one-second warning. Six eruptions, one second apart, each deal 7 base stab damage and renew a 55% movement penalty on enemies in the 3.6-cell zone. One thicket per caster; losing the technique or becoming unable to sustain it ends the thicket.', 'root thicket'),
    'PiercingBlood': ('PiercingBlood', 0, 22, 30, 'Fire a pressurized blood lance through enemies along the line to the chosen point, stopping at solid cover. Deals 34 base cutting damage. Consumes Convergence, if prepared, for 40% greater damage and increased armor penetration.', None),
    'Supernova': ('Supernova', 3, 18, 42, 'Detonate compressed blood after a 1.5-second warning, dealing 36 base cutting damage in a 3-cell radius. Consumes Convergence, if prepared, to raise base damage to 50 and radius to 4 cells. Droplets can hit allies and the caster. This advanced application was developed by Choso.', None),
    'Cleave': ('Cleave', 0, 1.9, 18, 'Touch an enemy and adapt a cutting attack to its toughness. Deals 24-48 base damage depending on armor and body size, with high armor penetration. Technique output scales the result. Requires contact range and cannot guarantee a kill against stronger opponents.', None),
}

def xml_text(value):
    return value.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

for path in FILES:
    text = path.read_text(encoding='utf-8')
    for name, (move, radius, distance, ticks, description, label) in MOVES.items():
        def edit(match):
            block = match.group()
            if f'<defName>JJK_{name}</defName>' in block:
                block = re.sub(r'<description>.*?</description>', '<description>' + xml_text(description) + '</description>', block, flags=re.S)
                block = re.sub(r'\s*<abilityClass>.*?</abilityClass>', '', block)
                block = re.sub(r'\s*<modExtensions>.*?</modExtensions>', '', block, flags=re.S)
                block = block.replace('    <abilityTiers>', f'    <abilityClass>JJKMod.Ability_LegacyTechnique</abilityClass>\n    <modExtensions>\n      <li Class="JJKMod.LegacyMoveExtension"><move>{move}</move><radius>{radius}</radius></li>\n    </modExtensions>\n    <abilityTiers>')
            elif f'<defName>JJK_{name}_Tier1</defName>' in block:
                block = re.sub(r'    <verbProperties>.*?</verbProperties>\n', '', block, flags=re.S)
                for tag in ('castDurationTicks', 'effectRadius', 'requireLineOfSight', 'targetingParameters'):
                    block = re.sub(r'\s*<' + tag + r'>.*?</' + tag + '>', '', block, flags=re.S)
                only_pawn = name == 'Cleave'
                target = f'''    <castDurationTicks>{ticks}</castDurationTicks>
    <effectRadius>{distance}</effectRadius>
    <requireLineOfSight>true</requireLineOfSight>
    <targetingParameters>
      <canTargetPawns>true</canTargetPawns><canTargetLocations>{str(not only_pawn).lower()}</canTargetLocations>
      <canTargetSelf>false</canTargetSelf>
    </targetingParameters>
'''
                block = block.replace('  </TaranMagicFramework.AbilityTierDef>', target + '  </TaranMagicFramework.AbilityTierDef>')
            else:
                return block
            if label:
                block = re.sub(r'<label>.*?</label>', f'<label>{label}</label>', block, count=1)
            return block
        text = re.sub(r'  <TaranMagicFramework\.(?:AbilityDef|AbilityTierDef)\b[^>]*>.*?</TaranMagicFramework\.(?:AbilityDef|AbilityTierDef)>', edit, text, flags=re.S)
    text = text.replace('Cursed technique library (basic tier). Every move is built in pure XML', 'Cursed technique library (basic tier). Legacy moves use custom C#')
    path.write_text(text, encoding='utf-8', newline='\n')

root = ET.Element('Defs')
def node(parent, name, text=None, **attrib):
    child = ET.SubElement(parent, name, attrib)
    if text is not None: child.text = str(text)
    return child

def ability(name, label, tree, parent, icon, position, grade, cost, cooldown, distance, ticks, move, radius, description, self_cast=False):
    d = node(root, 'TaranMagicFramework.AbilityDef', ParentName=parent)
    for key, value in dict(defName='JJK_'+name, label=label, description=description, uiPosition=position,
        uiSkillIcon='UI/Icons/CursedTechniques/'+icon, abilityClass='JJKMod.Ability_LegacyTechnique').items(): node(d, key, value)
    ext = node(node(d, 'modExtensions'), 'li', Class='JJKMod.LegacyMoveExtension')
    node(ext, 'move', move); node(ext, 'radius', radius)
    node(node(d, 'abilityTiers'), 'li', 'JJK_'+name+'_Tier1')
    t = node(root, 'TaranMagicFramework.AbilityTierDef', ParentName='JJK_AbilityTierBase')
    node(t, 'defName', 'JJK_'+name+'_Tier1'); node(t, 'label', label)
    req = node(t, 'acquireRequirement'); node(req, 'minLevel', grade)
    node(node(req, 'requiredGenes'), 'li', 'JJK_CT_Gene_'+tree)
    node(t, 'energyCost', cost); node(t, 'cooldownTicks', cooldown); node(t, 'castDurationTicks', ticks)
    if not self_cast:
        node(t, 'effectRadius', distance); node(t, 'requireLineOfSight', 'true')
        node(t, 'aiAbilityWorker', 'TaranMagicFramework.AIAbilityWorker_TargetHostile')
        targeting = node(t, 'targetingParameters')
        node(targeting, 'canTargetPawns', 'true'); node(targeting, 'canTargetLocations', str(move != 'CursedBuds').lower()); node(targeting, 'canTargetSelf', 'false')

ability('CursedBuds', 'cursed buds', 'DisasterPlants', 'JJK_DisasterPlantsBase', 'Roots', '(0.25, 0.6)', 1, 25, 600, 16, 30, 'CursedBuds', 0,
    'Embed energy-feeding buds in an enemy for 15 seconds. Each completed paid cursed-energy cast feeds the buds: they drain an extra 25% of that cast\'s cost (1-10 CE) and grow, at most once per second. Movement falls by 10%, then 25%, then 40%. Free controls do not feed them. Recasting refreshes duration without stacking another parasite. An enemy can stop casting and wait for the buds to wither.')
ability('FlowerField', 'flower field', 'DisasterPlants', 'JJK_DisasterPlantsBase', 'HugeRoots', '(0.75, 0.6)', 2, 40, 900, 14, 45, 'FlowerField', 4,
    'Bloom a distracting flower field in a fixed 4-cell area. Eight pulses one second apart reduce enemies\' shooting accuracy and melee hit chance by 30%. The distraction fades 1.5 seconds after leaving the flowers. One field per caster; losing the technique or becoming unable to sustain it ends the field.')
ability('Convergence', 'convergence', 'BloodManipulation', 'JJK_BloodManipulationBase', 'Supernova', '(0.7, 0.6)', 1, 15, 480, 0, 60, 'Convergence', 0,
    'Spend one second compressing blood. For 15 seconds, your next Piercing Blood gains 40% damage and stronger penetration, or your next Supernova gains damage and radius. The preparation is consumed by one successful attack and cannot stack.', True)

def hediff(name, label, description, ticks, factors, cls='HediffWithComps', bad=True):
    d = node(root, 'HediffDef')
    for key, value in dict(defName='JJK_'+name, label=label, description=description, hediffClass=cls, isBad=str(bad).lower(), initialSeverity=1, maxSeverity=3 if name=='CursedBuds' else 1, scenarioCanAdd='false').items(): node(d,key,value)
    comp = node(node(d,'comps'),'li',Class='HediffCompProperties_Disappears')
    node(comp,'disappearsAfterTicks',ticks); node(comp,'showRemainingTime','true')
    stages = node(d,'stages')
    for severity, stats in factors:
        stage=node(stages,'li'); node(stage,'minSeverity',severity)
        for key,value in stats.items(): node(node(stage,'statFactors') if stage.find('statFactors') is None else stage.find('statFactors'),key,value)

hediff('RootSnare','entangling roots','Cursed roots bind the legs, reducing movement by 55%.',180,[(0,{'MoveSpeed':.45})])
hediff('TidalDrag','tidal drag','Cursed water throws movement off balance, reducing speed by 25%.',150,[(0,{'MoveSpeed':.75})])
hediff('FlowerDistraction','flower distraction','The flowers dull fighting focus, reducing shooting accuracy and melee hit chance by 30%.',90,[(0,{'ShootingAccuracyPawn':.7,'MeleeHitChance':.7})])
hediff('CursedBuds','cursed buds','These buds feed on paid cursed-energy casts, draining extra reserves and growing into a stronger movement penalty. Stop casting and wait for them to wither.',900,[(0,{'MoveSpeed':.9}),(2,{'MoveSpeed':.75}),(3,{'MoveSpeed':.6})],'JJKMod.Hediff_CursedBuds')
hediff('Convergence','convergence','Compressed blood is ready for one empowered Piercing Blood or Supernova.',900,[],bad=False)

fish=node(root,'ThingDef',ParentName='BaseBullet')
for key,value in dict(defName='JJK_Proj_SwarmFish',label='swarming fish',thingClass='JJKMod.Projectile_LegacyFish').items(): node(fish,key,value)
graphic=node(fish,'graphicData')
for key,value in dict(texPath='Things/Pawn/Shikigami/Fish/Fish_east',graphicClass='Graphic_Single',drawSize=.8,color='(0.3, 0.75, 1.0)').items(): node(graphic,key,value)
projectile=node(fish,'projectile')
for key,value in dict(damageDef='Bite',damageAmountBase=7,armorPenetrationBase=.2,speed=28).items(): node(projectile,key,value)
ET.indent(root, space='  ')
ET.ElementTree(root).write(ROOT/'1.6/Defs/Misc/LegacyTechniques.xml',encoding='utf-8',xml_declaration=True)
print('Updated 10 existing moves; added 3 moves, 5 status effects and a fish projectile.')
