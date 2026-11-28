using RimWorld;
using UnityEngine;
using Verse;
using AbilityDef = TaranMagicFramework.AbilityDef;

namespace JJKMod
{
    // Projection Sorcery for a boss curse (Vengeful Cursed Spirit Naoya Zenin).
    // Animal-intelligence curses cannot hold TMF abilities, so this comp runs
    // the technique directly, reusing the sorcerer versions' effects:
    //   - 24 frames: JJK_ProjectionFrames is held while a hostile is within
    //     combatRadius and dropped when the fight is over.
    //   - Top Speed Punch: blink beside a hostile that is at least punchMinRange
    //     away and land one heavy blow (Ability_TopSpeedPunch.Strike).
    //   - Frame Freeze: freeze a nearby hostile that isn't already frozen.
    // At most one move per 30-tick pulse, and none while stunned or while a
    // CompBossPattern telegraph is resolving.
    public class CompProperties_ProjectionBoss : CompProperties
    {
        public float combatRadius = 18f;

        public float punchMinRange = 3f;
        public float punchRange = 16f;
        public float punchDamage = 40f;
        public int punchCooldownTicks = 300;

        public float freezeRange = 10f;
        public int freezeStunTicks = 90;
        public int freezeCooldownTicks = 240;

        public CompProperties_ProjectionBoss() { compClass = typeof(CompProjectionBoss); }
    }

    public class CompProjectionBoss : ThingComp
    {
        private int nextPunchTick;
        private int nextFreezeTick;

        private static AbilityDef punchDef, freezeDef;
        private static bool defsResolved;

        public CompProperties_ProjectionBoss Props => (CompProperties_ProjectionBoss)props;

        public override void CompTick()
        {
            Pawn boss = parent as Pawn;
            if (boss == null || !boss.Spawned || boss.Dead) return;
            if (!boss.IsHashIntervalTick(30)) return;

            bool fighting = !boss.Downed && HasHostileWithin(boss, Props.combatRadius);
            SetFrames(boss, fighting);
            if (!fighting || boss.stances?.stunner?.Stunned == true) return;
            if (boss.TryGetComp<CompBossPattern>()?.Busy == true) return;

            ResolveDefs();
            int now = Find.TickManager.TicksGame;

            if (now >= nextPunchTick)
            {
                Pawn target = FindTarget(boss, Props.punchMinRange, Props.punchRange, false);
                if (target != null)
                {
                    using (new MahoragaExposure(MahoragaPhenomena.ForAbility(punchDef), boss))
                        Ability_TopSpeedPunch.Strike(boss, target, Props.punchDamage);
                    nextPunchTick = now + Props.punchCooldownTicks;
                    return;
                }
            }

            if (now >= nextFreezeTick)
            {
                Pawn target = FindTarget(boss, 0f, Props.freezeRange, true);
                if (target != null)
                {
                    using (new MahoragaExposure(MahoragaPhenomena.ForAbility(freezeDef), boss))
                        target.stances.stunner.StunFor(Props.freezeStunTicks, boss, true, true);
                    FleckMaker.ThrowMicroSparks(target.DrawPos, boss.Map);
                    nextFreezeTick = now + Props.freezeCooldownTicks;
                }
            }
        }

        private static void SetFrames(Pawn boss, bool on)
        {
            HediffDef frames = JJK_DefOf.JJK_ProjectionFrames;
            if (frames == null || boss.health?.hediffSet == null) return;
            Hediff existing = boss.health.hediffSet.GetFirstHediffOfDef(frames);
            if (on && existing == null) boss.health.AddHediff(frames);
            else if (!on && existing != null) boss.health.RemoveHediff(existing);
        }

        private static void ResolveDefs()
        {
            if (defsResolved) return;
            defsResolved = true;
            punchDef = DefDatabase<AbilityDef>.GetNamedSilentFail("JJK_TopSpeedPunch");
            freezeDef = DefDatabase<AbilityDef>.GetNamedSilentFail("JJK_FrameFreeze");
        }

        private static bool HasHostileWithin(Pawn boss, float radius)
        {
            float r2 = radius * radius;
            var pawns = boss.Map.mapPawns.AllPawnsSpawned;
            for (int i = 0; i < pawns.Count; i++)
            {
                Pawn p = pawns[i];
                if (!p.Dead && !p.Downed && p.HostileTo(boss)
                    && p.Position.DistanceToSquared(boss.Position) <= r2)
                    return true;
            }
            return false;
        }

        // Nearest hostile in [minRange, maxRange] with line of sight.
        private static Pawn FindTarget(Pawn boss, float minRange, float maxRange, bool skipStunned)
        {
            Pawn best = null;
            float min2 = minRange * minRange;
            float bestDist = maxRange * maxRange;
            var pawns = boss.Map.mapPawns.AllPawnsSpawned;
            for (int i = 0; i < pawns.Count; i++)
            {
                Pawn p = pawns[i];
                if (p.Dead || p.Downed || !p.HostileTo(boss)) continue;
                if (skipStunned && (p.stances?.stunner == null || p.stances.stunner.Stunned)) continue;
                float d = p.Position.DistanceToSquared(boss.Position);
                if (d < min2 || d > bestDist) continue;
                if (!GenSight.LineOfSight(boss.Position, p.Position, boss.Map, true)) continue;
                bestDist = d;
                best = p;
            }
            return best;
        }

        public override void PostExposeData()
        {
            base.PostExposeData();
            Scribe_Values.Look(ref nextPunchTick, "jjk_projectionNextPunch", 0);
            Scribe_Values.Look(ref nextFreezeTick, "jjk_projectionNextFreeze", 0);
        }
    }
}
