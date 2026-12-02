import unittest

from score import CASES, SPEC, judge, score


def trace(*ticks):
    return [dict(frame=i, flags=list(flags)) for i, flags in enumerate(ticks, 1)]


def run_case(case_id, repeat=1):
    winning = {
        "land": [("grounded_in_target",)] * 8, "unhurt": [("cross_target",)],
        "cross": [("cross_target",)], "skip_cross": [("cross_target",)],
        "coin_cross": [("coin_target",), ("cross_target",)],
        "power_cross": [("block_target",), ("mushroom_target",), ("powered", "cross_target")],
        "clear": [("clear_level",)],
    }
    return dict(case=case_id, repeat=repeat, frames=trace(*winning[CASES[case_id][-2]]))


class Pilot(unittest.TestCase):
    def test_complete_suite(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(sum(row[1] == "holdout" for row in CASES.values()), 12)
        runs = [run_case(i, r) for i in CASES for r in range(1, 4)]
        refs = {i: len(run_case(i)["frames"]) for i in CASES}
        report = score(dict(suite=SPEC["suite"], runs=runs), refs)
        self.assertEqual(report["pilot_composite"], 100)
        self.assertEqual(report["abilities"]["recovery"]["planned"], 6)
        self.assertEqual(report["paired_goals"]["G01/G02"]["both_success"], 3)
        runs[0].update(error="test interruption", frames=[])
        fault = score(dict(suite=SPEC["suite"], runs=runs), refs)
        self.assertAlmostEqual(fault["verified_outcome_rate"], 98.61)
        self.assertLess(fault["pilot_composite"], 100)

    def test_mechanics(self):
        self.assertEqual(judge(CASES["J01"], trace(*([("grounded_in_target",)] * 7 + [()] + [("grounded_in_target",)] * 7)))[0], "incomplete")
        self.assertEqual(judge(CASES["G02"], trace(("cross_target", "coin_target")))[0], "failure")
        self.assertEqual(judge(CASES["G01"], trace(("coin_target",), ("cross_target",)))[0], "failure")
        self.assertEqual(judge(CASES["P01"], trace(("mushroom_target",), ("block_target",), ("powered", "cross_target")))[0], "failure")
        self.assertEqual(judge(CASES["H01"], trace(("hurt", "cross_target")))[0], "failure")
        self.assertEqual(judge(CASES["L01"], trace(("warp", "clear_level")))[0], "failure")

    def test_budget_and_evidence(self):
        budget = CASES["J01"][-1]
        self.assertEqual(judge(CASES["J01"], trace(*([()] * budget))), ("budget", budget))
        with self.assertRaises(ValueError):
            judge(CASES["H01"], [{"frame": 2, "flags": []}])
        row = run_case("G02")
        with self.assertRaises(ValueError):
            score(dict(suite=SPEC["suite"], runs=[row, row]))
        report = score(dict(suite=SPEC["suite"], runs=[row]))
        self.assertIsNone(report["abilities"]["goals"]["score"])
        self.assertIsNone(report["pilot_composite"])
