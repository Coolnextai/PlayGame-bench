# How to read the Super Mario Bros. results

[简体中文](READING.md) · [Results and replays](README.en.md) · [Specification](SPEC.en.md)

This page explains what each number on the leaderboard means and which questions it can answer.

## What the benchmark measures

PlayBench asks: **can a model play a game, observe the outcome, and turn that experience into reusable rules?**

On Super Mario Bros. stages 1-1, 2-1 and 1-4, every learner goes through three phases:

| Phase | Who controls Mario | Rules in use | Episodes per stage |
| --- | --- | --- | ---: |
| Baseline | The learner itself | None, basic control harness only | 3 |
| Self-learning (training) | Gemini 4 Hydrogen | Written and revised by the learner after each episode | 6 |
| Frozen retest | Gemini 4 Hydrogen | The learner's rules, frozen at the end of training | 3 |

- **Baseline** answers: how well does this model play on its own?
- During **self-learning**, the learner acts as a coach. It does not press the buttons; it reviews each episode and writes rules for the executor.
- **Frozen retest** answers: how far does the same executor get when it follows this learner's rules?

Baseline and frozen retest use the same stages and the same three start timings, so episodes can be compared one to one.

## The numbers

### Episode score

An unfinished episode scores its share of the stage distance, scaled to 70 (capped at 69.9). A clear scores 80 plus survival and speed bonuses, up to 100. See the [specification](SPEC.en.md) for details.

### H (harmonic mean)

Each stage's three episode scores are averaged, then the three stage means are combined with a **harmonic mean**, H. The harmonic mean weights the weakest stage heavily: a model that is steady on all three stages scores higher than one that excels on one and struggles on the others.

### Frozen H: the ranking

Frozen H is the **post-learning score**. Every frozen retest uses the same executor, stages and starting timings. The leaderboard ranks learners by frozen H to compare how their rules performed in this batch. Some runs used a different sampling interval, as detailed in the [specification](SPEC.en.md).

### Baseline H and ΔH: context

The **gain across the self-learning workflow** is ΔH = frozen H − baseline H. It describes:

> how much the score changes when control moves to the shared executor, following the learner's own rules, compared with the learner playing by itself.

The difference reflects both **a change of player** (from the learner to Gemini 4 Hydrogen) and **the effect of the rules**. Read ΔH as context, not as the gain from the rules alone or as a measure of self-improvement.

## Reading examples

| Observation | Reasonable reading |
| --- | --- |
| Seven of nine learners had a higher H after self-learning | On these stages and starts, Hydrogen playing with those seven learners’ rules scored higher overall than the learners playing themselves. |
| MiniMax M4 has the highest frozen H (18.62) | Under shared execution, its rules performed best. |
| MiniMax M4 has the largest ΔH (+12.27) | It started low when playing itself (baseline H 6.35); with the executor following its rules, the score rose substantially. |
| GPT-6.2 Astra has a negative ΔH (−2.56) | It had the highest baseline of all nine learners (14.57). The executor following its rules did not reach that level. This is not the same as getting worse through learning. |
| Lower baselines tend to come with larger ΔH | ΔH subtracts baseline H. For a given frozen H, a lower baseline gives a larger difference. This relationship alone cannot establish which models learn more effectively. |

Suggested order: **compare rule quality with frozen H, use baseline H to see how each model plays on its own, and use ΔH to relate the two.**

## Keep in mind

- **Results reflect fixed conditions.** They apply to the three stages, three start timings, executor and budgets in this release; rankings may differ under other conditions.
- **Samples per stage are small.** Each learner has three retest episodes per stage. Learners with nearly equal frozen H (for example Gemini 4 Carbon, Step 5 and GLM 5.4, about 0.1 apart) performed similarly in this release; the gaps do not establish a difference in ability.
- **Retest stages are the training stages.** Frozen retests measure rules on stages the learner has practised, not performance on new stages.
- **A few episodes were replayed.** Episodes replaced after a host boot fault or repeated executor errors are listed one by one in the [replay log](README.en.md#replays), with evidence for both runs in the release package.

## Verify it yourself

From the repository root:

```sh
make verify
```

The script checks every episode score and recomputes baseline H, frozen H and ΔH. Full videos and source are in the [release package](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05); field definitions are in [FIELDS.md](FIELDS.md).
