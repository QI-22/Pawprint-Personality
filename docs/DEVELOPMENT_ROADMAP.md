# Development Roadmap

## Phase 0 — Repository and source audit

- [x] Create the private Pawprint Personality repository.
- [x] Confirm repository write access.
- [x] Record the product scope and Etsy-first payment boundary.
- [x] Inspect upstream README and MIT license.
- [x] Inspect dog dimensions, question array, persona array, and scoring functions.
- [ ] Preserve an untouched copy of the upstream source in a clearly labelled legacy area.
- [ ] Complete question-by-question and persona-by-persona review.

## Phase 1 — Product and algorithm specification

- [ ] Confirm the final number of dog questions.
- [ ] Review every question and answer weight.
- [ ] Review all 12 persona definitions and vectors.
- [ ] Define score normalization and report interpretation.
- [ ] Define the code redemption and report revisit policy.
- [ ] Define the first-release report contents and card format.
- [ ] Approve a versioned scoring specification.

## Phase 2 — Technical foundation

- [ ] Create the React + TypeScript + Vite frontend.
- [ ] Add the styling system and responsive design tokens.
- [ ] Set up Supabase project, schema, and row-level security.
- [ ] Implement server-side access-code validation.
- [ ] Add environment-variable and secret-management documentation.
- [ ] Add unit and integration test foundations.

## Phase 3 — Assessment experience

- [ ] Build the dog introduction and name entry.
- [ ] Build the questionnaire and progress state.
- [ ] Add validation and safe answer persistence.
- [ ] Implement the versioned scoring engine.
- [ ] Build the full personality report.
- [ ] Build downloadable/shareable personality card.
- [ ] Test mobile, desktop, keyboard, and screen-reader basics.

## Phase 4 — Seller operations and fulfilment

- [ ] Build a restricted admin workflow for creating and revoking codes.
- [ ] Link codes to internal order references.
- [ ] Document manual Etsy fulfilment steps.
- [ ] Add support and recovery procedures.
- [ ] Test invalid, expired, redeemed, revoked, and recoverable code states.

## Phase 5 — Pre-launch

- [ ] Run end-to-end tests from purchase simulation to report download.
- [ ] Review privacy notice, terms, and product disclaimers.
- [ ] Review all assets and third-party licenses.
- [ ] Configure commercial hosting and production secrets.
- [ ] Test backups, monitoring, and rollback.
- [ ] Pilot with a small group before listing launch.

## Delivery principle

Work in small, reviewable commits. Keep the scoring engine independently testable. Do not start payment integration: Etsy remains the payment platform.
