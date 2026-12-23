# Development Roadmap

## Phase 0 — Repository and source audit

- [x] Create the private Pawprint Personality repository.
- [x] Confirm repository write access.
- [x] Record the product scope and Etsy-first payment boundary.
- [x] Inspect upstream README and MIT license.
- [x] Inspect dog dimensions, question array, persona array, and scoring functions.
- [ ] Preserve an untouched copy of the upstream source in a clearly labelled legacy area.

## Phase 1 — Product and algorithm specification

- [x] Confirm the current 20-question dog questionnaire baseline (V1.5).
- [x] Define six dimensions: SOC, COL, ENE, ALS, PRO, ADA.
- [x] Define answer encoding, reverse-scored items, NULL/NA handling, and Q05 applicability.
- [x] Define primary and auxiliary question weights.
- [x] Define ten cross-question features and the 70/30 matching rule.
- [x] Review all 12 archetype descriptions and reference vectors.
- [x] Adopt Quiet Sentinel Scheme C as the active V1.1 prototype while retaining the original vector as history.
- [x] Run a reproducible 1,000-sample synthetic simulation with a fixed seed.
- [ ] Complete realistic correlated-scenario testing across all 12 archetypes.
- [ ] Complete missing-answer, applicability, and coverage-threshold tests.
- [ ] Approve customer-facing interpretation and result presentation.
- [ ] Define the code redemption and report revisit policy.

**Current specification files:** `docs/QUESTIONNAIRE_V1.5.md`, `docs/SCORING_MATRIX_V1.1.md`, `docs/PERSONALITY_PROFILES_V1.1.md`, `docs/SIMULATION_TEST_REPORT.md`.

## Phase 2 — Result experience and technical foundation

- [ ] Define the report information hierarchy and visual presentation.
- [ ] Decide how to show the primary and secondary archetypes and their score gap.
- [ ] Decide how to visualize six dimensions and how to handle unavailable/low-coverage dimensions.
- [ ] Design the shareable personality card.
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
