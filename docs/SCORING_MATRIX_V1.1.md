# Pawprint Personality — Scoring Matrix V1.1

**Status:** First implementation baseline  
**Questionnaire:** V1.5  
**Persona vectors:** PERSONALITY_PROFILES_V1.1.md  
**Scoring version identifier:** `v1.1`

## 1. Answer encoding

For raw answer encoding, the four options always map to:

| Answer | Raw code |
|---|---:|
| A | 0 |
| B | 30 |
| C | 70 |
| D | 100 |

For reverse-scored questions Q16–Q20, the dimension score is:

`scored_value = 100 - raw_code`

The reverse-scored set is Q16, Q17, Q18, Q19 and Q20.

Do not use 0 as a missing-value marker. A valid A answer has score 0.

## 2. Response data contract

Store each response with three explicit fields:

| Field | Allowed values | Meaning |
|---|---|---|
| `answer` | A / B / C / D / NA | Selected response |
| `score` | 0 / 30 / 70 / 100 / NULL | Numeric score after the applicable direction is applied |
| `status` | valid / unobserved / not_applicable | Whether the answer contributes to scoring |

Rules:
- `valid`: answer is A–D and score is numeric, including 0.
- `unobserved`: the owner has not observed the situation; score is NULL.
- `not_applicable`: the situation does not apply or the question is not suitable; score is NULL.
- Q05 is not applicable if P04 indicates no relevant instruction training or the owner cannot confirm that the dog has learned a relevant cue.
- Both unobserved and not-applicable are excluded from scoring, but their status remains distinct.
- Never coerce NULL to 0.

## 3. Six dimension scores

Primary question weights are 1.0. Cross-dimension auxiliary weights are 0.25. Each question contributes at most once to any one dimension.

Let \\(v_i\\) be the direction-adjusted score for a question, and \\(w_i\\) its weight in the dimension being calculated.

\\[
Score_d = \frac{\sum_{i \in Valid(d)} w_i v_i}{\sum_{i \in Valid(d)} w_i}
\\]

Only valid observations enter the numerator and denominator.

### Primary question map

| Dimension | Primary questions | Direction |
|---|---|---|
| SOC | Q01, Q02, Q03 | Forward |
| COL | Q04, Q05, Q06, Q19 | Q04–Q06 forward; Q19 reverse |
| ENE | Q07, Q08, Q09 | Forward |
| ALS | Q10, Q11, Q12 | Forward |
| PRO | Q13, Q14, Q15 | Forward |
| ADA | Q16, Q17, Q18, Q20 | Reverse |

### Auxiliary contributions

| Question | Primary dimension | Auxiliary dimension | Auxiliary direction | Weight |
|---|---|---|---|---:|
| Q06 | COL | ENE | Forward | 0.25 |
| Q12 | ALS | ADA | Reverse | 0.25 |
| Q13 | PRO | ALS | Forward | 0.25 |
| Q16 | ADA | ALS | Forward | 0.25 |
| Q20 | ADA | ALS | Forward | 0.25 |
| Q19 | COL | None | — | — |

For example, Q16 uses the reverse-scored value for ADA but the forward raw value for its auxiliary ALS contribution. This is intentional: the same observed response can represent different constructs in different dimensions.

Auxiliary contributions affect a dimension score but do not increase primary-question coverage.

## 4. Cross-question features

Cross-features use **raw answer codes** (A=0, B=30, C=70, D=100), before reverse scoring. This is important: do not use the reverse-scored dimension values when calculating X01–X10.

`X = raw(Qa) - raw(Qb)`

| Feature | Formula | Intended contrast |
|---|---|---|
| X01 | Q01 − Q02 | Familiar-person greeting vs unfamiliar-person openness |
| X02 | Q02 − Q03 | Human social interest vs dog social interest |
| X03 | Q04 − Q05 | Attention to owner vs execution of a learned cue |
| X04 | Q05 − Q06 | Learned instruction response vs exploratory problem-solving |
| X05 | Q18 − Q10 | Observed recovery response vs initial response to a sudden stimulus |
| X06 | Q02 − Q13 | Unfamiliar-person openness vs household-entry boundary response |
| X07 | Q03 − Q15 | General dog social interest vs response when another dog joins an existing interaction |
| X08 | Q16 − Q11 | New-place adjustment response vs caution about an unfamiliar surface or route |
| X09 | Q19 − Q05 | Response to a familiar rule cue vs execution of a learned instruction |
| X10 | Q20 − Q18 | Alone-time response vs recovery after a startling/stressful event |

Each X value ranges from -100 to +100. If either source question is missing or not applicable, that X value is NULL and is excluded from the comparison.

Cross-features are not added again to the six dimension scores. They provide a separate pattern comparison and must not be double-counted as extra primary questions.

## 5. Persona matching

### 5.1 Six-dimension similarity

Let the dog's six-dimension vector be \\(D\\), and a persona's reference vector be \\(T\\). Both are centred around 50:

\\[
D' = D - 50, \qquad T' = T - 50
]

\\[
S_D = 50(1 + Cosine(D', T'))
]

The resulting similarity is on a 0–100 scale. If either vector has zero magnitude, use a neutral similarity of 50 for that comparison and lower the confidence/coverage interpretation. Missing dimensions must not be filled with zero. Compare only dimensions available for the dog and the corresponding persona, and disclose reduced coverage.

### 5.2 Cross-feature similarity

For the set of valid cross-features shared by the dog and a persona:

\\[
S_X = 100 - \frac{\sum |X_i - T_i|}{2n}
\\]

where (n) is the number of valid cross-features. If no cross-features are valid, (S_X) is unavailable.

### 5.3 Combined match

When at least 6 of the 10 cross-features are valid:

\\[
Match = 0.70S_D + 0.30S_X
\\]

When fewer than 6 cross-features are valid, use (S_D) only. Do not renormalize a partial cross-feature score into the 30% share.

The match value is a relative similarity score, not a probability, percentile, or scientifically calibrated confidence score. Persona match values do not need to sum to 100%.

## 6. Coverage and interpretation

Primary coverage is calculated from applicable primary questions only:

\\[
Coverage = \frac{\text{valid applicable primary answers}}{\text{applicable primary questions}} \times 100\%
\\]

- ≥80%: dimension-level interpretation may be shown normally.
- 50–79%: show results with a clear limited-information note.
- <50%: do not show a definitive dimension conclusion.
- Auxiliary contributions never increase primary coverage.
- Q05 marked not applicable is excluded from the applicable-question denominator; it is not scored as low COL.
- A cross-feature is valid only if both component questions are valid.
- At least 6 valid cross-features are required to use the 70/30 combined match.

For each dimension, also show the number of valid primary answers and the denominator used. If a dimension has no valid primary answers, its score is unavailable.

## 7. Ranking and result presentation

- Rank all 12 personas by combined match, or by dimension-only match when the cross-feature threshold is not met.
- Store the top match, second match, their scores, and the score gap.
- The gap is descriptive separation between two model matches, not a confidence interval.
- Do not claim that a small gap means the dog has two personalities.
- If coverage is low, show a limited-information state instead of presenting a strong archetype claim.
- Keep the scoring version with every assessment so later algorithm changes do not silently change historical reports.

## 8. Version notes

V1.1 formalizes:
- Six dimensions: SOC, COL, ENE, ALS, PRO, ADA.
- Twenty scored questions; no separate ENV dimension.
- Explicit NULL and NA handling.
- 0.25 auxiliary cross-dimension contributions.
- Ten cross-features using raw answer codes.
- 70% six-dimension / 30% cross-feature matching when at least six X values are available.
- Static persona vectors documented separately.

This is a first product implementation baseline. It has been tested with constructed scenarios and synthetic random answers, not validated against a representative real-world dog sample.
