# Scoring Analysis — Current Product Model

**Current scoring version:** v1.1  
**Questionnaire:** V1.5  
**Persona reference:** PERSONALITY_PROFILES_V1.1.md  
**Simulation baseline:** SIMULATION_TEST_REPORT.md

## 1. Purpose and status

This document now describes the Pawprint Personality product's own scoring model. It replaces the earlier upstream-dimension research notes as the active specification.

The assessment converts owner-reported observations of everyday dog behaviour into six descriptive dimensions and matches the resulting profile to one of 12 playful archetypes. It is designed for entertainment and behavioural insight. It is not a scientifically validated temperament test, veterinary instrument, or diagnostic tool.

## 2. Current six dimensions

| Code | Dimension | Current interpretation |
|---|---|---|
| SOC | Social Bonding | Social interest and interaction preferences toward familiar people, unfamiliar people, and other dogs |
| COL | Cooperation & Learning | Response to familiar owner cues, learned instructions, learning engagement, and response to familiar rules |
| ENE | Energy & Exploration | Activity, play engagement, exploration, and spontaneous activity-seeking |
| ALS | Alertness & Sensitivity | Initial response to unexpected stimuli and attention to environmental conditions or familiar-environment changes |
| PRO | Protective & Defensive Tendencies | Observable boundary-related responses in household space, personal resting space, and ongoing dog-dog interaction; no assumption about intent |
| ADA | Adaptability & Recovery | Adjustment to unfamiliar places and routine changes, plus recovery after a startling or stressful event |

There is no separate ENV dimension in the current model. Q19 is a COL primary question and Q20 is an ADA primary question.

## 3. Scoring pipeline

1. Encode A/B/C/D as 0/30/70/100.
2. Reverse-score Q16–Q20 for their primary dimension contributions.
3. Keep missing and not-applicable answers as NULL with explicit status; never use 0 as a missing marker.
4. Calculate six dimension scores using primary question weight 1.0 and documented auxiliary contribution weight 0.25.
5. Calculate X01–X10 from raw, pre-reversal answer codes.
6. Calculate centred cosine similarity for the six-dimensional vector.
7. Calculate cross-feature distance similarity where at least six X features are valid.
8. Combine dimension similarity (70%) and cross-feature similarity (30%) when the X threshold is met; otherwise use dimension similarity only.
9. Rank all 12 persona prototypes and retain the first/second match and score gap.

The complete formulas, item mappings, coverage rules, and missing-value contract are in [SCORING_MATRIX_V1.1.md](SCORING_MATRIX_V1.1.md).

## 4. Current validation baseline

- 20-question V1.5 questionnaire and six-dimension mapping documented.
- 12 archetype descriptions and reference vectors documented.
- Quiet Sentinel Scheme C is the active V1.1 prototype; the original vector is retained as historical comparison.
- 1,000 independent, equally likely A/B/C/D synthetic answer sets were tested with a fixed seed.
- Reproducible allocation, top-two presence, and first/second score-gap results are in [SIMULATION_TEST_REPORT.md](SIMULATION_TEST_REPORT.md).
- The simulation is synthetic and must not be presented as real-world prevalence, model accuracy, or validation evidence.

## 5. Important interpretation limits

- A 0–100 dimension score is a model score, not a percentile.
- A persona match score is a relative similarity score, not a probability.
- A small first/second gap is a descriptive sign that two prototypes are similarly close; it is not a calibrated confidence interval.
- The question set, dimensions, weights, and vectors have not been validated against a representative sample of dogs.
- Owner observations are affected by context, memory, training, age, physical comfort, opportunity to observe, and environment.
- Calmness, independence, selective sociability, or low activity are not inherently negative.
- Do not infer intent, moral understanding, aggression, anxiety, or a clinical condition from this assessment.

## 6. Next validation work

1. Test realistic correlated answer patterns, not only independent uniform random answers.
2. Complete scenario-based calibration for all 12 archetypes.
3. Test missing, unobserved, and not-applicable answers, including Q05 applicability.
4. Test coverage thresholds, zero-magnitude vectors, and insufficient cross-feature counts.
5. Review report language and result presentation, especially how the top match, second match, score gap, and limited coverage are communicated.
6. Conduct a small usability pilot before making stronger product claims.

## 7. Implementation principle

Implement the scoring engine as a pure, deterministic module. Keep question data, dimension mappings, archetype vectors, scoring logic, report copy, and UI separate. Store the scoring version with every completed assessment so historical reports remain stable after future revisions.
