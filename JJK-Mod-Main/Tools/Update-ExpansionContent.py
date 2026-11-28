from pathlib import Path
import xml.etree.ElementTree as E

root = Path(__file__).resolve().parents[1]
def load(relative):
    path = root / relative
    return path, E.parse(path, parser=E.XMLParser(target=E.TreeBuilder(insert_comments=True)))
def save(path, tree):
    E.indent(tree, space='  ')
    tree.write(path, encoding='utf-8', xml_declaration=True)

path, tree = load('1.6/Defs/ThingDefs/Races_DisasterCurses.xml')
patterns = {
    'JJK_Boss_Jogo': ('Eruption', 120, 120, 900, 18, 3, 35, 'Marks an eruption before it strikes. Leave the circle, then exploit the brief recovery opening.'),
    'JJK_Boss_Hanami': ('Roots', 120, 150, 900, 18, 3, 18, 'Marks a patch of roots before it erupts. The roots stun victims; leaving the marked patch avoids the strike.'),
    'JJK_Boss_Dagon': ('Tide', 150, 150, 1000, 14, 2, 28, 'Telegraphs a broad tidal lane. Move sideways out of the lane, then attack during its recovery.'),
    'JJK_Boss_Mahito': ('SoulTouch', 150, 180, 900, 2, 1.9, 10, 'Winds up a soul touch at melee range. Break away to avoid transfiguration; soul observers resist it. A missed touch leaves a recovery opening.'),
}
for node in tree.getroot().findall('ThingDef'):
    name = node.findtext('defName')
    if name not in patterns:
        continue
    pattern, windup, recovery, interval, reach, radius, damage, desc = patterns[name]
    comps = node.find('comps')
    if comps is None: comps = E.SubElement(node, 'comps')
    for existing in list(comps):
        if existing.get('Class') == 'JJKMod.CompProperties_BossPattern': comps.remove(existing)
    comp = E.SubElement(comps, 'li', {'Class':'JJKMod.CompProperties_BossPattern'})
    for key, value in dict(pattern=pattern, windup=windup, recovery=recovery, interval=interval, range=reach, radius=radius, damage=damage).items():
        E.SubElement(comp, key).text = str(value)
    if name == 'JJK_Boss_Mahito' and not any(c.get('Class') == 'JJKMod.CompProperties_BossCurse' for c in comps):
        boss = E.SubElement(comps, 'li', {'Class':'JJKMod.CompProperties_BossCurse'})
        E.SubElement(boss, 'domain').text = 'JJK_Domain_IdleTransfiguration'
        E.SubElement(boss, 'domainTriggerCount').text = '2'
    description = node.find('description')
    if desc not in description.text: description.text += '\n\n' + desc
save(path, tree)

path, tree = load('1.6/Defs/AbilityDefs/Abilities_CT_Wave2.xml')
descriptions = {
    'JJK_AbsorbCurse': 'Absorb a hostile cursed spirit when it is downed or at least two grades below you. Your own released curses can be recalled without a grade contest. Stores the actual individual, preserving its injuries and abilities in suspended time. Up to 25 curses can be held. Stored curses escape if their owner dies.',
    'JJK_ReleaseCurse': 'Release the individual chosen in the sorcerer dossier curse roster; otherwise release the strongest stored curse. Injuries and abilities are preserved. With no stored curses, summon a lesser curse from standing stock, scaled by grade. Selecting a curse is free; casting this ability pays its normal cursed-energy cost.',
    'JJK_MaximumUzumaki': 'Compress the curses selected in your dossier roster into a destructive vortex at the target point. Permanently consumes the selected individuals. All stored curses are selected by default. More and stronger sacrifices increase damage and radius; unselected curses remain stored. An empty sacrifice selection cannot be cast.'
}
for node in tree.getroot():
    if node.findtext('defName') in descriptions: node.find('description').text = descriptions[node.findtext('defName')]
save(path, tree)

path, tree = load('1.6/Defs/ThingDefs/Items_Talismans.xml')
for node in tree.getroot().findall('ThingDef'):
    if node.findtext('defName') == 'JJK_SukunaFinger':
        node.find('description').text = "A mummified finger of Ryomen Sukuna. Consumption grants 400 grade XP and adds 5 percentage points of Sukuna's influence, with an immediate 25% berserk risk. At 25% influence, spontaneous seizures become possible. High influence can bring temporary Shrine attacks and Malevolent Shrine during possession. Suppression talismans buy time; bargains grant power in exchange for deeper influence and a future seizure."
save(path, tree)
