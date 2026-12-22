# Security and Privacy Requirements

## 1. Security boundary

The browser is an untrusted environment. A paid report must never be protected only by hiding UI elements or setting a JavaScript variable in local storage.

The backend must validate access codes and enforce entitlement before returning protected report content.

## 2. Access-code handling

- Generate codes using a cryptographically secure random generator.
- Store a one-way hash of each code where feasible.
- Compare submitted codes server-side.
- Rate-limit failed attempts by appropriate signals such as IP and code fingerprint.
- Return generic failure messages that do not reveal whether a code exists, is expired, or belongs to another order.
- Never log raw codes.
- Never commit real customer codes or production secrets to Git.
- Provide an administrative revocation path.

## 3. Data minimisation

The first release should collect only what is needed to create and deliver the report, such as a dog name, questionnaire answers, result data, and minimal entitlement metadata.

Avoid collecting owner health, precise location, payment-card details, or other unnecessary personal information.

Define retention and deletion rules before launch. Do not promise a privacy practice until it is implemented and documented.

## 4. Backend and database

- Keep privileged service-role keys server-side only.
- Use row-level security for customer-accessible database records.
- Ensure a customer can access only the report associated with their entitlement.
- Validate all request payloads on the server.
- Use HTTPS in production.
- Separate development, staging, and production credentials.

## 5. Operational controls

- Restrict admin functions to authenticated operators.
- Record code creation, redemption, revocation, and support resets without storing raw codes.
- Back up production data and test restoration.
- Monitor unusual validation failures and abuse.
- Keep dependencies updated and review security advisories.

## 6. Privacy and legal review

Before launch, publish a clear privacy notice and terms appropriate to the markets served. Review Etsy's current seller policies and applicable privacy requirements. This document is an engineering checklist, not legal advice.
