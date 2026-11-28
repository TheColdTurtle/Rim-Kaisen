"""Generate only the definitions and English strings owned by this expansion."""
from pathlib import Path
import xml.etree.ElementTree as E

ROOT = Path(__file__).resolve().parents[1]
defs = '''<Defs>
<ThingDef ParentName="BuildingBase"><defName>JJK_SealingAnchor</defName><label>sealing anchor</label><description>Charge all three anchors for 20 CE each. Then hold the living enemy within 8 cells and line of sight of a charged anchor, with two conscious sorcerers nearby. A sorcerer must complete an uninterrupted 15-second ritual for 40 CE. Taking damage or breaking the conditions interrupts the ritual. Killing the enemy fails the assignment.</description><thingClass>JJKMod.Building_SealingAnchor</thingClass><graphicData><texPath>Things/Building/Misc/DropBeacon</texPath><graphicClass>Graphic_Single</graphicClass><color>(0.45,0.25,0.8)</color></graphicData><statBases><MaxHitPoints>500</MaxHitPoints><Flammability>0</Flammability></statBases><altitudeLayer>Building</altitudeLayer><passability>PassThroughOnly</passability><selectable>true</selectable></ThingDef>
<ThingDef ParentName="ResourceBase"><defName>JJK_SealedEnemy</defName><label>sealed enemy prison</label><description>The original enemy is suspended inside this portable prison. Choose defense or transport in Jujutsu headquarters. Defend it at the operation site for one day, or carry it home and defend it for half a day. Defeat all three waves, then return a participant home and claim the contract to hand it over. Destroying the prison before the defense is complete releases the enemy on its current map.</description><thingClass>JJKMod.SealedEnemyObject</thingClass><graphicData><texPath>Things/Item/Resource/ComponentSpacer</texPath><graphicClass>Graphic_StackCount</graphicClass><color>(0.6,0.25,0.8)</color></graphicData><statBases><MaxHitPoints>500</MaxHitPoints><Mass>12</Mass><MarketValue>0</MarketValue><Flammability>0</Flammability></statBases><stackLimit>1</stackLimit><tradeability>None</tradeability><thingCategories><li>Items</li></thingCategories></ThingDef>
<HediffDef><defName>JJK_SealOverwhelming</defName><label>overwhelming incarnation</label><description>This enemy takes 85% less damage. Use the three sealing anchors to capture it alive.</description><hediffClass>HediffWithComps</hediffClass><isBad>false</isBad><stages><li><statFactors><IncomingDamageFactor>0.15</IncomingDamageFactor></statFactors></li></stages></HediffDef>
<JobDef><defName>JJK_ActivateSeal</defName><driverClass>JJKMod.JobDriver_ActivateSeal</driverClass><reportString>charging sealing anchor.</reportString></JobDef>
<JobDef><defName>JJK_SealEnemy</defName><driverClass>JJKMod.JobDriver_SealEnemy</driverClass><reportString>binding the enemy into a prison.</reportString></JobDef>
</Defs>'''
strings = {
'JJK_Yes':'yes','JJK_No':'no',
'JJK_RecordTitle':'Mission history and sorcerer records',
'JJK_RecordScope':'Records begin with this update. Lifetime totals persist; the latest 2,000 events are kept. Existing historical events cannot be reconstructed.',
'JJK_RecordEntry':'Day {0} · {1} — {2}: {3}',
'JJK_RecordTotals':'{0}: {1} contracts · {2} promotions · {3} Black Flashes · {4} shadows lost · {5} major victories',
'JJK_RecordContract':'Completed contract','JJK_RecordFailure':'Failed contract','JJK_RecordPromotion':'Promotion',
'JJK_RecordFlash':'Black Flash','JJK_RecordShadow':'Shikigami permanently lost','JJK_RecordVictory':'Major victory',
'JJK_RecordStage':'Operation advanced','JJK_RecordSeal':'Enemy sealed','JJK_RecordBounty':'Bounty claimed','JJK_RecordTruce':'Truce negotiated',
'JJK_SchoolCampaign':'School operation: the hidden mastermind',
'JJK_SchoolBrief':'Tier 3 operation: investigation → civilian rescue → pursuit → boss. Complete all stages at one expedition site within 30 days, then return home. Evidence gathered before confronting the first curse weakens the final boss; saving all three civilians reduces its support.',
'JJK_SchoolStage':'Stage: {0}. Thorough investigation: {1}. Civilians rescued: {2}/3.',
'JJK_StageInvestigation':'Investigation','JJK_StageRescue':'Rescue','JJK_StagePursuit':'Pursuit','JJK_StageBoss':'Boss encounter',
'JJK_StageHelpInvestigation':'Gather all three clues before revealing the curse to expose the final boss. Defeat the revealed threats, then advance from headquarters with a colonist at the site.',
'JJK_StageHelpRescue':'Extract at least two survivors. You may advance after two, but saving all three halves the pursuit pack and reduces boss support. Thorough investigation delays the first rescue reinforcement wave.',
'JJK_StageHelpPursuit':'Clear the pursuit force before advancing and face fresh boss guards, or cut off the mastermind immediately to prevent those guards arriving. Cutting it off leaves every surviving pursuit enemy in the fight.',
'JJK_StageHelpBoss':'Defeat the mastermind and every remaining threat. Return a participating colonist home to claim the operation reward.',
'JJK_SchoolAdvance':'Advance to the next stage','JJK_SchoolCutOff':'Cut off the mastermind now — keep surviving enemies, prevent fresh guards',
'JJK_ContractSealing':'Sealing operation',
'JJK_SealBrief':'Capture the overwhelming incarnation alive. Charge three anchors (20 CE each), then hold the enemy within 8 cells and line of sight of an anchor with two conscious sorcerers nearby. Complete a 15-second ritual (40 CE); damage or a broken condition interrupts it. Destroyed anchors or a dead target fail the mission.',
'JJK_SealConditions':'Charged anchors: {0}/3. Two conscious sorcerers and the living hostile target must stay within 8 cells of the ritual anchor. The target must remain in line of sight. Ritual: 15 seconds, 40 CE.',
'JJK_SealActivate':'Charge anchor — 10 seconds, 20 CE','JJK_SealRitual':'Seal living enemy — 15 seconds, 40 CE',
'JJK_SealCaptured':'Enemy captured alive. Choose defense or transport in Jujutsu headquarters.',
'JJK_SealRouteHelp':'Choose once: defend at this site for one day, or transport the prison home and defend for half a day. Each route brings three escalating curse waves. Time counts only while a conscious colonist is on the prison’s destination map. All guards must be defeated. Return a participant home before claiming.',
'JJK_SealRouteUndecided':'Choose a route in headquarters','JJK_SealRouteDefend':'Defend the prison at the operation site',
'JJK_SealRouteTransport':'Transport the prison home and defend it',
'JJK_SealRouteProgress':'{0}. Defense waves: {1}/3. Time defended: {2} days.',
'JJK_SealRaid':'Enemies are attempting to reclaim the prison. Defense wave {0}/3.',
'JJK_SealDelivered':'The prison is secured for school custody. Return a participating colonist home and claim the contract.',
'JJK_SealContents':'Sealed inside: {0}',
'JJK_CullingRuleNegotiatedTruce':'Negotiated truces — pay 20 points after clearing a wave at a non-final colony to skip the next wave, once per site. Further waves and home raids pause for at least one day. Living bountied rivals at that site block negotiation.',
'JJK_CullingRuleBounties':'Bounties — stake 20 points on one living hostile registered rival. A registered allied killer receives the stake plus 10 points. Environmental or enemy kills forfeit the stake. Each bounty adds one rival pressure.',
'JJK_CullingRuleProtectedAreas':'Protected areas — the 6-cell circle around every active colony anchor blocks incoming and outgoing damage for both sides until disruption. Rivals respond with one extra defender per future wave and raid.',
'JJK_RivalPressure':'Rival pressure: {0}/3 extra defenders per future wave and raid.',
'JJK_NegotiateTruce':'Negotiate a truce — 20 points, skip one wave',
'JJK_PostBounty':'Post a bounty — 20 points, increase rival pressure',
'JJK_BountyValue':'Bounty reward: {0} points',
'JJK_BountyReaction':'A bounty has been posted on {0}. Rivals reinforce future waves and refuse truces at the target’s colony until the target dies.',
'JJK_TruceReaction':'The rivals accept a paid truce. One wave stands down, and further waves and home raids pause for at least a day.',
'JJK_Sanctuary':'Protected area — damage blocked for both sides',
'JJK_PreviewArea':'Impact area — allies can be hit','JJK_PreviewPull':'Pull area — hostiles only',
'JJK_PreviewLine':'Destructive line — other factions, structures and plants','JJK_PreviewTarget':'Target',
}
def save(root, path):
    E.indent(root, space='  ')
    E.ElementTree(root).write(ROOT/path, encoding='utf-8', xml_declaration=True)
for rule,label in [('NegotiatedTruce','Negotiated truces'),('Bounties','Bounties'),('ProtectedAreas','Protected areas')]:
    key='JJK_CullingRule'+rule
    strings['JJK_CullingRuleDesc'+rule]=strings[key]
    strings[key]=label
save(E.fromstring(defs), '1.6/Defs/Misc/CampaignPresentation.xml')
lang=E.Element('LanguageData')
for key,value in strings.items(): E.SubElement(lang,key).text=value
save(lang,'Languages/English/Keyed/JJK_CampaignPresentation.xml')
