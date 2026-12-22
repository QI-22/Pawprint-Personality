# Original Project Audit

## 1. Source project

- Repository: https://github.com/daizhetang-create/petti
- Main source file: `index.html`
- License: MIT
- Upstream copyright notice: Copyright (c) 2026 TANG DAIZHE (Jay)

The upstream project is a browser-based pet personality experience. It includes cat, dog, and rabbit-related content and a larger single-page interface. Pawprint Personality will initially reuse only the dog assessment concepts that are appropriate for the commercial product.

## 2. Verified findings

The upstream README describes the product as a zero-dependency frontend experience and states that cats and dogs each have 24 scenario questions, six dimensions, and 12 personality types.

A direct inspection of the current upstream `index.html` shows:

- A `DOG_DIMS` object with six dog dimensions.
- A `DOG_QUESTIONS` array containing **12 question objects** in the fetched source snapshot.
- A `DOG_PERSONAS` array documented as 12 archetypes; the source contains 12 dog persona entries.
- A scoring pipeline that accumulates answer weights, normalizes dimension values, and compares the resulting vector with persona vectors using cosine similarity.
- The result includes main and secondary persona matches.

### Documentation/source mismatch

The README's statement that the dog assessment has 24 questions does not match the current `DOG_QUESTIONS` array in `index.html`, which contains 12 questions. This must be resolved before any question-count claims are used in product copy or development estimates.

This audit records the source snapshot inspected during initial setup. Re-check the upstream repository before importing or adapting code, because the upstream branch may change.

## 3. Dog dimensions

| Code | Dimension | Initial interpretation |
|---|---|---|
| SOC | Social openness | Interest and comfort around people and other dogs |
| OBD | Responsiveness | Response to the owner's cues and name |
| NRG | Energy level | Activity and play tendencies |
| GRD | Alertness / guarding | Responses to sounds, visitors, and perceived threats |
| FOOD | Food motivation | Behaviour around treats and food |
| ATC | Attachment / separation | Proximity-seeking and observed responses to being left alone |

These are product labels, not clinical constructs. In particular, the ATC dimension must not be presented as a diagnosis of separation anxiety.

## 4. Initial technical observations

- The upstream implementation is concentrated in a large `index.html` rather than separated into application modules.
- Question content, dimension definitions, persona copy, scoring, and UI are coupled in the same source file.
- The current experience is designed to run locally in the browser and does not provide the server-side purchase-code entitlement required by this product.
- A client-only unlock flag would be bypassable and is not acceptable for paid report protection.
- The upstream project contains species and interface features outside the first Pawprint release scope.

## 5. Reuse strategy

1. Preserve the upstream license and attribution when copying substantial source code.
2. Keep an untouched upstream snapshot or clearly documented source reference.
3. Extract dog question data, dimension definitions, persona data, and scoring into separately testable modules.
4. Review the question count and scoring assumptions before changing the content.
5. Rework the interface around the Etsy-to-code-to-report journey.
6. Implement server-side code validation before treating the result as a paid product.

## 6. Audit items still to complete

- Inspect every dog question and answer weight.
- Confirm all 12 persona vectors and their written descriptions.
- Check whether score normalization produces meaningful separation across dimensions.
- Test edge cases such as all-low, all-high, and mixed answers.
- Review the displayed match percentage: the current mapping clamps the displayed score to a range of 78–99, so it should not be described as a statistical probability or confidence interval.
- Review accessibility, keyboard operation, mobile layouts, and result export.
- Check all fonts, icons, images, and other external assets for their own license terms.
