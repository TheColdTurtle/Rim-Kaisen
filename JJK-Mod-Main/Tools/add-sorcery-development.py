from pathlib import Path
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
defs = ET.Element('Defs')
def node(parent, name, value):
    e = ET.SubElement(parent, name); e.text = str(value); return e
def hediff(name, label, description, factors=None, offsets=None, cls=None):
    h = ET.SubElement(defs, 'HediffDef'); node(h, 'defName', name); node(h, 'label', label); node(h, 'description', description)
    node(h, 'hediffClass', cls or 'Verse.HediffWithComps'); node(h, 'isBad', 'false')
    if factors or offsets:
        stage = ET.SubElement(ET.SubElement(h, 'stages'), 'li')
        for tag, values in [('statFactors', factors), ('statOffsets', offsets)]:
            if values:
                stats = ET.SubElement(stage, tag)
                for k,v in values.items(): node(stats, k, v)
    return h
vows = [
 ('CloseRange', 'close-range vow', 'Permanently sacrifice 40% of targeted cursed-technique range for 30% greater cursed-technique output. Self-centered areas and domains keep their own radius.', {'JJK_CTOutput':1.3}),
 ('Spoken', 'spoken preparation vow', 'Permanently gain 25% cursed-technique output. Every cursed-energy cast requires three additional seconds of preparation and at least 50% Talking capacity. Losing your voice prevents casting.', {'JJK_CTOutput':1.25}),
 ('Protector', 'vow of protection', 'Swear to protect one named colonist. Gain 30% cursed-technique output within 12 cells of them on the same map. Their death, loss from your faction, or damage you inflict on them permanently breaks the vow: 25% less output and six days of grief. Distance suspends the benefit; the target cannot be changed.', None)]
for name,label,description,factors in vows:
    hd = 'JJK_Vow_'+name; hediff(hd,label,description,factors)
    v = ET.SubElement(defs,'JJKMod.BindingVowDef'); node(v,'defName','JJK_BindingVow_'+name); node(v,'label',label); node(v,'description',description)
    node(ET.SubElement(v,'grantHediffs'),'li',hd)
    if name == 'Protector': node(v,'requiresProtectedPawn','true')
hediff('JJK_VesselQuietPrice','price of silence','Sukuna took 15% of your maximum cursed energy forever in exchange for three days of suppression.',{'JJK_MaxCursedEnergy':.85})
hediff('JJK_InheritGrip','inherited binding grip','Landed melee hits stun for 0.75 seconds, at most once every 10 seconds.',cls='JJKMod.Hediff_InheritedShadow')
hediff('JJK_InheritSpark','inherited lightning','Landed melee hits stun for 0.75 seconds, at most once every 10 seconds.',cls='JJKMod.Hediff_InheritedShadow')
hediff('JJK_InheritFang','inherited fangs','Melee damage increases by 15%.',{'MeleeDamageFactor':1.15})
vigor=hediff('JJK_InheritVigor','inherited vitality','Natural healing increases by 30% and pain is reduced by 10%.',{'InjuryHealingFactor':1.3})
node(vigor.find('stages/li'),'painFactor',.9)
for name,label,desc,mood,opinion,days in [
 ('ProtectionFailed','broken protection vow','I failed the person I swore to protect.',-10,0,6),
 ('AttunedToolLost','lost attuned cursed tool','Part of me is missing without my bonded weapon.',-6,0,5),
 ('VesselAbandoned','alone against Sukuna','No one anchored my soul after the seizure.',-8,0,6),
 ('VesselRescued','anchored my soul','They helped me return from Sukuna.',0,25,30),
 ('VesselTrusted','trusted vessel','We faced the curse inside them together.',0,15,30),
 ('VesselHarmedMe','hurt me while possessed','I remember what Sukuna did with their body.',0,-20,30)]:
    t=ET.SubElement(defs,'ThoughtDef'); node(t,'defName','JJK_'+name); node(t,'durationDays',days); node(t,'stackLimit',1)
    node(t,'thoughtClass','Thought_MemorySocial' if opinion else 'Thought_Memory')
    if opinion: node(t,'stackLimitForSameOtherPawn',1)
    s=ET.SubElement(ET.SubElement(t,'stages'),'li'); node(s,'label',label); node(s,'description',desc)
    node(s,'baseOpinionOffset' if opinion else 'baseMoodEffect',opinion or mood)
for name,driver,report in [('FollowResidual','FollowResidual','following residual cursed energy.'),('InnerConfrontation','InnerConfrontation','confronting Sukuna within.'),('AnchorVessel','AnchorVessel','anchoring a vessel’s soul.')]:
    j=ET.SubElement(defs,'JobDef'); node(j,'defName','JJK_'+name); node(j,'driverClass','JJKMod.JobDriver_'+driver); node(j,'reportString',report)
    node(j,'casualInterruptible','false'); node(j,'checkOverrideOnDamage','Always')
site=ET.SubElement(defs,'SitePartDef'); node(site,'defName','JJK_ResidualCamp'); node(site,'label','residual-energy camp'); node(site,'description','A hostile camp located by following a departed sorcerer’s residual energy.')
node(site,'workerClass','JJKMod.SitePartWorker_ResidualCamp')
node(site,'siteTexture','World/WorldObjects/Sites/GenericSite'); node(site,'expandingIconTexture','World/WorldObjects/Expanding/Sites/ItemStash')
node(site,'requiresFaction','false'); node(site,'wantsThreatPoints','false')
node(site,'approachOrderString','Investigate residual camp'); node(site,'approachingReportString','Investigating residual camp.')
node(site,'minMapSize','(100, 1, 100)')
ET.indent(defs)
ET.ElementTree(defs).write(root/'1.6/Defs/Misc/SorceryDevelopment.xml',encoding='utf-8',xml_declaration=True)

p=root/'1.6/Defs/StatDefs/Stats_CursedEnergy.xml'
s=p.read_text(encoding='utf-8-sig')
if 'StatPart_SorceryDevelopment' not in s:
    s=s.replace('<displayPriorityInCategory>70</displayPriorityInCategory>','<displayPriorityInCategory>70</displayPriorityInCategory>\n    <parts><li Class="JJKMod.StatPart_SorceryDevelopment" /></parts>')
    p.write_text(s,encoding='utf-8')

strings = {
 'VoiceRequired':'Spoken preparation requires at least 50% Talking capacity.',
 'Seconds':'{0} seconds',
 'Title':'Sorcery development', 'Intro':'Develop your existing sorcery through costly commitments, personal refinements and bonds.',
 'Vows':'Binding vows are sworn at a binding-vow altar. Only one vow per sorcerer; its restriction is permanent.',
 'ProtectionBroken':'{0} broke their protection vow. Output is permanently reduced by 25%.', 'Output':'Sorcery commitments: ×{0}',
 'Revealed':'{0} revealed their technique to {1}. Both now have an advantage for 30 seconds.',
 'Reveal':'Reveal your hand', 'RevealDesc':'Explain your technique to a hostile human within 12 cells and line of sight. Requires 50% Talking and the listener needs 50% Hearing. For 30 seconds: +20% cursed-technique output, but that enemy takes 30% less damage from you and deals 25% more damage to you. Cooldown: 100 seconds.',
 'RevealInvalid':'Choose a conscious hostile human within 12 cells and line of sight who can hear you.',
 'RevealUnavailable':'Requires a usable voice. Remaining cooldown: {0}.', 'RevealStatus':'Revealed to {0}: {1} remaining. +20% output; they resist 30% of your damage and deal +25% damage to you.',
 'Scan':'Sense residual energy', 'ScanDesc':'Grade 2+ sorcerers spend 5 CE to detect hostile technique trails within 25 cells, or investigation clues within 50 cells. Traces last six in-game hours. Follow on foot to find a source; departed hostile sorcerers can lead to a nearby camp, at most once per five days per map. Scan cooldown: 10 seconds.',
 'Cooling':'Recovering from the last scan.', 'Trace':'Follow {0} residue — {1} old', 'Unknown':'unknown technique',
 'HiddenTrail':'Locate concealed-curse investigation trail', 'NoTrace':'No recent hostile residue or investigation trail detected nearby.',
 'TrailEnd':'The trail ends here. Its source may still be nearby.', 'Camp':'Residual trail: enemy camp',
 'CampText':'The residual signature points to a nearby hostile camp. A caravan can investigate it. The site expires in five days.',
 'ProtectedStatus':'Protected pawn: {0}. Vow: {1}.', 'Missing':'missing', 'Broken':'broken (−25% output)', 'Active':'active (+30% output)', 'Dormant':'dormant',
 'Domains':'Personal domain refinement', 'DomainRules':'At 1,000 earned mastery XP in a domain’s technique, choose one permanent refinement for that technique. Choices are exclusive and apply on the next full domain opening. Collapse an active domain before choosing. Simple Domains are unaffected.',
 'DomainNone':'Unrefined', 'DomainCondensed':'Condensed domain', 'DomainFortified':'Fortified barrier', 'DomainEconomical':'Economical domain',
 'DomainCondensedDesc':'Radius −35%; sure-hit damage, stun duration and domain summon count +35%.',
 'DomainFortifiedDesc':'Closed-domain barriers gain 25% effective mastery in domain clashes; upkeep +20%. Ordinary domain walls remain impassable. Only techniques with a closed domain can choose this refinement.',
 'DomainEconomicalDesc':'Upkeep −35%; sure-hit damage, stun duration and domain summon count −15%.',
 'Permanent':'This choice is permanent and excludes the other options.',
 'Tools':'Cursed-tool attunement', 'ToolRules':'A landed hit on a standing hostile begins an exclusive weapon bond. Wield it for three days and land 20 practice hits (at most one counted per 10 seconds). The signature deals 6 additional cutting damage every 10 seconds. Losing or unequipping it causes −6 mood for five days; re-equipping it removes that memory. A living owner’s bond cannot be transferred.',
 'ToolUnbound':'Unattuned: land a hit on a standing hostile to begin a bond.', 'ToolProgress':'Bond: {0} — {1}/3 days wielded, {2}/20 practice hits.',
 'ToolEffect':'Signature unlocked: +6 cutting damage on a landed hit, once per 10 seconds.',
 'Inheritance':'Shikigami inheritance', 'InheritanceRules':'At 500 earned Ten Shadows mastery XP, a permanently lost compatible shadow can pass one limited effect to an available, tamed heir. Maximum two inheritances per sorcerer; each donor and heir may participate once. Inherited power cannot pass on again. Dogs retain their existing Totality; Mahoraga, rabbits, other techniques and domain summons are excluded.', 'Inherit':'Seal this inheritance',
 'Vessel':'Sukuna: the inner conflict', 'VesselProgress':'Resolve: {0}/5. Successful rescues: {1}.',
 'Confront':'Confront Sukuna', 'ConfrontDesc':'Spend 10 uninterrupted seconds in an internal confrontation, then pay 30 CE. Success chance: 55% +5% per resolve −25% × influence (30–85% bounds). Victory earns one resolve, removes 5% influence and suppresses seizures for half a day. Defeat adds 5% influence and triggers possession. Once per day; unavailable during loans, debt or a rescue crisis.',
 'ConfrontWon':'You held your ground against Sukuna. Resolve increased; seizures are suppressed for half a day.',
 'Quiet':'Bargain for silence', 'QuietDesc':'One-time competing bargain: permanently surrender 15% maximum CE for three days free of seizures. Grants no borrowed technique. Other bargains are unavailable during that period.',
 'QuietMade':'Sukuna accepted the price. Three days of silence cost 15% maximum cursed energy forever.',
 'Rescue':'Anchor the vessel', 'RescueText':'{0} is fighting Sukuna. Within 100 seconds, end the berserk state (subdue them or wait for it to end), then have another sorcerer right-click the vessel and anchor their soul for 5 seconds at a cost of 40 CE. Success suppresses seizures for a day and builds lasting trust. Missing the deadline adds 10% influence and six days of distress.',
 'Anchor':'Anchor vessel soul (40 CE, 5 seconds)', 'RescueRemaining':'Rescue objective: another sorcerer must anchor your soul. {0} remaining.',
 'RescueFailed':'{0} faced the aftermath alone. Sukuna’s influence increased by 10%.',
 'Rescued':'{1} anchored {0}’s soul. Both will remember the trust for 30 days.'
}
lang=ET.Element('LanguageData')
for k,v in strings.items(): node(lang,'JJK_Deep'+k,v)
ET.indent(lang)
ET.ElementTree(lang).write(root/'Languages/English/Keyed/JJK_SorceryDevelopment.xml',encoding='utf-8',xml_declaration=True)
