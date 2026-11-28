"""Summarize measured runtime exports; estimates are explicitly labeled."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1]
folder = root / 'QA' / 'CampaignBalance'

def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def latest(prefix):
    return sorted(folder.glob(prefix + '-*.csv'))[-1]

abilities = rows(latest('abilities'))
economy = rows(latest('economy'))
recipes = rows(latest('recipes'))
recovery = rows(latest('recovery'))
out = ['# Runtime balance tables', '', 'Generated from loaded game definitions. '
       'Ability damage columns describe projectiles only; zero does not imply zero custom damage. '
       'The audit deliberately learns all abilities to inspect tiers, regardless of normal acquisition gates.', '',
       f'{len(abilities)//3} ability definitions sampled at each of three grades; '
       f'{len(economy)} item definitions; {len(recipes)} recipes; '
       f'{len(rows(latest("spirits")))} marked spirit kinds; '
       f'{len(rows(latest("summons")))} shikigami definitions; '
       f'{len(rows(latest("domains")))} domain definitions; {len(recovery)} reserve/grade pairs.', '',
       '## Natural recovery at 65% mood', '',
       '| Reserve | Grade | Max CE | CE/day | Refill days |', '|---|---|---:|---:|---:|']
for r in recovery:
    if r['grade'] in ('Grade4', 'Grade2', 'Special'):
        out.append(f"| {r['reserve']} | {r['grade']} | {r['max_CE']} | {float(r['CE_per_day']):.1f} | {float(r['empty_to_full_days']):.2f} |")
out += ['', '## Crafting comparison', '',
        'Market values are not sale proceeds. The last column uses an illustrative 60% '
        'sale multiplier and excludes quality, supply scarcity, upstream refining labor, '
        'trader access and difficulty/negotiation adjustments. Materials use market opportunity cost. '
        'Stuff-dependent products are excluded. This is a screening calculation, not measured colony income.', '',
        '| Item | Market value | Fixed materials | Work | Illustrative net/1000 work |',
        '|---|---:|---:|---:|---:|']
fixed = [r for r in economy if float(r['fixed_material_value']) > 0 and float(r['work_to_make']) > 0 and float(r['stuff_count']) == 0]
for r in sorted(fixed, key=lambda r: (float(r['market_value'])*.6-float(r['fixed_material_value']))/float(r['work_to_make']), reverse=True):
    net = (float(r['market_value'])*.6-float(r['fixed_material_value'])) / float(r['work_to_make'])*1000
    out.append(f"| {r['def']} | {r['market_value']} | {r['fixed_material_value']} | {r['work_to_make']} | {net:.1f} |")
out += ['', '## Corpse pressure model', '',
        'Analytical steady-state estimate for a constant corpse score, successful spawns, '
        '2500-tick checks and 45000-tick cooldown. Actual corpses change and available spawn cells matter.', '',
        '| Human-equivalent corpses | Chance/check | Pack points | Estimated packs/day |', '|---|---:|---:|---:|']
for score in (0,8,10,15,20,30,40,60):
    p=max(0,min(.4,(score-8)*.012))
    rate=0 if p==0 else 60000/(45000+2500*(1/p-1))
    out.append(f'| {score} | {p:.1%} | {max(120,min(900,score*20)) if p else 0} | {rate:.2f} |')
out += ['', '## Progression bounds at default XP setting', '',
        'Casting alone: at most 120 grade XP and 80 mastery per pawn per rolling game day '
        'across all trees. Grade thresholds are 100 / 400 / 1400 / 4900. '
        'Earliest theoretical grade attainment with immediate allowance use: days '
        '0 / 3 / 11 / 40 after starting practice. A 1000-mastery domain requires at least '
        '13 daily allowances (first on day 0), before its separate grade and CE gates. '
        'This is an upper bound on cast grinding, not an estimate of normal progression: '
        'kills, training, manuals, trials and fingers also grant progression.', '',
        '## Kenjaku pressure bounds', '',
        'Home big-threat cycle: 1–2 threats per 11-day cycle after day 9. '
        'Separate scheme: mean 6.5 days after day 8, roughly half curse-user raids '
        'when that faction is available. Comfortable colonies receive up to 1.5x '
        'threat points; low-mood colonies down to 0.8x. These independent sources can '
        'overlap; the scheme is not protected by the generic cycle spacing. '
        'Disaster curse assaults require day 40, 1600 threat points and 25-day refire spacing. '
        'Corpse manifestations and opt-in Culling Game attacks add separate pressure. '
        'No whole-season observed event-rate claim is made.']
for path in sorted(folder.glob('combat-*.csv')):
    data=rows(path)
    out += ['', '## Native fight samples: '+path.name, '',
            '| Trial | Grade | Actual enemy points | Ticks | Standing allies | Outcome |',
            '|---|---|---:|---:|---:|---|']
    for r in data:
        out.append('| '+' | '.join(r[k] for k in ('trial','grade','actual_enemy_points','elapsed_ticks','standing_allies','outcome'))+' |')
(folder/'TABLES.md').write_text('\n'.join(out)+'\n', encoding='utf-8')
print('\n'.join(out[:5]))
print('Wrote', folder/'TABLES.md')
