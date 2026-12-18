# Reference 02 · Commercial Boundaries and Three-Party Rights

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's rights rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Three rights layers, tier table, screening separation, scenario duties, watermark facts | Verified (package internal) | 2026-12-18 |
| Vendor subscription terms | as captured 2026-10 | vendor | 2026-10 | Tier commercial rights and download limits | Time-stamped; official page prevails | 2026-10 |
| scripts/verify_delivery.py | selftest 9 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 9 pass) | 2026-12-18 |

## 1 What to look at

"Is this song usable" is not one question but three stacked questions. Answer them as one and something will be wrong.

| Layer | Question | Who decides |
|---|---|---|
| Generator licence layer | Does the generation tool grant me commercial use of this recording | The tool's subscription terms |
| Distribution platform layer | Does the platform allow AI-generated content and require labelling | Platform publishing rules and review |
| Content legality layer | Do lyrics, melody or voice infringe anyone's rights | Law and case-by-case judgement, not the skill |

All three layers must pass for confident commercial use. Passing only the first and announcing "commercial use is fine" is the most common error.

## 2 Step 1: confirm the subscription tier first

The following reflects the 2026-10 check; **the current official page prevails and terms can change at any time.**

| Tier | Commercial right | Download | Other limits |
|---|---|---|---|
| Free | No commercial right | Download unavailable | Audition only; not for any commercial purpose |
| Paid basic | Commercial right | Monthly download quota | Credits reset monthly, no rollover |
| Paid higher | Commercial right, fuller editing and stems | Higher quota | Same reset rule; wider features |

Rule: **as long as the account is on the free tier, every commercial discussion stops** — upgrade first, then talk about the rest. This is a hard conclusion, not a suggestion.

## 3 Step 2: separate "has commercial right" from "passes screening"

| Statement | True? | Reason |
|---|---|---|
| I paid, so I have commercial right | True | The paid tier's terms grant commercial use |
| I paid, so the platform will certainly allow it | False | The distribution platform runs its own AI-content screening |
| The platform allowed it, so no rights risk | False | Platform review is not a rights determination |
| Nobody complained, so it is fine | False | Non-enforcement is not a licence |

Screening reads statistical features of the file, not musical quality. A well-written and a poor take have no advantage over each other in screening. **Screening outcomes cannot be predicted; no pass promise is given** — only the pre-check list.

## 4 Step 3: additional duties by scenario

| Use | Extra concern | Handling |
|---|---|---|
| Short-video commerce | Platform may require AI-content labelling | Tick the label option on the publishing page; never omit it |
| Client delivery | Client will ask where the rights come from | Attach subscription proof and clause screenshot; state scope and limits |
| Personal music-platform release | Distributor may require an AI-participation declaration | Fill the form truthfully; never hide it |
| In-game use | Needs long-term, multi-platform, modifiable use | Check whether sublicensing and embedding are allowed; get written confirmation if needed |
| Paid ad traffic | Stricter platform review | Allow review time; keep a replacement version ready |

## 5 Step 4: the fixed four-step verification

1. Capture the current subscription page and clause page; record the date.
2. Walk the three-layer table and state per layer: pass, fail, or to confirm.
3. For open items, write what information is missing and whom to ask.
4. Deliver the three layer conclusions side by side, never as one sentence.

## 6 Step 5: know the watermark situation

The platform has announced extending invisible watermarking to generated output. Practical effect: **the watermark cannot be removed by the user and does not affect local playback or editing**, but platform-side systems may identify the source. Therefore:

| Misconception | Fact |
|---|---|
| Removing the watermark avoids detection | It is not a file-header tag; transcoding and editing usually do not remove it |
| A watermark makes the track unusable | The paid-tier commercial right is independent of the watermark |
| A watermark proves infringement | It only indicates source; infringement is another layer's question |

## 7 Conclusions this skill does not give

| Question | Why not | What can be given |
|---|---|---|
| Is this infringement | Legal determination, case-specific | The categories of rights possibly involved and where to check |
| Will the platform approve it | Review rules not public, decided per case | Pre-check list and common rejection reasons |
| Will the terms change later | Unpredictable | Check date and "official page prevails" |
| How much compensation | Legal and valuation territory | Advise consulting a qualified professional |

Saying "cannot give" is not passing the buck; it is what makes the conclusions that can be given trustworthy.

## Worked Example

Client asks: "Can this track go into our Douyin paid ad?"

| Layer | Finding | Conclusion |
|---|---|---|
| Generator licence | Pro tier active since 2026-11-02; receipt and clause screenshot stored | Pass (commercial use within terms, as captured 2026-10) |
| Platform | Douyin may require AI-content labelling for ad creatives | To confirm on the publishing page; label if offered |
| Content legality | All lyrics and melody from own prompts; no third-party samples or voice cloning | Nothing identified; this is not a legal clearance |

Delivered wording: "Generator licence permits commercial use per terms captured on 2026-12-18; platform labelling duty remains with the publisher; content layered checked on facts only, not a legal opinion." The open item (platform label requirement) is listed separately rather than folded into the conclusion.

## Common Misjudgments

1. Merging the three layers into one sentence: the platform's approval gets read as a rights clearance. State each layer separately.
2. Assuming the free tier allows "small commercial projects": the free tier grants no commercial right at all. Upgrade first.
3. Promising the platform screening will pass because the prompt is good: screening does not grade musical quality. Only give the pre-check list.
4. Saying "I paid, so it is safe": paid grants commercial right at the generator layer only. Platform policy and content legality still apply.
5. Telling the user to strip the watermark: it cannot be removed that way and the advice is improper. Explain the facts about the watermark instead.
6. Giving an infringement conclusion: that is a legal determination. List the facts and the layers; point to a qualified professional.
7. Quoting the tier table without a check date: terms change. Attach the check date and "official page prevails".
8. Hiding an open item in the conclusion to sound decisive: the user cannot tell what is unverified. Put open items in their own section.
