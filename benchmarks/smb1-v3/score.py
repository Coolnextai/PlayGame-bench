"""Recompute the Mario v3 blind leaderboard from the release CSV."""
import csv
import statistics
from collections import Counter, defaultdict
from pathlib import Path

STAGES = ("1-1", "2-1", "1-4")
GOAL = dict(zip(STAGES, (3161, 3193, 2244)))
REFERENCE = dict(zip(STAGES, (1600, 1800, 1500)))


def episode_score(row):
    stage = row["stage"]
    if row["cleared"] == "0":
        progress = (int(row["max_x"]) - 40) / (GOAL[stage] - 40)
        return min(69.9, round(70 * max(0, min(1, progress)), 2))
    survival = 1.5 if int(row["hurt_count"]) else (5 if int(row["final_power_level"]) >= 1 else 3.5)
    speed = round(15 * min(1, REFERENCE[stage] / max(1, int(row["active_play_ticks"]))), 2)
    return round(min(100, 80 + survival + speed), 2)


def leaderboard(path):
    groups = defaultdict(lambda: defaultdict(list))
    counts = Counter()
    seen = set()
    with Path(path).open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = (row["model"], row["stage"], row["phase"], row["episode"])
            if key in seen or episode_score(row) != float(row["score"]):
                raise ValueError(f"Duplicate episode or score mismatch: {key}")
            seen.add(key)
            counts[row["phase"]] += 1
            if row["phase"] == "blind":
                groups[row["model"]][row["stage"]].append(float(row["score"]))
    if counts != {"evaluation": 81, "training": 162, "blind": 81} or len(groups) != 9:
        raise ValueError(f"Unexpected release inventory: {counts}")
    results = []
    for model, stages in groups.items():
        if set(stages) != set(STAGES) or any(len(v) != 3 for v in stages.values()):
            raise ValueError(f"Incomplete blind set: {model}")
        means = [statistics.mean(stages[s]) for s in STAGES]
        h = statistics.harmonic_mean(means)
        score = 60 * h / 19 if h <= 19 else 60 + 40 * (h - 19) / 81
        results.append((score, model, *means))
    return sorted(results, reverse=True)


if __name__ == "__main__":
    print("Model                     Score     1-1     2-1     1-4")
    for score, model, *means in leaderboard(Path(__file__).with_name("runs.csv")):
        print(f"{model:24} {score:6.2f} " + " ".join(f"{v:7.2f}" for v in means))
