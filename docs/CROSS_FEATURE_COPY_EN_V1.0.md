# HeadTilt — Cross-Feature Analysis Copy EN V1.0

**Status:** Fixed English content library for the individual report  
**Scoring reference:** SCORING_MATRIX_V1.1.md  
**Language:** English  
**Purpose:** Match observed cross-feature scores to prewritten interpretations. This library is not a diagnostic tool and does not infer motivation, emotion, aggression, or intent.

---

## 1. Matching rules

Each cross-feature is calculated as:

`X = raw(Qa) - raw(Qb)`

Raw answer codes are A=0, B=30, C=70, D=100. Cross-feature calculations use raw codes before reverse scoring.

- A **positive** score means the first behaviour in the pair received a higher response code than the second.
- A **negative** score means the second behaviour received a higher response code than the first.
- A score near zero means the two responses were relatively similar.
- If either question is missing or not applicable, the feature is unavailable and must not be interpreted.

### Difference bands

Use the absolute value of the score to select the fixed strength label:

| Absolute score | Label | Interpretation |
|---|---|---|
| 0–20 | Similar responses | Little difference between the paired responses |
| 21–50 | Some difference | A noticeable but moderate difference |
| 51–100 | Clear difference | A pronounced contrast between the paired responses |

Do not describe a score as good, bad, healthy, unhealthy, confident, fearful, dominant, or aggressive. A larger difference means the two measured responses are less alike; it does not mean the dog has a problem.

### Report selection

1. Keep only valid X values.
2. Rank them by absolute score, highest first.
3. Select up to three features with the largest absolute differences.
4. For each selected feature, retrieve the matching direction copy and strength sentence below.
5. If fewer than two features are valid, show the available feature(s) with a limited-information note. If none are valid, omit the analysis and show the no-data message.
6. Do not infer an interpretation for unobserved features or replace NULL with zero.

---

## 2. Fixed strength copy

Select one sentence by absolute score band and append it to the direction-specific interpretation.

- **Similar responses (0–20):** "The two responses were broadly similar in the situations covered by these questions."
- **Some difference (21–50):** "The responses showed a noticeable difference across these two situations."
- **Clear difference (51–100):** "The responses showed a pronounced contrast across these two situations."

---

## 3. Feature definitions and fixed direction copy

### X01 — Familiar people and unfamiliar people
**Formula:** Q01 − Q02  
**Contrast:** Greeting response to familiar people vs openness towards unfamiliar people.

- **Positive:** "Your dog showed a stronger response to familiar people than to unfamiliar people. Familiar relationships may bring out a more immediate social response, while meeting someone new may call for more time or context."
- **Negative:** "Your dog showed a stronger response to unfamiliar people than to familiar people. Their social response may be especially noticeable when meeting someone new, rather than being limited to familiar relationships."

### X02 — Interest in people and interest in dogs
**Formula:** Q02 − Q03  
**Contrast:** Social interest in people vs social interest in other dogs.

- **Positive:** "Your dog showed a stronger social response towards people than towards other dogs. They may find human interaction more engaging, or simply prefer a different pace when meeting dogs."
- **Negative:** "Your dog showed a stronger social response towards other dogs than towards people. Interaction with canine companions may be especially engaging, while human greetings may be more selective or understated."

### X03 — Checking in with their person and following a learned cue
**Formula:** Q04 − Q05  
**Contrast:** Attention to the owner vs execution of a learned instruction.

- **Positive:** "Your dog showed a stronger response in checking in with you than in carrying out the familiar cue described in the question. Staying connected with their person may be more evident than formal cue-following in that setting."
- **Negative:** "Your dog showed a stronger response to the familiar learned cue than to checking in with you in the situation covered. They may respond readily to clear, familiar guidance, even when spontaneous check-ins are less noticeable."

### X04 — Following a learned cue and exploring a problem
**Formula:** Q05 − Q06  
**Contrast:** Response to a learned instruction vs exploratory problem-solving.

- **Positive:** "Your dog showed a stronger response to a familiar learned cue than to the exploratory problem-solving situation. Clear, known guidance may be an easier route into an activity than working out an unfamiliar challenge."
- **Negative:** "Your dog showed a stronger response in the exploratory problem-solving situation than to the familiar learned cue. They may be particularly engaged by opportunities to investigate and work things out independently."

### X05 — Recovery after a startling event and initial response to sudden stimulation
**Formula:** Q18 − Q10  
**Contrast:** Recovery response after a startling event vs initial response to a sudden stimulus.

- **Positive:** "Your dog's response suggested a stronger recovery-related pattern than an initial reaction to sudden stimulation. The way they settle after an unexpected event may be more distinctive than their first response to it."
- **Negative:** "Your dog's response to sudden stimulation was stronger than the recovery-related response captured by the paired question. Their first reaction to an unexpected event may be more noticeable than the way they settle afterwards."
- **Caution:** "This comparison describes two reported responses; it does not establish anxiety, trauma, or a clinical sensitivity."

### X06 — Openness to unfamiliar people and response at the household entrance
**Formula:** Q02 − Q13  
**Contrast:** Openness towards unfamiliar people vs boundary-related response at the household entrance.

- **Positive:** "Your dog showed greater openness towards unfamiliar people than response intensity around the household entrance. Their reaction to visitors may depend on the setting, rather than reflecting one consistent response to all unfamiliar people."
- **Negative:** "Your dog showed a stronger response around the household entrance than openness towards unfamiliar people. The home-entry context may bring out a more noticeable boundary-related response than meeting unfamiliar people elsewhere."
- **Caution:** "An entrance-related response alone does not establish guarding intent, dominance, or aggression."

### X07 — General interest in dogs and response when another dog joins an interaction
**Formula:** Q03 − Q15  
**Contrast:** General social interest in other dogs vs response when another dog joins an existing interaction.

- **Positive:** "Your dog showed greater general interest in other dogs than response intensity when another dog joined an ongoing interaction. They may enjoy canine company while responding differently when an interaction is already underway."
- **Negative:** "Your dog showed a stronger response when another dog joined an ongoing interaction than in the general dog-social situation. The change in context may matter more than their overall interest in other dogs."
- **Caution:** "This contrast describes the situations in the questionnaire and should not be treated as proof of possessiveness or resource guarding."

### X08 — Adjustment to a new place and caution around unfamiliar surfaces or routes
**Formula:** Q16 − Q11  
**Contrast:** Adjustment response in a new place vs caution around an unfamiliar surface or route.

- **Positive:** "Your dog showed a stronger adjustment response in a new place than caution around an unfamiliar surface or route. A change of location may be easier for them than a specific unfamiliar physical feature."
- **Negative:** "Your dog showed more caution around an unfamiliar surface or route than difficulty adjusting to a new place. The physical details of a route may matter more than the novelty of the location itself."
- **Caution:** "This comparison does not establish a sensory or medical condition."

### X09 — Response to a familiar rule cue and execution of a learned instruction
**Formula:** Q19 − Q05  
**Contrast:** Response to a familiar rule cue vs execution of a learned instruction.

- **Positive:** "Your dog showed a stronger response to the familiar rule-related cue than to the learned instruction. They may respond more clearly when a familiar boundary or expectation is involved."
- **Negative:** "Your dog showed a stronger response to the learned instruction than to the familiar rule-related cue. Clear task cues may be more reliable for them than reminders involving a boundary or expectation."
- **Caution:** "This is a comparison between two questionnaire situations, not a measure of obedience or character."

### X10 — Alone-time response and recovery after a startling event
**Formula:** Q20 − Q18  
**Contrast:** Response to being alone vs recovery after a startling or stressful event.

- **Positive:** "Your dog showed a stronger response in the alone-time situation than in the recovery situation. Being apart from their person may be a more noticeable part of their reported behaviour pattern than settling after a startling event."
- **Negative:** "Your dog showed a stronger recovery-related response after a startling event than response in the alone-time situation. Their response after an unexpected event may be more noticeable than their reported response to being alone."
- **Caution:** "This comparison does not diagnose separation anxiety or any other behavioural or medical condition."

---

## 4. Fixed report labels and fallback copy

**Section title:** Cross-Feature Analysis

**Section introduction:** "Some behaviours can look different depending on the situation. These comparisons highlight the clearest differences in your dog's answers."

**Coverage label:** "{valid_count} of 10 comparisons available"

**Limited-information note (1 valid feature):** "Only one comparison could be assessed from the answers provided. Treat this as a small observation rather than a broad pattern."

**No-data message (0 valid features):** "There isn't enough observed information to compare behaviour across situations yet. You can still explore the personality overview above."

**No pronounced contrast message (all valid absolute scores ≤20):** "The available paired responses were broadly similar. No pronounced contrast stood out across these comparisons."

**Interpretation note:** "These comparisons describe differences between questionnaire responses. They are intended as everyday observations, not diagnoses or fixed predictions of behaviour."

---

## 5. Implementation constraints

- Keep all report-facing copy in English.
- Do not generate new prose from the dog's name, archetype, or scores.
- Use the feature's fixed direction copy and the fixed strength sentence only.
- The score determines which existing copy is selected; it does not alter the wording.
- Show no more than three feature interpretations in the report to keep the page readable.
- If multiple selected features share overlapping question pairs, show them as separate comparisons only when each adds a distinct observation.
- Preserve the exact X01–X10 formulas and meanings from SCORING_MATRIX_V1.1.md.
- This library is a product-content baseline and should be reviewed against real user feedback before being treated as validated behavioural guidance.
