# Analytics Implementation and Data Quality Checks

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Implementation rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Setup steps, QA checks, common implementation errors | Verified (package internal) | 2026-12-18 |
| event-library.md, funnel-math-and-cohorts.md, privacy-and-data-governance.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Event schema, funnel math, privacy governance | Verified (package internal) | 2026-12-18 |
| Implementation fixture | package example | 银橙AI | 2026-12-18 | Signup and purchase event validation | Illustrative fixture | 2026-12-18 |

## 1. Implementation sequence

1. Write event schema (names, triggers, properties, privacy class) and get owner sign-off.
2. Configure data stream, consent mode/banner, retention and IP settings; document data location.
3. Implement via tag manager or SDK; centralize a thin tracking wrapper, not ad hoc calls scattered in UI code.
4. Test in debug view and a QA property; use a test user/device and mark internal traffic.
5. Register conversions/key events, built-in audiences and custom dimensions; limit high-cardinality dimensions.
6. Validate in reports: event count, unique users, property values, funnel order and totals vs source system.
7. Document changes and version the schema; review quarterly.

## 2. Data quality checks

Freshness: latest event arrives within expected latency. Duplicates: same `event_id` not counted twice. Missing IDs: `user_id` absent on logged-in events. Cross-device: login stitching works when user signs in on another device. Bot/internal traffic: excluded or flagged. Time zone: reporting calendar matches business day. Consent: no analytics request before consent where required. Purchase parity: analytics purchase count and amount reconcile with billing/payment processor within a stated tolerance (for example 2-5%, explained by refunds, failed payment or tracking gaps).

## 3. Common implementation errors

Hard-coded event names in multiple places; duplicate initialization on route changes in single-page apps; enhanced-measurement events duplicating custom events; missing currency/value on purchase; wrong decimal handling for amounts; sending PII in page paths or query strings; firing events before consent; testing only on desktop; not filtering internal IPs; changing schema without announcing to dashboard owners.

## Worked Example

QA launch for a signup page: debug view shows `signup_started` once per form view, `signup_completed` once on success, `project_created` once on first project. A refresh after success repeats `signup_completed` because the success URL reload fires the event; fix adds an event_id/server confirmation and removes duplicate. Purchase validation: 120 purchases in analytics vs 118 in payment processor; 2 refunds explain the gap (1.7%), within tolerance. Consent test: analytics request does not fire until banner accepted. Internal traffic filter excludes office IP; report counts drop 14 test events. Data quality checklist passes; residual risk: country field derived from IP may be inaccurate for VPN users, noted.

## Common Misjudgments

1. Firing analytics before consent loads. Data already sent cannot be undone by a later banner click; gate the tag initialization on consent where required.
2. Tracking page views in a single-page app only on full reload. Route changes are missed; trigger page_view on history changes and avoid double counting initial load.
3. Letting enhanced measurement and custom events both fire for the same action. Counts double; audit event names and disable the redundant measurement.
4. Reporting a purchase count without amount and currency. Conversion value becomes meaningless; send value and currency with purchase events.
5. Skipping purchase reconciliation with billing. A 10% gap may indicate failed event fires or test transactions; reconcile monthly.
6. Leaving internal and QA traffic in production reports. Test events distort small funnels; filter internal IPs and test devices.
7. Treating event count as unique users. One user can trigger many events; funnel conversion needs user-level deduplication and identity stitching.
