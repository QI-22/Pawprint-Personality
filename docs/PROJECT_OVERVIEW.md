# Project Overview

## 1. Product definition

Pawprint Personality is a paid, dog-focused personality assessment delivered through a dedicated website. It is sold on Etsy; the website itself does not take payment.

The product turns an owner's observations of their dog's everyday behaviour into an engaging personality profile. The initial commercial experience should feel polished, easy to complete on mobile, and simple to redeem after an Etsy purchase.

## 2. Customer journey

1. Discover and purchase the assessment listing on Etsy.
2. Receive a unique access code from the seller.
3. Visit the assessment website and enter the code before starting the questionnaire.
4. The server validates the code and creates or restores the assessment record.
5. Enter the dog's profile details and complete the questionnaire.
6. Save progress automatically so the customer can leave and resume later.
7. After the final answer, display the full report directly. No additional payment or second code entry is required.
8. View, revisit, and save or download a shareable personality card.

The code is the purchase entitlement, not a post-assessment paywall. Invalid codes must not consume an entitlement or force the customer to repeat an assessment. Validation must be performed server-side.

The approved Page A visual prototype uses the **HeadTilt** wordmark and a warm, tactile envelope/stationery direction. This naming decision is scoped to Page A; it does not by itself rename the repository or all product materials. See [Access-Code Homepage Design](ACCESS_CODE_HOMEPAGE_DESIGN.md) and [HTML prototype](../design/access-code-homepage.html).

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
- Server-side access-code validation before the questionnaire.
- Assessment record restoration and saved progress.
- Full personality report immediately after successful completion.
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

The approved visual direction is a tactile dog-personality archive: a kraft folder / paper-file presentation with a distinctive dog illustration, concise visual trait markers, six-dimension graphics, a secondary archetype card, behaviour cards, and illustrated daily-life suggestions. The report should be image-led rather than a long text document. The exact report-page layout will be specified separately.

The wording must avoid diagnosing separation anxiety, aggression, or other clinical conditions from this questionnaire.

## 6. Product principles

- **Honest interpretation:** distinguish playful personality language from validated behavioural science.
- **Low-friction redemption:** one purchase code should have an understandable and predictable lifecycle.
- **Privacy by design:** collect only the information needed to deliver the report.
- **Reliable delivery:** code validation and report access must be enforced on the server, not only in browser code.
- **Maintainability:** separate question data, scoring logic, report content, and interface components.
- **Versioned results:** store the scoring version with each assessment so future changes do not silently alter historical reports.

## 7. Open decisions

- Whether customers can revisit a report using a private result link.
- Whether the report is generated and stored at submission time or recalculated on demand.
- Exact final layout and responsive behaviour of the multi-page personality archive.
- The wider product-wide brand naming decision beyond the approved HeadTilt Page A wordmark.
