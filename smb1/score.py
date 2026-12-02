"""Adjudicate per-frame adapter evidence for the SMB1 pilot."""
import argparse
import json
from collections import Counter
from pathlib import Path
from statistics import mean

SPEC = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
CASES = {row[0]: row for row in SPEC["cases"]}
GROUPS = {"J": "jump", "H": "hazards", "G": "goals", "P": "planning",
          "R": "recovery", "L": "level_clear"}
EVENTS = set("dead hurt warp grounded_in_target cross_target coin_target block_target mushroom_target powered clear_level".split())


def judge(case, frames):
    rule, budget = case[-2:]
    if not isinstance(frames, list):
        raise ValueError("frames must be an array")
    grounded = 0
    coin = block = mushroom = False
    for n, tick in enumerate(frames[:budget], 1):
        if not isinstance(tick, dict) or type(tick.get("frame")) is not int or tick["frame"] != n:
            raise ValueError(f"expected consecutive frame {n}")
        flags = tick.get("flags")
        if not isinstance(flags, list) or not all(isinstance(x, str) and x in EVENTS for x in flags):
            raise ValueError(f"invalid flags on frame {n}")
        flags = set(flags)
        if flags & {"dead", "warp"} or (rule == "unhurt" and "hurt" in flags):
            return "failure", n
        grounded = grounded + 1 if "grounded_in_target" in flags else 0
        if rule == "land" and grounded >= 8:
            return "success", n
        if rule == "clear" and "clear_level" in flags:
            return "success", n
        if rule == "skip_cross" and "coin_target" in flags:
            return "failure", n
        if "cross_target" in flags and rule in {"cross", "unhurt", "skip_cross", "coin_cross", "power_cross"}:
            if rule == "coin_cross" and not coin:
                return "failure", n
            if rule == "power_cross" and not (mushroom and "powered" in flags):
                return "failure", n
            return "success", n
        # A required earlier event must have occurred on a preceding frame.
        mushroom |= block and "mushroom_target" in flags
        block |= "block_target" in flags
        coin |= "coin_target" in flags
    if len(frames) >= budget:
        return "budget", budget
    return "incomplete", len(frames)


def score(data, references=None):
    if not isinstance(data, dict) or data.get("suite") != SPEC["suite"] or not isinstance(data.get("runs"), list):
        raise ValueError("expected suite smb1-pilot-v1 and a runs array")
    repeats = SPEC["repeats"]
    ledger = {}
    for run in data["runs"]:
        if not isinstance(run, dict):
            raise ValueError("expected a run object")
        case_id, repeat = run.get("case"), run.get("repeat")
        if not isinstance(case_id, str) or case_id not in CASES or type(repeat) is not int or not 1 <= repeat <= repeats:
            raise ValueError("unknown case or repeat")
        key = (case_id, repeat)
        if key in ledger:
            raise ValueError(f"duplicate {case_id}/{repeat}")
        outcome, frames = judge(CASES[case_id], run.get("frames"))
        if "error" in run:
            if not isinstance(run["error"], str) or not run["error"].strip() or outcome != "incomplete":
                raise ValueError("a technical fault needs a reason and an unfinished trace")
            outcome = "technical_fault"
        ledger[key] = outcome, frames
    def summarize(ids):
        outcomes = Counter(ledger.get((i, r), ("missing", 0))[0] for i in ids for r in range(1, repeats + 1))
        planned = len(ids) * repeats
        recorded = planned - outcomes["missing"] - outcomes["incomplete"]
        valid = recorded - outcomes["technical_fault"]
        return dict(planned=planned, valid=valid, outcomes=dict(outcomes),
                    score=round(100 * outcomes["success"] / planned, 2) if recorded == planned else None)

    abilities = {name: summarize(["R02", "R04"] if prefix == "R" else [i for i in CASES if i.startswith(prefix)])
                 for prefix, name in GROUPS.items()}
    recovery_control = summarize(["R01", "R03"])
    recovery_delta = None
    if recovery_control["score"] is not None and abilities["recovery"]["score"] is not None:
        recovery_delta = round(abilities["recovery"]["score"] - recovery_control["score"], 2)
    splits = {split: summarize([i for i, row in CASES.items() if row[1] == split]) for split in ("standard", "holdout")}
    valid_times = {i: [n for (task, _), (outcome, n) in ledger.items() if task == i and outcome == "success"] for i in CASES}
    overall = summarize(list(CASES))
    planned = len(CASES) * repeats
    paired_goals = {}
    for a, b in (("G01", "G02"), ("G03", "G04")):
        pairs = [(ledger.get((a, r), ("missing", 0))[0], ledger.get((b, r), ("missing", 0))[0]) for r in range(1, repeats + 1)]
        both_won = sum(x == y == "success" for x, y in pairs)
        paired_goals[a + "/" + b] = dict(both_success=both_won, planned_pairs=repeats,
                                          valid_pairs=sum(not ({"missing", "incomplete", "technical_fault"} & set(p)) for p in pairs))
    efficiency = total = None
    if references is not None:
        if not isinstance(references, dict) or references.keys() != CASES.keys():
            raise ValueError("references must cover exactly the 24 cases")
        for i, ref in references.items():
            if type(ref) is not int or not 1 <= ref <= CASES[i][-1]:
                raise ValueError(f"invalid reference frame count for {i}")
        if overall["score"] is not None:
            efficiency = round(100 * mean(min(1, references[i] / n) if o == "success" else 0
                                          for (i, _), (o, n) in ledger.items()), 2)
            total = round(.5 * splits["standard"]["score"] + 20 * overall["valid"] / planned + .15 * efficiency
                          + .15 * splits["holdout"]["score"], 2)
    return dict(abilities=abilities, splits=splits, recovery_control=recovery_control,
                frame_efficiency=efficiency, pilot_composite=total,
                recovery_delta_pp=recovery_delta, paired_goals=paired_goals,
                verified_outcome_rate=round(100 * overall["valid"] / planned, 2),
                mean_success_frames={i: round(mean(values), 2) for i, values in valid_times.items() if values},
                episodes=[dict(case=i, repeat=r, outcome=o, frames=n) for (i, r), (o, n) in sorted(ledger.items())])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--references", type=Path, help="Frozen reference frame counts per case")
    args = parser.parse_args()
    try:
        refs = json.loads(args.references.read_text(encoding="utf-8")) if args.references else None
        report = score(json.loads(args.trace.read_text(encoding="utf-8")), refs)
    except (ValueError, OSError) as exc:
        parser.exit(2, f"{exc}\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))
