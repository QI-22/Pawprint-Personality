# Etsy Purchase and Access-Code Workflow

## 1. Commercial boundary

Etsy is the sales and payment channel. The assessment website is the code-redemption, questionnaire, and report-delivery channel.

**Do not add a checkout, card form, payment processor, or paid subscription flow to the assessment website in the initial release.**

## 2. Initial manual fulfilment

1. A customer purchases the dog personality assessment listing on Etsy.
2. The seller confirms the order is eligible for fulfilment.
3. The seller creates or selects a unique access code in the admin workflow.
4. The seller sends the code and website instructions through Etsy's permitted order-delivery or messaging workflow.
5. The customer visits the website and enters the code on the first page, before answering any questions.
6. The backend validates the code and creates or restores the assessment record.
7. The customer completes the questionnaire. Their progress is saved and can be resumed.
8. On completion, the website immediately displays the full personality report. No additional payment or second code entry is required.
9. The customer can revisit or download/share the report according to the chosen secure access policy.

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

## 4. Redemption and recovery behaviour

The first release should follow these rules:

- A valid, unused code grants one assessment entitlement and creates one assessment record.
- A code already redeemed by the same customer restores the existing assessment or report; it must not silently create a second assessment or consume another entitlement.
- Invalid codes show a clear, non-destructive error and do not create an entitlement.
- Progress is saved so a customer can resume after closing or refreshing the browser.
- Once the assessment is complete, the full report is shown immediately without another payment or code prompt.
- Support staff need a controlled way to review or reset a code if a genuine fulfilment problem occurs.

The exact secure mechanism for recognising the returning customer (for example, a private recovery link or another non-guessable token) must be designed before implementation. Do not expose assessment records through predictable IDs.

## 5. Customer support

Prepare short instructions for:

- Where to enter the code (on the first page, before starting the assessment).
- What to do if the code is reported as invalid.
- What to do if the code has already been redeemed.
- How to resume an unfinished assessment.
- How to reopen or download an existing report.
- How to contact the seller through Etsy if the order or code needs review.

Do not ask customers to send payment-card details or sensitive personal information to the assessment website.
