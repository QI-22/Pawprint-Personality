# Project Overview

## 1. Product definition

Pawprint Personality is a paid, dog-focused personality assessment delivered through a dedicated website. It is sold on Etsy; the website itself does not take payment.

The product turns an owner's observations of their dog's everyday behaviour into an engaging personality profile. The initial commercial experience should feel polished, easy to complete on mobile, and simple to redeem after an Etsy purchase.

## 2. Customer journey

1. Discover and purchase the assessment listing on Etsy.
2. Receive a unique access code from the seller.
3. Visit the Pawprint Personality website.
4. Enter the dog's name and complete the questionnaire.
5. Enter the purchase code when prompted to unlock the paid result.
6. View the full report and save or download a shareable personality card.

The exact point at which the code is entered (before starting or after answering) remains a product decision to validate. The initial implementation should avoid making customers answer the questionnaire twice if they enter an invalid code.

## 3. Current product specification

| Area | Current baseline |
|---|---|
| Questionnaire | V1.5, 20 behavioural questions |
| Profile fields | Dog name, age, sex, basic instruction-training context |
| Dimensions | SOC, COL, ENE, ALS, PRO, ADA |
| Scoring | V1.1, including 0.25 auxiliary weights and 10 cross-features |
| Archetypes | 12 reference profiles |
| Quiet Sentinel | Scheme C is the active prototype |
| Synthetic test | 1,000 samples, fixed seed 20261223 |
| Source of truth | Versioned documents in `docs/` and reproducible script in `scripts/` |

See:
- [Questionnaire V1.5](QUESTIONNAIRE_V1.5.md)
- [Scoring Matrix V1.1](SCORING_MATRIX_V1.1.md)
- [Personality Profiles V1.1](PERSONALITY_PROFILES_V1.1.md)
- [Simulation Test Report](SIMULATION_TEST_REPORT.md)

V1.4 remains in the repository as a historical baseline and is not the active questionnaire.

## 4. Initial release scope

### Included
- Dog-only assessment.
- Responsive, mobile-first questionnaire.
- Clear progress and answer selection.
- Server-side access-code validation.
- Full personality report after successful redemption.
- Six-dimension score display.
- Main and secondary personality archetypes.
- Behavioural interpretation and practical owner-facing suggestions.
- Downloadable or shareable result card.
- Basic operational tools for manually issuing and managing codes.

### Excluded from the first release
- Website checkout or payment processing.
- Customer accounts unless a later requirement demonstrates they are necessary.
- Cat and rabbit assessments.
- Automated Etsy order synchronisation.
- Claims of clinical, veterinary, or scientific diagnostic validity.

## 5. Report content — proposed

The report is expected to contain:
- Dog name and assessment date.
- Main and secondary personality archetypes.
- Six behavioural dimension scores.
- Plain-language interpretation of the observed tendencies.
- Strengths and possible friction points.
- Practical suggestions for daily interaction and enrichment.
- A visually consistent personality card for download or sharing.

The exact visual hierarchy and treatment of match scores, score gaps, dimension bars/radar charts, and secondary archetypes are not yet finalized. This is the next product-design discussion.

The wording must avoid diagnosing separation anxiety, aggression, or other clinical conditions from this questionnaire.

## 6. Product principles

- **Honest interpretation:** distinguish playful personality language from validated behavioural science.
- **Low-friction redemption:** one purchase code should have an understandable and predictable lifecycle.
- **Privacy by design:** collect only the information needed to deliver the report.
- **Reliable delivery:** code validation and report access must be enforced on the server, not only in browser code.
- **Maintainability:** separate question data, scoring logic, report content, and interface components.
- **Versioned results:** store the scoring version with each assessment so future changes do not silently alter historical reports.

## 7. Open decisions

- Whether a code is single-use per assessment attempt or can restore access to an existing result.
- Whether customers can revisit a report using a private result link.
- Whether the report is generated and stored at submission time or recalculated on demand.
- Final visual system for dimension scores, top/secondary matches, score-gap wording, and downloadable card.
- Final brand identity and report-card format.
