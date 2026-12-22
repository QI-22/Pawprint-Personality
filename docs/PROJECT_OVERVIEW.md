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

The exact point at which the code is entered (before starting or after answering) is a product decision to validate. The initial implementation should avoid making customers answer the questionnaire twice if they enter an invalid code.

## 3. Initial release scope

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

## 4. Report content

The report is expected to contain:

- Dog name and assessment date.
- Main and secondary personality archetypes.
- Six behavioural dimension scores.
- Plain-language interpretation of the observed tendencies.
- Strengths and possible friction points.
- Practical suggestions for daily interaction and enrichment.
- A visually consistent personality card for download or sharing.

The wording must avoid diagnosing separation anxiety, aggression, or other clinical conditions from this questionnaire.

## 5. Product principles

- **Honest interpretation:** clearly distinguish playful personality language from validated behavioural science.
- **Low-friction redemption:** one purchase code should have an understandable and predictable lifecycle.
- **Privacy by design:** collect only the information needed to deliver the report.
- **Reliable delivery:** code validation and report access must be enforced on the server, not only in browser code.
- **Maintainability:** separate question data, scoring logic, report content, and interface components.

## 6. Open decisions

- Whether a code is single-use per assessment attempt or can restore access to an existing result.
- Whether customers can revisit a report using a private result link.
- Whether the report is generated and stored at submission time or recalculated on demand.
- Final question count and wording after algorithm review.
- Final brand identity, visual system, and report-card format.
