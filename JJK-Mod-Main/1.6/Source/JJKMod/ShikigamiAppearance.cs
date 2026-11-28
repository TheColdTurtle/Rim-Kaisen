using HarmonyLib;
using UnityEngine;
using Verse;

namespace JJKMod
{
    public sealed class CompProperties_NueFlightArt : CompProperties
    {
        public CompProperties_NueFlightArt() { compClass = typeof(CompNueFlightArt); }
    }

    public sealed class CompNueFlightArt : ThingComp
    {
        public bool Flying { get; private set; }

        public override void CompTick()
        {
            var pawn = (Pawn)parent;
            bool flying = pawn.Spawned && !pawn.Downed && !pawn.Dead && pawn.pather.MovingNow;
            if (flying == Flying) return;

            Flying = flying;
            pawn.Drawer.renderer.SetAllGraphicsDirty();
        }
    }

    [HarmonyPatch(typeof(PawnRenderNode_AnimalPart), nameof(PawnRenderNode_AnimalPart.GraphicFor))]
    public static class Patch_ShikigamiAppearance
    {
        private static readonly string[] FishPaths =
        {
            "Things/Pawn/Shikigami/Fish/Fish",
            "Things/Pawn/Shikigami/Fish/Eel",
            "Things/Pawn/Shikigami/Fish/Manta"
        };

        public static void Postfix(Pawn pawn, ref Graphic __result)
        {
            if (__result == null) return;
            string path;
            if (pawn.TryGetComp<CompNueFlightArt>()?.Flying == true)
            {
                path = "Things/Pawn/Shikigami/Nue/NueFlying";
            }
            else if (pawn.kindDef.defName == "JJK_DomainFish")
            {
                // Each pawn rolls independently without advancing the simulation RNG.
                // The persisted thing ID keeps the result stable across redraws and saves.
                int variant = Rand.RangeSeeded(0, FishPaths.Length, pawn.thingIDNumber);
                if (variant == 0) return;
                path = FishPaths[variant];
            }
            else return;

            __result = GraphicDatabase.Get<Graphic_Multi>(
                path, ShaderDatabase.Cutout, __result.drawSize, Color.white, Color.white, __result.data);
        }
    }
}
