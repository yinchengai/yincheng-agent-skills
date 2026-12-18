# Event Library and Naming Conventions

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Event library rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Event naming, four-stage core events, properties, taboos | Verified (package internal) | 2026-12-18 |
| funnel-math-and-cohorts.md, ga4-implementation.md, privacy-and-data-governance.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Funnel math, implementation, privacy | Verified (package internal) | 2026-12-18 |
| Event schema fixture | package example | 银橙AI | 2026-12-18 | Signup-to-paid event set | Illustrative fixture | 2026-12-18 |

## 1. Naming rules

Use `object_action` in lower snake_case, past tense for completed events (`project_created`), present for UI impressions if needed (`pricing_viewed`). Keep names stable once shipped; version breaking renames explicitly. No spaces, no camelCase, no vague verbs (`clicked`, `submitted`) without object. Event names describe what the user did, not internal implementation (`button_2_clicked` is forbidden). Properties use snake_case and units in the name (`amount_usd`, `duration_ms`).

## 2. Four-stage core events

| Stage | Core events | Key properties |
|---|---|---|
| Acquisition | `page_viewed`, `signup_started`, `signup_completed` | source, medium, campaign, landing_page, referrer |
| Activation | `project_created`, `first_value_action_completed` | project_id, elapsed_since_signup_seconds, template_used |
| Retention | `session_started`, `core_action_completed` | cohort_week, days_since_signup, device_type |
| Revenue | `checkout_started`, `purchase_completed`, `refund_completed` | plan_id, billing_interval, amount, currency, seats |

Add events only when a decision or metric needs them. Every event in the schema must have owner, purpose, trigger, properties, allowed values and privacy classification; an event without a consumer is noise and costs maintenance.

## 3. Properties and taboos

Standardize global properties: `user_id` (opaque internal ID), `anonymous_id`, `session_id`, `timestamp`, `app_version`, `platform`, `country` (from coarse IP or profile, not precise location). Never send emails, names, phone numbers, free-text form contents, payment card data, health data or exact addresses. Do not put high-cardinality IDs with no analytical use into event properties. Keep event volume bounded; debounce scroll and hover events.

## Worked Example

A B2B signup flow schema: `page_viewed` (page_path, source, medium, campaign), `signup_started` (method), `signup_completed` (method, user_id, elapsed_ms), `project_created` (project_id, template_used), `first_value_action_completed` (action_type, elapsed_since_signup_seconds), `checkout_started` (plan_id, billing_interval, seats), `purchase_completed` (plan_id, billing_interval, amount, currency, seats, coupon_id). Test: a QA signup fires `signup_started` once, `signup_completed` once, `project_created` once; a page refresh does not duplicate `signup_completed` because dedup key is `user_id + event + date`. Schema review removes a proposed `user_email` property and replaces it with internal `user_id`.

## Common Misjudgments

1. Using generic event names like `click` or `submit`. You cannot tell what was clicked, and funnels mix unrelated actions; name the object and action.
2. Changing event names after launch without versioning. Dashboards and historical funnels break; keep old events or dual-emit with a migration window.
3. Tracking every click because it is easy. Volume and schema drift explode; track only events with a named consumer and decision.
4. Putting email or free-text content into properties. That creates privacy risk and contaminates analytics storage; use opaque IDs and non-sensitive categories.
5. Mixing snake_case and camelCase across teams. Queries and dashboards become inconsistent; enforce one naming convention in schema review.
6. Forgetting deduplication for critical events. Page refresh or retry can double-count purchases; define event_id or dedup key.
7. Defining a metric without naming the exact event that produces it. Metric definitions drift from implementation; link each metric to events and properties in the schema.
