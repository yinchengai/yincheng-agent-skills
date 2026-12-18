# Reference 01 · The Four Greenlight Questions

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's four-question rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Four questions, fake answers, verification methods and costs, assumption format | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 16 cases | 银橙AI | 2026-12-18 | four_questions must cover who, why, finish, survive | Verified (selftest 16 pass) | 2026-12-18 |
| scripts/greenlight.py regression suite | 14 assertions | 银橙AI | 2026-12-18 | Scope and revenue formulas used by questions 3 and 4 | Verified (selftest 14 pass) | 2026-12-18 |

## 1 The four questions at a glance

| # | Question | Verifiable answer form | What a failing answer looks like |
|---|---|---|---|
| 1 | Who is it for | One concrete group + what they play now + what they complain about | "Young people", "everyone who likes games" |
| 2 | Why would it get played | One sentence on why players pick it over the existing options | "Good art style", "innovative gameplay", "educational" |
| 3 | Can it be finished | Countable deliverables + real capacity → calendar months | "Should take a few months" |
| 4 | How does it survive | Monetization model + revenue formula + scale to break even | "Ship it first and see", "it will make money if it gets popular" |

All four must be answered or explicitly marked as unverified assumptions; skipped questions come back doubled during production.

## 2 Question 1: who is it for

Not an age range — "what do they play now, what is missing for them".

| To answer | What a good answer looks like | How to verify | Cost |
|---|---|---|---|
| Who | A group that can be pictured: age, device, play situation | Talk to three such people for 15 minutes | Low |
| What they play now | Name two or three comparable products | Check store charts and review sections | Low |
| What is missing | Recurring complaints grouped from reviews | Read the first few hundred reviews of the target products and classify | Low |

Criterion: if you cannot name which product the group plays today, this question has no answer.

## 3 Question 2: why would it get played

This question attracts fake answers most. Translate them into verifiable statements:

| Fake answer | Why it does not count | Verifiable alternative |
|---|---|---|
| Good art style | Art is a threshold, not a reason | The group's reviews complain current games are too flashy to read; ours is clean |
| Innovative gameplay | Innovation needs learning; learning cost can exceed the fun | We combine two existing mechanics; no new rules to learn, the combination is new |
| Educational | Educational value is not a play motive | Parents pay for it and children play it because it feels like a game |
| Better than X | Unverifiable, and X already owns the base | X has an annoying step (cite the reviews); we remove that step |
| Made with more care | Care is self-assessment, not player perception | A specific area is visibly more complete than the free competitors |

Criterion: a stranger hearing it should say "I might try it because…", not "good luck".

## 4 Question 3: can it be finished

Scope must land on countable items, detailed in reference 02. The minimum is three numbers: real hours per day (not ideal), sustainable months (account for motivation decay and life changes), and total countable deliverables. Criterion: all three exist and calendar months can be computed; missing any one means no answer.

## 5 Question 4: how does it survive

| Item | What to answer | Criterion |
|---|---|---|
| Monetization model | One primary among IAA ads / in-app purchase / buyout / hybrid | Can say why not the other three |
| Revenue formula | Revenue = which volume × which price | Every term has a checkable reference value |
| Break-even line | What scale covers costs | A concrete number, even as a wide range |
| Design constraints | What the model requires from gameplay | At least one hard requirement on gameplay |

Criterion: whoever cannot state the revenue formula usually has not thought the product shape through.

## 6 Format for unverified assumptions

Do not skip unanswerable questions; register them as assumptions with verification method and cost:

| Field | Content |
|---|---|
| Assumption | One sentence, falsifiable |
| If false | Affects scope, platform or monetization |
| Verification | A concrete action, e.g. read 50 reviews and classify, or test with three people |
| Cost | Hours or days |
| Due point | Before which stage it must be verified |

An assumption unverified before development starts counts as a risk, not a plan.

## 7 Passing rules for the four questions

| Situation | Greenlight verdict |
|---|---|
| All four answered | Proceed to scope estimate and one-page memo |
| One unverified assumption, cheap to verify, due in stage 1 | Conditional go; assumption listed as a stage-1 verification item |
| Two or more unverified assumptions | No-go; verify first and come back |
| Question 1 or 2 unanswered | No-go; the problem is positioning, not execution |

## Worked Example

Word puzzle minigame for phones, 2026-12-18.

| Question | Answer recorded | Verifiable? |
|---|---|---|
| who | Parents of grade-school children; they already play one-minute word games; reviews complain the games are too flashy to read on the bus | Yes — 3 product pages and 120 reviews read |
| why | Clean layout readable in sunlight and one-hand play; removes the visual-noise complaint | Yes — tied to the review complaint |
| finish | 18 levels, 5 systems, 12 content units, art 60, audio 20 → 316 h content, 450.8 h total, 7.3 months at 4 h/day | Yes — `greenlight.py scope` reproduces the numbers |
| survive | IAA: DAU 3,000 × 4 impressions × eCPM 30 CNY / 1000 × 30 = 10,800 CNY/month (range 6,480 to 17,280) | Yes — formula with checkable terms |

One unverified assumption left: eCPM 30 CNY as the midpoint of comparable minigames — verification: check public ad reports for 5 comparable titles; cost about 2 hours; due before stage 1 ends. Per the passing rules this is a conditional go, so the verdict is trim-then-go after the scope check in reference 02.

## Common Misjudgments

1. Answering question 1 with "young people" or "everyone": the answer is not a group anyone can talk to. Name a group, two or three games they play now, and a repeated complaint.
2. Treating "good art style" as an answer to question 2: art is a threshold every competitor clears. Tie the reason to a specific complaint in reviews that your design answers.
3. Writing "innovative gameplay" as the reason: players do not pay for novelty they have to learn first. Describe the combination in terms the player already understands.
4. Estimating schedule with "should be a few months": that is a wish, not an answer. Compute from counts and unit hours, then show calendar months.
5. Stating a revenue point estimate ("will earn 10k a month"): the number is uncertain and invites false confidence. Give a range with the assumptions that produce it.
6. Skipping the "why not the other models" part: the model choice looks arbitrary and later changes mid-development. Write one line per rejected model.
7. Leaving unanswerable questions blank instead of registering them: they return as late surprises. Register each as an assumption with verification method, cost and due point.
8. Letting two or more unverified assumptions pass as "we'll figure it out": the risk stack is too high to act. Per the passing rules, two or more unverified means no-go until verified.
9. Checking question 2 only after question 3: the most common order error is calculating scope for a product with no reason to exist. Answer positioning first, then size the work.
