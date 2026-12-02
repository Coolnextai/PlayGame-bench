"""Adjudicate per-frame adapter evidence for the SMB1 pilot."""
import argparse
import json
from collections import Counter
from pathlib import Path
from random import Random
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
            return "success", n - 7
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


def cluster_interval(success_counts):
    """Percentile interval; draw whole, equally sized case clusters."""
    if len(set(success_counts)) == 1:
        point = 100 * success_counts[0] / SPEC["repeats"]
        return [point, point]
    rng = Random(0)
    count = len(success_counts)
    planned = count * SPEC["repeats"]
    draws = sorted(sum(rng.choices(success_counts, k=count)) for _ in range(10_000))
    return [round(100 * draws[i] / planned, 2) for i in (249, 9749)]


def score(data, references=None):
    if not isinstance(data, dict) or data.get("suite") != SPEC["suite"] or not isinstance(data.get("runs"), list):
        raise ValueError(f"expected suite {SPEC['suite']} and a runs array")
    repeats = SPEC["repeats"]
    ledger = {}
    attempts = []
    attempt_counts = Counter()
    for run in data["runs"]:
        if not isinstance(run, dict):
            raise ValueError("expected a run object")
        case_id, repeat = run.get("case"), run.get("repeat")
        if not isinstance(case_id, str) or case_id not in CASES or type(repeat) is not int or not 1 <= repeat <= repeats:
            raise ValueError("unknown case or repeat")
        key = (case_id, repeat)
        if key in ledger and ledger[key][0] != "infra_fault":
            raise ValueError(f"unexpected retry for {case_id}/{repeat}")
        status = run.get("status", "ok")
        if status not in ("ok", "infra_fault", "model_invalid") or "error" in run:
            raise ValueError("expected ok, infra_fault or model_invalid status")
        outcome, frames = judge(CASES[case_id], run.get("frames"))
        if status != "ok":
            reason = run.get("reason")
            if not isinstance(reason, str) or not reason.strip() or outcome != "incomplete":
                raise ValueError("an interrupted attempt needs a reason and an unfinished trace")
            outcome = status
        attempt_counts[key] += 1
        exhausted = outcome == "infra_fault" and attempt_counts[key] == 3
        ledger[key] = ("incomplete" if exhausted else outcome), frames
        entry = dict(case=case_id, repeat=repeat, attempt=attempt_counts[key], outcome=outcome, frames=frames)
        if status != "ok":
            entry["reason"] = reason
        attempts.append(entry)

    def summarize(ids):
        outcomes = Counter(ledger.get((i, r), ("missing", 0))[0] for i in ids for r in range(1, repeats + 1))
        planned = len(ids) * repeats
        valid = planned - sum(outcomes[k] for k in ("missing", "incomplete", "infra_fault"))
        return dict(planned=planned, valid=valid, outcomes=dict(outcomes),
                    score=round(100 * outcomes["success"] / planned, 2) if valid == planned else None)

    def ability_scores(ids):
        return {name: summarize([i for i in ids if i.startswith(prefix)
                                 and (prefix != "R" or i in ("R02", "R04"))])
                for prefix, name in GROUPS.items()}

    abilities = ability_scores(CASES)
    recovery_control = summarize(["R01", "R03"])
    recovery_delta = None
    if recovery_control["score"] is not None and abilities["recovery"]["score"] is not None:
        recovery_delta = round(abilities["recovery"]["score"] - recovery_control["score"], 2)
    splits = {}
    for split in ("standard", "holdout"):
        ids = [i for i, row in CASES.items() if row[1] == split]
        result = summarize(ids)
        result["abilities"] = ability_scores(ids)
        result["ci95"] = None
        if result["valid"] == result["planned"]:
            successes = [sum(ledger[i, r][0] == "success" for r in range(1, repeats + 1)) for i in ids]
            result["ci95"] = cluster_interval(successes)
        splits[split] = result
    valid_times = {i: [n for (task, _), (outcome, n) in ledger.items() if task == i and outcome == "success"] for i in CASES}
    overall = summarize(list(CASES))
    planned = len(CASES) * repeats
    paired_goals = {}
    for a, b in (("G01", "G02"), ("G03", "G04")):
        pairs = [(ledger.get((a, r), ("missing", 0))[0], ledger.get((b, r), ("missing", 0))[0]) for r in range(1, repeats + 1)]
        both_won = sum(x == y == "success" for x, y in pairs)
        paired_goals[a + "/" + b] = dict(both_success=both_won, planned_pairs=repeats,
                                          valid_pairs=sum(not ({"missing", "incomplete", "infra_fault"} & set(p)) for p in pairs))
    efficiency = total = None
    if references is not None:
        if not isinstance(references, dict) or references.keys() != CASES.keys():
            raise ValueError("references must cover exactly the 24 cases")
        for i, ref in references.items():
            if type(ref) is not int or not 1 <= ref <= CASES[i][-1]:
                raise ValueError(f"invalid reference frame count for {i}")
        if overall["score"] is not None:
            raw_efficiency = 100 * mean(min(1, references[i] / n) if o == "success" else 0
                                        for (i, _), (o, n) in ledger.items())
            def completion(split):
                row = splits[split]
                return 100 * row["outcomes"].get("success", 0) / row["planned"]
            total = round(.60 * completion("holdout") + .25 * completion("standard") + .15 * raw_efficiency, 2)
            efficiency = round(raw_efficiency, 2)
    return dict(abilities=abilities, splits=splits, recovery_control=recovery_control,
                frame_efficiency=efficiency, composite=total,
                recovery_delta_pp=recovery_delta, paired_goals=paired_goals,
                attempts=attempts, completed_outcome_rate=round(100 * overall["valid"] / planned, 2),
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
