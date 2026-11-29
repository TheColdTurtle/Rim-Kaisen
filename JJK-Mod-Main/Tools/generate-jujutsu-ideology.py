"""Generate the optional Ideology definitions from this auditable balance table."""
from pathlib import Path
import xml.etree.ElementTree as E

ROOT = Path(__file__).resolve().parents[1]
defs = E.Element('Defs')
def node(parent, tag, text=None, **attrs):
    n = E.SubElement(parent, tag, attrs)
    if text is not None: n.text = str(text)
    return n
def definition(tag, name, label=None, **attrs):
    d = node(defs, tag, MayRequire='Ludeon.RimWorld.Ideology', **attrs)
    node(d, 'defName', name)
    if label: node(d, 'label', label)
    return d
def items(parent, tag, values):
    n = node(parent, tag)
    for value in values: node(n, 'li', value)
    return n
def extension(d, ethic):
    node(node(node(d, 'modExtensions'), 'li', Class='JJKMod.JujutsuEthicExtension'), 'ethic', ethic)

# Values below are adaptations for colony play, not claims of canon religious doctrine.
paths = [
 ('Guardian', 'Guardians of Humanity', 'UI/Memes/Loyalist', 2,
  'Sorcerers shoulder the danger so ordinary people can live. Inspired by Nanami, Yuji and the protective ideal of jujutsu, this path values rescue, exorcism and service rather than inherited privilege.',
  ['Charity_Important','Execution_HorribleIfInnocent','Slavery_Abhorrent','OrganUse_HorribleSellOK'],
  'Protection is a duty. Completing a school contract grants +4 mood for 3 days; personally exorcising a hostile curse grants +3 for 2 days. Living with another non-sorcerer colonist grants +2 mood. Charity matters and harming innocent prisoners is condemned.',
  [('Service','duty fulfilled',4,3),('Exorcism','another life protected',3,2)],
  [('people to protect','Ordinary people live among us. Our work has a purpose.',2)], [], {}, 'Vigil for the living'),
 ('Reform', 'The New Generation', 'UI/Memes/Individualist', 2,
  'Build a future that does not sacrifice the young to the old order. Inspired by Gojo as a teacher, this path prizes mentorship, humane treatment and learning over clan pedigree. Belief does not create innate techniques.',
  ['Charity_Worthwhile','Execution_HorribleIfInnocent','Slavery_Abhorrent','Research_Normal'],
  'Completing an actual mentored jujutsu practice session grants both participating believers +4 mood for 3 days. Training without a mentor grants no memory. Ordinary colonists and heavenly-restricted fighters face no additional JJK prejudice.',
  [('Mentorship','building the next generation',4,3)], [], [], {}, 'Exchange of lessons'),
 ('Clan', 'Clan Orthodoxy', 'UI/Memes/Collectivist', 2,
  'Order, pedigree and rank preserve jujutsu society. Inspired by conservative clans and higher-ups, this path honors innate talent and qualified leadership. Its hierarchy can stabilize a school or alienate those it undervalues.',
  ['Execution_RespectedIfGuilty','Research_Normal'],
  'A living Grade 1 or higher sorcerer in the ideology leader role grants +3 mood; a lower-ranked or non-sorcerer leader causes -3. No leader adds no extra JJK penalty. Innate technique users receive +8 opinion, others -4. Completing a school contract grants +3 mood for 3 days. Leadership remains assignable regardless of grade.',
  [('Service','clan duty honored',3,3)],
  [('unworthy leadership','Our leader lacks the sorcerer rank this office deserves.',-3),('ranked leadership','A proven senior sorcerer leads us.',3)],
  [('without innate distinction',-4),('recognized innate talent',8)], {}, 'Council of the clans'),
 ('Supremacy', 'Sorcerer Supremacy', 'UI/Memes/Supremacist', 3,
  'A world for sorcerers alone. Inspired by Geto after his defection, this exclusionary creed blames non-sorcerers for the world of curses. It is distinct from the protective ideal he held as a student.',
  ['Execution_DontCare','JJK_Charity_Indifferent'],
  'With at least two free colonists present, any non-sorcerer colonist causes -5 mood; an entirely sorcerer community grants +3. Known sorcerers receive +10 opinion and non-sorcerers -15, including zero-energy heavenly-restricted people. Hostile curse exorcism grants +3 mood for 2 days. Temporary borrowed energy does not confer membership. No execution or conversion is automatic.',
  [('Exorcism','purging the curse of the old world',3,2)],
  [('non-sorcerers among us','This community still makes room for non-sorcerers.',-5),('a sorcerer community','Our community belongs to sorcerers.',3)],
  [('non-sorcerer',-15),('fellow sorcerer',10)], {}, 'Assembly of sorcerers'),
 ('Sovereign', 'The Sovereign Self', 'UI/Memes/Raider', 3,
  'Live according to your own appetite and acknowledge strength wherever it appears. Inspired by Sukuna, this creed rejects obligations of protection and clan pedigree. It respects formidable opponents rather than granting power through worship.',
  ['JJK_Charity_Indifferent','Execution_DontCare','Cannibalism_Acceptable'],
  'Personally killing a standing hostile with combat power at least 100 and at least your pawnkind combat power grants +5 mood for 3 days. Downed victims and prisoners do not qualify. Grade 1+ sorcerers, zero-energy heavenly-restricted fighters, or people with Melee 12+ receive +10 opinion. Human meat is accepted, not required.',
  [('Victory','a worthy victory',5,3)], [], [('strength acknowledged',10)], {}, 'Feast of the self'),
 ('Evolution', 'Cursed Evolution', 'UI/Memes/Transhumanist', 3,
  'Push cursed energy beyond its present limits. Inspired by Kenjaku, this experimental philosophy values discovery and treats conventional moral limits as obstacles. Unlike Geto, it seeks new possibilities for cursed energy rather than a world without curses.',
  ['Research_Fast','OrganUse_Acceptable','Execution_DontCare','JJK_Charity_Indifferent'],
  'Finishing a Jujutsu research project grants believers on player home maps +5 mood for 4 days. The required fast-research precept increases research speed by 25%. Organ use is accepted and charity is not required. Belief grants no technique, reserve gene or guaranteed awakening.',
  [('Discovery','new possibilities for cursed energy',5,4)], [], [], {}, 'Symposium of possibilities'),
]

category = definition('IdeoPresetCategoryDef','JJK_JujutsuPaths','Jujutsu paths')
node(category,'description','Colony philosophies inspired by Jujutsu Kaisen. Choose one path, then customize compatible memes, roles and rituals. Innate techniques remain rare and random.')
node(category,'groupLabel','Jujutsu presets')
group=definition('MemeGroupDef','JJK_JujutsuPhilosophy')
node(group,'maxRows',2)
issue=definition('IssueDef','JJK_JujutsuEthic','jujutsu philosophy')
node(issue,'iconPath','UI/Issues/Research')
indifferent=definition('PreceptDef','JJK_Charity_Indifferent','no obligation')
node(indifferent,'issue','Charity');node(indifferent,'impact','Low')
node(indifferent,'description','Helping strangers is a personal choice. This precept adds no mood reward or penalty for charity.')
node(indifferent,'selectionWeight',1);node(indifferent,'defaultSelectionWeight',0)
items(indifferent,'requiredMemes',['JJK_Meme_Supremacy','JJK_Meme_Sovereign','JJK_Meme_Evolution'])
for event in ['Service','Exorcism','Mentorship','Victory','Discovery']:
    definition('HistoryEventDef','JJK_Ideo_'+event,event.lower())

# Shared mentor role: every Jujutsu path has one, and its holder can open group school lessons.
MENTOR_ROLE='JJK_IdeoRole_JujutsuMentor'
MENTOR_ABILITY='JJK_StartJujutsuLesson'
ability=definition('AbilityDef',MENTOR_ABILITY,'start jujutsu lesson')
node(ability,'description','Call enrolled students to the jujutsu school desk and begin a group lesson immediately. '
     'Each student can attend one lesson per day. Needs a school desk and at least one enrolled student who has not had a lesson today.')
node(ability,'iconPath','UI/Abilities/ResearchCommand')
node(ability,'gizmoClass','JJKMod.Command_StartJujutsuLesson')
node(ability,'targetRequired','False');node(ability,'hostile','false')
node(ability,'casterMustBeCapableOfViolence','false');node(ability,'showWhenDrafted','false')
node(ability,'displayGizmoWhileUndrafted','True');node(ability,'disableGizmoWhileUndrafted','False')
verb=node(ability,'verbProperties');node(verb,'verbClass','Verb_CastAbility');node(verb,'range',-1)
acomps=node(ability,'comps')
node(node(acomps,'li',Class='CompProperties_AbilityRequiresCapacity'),'capacity','Talking')
node(node(acomps,'li',Class='CompProperties_AbilityEffect'),'compClass','JJKMod.CompAbilityEffect_StartJujutsuLesson')
namer=definition('RulePackDef',MENTOR_ROLE)
rules=node(node(namer,'rulePack'),'rulesStrings')
for rule in ['r_roleName(p=3)->jujutsu mentor','r_roleName->[memeAdjective] mentor','r_roleName->sensei of [memeConcept]']:
    node(rules,'li',rule)
role=definition('PreceptDef',MENTOR_ROLE,'jujutsu mentor',ParentName='PreceptRoleSingleBase')
node(role,'description','A teacher of the next generation, in the spirit of Gojo at Jujutsu High. The mentor can start '
     'a group lesson at the jujutsu school desk at any time and may teach classes even below Grade 2. '
     'The role must be held by an awakened sorcerer. It does not grant techniques or cursed energy.')
node(role,'iconPath','UI/Roles/SpecialistResearch');node(role,'nameMaker',MENTOR_ROLE)
node(role,'displayOrderInImpact',3)
reqs=node(role,'roleRequirements')
node(node(reqs,'li',Class='RoleRequirement_SameIdeo'),'labelKey','RoleRequirementLabelSameIdeo')
node(node(reqs,'li',Class='RoleRequirement_SupremeGender'),'labelKey','RoleRequirementLabelSupremeGender')
node(reqs,'li',Class='JJKMod.RoleRequirement_JujutsuSorcerer')
items(role,'roleTags',['JJK_JujutsuMentor'])
items(role,'requiredMemes',['JJK_Meme_'+p[0] for p in paths])
items(role,'grantedAbilities',[MENTOR_ABILITY])

for ethic,label,icon,impact,lore,required,mechanics,memories,moods,social,stats,ritual_label in paths:
    meme_name='JJK_Meme_'+ethic
    precept_name='JJK_Ethic_'+ethic
    ritual_name='JJK_Gathering_'+ethic
    meme=definition('MemeDef',meme_name,label)
    node(meme,'description',lore+'\n\n'+mechanics)
    node(meme,'iconPath',icon); node(meme,'impact',impact); node(meme,'groupDef','JJK_JujutsuPhilosophy')
    items(meme,'exclusionTags',['JJK_JujutsuPhilosophy'])
    node(meme,'randomizationSelectionWeightFactor',0) # Opt-in; no unrequested NPC ideology replacement.
    extension(meme,ethic)
    require=node(meme,'requireOne')
    for precept in [precept_name,MENTOR_ROLE]+required: items(require,'li',[precept])
    rr=node(node(meme,'requiredRituals'),'li'); node(rr,'precept',ritual_name);node(rr,'pattern','CelebrationPartyChat')
    rules=node(node(meme,'generalRules'),'rulesStrings')
    adjective,creed={'Guardian':('protective','guardianship'),'Reform':('reformist','school'),
        'Clan':('orthodox','clan'),'Supremacy':('sorcerous','brotherhood'),
        'Sovereign':('sovereign','dominion'),'Evolution':('experimental','convergence')}[ethic]
    for rule in [f'memeAdjective->{adjective}',f'memeCreed->{creed}',f'memeConcept->{label.lower()}', 'memeLeaderNoun->guide']:
        node(rules,'li',rule)
    # Native grammar combines this with the other selected memes.
    dm=node(node(node(meme,'descriptionMaker'),'rules'),'rulesStrings')
    teaching={
        'Guardian': ('sorcerers must protect ordinary people', 'Followers took dangerous exorcism work so others could live in peace.'),
        'Reform': ('the next generation deserves teachers instead of executioners', 'Students learned together, regardless of clan pedigree.'),
        'Clan': ('rank and inherited talent must guide jujutsu society', 'The clans entrusted authority to their senior sorcerers.'),
        'Supremacy': ('the world should belong to sorcerers alone', 'The faithful rejected non-sorcerers and gathered a community of their own.'),
        'Sovereign': ('strength needs neither permission nor pedigree', 'They pursued their own desires and acknowledged those strong enough to stand against them.'),
        'Evolution': ('cursed energy holds possibilities that humanity has yet to discover', 'They pursued experiments that more cautious scholars refused to attempt.')
    }[ethic]
    for rule,text in [('setup','[founderName] taught that '+teaching[0]+'.'),('story',teaching[1]),
                      ('lesson',teaching[0]),('lessonReinforcement',teaching[1])]:
        node(dm,'li',rule+'(uses=1,tag=meme_'+meme_name+')->'+text)

    precept=definition('PreceptDef',precept_name,label.lower())
    node(precept,'issue','JJK_JujutsuEthic'); node(precept,'description',mechanics)
    node(precept,'impact','High' if impact==3 else 'Medium')
    items(precept,'requiredMemes',[meme_name]); node(precept,'selectionWeight',1); node(precept,'defaultSelectionWeight',1)
    comps=node(precept,'comps')
    for event,mlabel,amount,days in memories:
        name=f'JJK_IdeoMemory_{ethic}_{event}'
        c=node(comps,'li',Class='PreceptComp_SelfTookMemoryThought'); node(c,'eventDef','JJK_Ideo_'+event); node(c,'thought',name)
        t=definition('ThoughtDef',name); node(t,'thoughtClass','Thought_Memory'); node(t,'durationDays',days);node(t,'stackLimit',1)
        st=node(node(t,'stages'),'li');node(st,'label',mlabel);node(st,'description',lore);node(st,'baseMoodEffect',amount)
    for is_social,stages in [(False,moods),(True,social)]:
        if not stages: continue
        name='JJK_Ideo'+('Respect_' if is_social else 'Mood_')+ethic
        c=node(comps,'li',Class='PreceptComp_SituationalThought');node(c,'thought',name)
        t=definition('ThoughtDef',name);node(t,'thoughtClass','Thought_SituationalSocial' if is_social else 'Thought_Situational')
        node(t,'workerClass','JJKMod.ThoughtWorker_JujutsuRespect' if is_social else 'JJKMod.ThoughtWorker_JujutsuEthic');extension(t,ethic)
        ss=node(t,'stages')
        for stage in stages:
            st=node(ss,'li');node(st,'label',stage[0])
            if not is_social: node(st,'description',stage[1])
            node(st,'baseOpinionOffset' if is_social else 'baseMoodEffect',stage[-1])

    ritual=definition('PreceptDef',ritual_name,ritual_label,ParentName='FestivalBase')
    node(ritual,'description',f'{ritual_label}: a gathering with a leader speech and social time, using the normal festival quality and cooldown rules. This is a RimWorld ritual inspired by the philosophy; it grants no cursed powers.')
    node(ritual,'allowDuplicates','false');node(ritual,'selectionWeight',0);items(ritual,'requiredMemes',[meme_name])
    preset=definition('IdeoPresetDef','JJK_Preset_'+ethic,label)
    node(preset,'description',lore+'\n\n'+mechanics);node(preset,'categoryDef','JJK_JujutsuPaths');node(preset,'iconPath',icon)
    items(preset,'memes',['Structure_Ideological',meme_name])

E.indent(defs, space='  ')
target=ROOT/'1.6/Defs/Misc/JujutsuIdeology.xml'
E.ElementTree(defs).write(target,encoding='utf-8',xml_declaration=True)
print(f'Wrote {len(defs)} optional Ideology definitions to {target}')
