# Form Design and Friction Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Form design rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Field selection, required strategy, errors, trust cues | Verified (package internal) | 2026-12-18 |
| experiments.md and sample-size-and-stopping.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Page hypotheses, sample and stopping | Verified (package internal) | 2026-12-18 |
| Form flow fixture | package example | 银橙AI | 2026-12-18 | Demo booking form field-by-field | Illustrative fixture | 2026-12-18 |

## 1. Field count and necessity

Every field must earn its place by answering: who uses the data, for what action, and what happens if it is missing? Start with the minimum needed to complete the first action. Common sequence: email for self-serve signup; work email, company size and goal for B2B demo; no phone unless sales calls within one business day. Move qualification questions after the user commits to a slot or starts a trial. Each optional field costs completion; measure field-level drop-off, not only final submit rate.

## 2. Required, optional and error handling

Mark optional fields, not required ones if most are required; keep labels visible above the input, never placeholder-only. Validate on blur and on submit, with specific messages ("Use your work email, e.g. name@company.com") next to the field and an error summary at the top linked to each field. Never clear the form on error. For multi-step forms, show step count, allow back without losing data, and do not ask for the same information twice. Inline validation must not reject valid international phone formats or accented characters.

## 3. Trust and friction at the point of submission

State what happens after submit and when ("We reply within one business day"). Show privacy note and link near the submit button. Remove unnecessary phone, company size or industry fields from first touch. If a CAPTCHA is used, provide an accessible alternative and do not make it the only fraud control; rate limits and server-side checks are less intrusive. Disable double-submit while keeping the button label explicit ("Sending...") and show a clear success state.

## Worked Example

B2B demo form before: 9 fields, 6 required, including phone, company size, industry, budget, timeline; submit rate 1.8%, field drop-off highest at phone (34% abandon). After: work email, company name, one goal selector; 3 fields, 2 required; phone and timeline moved into post-booking qualification call or optional step; privacy line added above button; error summary and 48 px focus outline added. New submit rate 3.4% (test period, same traffic mix). Lead quality held: sales reported no drop in qualified conversations over the next 30 days, though the sample was too short to prove it; the card marks lead quality as a guardrail to continue monitoring.

## Common Misjudgments

1. Asking for phone and budget on the first touch. High-intent buyers abandon rather than surrender a phone number before seeing value; ask after commitment or during a live conversation.
2. Using placeholders as labels. Placeholders disappear on focus and make errors harder to fix; keep persistent labels.
3. Marking every field optional to look friendly. If a field is truly needed for the action, mark it required and explain why; optional-but-ignored fields waste both sides' time.
4. Clearing inputs when validation fails. Users must retype everything, which increases abandonment more than the original error.
5. Blaming CAPTCHA for all bot traffic. Malformed or hidden fields, timing analysis and server-side rate limits are often more effective and invisible to real users.
6. Measuring submit rate without lead quality. A form can double submissions by removing qualification while sales gets unusable leads; pair conversion with a downstream quality guardrail.
7. Hiding the submit button until every field is valid. Users rarely know what is wrong; keep the button active and explain errors on attempt.
