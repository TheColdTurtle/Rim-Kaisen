using System.Collections.Generic;
using HarmonyLib;
using RimWorld;
using UnityEngine;
using Verse;
using Verse.AI;

namespace JJKMod
{
    [HarmonyPatch(typeof(PawnRenderNode_AnimalPart), nameof(PawnRenderNode_AnimalPart.GraphicFor))]
    public static class Patch_GradedCurseAppearance
    {
        private static readonly Dictionary<string, string[]> AlternateNames = new Dictionary<string, string[]>
        {
            ["JJK_Curse_Grade4_Kind"] = new[] { "FlyHead", "SkullImp" },
            ["JJK_Curse_Grade3_Kind"] = new[] { "Centipede", "Wasp" },
            ["JJK_Curse_Grade2_Kind"] = new[] { "Grasshopper", "Shellback" },
            ["JJK_Curse_Grade1_Kind"] = new[] { "SixLimbs", "CoiledWorm" },
            ["JJK_Curse_Special_Kind"] = new[] { "WingedMask", "StoneMantle" }
        };

        public static void Postfix(Pawn pawn, ref Graphic __result)
        {
            if (__result == null) return;
            string path;
            var soul = pawn.TryGetComp<CompTransfiguredSoulAppearance>();
            if (soul != null)
            {
                path = soul.AlternateTexturePath;
                if (path == null) return;
            }
            else
            {
                if (!AlternateNames.TryGetValue(pawn.kindDef.defName, out var alternatives)) return;
                // The roster stores this same pawn, including its saved Thing ID.
                int choice = Rand.RangeSeeded(0, alternatives.Length + 1, pawn.thingIDNumber);
                if (choice == 0) return;
                path = "Things/Pawn/Curse/" + alternatives[choice - 1];
            }
            __result = GraphicDatabase.Get<Graphic_Multi>(path, ShaderDatabase.Cutout,
                __result.drawSize, Color.white, Color.white, __result.data);
        }
    }

    public class CompProperties_TransfiguredSoulAppearance : CompProperties
    {
        public CompProperties_TransfiguredSoulAppearance() => compClass = typeof(CompTransfiguredSoulAppearance);
    }

    public class CompTransfiguredSoulAppearance : ThingComp
    {
        private static readonly string[] AlternateNames = { "FoldedBelly", "TwinHead" };
        public const int Unassigned = -1;
        public int StoredVariant = Unassigned;

        public int Variant => StoredVariant >= 0 && StoredVariant <= AlternateNames.Length
            ? StoredVariant
            : Rand.RangeSeeded(0, AlternateNames.Length + 1, parent.thingIDNumber);

        public string AlternateTexturePath
        {
            get
            {
                int variant = Variant;
                return variant == 0 ? null : "Things/Pawn/TransfiguredSoul/" + AlternateNames[variant - 1];
            }
        }

        public override void PostExposeData()
        {
            base.PostExposeData();
            Scribe_Values.Look(ref StoredVariant, "storedAppearance", Unassigned);
        }
    }

    [HarmonyPatch(typeof(Pawn_PathFollower), nameof(Pawn_PathFollower.StartPath))]
    public static class Patch_StationaryCursedWomb
    {
        public static bool Prefix(Pawn ___pawn) => ___pawn.TryGetComp<CompPhaseShift>()?.Props.stationary != true;
    }

    [HarmonyPatch(typeof(Verb_MeleeAttackDamage), nameof(Verb_MeleeAttackDamage.ApplyMeleeDamageToTarget))]
    public static class Patch_NaoyaProjection
    {
        public static void Postfix(Verb_MeleeAttackDamage __instance, LocalTargetInfo target, DamageWorker.DamageResult __result)
        {
            Pawn caster = __instance.CasterPawn;
            Pawn victim = target.Pawn;
            if (caster?.def.defName != "JJK_Boss_Naoya" || victim == null || victim.Dead
                || __result?.totalDamageDealt <= 0f || __result == null) return;
            using var exposure = new MahoragaExposure(
                MahoragaPhenomena.ForAbility(DefDatabase<TaranMagicFramework.AbilityDef>.GetNamed("JJK_ProjectionSorcery")), caster);
            victim.stances?.stunner?.StunFor(60, caster, true, true);
        }
    }
}
