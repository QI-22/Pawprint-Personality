# Dog Scoring Analysis

## 1. Purpose

This document records the upstream dog assessment model as a starting point for product research. It is not a claim that the model is scientifically validated.

## 2. Six dimensions

| Code | Dimension | What the questionnaire currently tries to observe |
|---|---|---|
| SOC | Social openness | Greeting and interaction tendencies around people and dogs |
| OBD | Responsiveness | Response to name and owner cues |
| NRG | Energy level | Activity, play, and movement tendencies |
| GRD | Alertness / guarding | Reactions to doorbells, visitors, and unfamiliar events |
| FOOD | Food motivation | Attention and behaviour around food and treats |
| ATC | Attachment / separation | Proximity-seeking and observed behaviour when the owner leaves |

The dimensions describe tendencies inferred from owner-reported scenarios. They do not measure a dog's complete temperament or diagnose a behavioural condition.

## 3. Upstream calculation flow

The inspected source uses this broad pipeline:

1. Initialise a raw score of zero for each dimension.
2. For each selected answer, add the answer's signed weights to the relevant dimensions.
3. Normalize each raw dimension score to a 0–100 display value.
4. Compare the normalized dog vector with each persona vector using cosine similarity.
5. Sort personas by similarity and return the closest match and the second-closest match.
6. Convert the leading similarity into a displayed match value, clamped to 78–99.

The inspected normalization code assumes a raw range of approximately -6 to +24 and applies a linear mapping to 0–100 with clamping. The inspected match display maps a similarity range of 0.7–1.0 to 78–99 and clamps the result. These assumptions require testing against the actual questionnaire and all answer combinations.

## 4. Important interpretation limits

- A 0–100 display score is a transformed questionnaire score, not a population percentile.
- A cosine similarity is a geometric similarity between two vectors, not the probability that a persona is correct.
- The displayed 78–99 match value is a presentation mapping, not a calibrated confidence score.
- The current question set and answer weights have not been validated against a representative sample of dogs.
- Owner observations can be affected by context, memory, expectations, training history, age, health, and environment.

## 5. Recommended validation work

Before commercial release:

- Build automated tests for score calculation and normalization.
- Verify that every answer option references valid dimension keys.
- Verify that every persona vector contains all six dimensions.
- Simulate answer patterns and inspect whether scores move in intuitive directions.
- Check for dimensions that are over-weighted or rarely affected.
- Review questions for ambiguity, double-barrelled wording, and assumptions about breed or household.
- Conduct a small usability pilot and gather feedback without presenting it as scientific validation.
- Consider expert review by a qualified canine behaviour professional if the product later makes stronger behavioural claims.

## 6. Refactoring target

Move the scoring engine into a pure, deterministic module with no UI or database dependencies. The same test cases should be runnable in Python during research and in the production TypeScript implementation after the algorithm is frozen.

A scoring version identifier should be stored with each completed assessment so that future algorithm changes do not silently alter historical reports.
