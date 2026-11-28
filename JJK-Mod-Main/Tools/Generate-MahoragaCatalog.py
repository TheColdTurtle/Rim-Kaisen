"""Author the adaptation catalog; validate every named source against workspace defs."""
from pathlib import Path
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
known = {}
for path in (root / '1.6/Defs').rglob('*.xml'):
    for node in ET.parse(path).getroot():
        name = node.findtext('defName')
        if name:
            known.setdefault(node.tag, set()).add(name)
catalog = ET.Element('Defs')

def group(name, label, *, basic=False, **sources):
    node = ET.SubElement(catalog, 'JJKMod.MahoragaPhenomenonDef')
    ET.SubElement(node, 'defName').text = 'JJK_Adapt_' + name
    ET.SubElement(node, 'label').text = label
    if basic:
        ET.SubElement(node, 'basic').text = 'true'
    for kind, names in sources.items():
        parent = ET.SubElement(node, kind)
        for source in names.split():
            tag = {'abilities':'TaranMagicFramework.AbilityDef', 'projectiles':'ThingDef', 'pawns':'ThingDef', 'tools':'ThingDef', 'hediffs':'HediffDef'}.get(kind)
            if tag and source not in known.get(tag, set()):
                raise ValueError(f'{name}: unknown {kind} source {source}')
            ET.SubElement(parent, 'li').text = source

group('Ballistic', 'ballistic projectiles', basic=True, damageTypes='Bullet Arrow ArrowHighVelocity RangedStab')
group('Blast', 'conventional explosions', basic=True, damageTypes='Bomb Thump')
group('Cutting', 'physical cutting', basic=True, damageTypes='Cut Scratch')
group('Piercing', 'physical piercing', basic=True, damageTypes='Stab Bite')
group('Impact', 'physical impact', basic=True, damageTypes='Blunt Crush')
group('Heat', 'ordinary heat and fire', basic=True, damageTypes='Flame Burn')
group('Shrine', 'Shrine: slashes', abilities='JJK_Dismantle JJK_Cleave JJK_DismantleAOE JJK_Domain_Shrine', projectiles='JJK_Proj_Dismantle JJK_Proj_Cleave JJK_Proj_DismantleAOE')
group('DivineFlame', 'Shrine: Divine Flame', abilities='JJK_DivineFlame', projectiles='JJK_Proj_DivineFlame')
group('Blue', 'Limitless: attraction', abilities='JJK_LapseBlue')
group('Red', 'Limitless: repulsion', abilities='JJK_ReversalRed')
group('Purple', 'Limitless: Hollow Purple', abilities='JJK_HollowPurple')
group('Infinity', 'Limitless: Infinity', abilities='JJK_Infinity')
group('Void', 'Unlimited Void', abilities='JJK_Domain_Limitless')
group('Flames', 'Disaster Flames: cursed fire', abilities='JJK_DisasterFlames JJK_LavaLaser JJK_EmberBurst JJK_Domain_DisasterFlames', projectiles='JJK_Proj_DisasterFlames JJK_Proj_LavaLaser JJK_Proj_EmberBurst')
group('Meteor', 'Disaster Flames: Maximum Meteor', abilities='JJK_MaximumMeteor', projectiles='JJK_Proj_MaximumMeteor')
group('Blood', 'Blood Manipulation: blood attacks', abilities='JJK_PiercingBlood JJK_SlicingExorcism JJK_BloodEdge JJK_Supernova JJK_Domain_BloodManipulation', projectiles='JJK_Proj_PiercingBlood JJK_Proj_SlicingExorcism JJK_Proj_BloodEdge JJK_Proj_Supernova')
group('Tides', 'Disaster Tides: water pressure', abilities='JJK_DisasterTides', projectiles='JJK_Proj_Tides', hediffs='JJK_TidalDrag')
group('Fish', 'Disaster Tides: fish shikigami', abilities='JJK_DeathSwarm JJK_Domain_DisasterTides', projectiles='JJK_Proj_DeathSwarm JJK_Proj_SwarmFish', pawns='JJK_DomainFish')
group('Roots', 'Disaster Plants: roots', abilities='JJK_Roots JJK_HugeRoots JJK_Domain_DisasterPlants', projectiles='JJK_Proj_Roots JJK_Proj_HugeRoots', hediffs='JJK_RootSnare')
group('Flowers', 'Disaster Plants: flowers', abilities='JJK_FlowerField', hediffs='JJK_FlowerDistraction')
group('Buds', 'Disaster Plants: cursed buds', abilities='JJK_CursedBuds', hediffs='JJK_CursedBuds')
group('Speech', 'Cursed Speech', abilities='JJK_Speech_DontMove JJK_Speech_BlastAway JJK_Speech_Crush JJK_Speech_Explode')
group('Nails', 'Straw Doll: cursed nails', abilities='JJK_StrawDoll_NailVolley JJK_StrawDoll_NailScatter', projectiles='JJK_Proj_StrawNail JJK_Proj_NailBurst', hediffs='JJK_NailsEmbedded')
group('Resonance', 'Straw Doll: Hairpin and Resonance', abilities='JJK_StrawDoll_Hairpin JJK_StrawDoll_HairpinResonance')
group('Lightning', 'cursed lightning', abilities='JJK_LightningDischarge', projectiles='JJK_Proj_NueLightning JJK_Proj_Lightning')
group('Toad', 'Ten Shadows: binding tongue', projectiles='JJK_Proj_ToadTongue')
group('Soul', 'Idle Transfiguration: soul alteration', abilities='JJK_Idle_SoulDistortion JJK_Domain_IdleTransfiguration')
group('SoulHurl', 'Idle Transfiguration: soul projectile', abilities='JJK_Idle_UnleashSoul', projectiles='JJK_Proj_SoulHurl')
group('Ratio', 'Ratio Technique', abilities='JJK_Ratio_Strike JJK_LineSegment', hediffs='JJK_RatioMark')
group('Collapse', 'Ratio Technique: Collapse', abilities='JJK_Ratio_Collapse')
group('Projection', 'Projection Sorcery', abilities='JJK_FrameFreeze JJK_TopSpeedPunch JJK_Domain_Projection')
group('Boogie', 'Boogie Woogie', abilities='JJK_BoogieWoogie')
group('Mass', 'Star Rage: virtual mass', abilities='JJK_StarRage_Blow JJK_StarRage_Impact', projectiles='JJK_Proj_StarRage JJK_Proj_StarImpact')
group('Ice', 'Ice Formation', abilities='JJK_IceSpear JJK_IceFall JJK_Frozen JJK_Domain_IceFormation', projectiles='JJK_Proj_IceSpear JJK_Proj_IceFall')
group('Energy', 'cursed energy discharge', abilities='JJK_EnergyWave', projectiles='JJK_Proj_EnergyWave')
group('Bird', 'Black Bird Manipulation: Bird Strike', abilities='JJK_BirdStrike', projectiles='JJK_Proj_BirdStrike')
group('Metal', 'Construction: liquid metal', abilities='JJK_X_Metal', hediffs='JJK_MetalBind')
group('Sphere', 'Construction: Perfect Sphere', abilities='JJK_X_Sphere JJK_Domain_ThreefoldAffliction')
group('ConstructedBullet', 'Construction: created ammunition', abilities='JJK_X_FireBullet', projectiles='JJK_Proj_ConstructedBullet')
group('Sky', 'Sky Manipulation', abilities='JJK_X_SkyDistort JJK_X_ThinIce', hediffs='JJK_SkyDistortion')
group('ReceiptKnife', 'Contractual Re-Creation: knives', abilities='JJK_X_ReceiptKnives', projectiles='JJK_Proj_ReceiptKnife')
group('ReceiptWeight', 'Contractual Re-Creation: falling weight', abilities='JJK_X_ReceiptWeight')
group('Gravity', 'Antigravity System: gravity reversal', abilities='JJK_X_Gravity', hediffs='JJK_GravityCrush')
group('Doors', 'Pachinko: train doors', abilities='JJK_X_Doors')
group('Stars', 'Love Rendezvous', abilities='JJK_X_StarMark')
group('Extinguishment', 'Technique Extinguishment', abilities='JJK_X_Extinguish JJK_X_Ladder', hediffs='JJK_TechniqueSealed')
group('Disruption', 'cursed technique disruption', hediffs='JJK_TechniqueDisrupted')
group('Execution', "Deadly Sentencing: executioner's sword", abilities='JJK_ExecutionersSword')
group('PositiveEnergy', 'positive energy', abilities='JJK_PositiveEnergyOutput')
group('SoulCut', 'Split Soul Katana: soul cutting')

ET.indent(catalog, space='  ')
out = root / '1.6/Defs/Misc/MahoragaAdaptation.xml'
out.write_text('<?xml version="1.0" encoding="utf-8"?>\n<!-- Authored by Tools/Generate-MahoragaCatalog.py. Per-phenomenon spins/delayTicks override race defaults. -->\n' + ET.tostring(catalog, encoding='unicode') + '\n', encoding='utf-8')
print(f'{len(catalog)} adaptation phenomena; all named mod sources validated.')
