using System.Linq;
using RimWorld;
using UnityEngine;
using Verse;

namespace JJKMod
{
    // Starts every colonist of one pawnkind at a fixed sorcerer grade.
    //
    // Why a scenario part instead of PawnKindSorcererExtension.grade: that field
    // calls SetGrade during PawnGenerator.GeneratePawn, and on the starting-pawn
    // page that runs for every rerolled candidate. The discarded candidates would
    // leave grade XP and promotion-history entries keyed to pawns that never
    // enter the world. Waiting until PostGameStart touches only the colonists
    // that actually landed.
    public class ScenPart_StartingSorcererGrade : ScenPart
    {
        public PawnKindDef kindDef;
        public SorcererGrade grade = SorcererGrade.Grade3;

        public override void PostGameStart()
        {
            GameComponent_JJK comp = GameComponent_JJK.Instance;
            if (comp == null || kindDef == null) return;
            foreach (Pawn pawn in PawnsFinder.AllMaps_FreeColonists.ToList())
            {
                if (pawn.kindDef != kindDef || !JJK_GradeUtility.IsSorcerer(pawn)) continue;
                if (comp.GetGrade(pawn) >= grade) continue;
                comp.SetGrade(pawn, grade);
            }
        }

        public override string Summary(Scenario scen)
        {
            if (kindDef == null) return null;
            return "JJK_ScenPart_StartingGrade".Translate(kindDef.LabelCap,
                JJK_GradeUtility.GradeLabels[(int)grade]);
        }

        public override void DoEditInterface(Listing_ScenEdit listing)
        {
            Rect rect = listing.GetScenPartRect(this, RowHeight * 2f);
            Rect kindRect = new Rect(rect.x, rect.y, rect.width, RowHeight);
            Rect gradeRect = new Rect(rect.x, rect.y + RowHeight, rect.width, RowHeight);

            if (Widgets.ButtonText(kindRect, kindDef?.LabelCap ?? "-"))
            {
                // Only humanlike player kinds can start as colonists.
                FloatMenuUtility.MakeMenu(
                    DefDatabase<PawnKindDef>.AllDefs.Where(k => k.RaceProps?.Humanlike == true
                        && k.defaultFactionDef != null && k.defaultFactionDef.isPlayer),
                    k => k.LabelCap, k => () => kindDef = k);
            }
            if (Widgets.ButtonText(gradeRect, JJK_GradeUtility.GradeLabels[(int)grade]))
            {
                // Calamity is a story unlock, not a starting rank.
                FloatMenuUtility.MakeMenu(
                    Enumerable.Range(0, (int)SorcererGrade.Calamity).Select(i => (SorcererGrade)i),
                    g => JJK_GradeUtility.GradeLabels[(int)g], g => () => grade = g);
            }
        }

        public override void ExposeData()
        {
            base.ExposeData();
            Scribe_Defs.Look(ref kindDef, "kindDef");
            Scribe_Values.Look(ref grade, "grade", SorcererGrade.Grade3);
        }

        public override int GetHashCode()
        {
            return base.GetHashCode() ^ (kindDef?.shortHash ?? 0) ^ (int)grade;
        }
    }
}
