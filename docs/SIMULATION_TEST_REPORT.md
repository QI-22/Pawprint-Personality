# Pawprint Personality — Synthetic Simulation Report

**Scoring version:** v1.1  
**Questionnaire:** V1.5  
**Persona vectors:** V1.1 (Quiet Sentinel Scheme C)  
**Run date:** 2026-12-23  
**Script:** `scripts/simulate_v1_1.py`  
**Random seed:** `20261223`  
**Samples:** 1,000 complete synthetic answer sets

## 1. Purpose and limits

This run checks how the current fixed persona vectors divide a deliberately simple synthetic answer space. Each of the 20 questions is independently assigned A, B, C, or D with equal probability.

This is a technical stress-test, not a model of real dog behaviour. Real answers are likely to be correlated, and answer frequencies are unlikely to be uniform. The results do **not** estimate real-world personality prevalence, test accuracy, clinical validity, or the expected sales-customer distribution.

## 2. Reproducibility

Run from the repository root:

```bash
python scripts/simulate_v1_1.py
```

Dependency: NumPy.

The script uses NumPy's `RandomState(20261223)`, independently samples 20 answer indices from 0–3 for each sample, and applies the documented v1.1 scoring and matching rules. The same script, dependency behaviour, and seed reproduce the table below.

## 3. Winner allocation

Each sample is assigned to the persona with the highest combined match score.

| Rank | Persona | Wins | Share |
|---:|---|---:|---:|
| 1 | 温柔界线家 | 192 | 19.2% |
| 2 | 静观哨兵 | 161 | 16.1% |
| 3 | 自在独行客 | 126 | 12.6% |
| 4 | 慢热侦察员 | 117 | 11.7% |
| 5 | 安静守候者 | 106 | 10.6% |
| 6 | 派对领航员 | 71 | 7.1% |
| 7 | 灵感追踪手 | 69 | 6.9% |
| 8 | 稳稳搭档 | 35 | 3.5% |
| 9 | 奇思妙嗅家 | 35 | 3.5% |
| 10 | 社交调频师 | 32 | 3.2% |
| 11 | 灵活合拍家 | 29 | 2.9% |
| 12 | 暖场小队长 | 27 | 2.7% |
|  | **Total** | **1,000** | **100.0%** |

## 4. Top-two presence

A persona is counted once for a sample if it appears in either first or second place. Therefore the counts in this table sum to 2,000.

| Persona | Top-two appearances |
|---|---:|
| 静观哨兵 | 325 |
| 温柔界线家 | 274 |
| 慢热侦察员 | 231 |
| 安静守候者 | 221 |
| 自在独行客 | 175 |
| 灵感追踪手 | 146 |
| 奇思妙嗅家 | 137 |
| 派对领航员 | 120 |
| 稳稳搭档 | 113 |
| 灵活合拍家 | 93 |
| 暖场小队长 | 90 |
| 社交调频师 | 75 |

## 5. Separation between first and second match

The gap is the highest match score minus the second-highest match score for each sample.

| Gap | Samples | Share |
|---|---:|---:|
| Less than 1 point | 160 | 16.0% |
| Less than 2 points | 300 | 30.0% |
| Less than 5 points | 605 | 60.5% |
| Greater than 10 points | 138 | 13.8% |

- Mean gap: **5.09**
- Median gap: **3.71**

The gap is a descriptive ranking separation, not a calibrated confidence interval. It may help decide how to word a secondary archetype in the customer-facing report, but it should not be called a probability.

## 6. Interpretation

1. The synthetic winner distribution is uneven. This is not automatically a defect; archetypes do not need equal synthetic win rates.
2. Gentle Gatekeeper and Quiet Sentinel win most often in this artificial answer space. They also appear frequently in the top two.
3. Several archetypes win relatively rarely. This should trigger scenario-based review, not automatic vector changes.
4. About 30% of samples have a first/second gap under 2 points. The result page should avoid presenting every first-place match as equally decisive.
5. A more realistic follow-up simulation should use correlated and behaviourally coherent answer patterns. That will be more informative than equal-probability independent answers.

## 7. Version-control decision

This 1,000-sample run is retained as the v1.1 synthetic baseline with a fixed seed. Future algorithm or vector changes should rerun the same script and compare deltas, while keeping this baseline available.

**Correction note:** A different 1,000-sample allocation table appeared earlier in the conversation. It was not reproduced by the finalized, explicitly documented v1.1 implementation and is superseded by the reproducible results in this report. Use this report and its script as the repository source of truth.
