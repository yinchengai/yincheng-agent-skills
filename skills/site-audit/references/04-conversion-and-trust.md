# Conversion, Trust and Content Quality Checks

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| audit-scorecard.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Scoring formula, check codes, report template | Verified (package internal) | 2026-12-18 |
| Trust and usability heuristic sources | UX practice | Usability references | not re-read this session | Clarity, credibility, friction, error prevention | Name-level only | 2026-12-18 |
| Conversion and trust fixture | package example | 银橙AI | 2026-12-18 | B2B landing page and checkout audit | Illustrative fixture | 2026-12-18 |

## 1. Five-second clarity test

Show the first viewport for five seconds to someone outside the project, then ask: what does this offer, who is it for, what do you do next? If two of three answers are missing or wrong, the hero fails regardless of visual polish. Record the answers, not just a score. Check that the primary CTA is visible without scrolling on a 375 px phone and that the value proposition does not rely on a video or carousel slide the visitor has to wait for.

## 2. Trust and friction checklist

| Area | Pass condition | Common failure |
|---|---|---|
| Proof | Specific numbers, named logos or reviews with source | "Trusted by thousands" with no evidence |
| Pricing | Prices or starting range visible; billing terms clear | "Contact us" with no clue on cost |
| Contact | Real address, email or form with stated response time | Contact page only has a generic contact form with no company details |
| Policies | Privacy notice, terms, refund or cancellation policy reachable in footer | Dead links or missing policy pages |
| Forms | Minimum fields; labels; clear errors; no unexpected steps | Phone field required without explanation; captcha blocks without fallback |
| Checkout | Total cost, fees, delivery time stated before payment | Shipping or service fee appears only on the final step |
| Content quality | Author or reviewer where relevant; dates on time-sensitive pages | Stale pricing article with no update date |
| Broken links | Zero broken internal links in primary navigation and footer | 404s in footer legal links or outdated blog links |

## 3. Instrumentation readiness

Check that analytics events exist for the primary conversion and key steps (view, click CTA, form start, form submit, error). A conversion page with no event cannot be optimized later. Verify consent gate, event deduplication and test transactions; a QA transaction must be excluded from reports. Do not include personal data in event parameters.

## Worked Example

B2B landing page audit: five-second test on six outsiders yields 2/6 correct on what the product does, 1/6 on who it serves. Hero headline is a slogan, CTA reads "Submit" inside a full form above the fold. Footer links to privacy and terms return 404. Pricing page is a blank "contact sales" form. Fixes: new headline naming the outcome and audience, single CTA "Book a demo" with a 3-field form below the hero, real pricing range with FAQ, restored policy pages, and events for `cta_click` and `form_submit`. Re-test six outsiders: 5/6 identify the product and next step; demo requests rise from 11 to 19 over the following comparable four weeks (traffic unchanged). Report separates the copy/CTA fix from seasonal variation as an assumption.

## Common Misjudgments

1. Calling a page "beautiful" while visitors cannot tell what it sells. Aesthetic judgment is not a substitute for the five-second clarity test.
2. Hiding pricing because "everyone is custom". Even a starting price or a range filters unqualified leads and reduces sales back-and-forth.
3. Requiring a phone number on a first-touch form. Extra fields raise friction; only ask for what sales will use before first contact.
4. Treating a privacy policy link as boilerplate that can 404. Broken legal links undermine trust and can fail store or ad platform reviews.
5. Adding a live chat or pop-up before the main content paints. It interrupts reading and adds performance cost; delay or trigger on exit intent.
6. Optimizing the CTA color while the offer is unclear. Button color tests yield small effects; clarity and proof typically dominate.
7. Not instrumenting the form's error states. If only submissions are tracked, the team cannot see whether users fail validation or abandon at a specific field.
