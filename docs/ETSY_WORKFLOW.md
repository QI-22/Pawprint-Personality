# Etsy Purchase and Access-Code Workflow

## 1. Commercial boundary

Etsy is the sales and payment channel. Pawprint Personality is the assessment and report-delivery channel.

**Do not add a checkout, card form, payment processor, or paid subscription flow to the assessment website in the initial release.**

## 2. Initial manual fulfilment

1. A customer purchases the Pawprint Personality listing on Etsy.
2. The seller confirms the order is eligible for fulfilment.
3. The seller creates or selects a unique access code in the admin workflow.
4. The seller sends the code and website instructions through Etsy's permitted order-delivery or messaging workflow.
5. The customer completes the assessment and submits the code.
6. The backend validates the code and grants the defined entitlement.
7. The customer receives the full report and a way to revisit or download it, according to the chosen access policy.

Manual fulfilment is intentional for the first release. It reduces integration complexity while order volume and customer behaviour are still unknown.

## 3. Code requirements

Each code should be:

- Unique and generated with a cryptographically secure random source.
- Difficult to guess; avoid sequential IDs and customer-identifying text.
- Stored as a secure hash where practical, rather than reusable plaintext.
- Associated with an order reference or internal fulfilment record, without exposing private Etsy order data to the browser.
- Revocable and auditable.
- Subject to a clear redemption policy.

Do not put access codes in public URLs, analytics events, frontend source code, or logs.

## 4. Redemption policy decisions

Before implementation, decide:

- Is a code redeemable once, or can the same customer reopen the same report?
- Does a code unlock one dog assessment or multiple dogs?
- Can support staff reset a code after a customer loses access?
- Does an unused code expire?
- What happens if a customer submits the code but closes the browser before the report is saved?

Recommended starting point: one code grants one assessment entitlement; after successful redemption, it is linked to one saved result that the customer can revisit through a secure, non-guessable access mechanism. This is a proposed policy and should be confirmed before implementation.

## 5. Customer support

Prepare short instructions for:

- Where to enter the code.
- What to do if the code is reported as invalid.
- What to do if the code has already been redeemed.
- How to reopen or download an existing report.
- How to contact the seller through Etsy if the order or code needs review.

Do not ask customers to send payment-card details or sensitive personal information to the assessment website.
