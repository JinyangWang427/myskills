---
name: experiment-design
description: "Design and run experiments that prove a claim, given an existing idea and baseline. Use when an AI research agent needs to: (1) turn an idea into a concrete implementation plan across five layers (task / data / model / learning / inference), (2) build a claim-experiment matrix so every claim is backed by a controlled experiment, (3) design ablations that isolate each module's true contribution, (4) reproduce other baselines under a unified metric and aligned data loading for fair comparison, or (5) debug experiments that do not work via good/bad-case analysis and first-principles reasoning. Produces experiment specs, ablation plans, comparison protocols, and debugging playbooks. End goal: experiments must prove your viewpoint AND bring understanding of the problem — reaching SOTA is not enough; systematic insights and technical novelty are required."
---

# Experiment Design Skill

## Overview

Use this skill to turn an idea into a rigorous experiment program. The skill operates on a simple principle: **experiments must prove your viewpoint and bring understanding of the problem.** Reaching SOTA by itself is not enough — you also need a technical innovation point and systematic insights. If the direction is correct, you can start drafting the paper to organize your thinking and stress-test correctness.

An experiment program has three jobs:

1. **Prove the claim**: every claim maps to a controlled experiment that removes alternative explanations.
2. **Reproduce fairly**: every baseline runs under the same metric, the same data loading, and the same I/O interface as your method.
3. **Generate understanding**: ablations and case analysis explain *why* the method works (or does not), not just *that* it works.

## Operating Modes

Choose the smallest mode that satisfies the request.

1. **Experiment Design**: Given an idea + baseline, produce the full experiment plan — five-layer spec, claim-experiment matrix, ablation plan, comparison protocol. No code yet.
2. **Baseline Reproduction**: Reproduce one or more baselines under a unified metric and aligned data loading for fair comparison. Produce a reproduction report with matched metrics.
3. **Experiment Debugging**: When experiments do not work, diagnose via good/bad-case analysis, data-difference investigation, and first-principles reasoning. Produce a diagnosis + next-step plan.
4. **Full Cycle**: Design → implement → debug → ablation → comparison → insight extraction. End-to-end. Used when the user wants the complete experimental arc.

Default: **Experiment Design**. Switch to Full Cycle only when the user asks to also implement and run.

## Core Workflow

### 1. Intake

Before designing, establish the ground truth:

- What is the idea / claim in one sentence?
- What is the baseline, and why does the existing approach fall short? (Study *why* the baseline fails, not just that it scores lower.)
- What is the current SOTA on this task, and what factors plausibly contribute to its performance? Borrow the valuable parts from other papers rather than reinventing.
- What is the target venue / level? (This sets how much rigor is expected.)

### 2. Five-Layer Specification

An experiment is not runnable until all five layers are specified. For each layer, answer the questions — do not leave any blank.

#### Layer 1 — Task (任务层)
- What task are you actually solving?
- What is the evaluation metric? Is it the right metric, or does it reward a shortcut?
- Does the metric capture the claimed capability, or could a method game it?

#### Layer 2 — Data (数据层)
- Where does the data come from? How is it cleaned, sampled, and labeled? How is a batch formed?
- What does a raw sample look like?
- What is *one* sample?
- At what granularity do you sample during training? Frame / clip / sequence / sample-pair?
- Is the label given directly, or does it need to be constructed?
- Is there positive/negative imbalance?
- Is the input length the same at training and inference time?
- At which layer is data augmentation applied?

#### Layer 3 — Model (模型层)
- What is the backbone? What are the input and output tensors? How do intermediate features flow?
- What is the simplest possible baseline?
- What is the input tensor shape?
- What does the backbone output?
- What do the temporal / fusion / decoder modules each do?
- What does the final head output?
- What is the necessity of *each* module? (Every module must justify its existence by a failure mode it addresses, not just "it improves performance.")

#### Layer 4 — Learning (学习层)
- How is the loss designed? Where does supervision come from? What constraints or auxiliary tasks exist during training?
- What is the main loss?
- Is an auxiliary loss needed?
- Which supervisions are strong supervision, and which are pseudo-labels / self-supervision / constraints?
- Where is the risk of training instability?
- How are positive/negative samples, temporal pairs, pairs, and hard samples sampled?

#### Layer 5 — Inference (推理层)
- How is the model used at test time? Is post-processing, caching, sliding window, thresholding, decoding, or re-ranking needed?
- Is the inference input the same as the training input?
- Is a sliding window needed?
- Is temporal smoothing needed?
- Is threshold search needed?
- Is post-processing needed to convert raw output to the final result?

### 3. Claim-Experiment Matrix

Every claim must map to an experiment that proves it, and every experiment must have an interpretation if it fails. Many problems are really math problems (how to optimize / how to converge fast) — the experiment must prove your viewpoint and bring understanding.

| Claim | Experiment that proves it | Alternative explanation to exclude | Control variable |
|---|---|---|---|
| | | | |

If the matrix has a claim with no experiment, the claim is unsupported. If an experiment has no interpretation for failure, it is not diagnostic.

**When experiments are not enough**, introduce one more variable into the potential assumptions (you may have defaulted some assumptions that are not actually true).

Example chain:
> Semantic conflict is too large → generation quality drops.
> → Reduce semantic conflict / manifest the conflict in text and image modalities / reduce the conflict in the image modality.
> Each iteration of this variable-manipulation loop adds value.

Then test broader data-type combinations and evaluation methods.

### 4. Ablation Design

Bad ablation: "remove A → drop 1 pt, remove B → drop 2 pt, therefore each works."

Good ablation:
- Fix backbone, data, prompt, and retrieval. Change only the claimed key variable.
- Use random labels, shuffled evidence, single-evidence samples, or conflict-free samples to test whether the explanation still holds.
- Find the best configuration, but more importantly verify the *rationale* — why the method works or does not.
- Each module's true meaning must be tested by a single comparable experiment.

Required ablation roles:
1. **Module necessity**: does each module address a failure mode, or does it exist only because it lifts the score?
2. **Variable isolation**: change only the claimed variable; hold everything else fixed.
3. **Alternative-explanation exclusion**: could the gain come from more parameters, a stronger backbone, cleaner data, better prompts, or a changed evaluation setting?
4. **Best configuration**: sweep to find the optimal setting — but report the sweep, not just the cherry-picked best.

### 5. Fair Comparison Protocol (对比实验基本流程)

Fairness is non-negotiable. A reviewer will reject a paper whose baselines were run under different conditions.

#### Step 1 — Unify the evaluation metric
- All baselines and your method must use the *exact same* metric.
- Classification → ACC; segmentation → IoU; text → ROUGE / BERTScore; etc.
- If a baseline's original paper used a different metric, implement an extra copy of the evaluation so it matches yours. Do not trust the baseline's self-reported number under a different metric.

#### Step 2 — Align dataset loading
- Dataset splits (train / val / test), preprocessing (resize, normalization, tokenization), and mask generation must be *completely identical* across all methods.
- If a baseline's code defaults to a different split, rewrite the data-loading part to ensure fairness.
- Clearly document which baselines are **official implementations** (author-released) vs **your reproductions** (flag this explicitly).

#### Step 3 — Align model I/O
- Some baselines do not natively support pixel-level / region-level tasks. Modify their data interface so they can output predictions, then evaluate with your metric.
- For models with no mask output, add a simple head (e.g., SAM + LLM) as an "augmented baseline" — and disclose the augmentation.

### 6. Debugging Playbook (when experiments do not work)

When results are bad:

1. **Look at good and bad cases first.** Study the data difference to find the cause — for example, add a mask and re-check.
2. **If everything is bad**, read papers for better algorithms and reason from first principles about *why* it does not work. Do not keep blindly tuning.
3. **Even at SOTA**, you still need a technical innovation point and systematic insights. SOTA alone is not a contribution.

When the direction is correct, start drafting the paper to organize your thinking and verify correctness. The act of writing exposes holes in the experiment plan.

Standard debugging checklist:
- baseline: study *why* the existing approach does not work
- ablation study: find the best configuration
- rationale verification: the reason the approach works (or does not)
- what other experiments are still needed → contribution, motivation, innovation

### 7. Insight Extraction

After the experiments run, extract understanding, not just numbers:

- Which module is the most important — the one that lifts the score most?
- Does the highest-gain module match the claimed novelty? If the novelty is "evidence composition" but the gain comes from a stronger retriever, the story is misaligned.
- What does *each* experiment prove? Map each table/figure back to a claim.
- What systematic insight does the field gain — even if the method were removed, what understanding remains?

## Output Templates

### Experiment Design output

```
# Experiment Plan: <Idea / Claim>

## 1. Intake
- Claim (one sentence):
- Baseline and why it falls short:
- SOTA landscape:
- Target venue:

## 2. Five-Layer Spec
### Task layer
### Data layer
### Model layer
### Learning layer
### Inference layer

## 3. Claim-Experiment Matrix
| Claim | Experiment | Alternative explanation excluded | Control variable |
|---|---|---|---|

## 4. Ablation Plan
- Module necessity tests:
- Variable isolation tests:
- Alternative-explanation exclusions:
- Best-configuration sweep:

## 5. Fair Comparison Protocol
- Unified metric:
- Data-loading alignment notes:
- Baseline I/O alignment notes:
- Baseline inventory (official vs reproduced):

## 6. Debugging Watchpoints
- Likely failure modes:
- First diagnostic to run if it breaks:

## 7. Insight Goals
- What understanding should remain even if the method is removed?
```

### Baseline Reproduction output

```
# Baseline Reproduction Report: <Baseline Name>

## Metric alignment
- Unified metric used:
- Discrepancy vs original paper:

## Data alignment
- Split:
- Preprocessing:
- Mask generation:

## I/O alignment
- Modifications made to interface the baseline:
- Augmented-baseline disclosures (if any):

## Reproduced results
| Method | Metric (original paper) | Metric (our unified eval) | Notes |
|---|---|---|---|

## Fairness checklist
- [ ] Same split as proposed method
- [ ] Same preprocessing
- [ ] Same metric implementation
- [ ] Same compute / tuning effort disclosed
```

## Output Style

- Be concrete and runnable. Tensor shapes, loss formulas, sampling granularity, and metric implementations must be explicit — not "use a standard pipeline."
- Every module's necessity must be tied to a failure mode and a test, not to a score bump.
- For the comparison protocol, state the alignment facts (split, preprocessing, metric, compute) explicitly. Vague "we used the same setting" is unacceptable.
- When debugging, lead with the diagnostic (good/bad-case analysis), not with a fix. Understand before patching.

## Anti-patterns (do NOT do these)

- Designing ablations that only delete modules ("remove A → drop 1pt") without controlling variables or excluding alternative explanations.
- Reproducing baselines under a different metric / split / preprocessing than your method and calling the comparison fair.
- Trusting a baseline's self-reported number under a different metric instead of re-evaluating it yourself.
- Hiding which baselines are official implementations vs your reproductions.
- Declaring victory at SOTA without a technical innovation point or systematic insight.
- Tuning blindly when experiments fail instead of diagnosing via good/bad cases and first-principles reasoning.
- Leaving a claim in the matrix with no corresponding experiment.
- Adding a module that can only be justified by "it improves performance" with no failure-mode rationale.
