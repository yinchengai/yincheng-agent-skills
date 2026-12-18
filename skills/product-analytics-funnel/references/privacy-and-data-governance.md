# Privacy, Data Minimization and Analytics Governance

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| event-library.md and ga4-implementation.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Event schema and implementation QA | Verified (package internal) | 2026-12-18 |
| GDPR and privacy-by-design principles | regulation and guidance | EU GDPR / supervisory authorities | not re-read this session | Lawful basis, minimization, retention, data subject rights | Name-level only | 2026-12-18 |
| Data governance policy | package policy | 银橙AI | 2026-12-18 | Event allow-list, retention labels, access roles | Verified (package internal) | 2026-12-18 |

## 1. Minimize before you collect

Every event field needs a purpose: measurement, debugging or billing. Do not send names, email addresses, phone numbers, precise location, free-text form contents or health/financial identifiers into analytics events. Use opaque user IDs and keep the mapping in the product database, not in the analytics tool. Hash only where hashing is irreversible and lawful in the jurisdiction; hashed emails can still be personal data. Define an event allow-list and reject unknown parameter names in the tracking plan review.

## 2. Consent, retention and access

Where consent is the legal basis, analytics and marketing tags do not load until consent is recorded; consent state is logged with timestamp and version. Where legitimate interest is used, complete and document the balancing test with counsel. Set retention by data type in the analytics tool: raw event data commonly 14 months (adjustable in GA4), user-level exports shorter, aggregated reports longer. Restrict raw-data access to named analysts; give product managers aggregated dashboards. Do not export user-level data into personal spreadsheets or unapproved tools.

## 3. Implementation and vendor checks

List every third-party tag and where it sends data (region, vendor, sub-processors). Configure IP anonymization or consent mode where required. Do not enable data sharing with advertising products unless the privacy notice and consent cover it. Review data processing agreements, data location and deletion APIs before adding a tool. Document the owner, review date and change log for the tracking plan; any new event requires privacy review when it touches user identifiers or behavior across sites.

## Worked Example

A signup flow currently sends the email address in an event parameter called `user_email` and loads analytics before the cookie banner is answered. Review flags two blockers. Fix: replace the email with an internal user ID, remove the email from the analytics schema, and gate analytics tags behind consent. The data retention is set to 14 months raw events and 6 months for user-level exports; a quarterly access review removes two former contractors from the analytics account. The change log records the event schema version, the privacy reviewer and the date. This is a process example, not legal advice; confirm the lawful basis and notice language with counsel for each market.

## Common Misjudgments

1. Treating hashed email as anonymous. A hash of a known email is trivially re-identifiable; it is pseudonymized personal data, not anonymous.
2. Sending free-text search queries or form fields to analytics. Users type names, addresses and sometimes payment details into free-text boxes; strip or do not collect them.
3. Loading tags before consent and assuming the banner fixes it. Data already sent to the vendor cannot be un-sent by a later click; gate the tag load itself.
4. Keeping raw event exports forever "for history". Retention limits reduce breach impact and storage cost; aggregate what you need for long-term trends.
5. Letting every PM connect personal spreadsheets to the warehouse. Access reviews cannot track copies; use governed dashboards or a controlled export path.
6. Adding a new marketing pixel without checking the privacy notice and vendor list. Each new recipient of personal data needs a lawful basis and disclosure.
7. Confusing a DPA with actual compliance. A signed agreement is necessary but not sufficient; data location, retention settings and access still need configuration and review.
