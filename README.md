# Pawprint Personality

A purchase-code-unlocked dog personality assessment for Etsy customers.

Pawprint Personality is being developed as a standalone web experience. Customers purchase the assessment through Etsy, receive a unique access code, redeem it before starting the questionnaire, and then complete the assessment to receive their full personality report.

**Payments happen on Etsy. This website will not process payments.**

## Product flow

1. Customer purchases the digital assessment on Etsy.
2. The seller delivers a unique access code through Etsy's order messaging or digital-delivery workflow.
3. Customer opens the assessment website and enters the access code before answering questions.
4. The server validates the code and creates or restores the assessment record.
5. Customer completes the questionnaire; progress is saved so they can resume later.
6. The completed assessment immediately displays the full personality report. No second payment or second code entry is required.
7. Customer can view, revisit, and download/share a personality card according to the access policy.

The initial release will use manually issued codes. Code generation and fulfilment automation can be added after the core product is stable.

## Current development status

The product specification and editable Page A access-code homepage prototype are in place. The current landing page is an editable HTML implementation using a repository-hosted photographic scene asset; CSS is limited to layout and responsive positioning; secure code validation, assessment persistence, and the production application are not yet connected. The original PetTI project is being reviewed as a reference implementation; its code has not yet been integrated into the production application.

The first release is dog-focused. Cat and rabbit experiences from the upstream project are outside the initial commercial scope unless explicitly added later.

## Planned technology

- Frontend: React, TypeScript, Vite
- Styling: Tailwind CSS
- Backend and database: Supabase (PostgreSQL and server-side functions)
- Hosting: a production plan suitable for commercial use
- Version control and collaboration: GitHub

Technology choices will be revisited during implementation if the audit identifies a simpler or safer fit.

## Repository guide

- `docs/PROJECT_OVERVIEW.md` — product scope, user journey, and release principles
- `docs/ACCESS_CODE_HOMEPAGE_DESIGN.md` — approved HeadTilt Page A design and implementation requirements
- `design/access-code-homepage.html` — responsive static HTML/CSS homepage prototype
- `docs/PROJECT_AUDIT.md` — findings from the original PetTI codebase
- `docs/SCORING_ANALYSIS.md` — current dog assessment dimensions and scoring logic
- `docs/ETSY_WORKFLOW.md` — Etsy purchase, code delivery, and redemption flow
- `docs/SECURITY.md` — access-code and customer-data security requirements
- `docs/DEVELOPMENT_ROADMAP.md` — staged implementation plan
- `NOTICE.md` — upstream attribution and license notes

## Important limitations

The assessment is an entertainment and owner-observation product. It is not a veterinary diagnosis, a validated behavioural assessment, or a substitute for professional training or veterinary advice. Results must be described as an interpretive profile based on the owner's answers.

## License and attribution

The upstream PetTI project is distributed under the MIT License. Its copyright and license notice must be retained in copies or substantial portions of that upstream code. See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).

The license of newly written Pawprint Personality materials and code will be clarified before public distribution. Do not assume every third-party asset or dependency is covered by the upstream MIT license.
