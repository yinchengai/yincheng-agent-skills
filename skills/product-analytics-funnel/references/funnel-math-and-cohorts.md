# Funnel Math, Cohorts and Identity

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| event-library.md and ga4-implementation.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Event naming, four-stage events, implementation QA | Verified (package internal) | 2026-12-18 |
| Cohort and funnel analysis practice | analytics methods | Product analytics references | not re-read this session | Step conversion, cohort windows, identity stitching | Name-level only | 2026-12-18 |
| Funnel arithmetic fixture | computed example | 银橙AI | 2026-12-18 | Signup to paid cohort with step drop-off | Illustrative fixture | 2026-12-18 |

## 1. Funnel mechanics

A funnel defines the entry cohort, the ordered steps, the conversion window and the identity key. Report `step conversion = users reaching step N / users reaching step N-1` and `overall conversion = users reaching final step / entry cohort`. State whether the funnel is open (users may enter at any step) or closed (must start at step 1). Most product funnels should be closed and strict-ordered; a user who triggers step 3 before step 2 because of an alternate path either needs a separate funnel or an explicit "any-order" setting.

## 2. Cohorts and windows

Group users by the week or month of their first qualifying event, then measure each cohort over the same relative window (day 1, day 7, day 30). Comparing a 3-day-old cohort with a 30-day-old cohort at the same absolute date understates the new cohort. Activation rate uses a fixed window from signup (commonly 7 days); retention uses the product's natural cycle (daily for messaging, weekly for collaboration, monthly for finance tools). Do not change the window mid-quarter without restating prior numbers.

## 3. Identity stitching and attribution

Anonymous visitor IDs merge into a user ID at signup or login. Define the merge rule: first-touch anonymous activity before signup counts toward acquisition source only if the identifier is linked before the attribution window closes. Stitch across devices through login, not through shared IP or probabilistic matching. When reporting acquisition, separate first-touch and last-touch; they answer different questions and should not be blended into one channel credit. Exclude internal users, test accounts and known bots from all cohorts.

## Worked Example

Cohort of 1,200 users who signed up in week 1. Step counts within 14 days: 1,200 signed up; 840 created a project (70.0% step conversion); 420 invited a teammate (50.0% of project creators); 168 upgraded to paid (40.0% of inviters; 14.0% overall). Day-30 retention on this cohort: 336 active at day 30 (28.0% of signups; 40.0% of project creators). A second cohort from week 4 has only 21 days of observation at the reporting date, so its day-30 retention is blank rather than computed on 21 days. The largest absolute drop is project creation to invite (420 users), so the product review focuses there before the paid step.

## Common Misjudgments

1. Reporting overall conversion as the product of step ratios computed on different cohorts. Align the entry cohort and window; otherwise the funnel mixes periods and users.
2. Comparing a new cohort's 30-day retention with an old cohort's at the same calendar date. Use relative days since entry.
3. Letting anonymous events merge by IP address. Shared offices and carriers link unrelated users; use deterministic login stitching or leave anonymous sessions separate.
4. Changing the activation definition after the quarter starts. Restate prior numbers or keep the old definition as a secondary metric so trends stay comparable.
5. Treating step drop-off as equal to opportunity. A 50% drop at a step matters only in absolute user volume and recoverable value; rank by users times downstream value.
6. Counting a paid upgrade triggered before the funnel entry as funnel conversion. Use a closed funnel with event timestamps; out-of-order events need an explicit rule.
7. Ignoring event latency. A 14-day window with 48-hour processing delay undercounts late conversions; either wait for the latency or mark the latest days as incomplete.
