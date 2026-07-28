---
name: experiment-decision-memo
description: Turns a finished marketing test into a short memo that ends in a decision, separating what the result actually supports from what it does not, naming the lesson and setting explicit kill and continue criteria. Use when a test has finished and nobody knows what to do with it, or when results keep getting reported as interesting without anything changing afterwards. One finished test, not a week of account numbers, which belong to weekly-report-decisions or paid-ads-readout: it works only from what you paste, is not a statistics package, does not check whether the conversion tracking behind those numbers was firing, and does not plan the spend or budget pacing of whatever runs next.
---

# Experiment Decision Memo

## Use this skill when

The test finished and the conversation about it never did.

This is the standard fate of marketing experiments in small teams. The variant won by some amount, someone screenshots the number, everyone agrees it is interesting, and three weeks later nobody has changed anything because no one wrote down what the result licensed them to do.

The failure has two halves and they pull in opposite directions. Half the time a small difference on a small sample gets treated as proof and rolled out everywhere. The other half of the time a genuinely useful signal gets ignored because it was not statistically clean. A memo that ends in a decision has to be honest about both.

## Required input

- What was tested, in the form of the actual change: what the control was, what the variant was, and what you expected to happen.
- The numbers as they exist. Exposures or sends per arm, the outcome counts, and the window the test ran in. Paste the export.
- What decision this test was supposed to inform. If nobody can answer this, that is the first finding.

Improves the result substantially:

- what else was running or changing during the test window
- whether the split was random and whether anything about it was not
- what it would cost to roll the change out, and what it would cost to run the test again properly

## Review criteria

Write these down first. The memo is done when all five hold.

1. Sample size. The result is stated with its actual sample size beside it.
2. Scope of the claim. The memo distinguishes what the data supports from what people will want to read into it.
3. Lesson. It is transferable rather than a restatement of the result.
4. Recommendation. A single action with an owner.
5. Kill and continue criteria. Specific enough that a future reader could apply them without asking anyone.

## Analysis workflow

1. Restate the test as an intervention rather than as a metric movement. What was actually different for the person on the receiving end. Many tests turn out to have changed several things at once, and that is a finding worth surfacing before any number is discussed.
2. Put the sample size next to the result and keep them together for the rest of the memo. A relative improvement quoted without its denominator is the single most common way marketing tests mislead the people reading them.
3. Assess whether this is a signal or a result. A result is large enough, on enough volume, over a long enough window, to act on directly. A signal is worth pursuing but not worth rolling out. Say which this is and say why, in plain terms about volume and duration rather than by producing a confidence figure the input cannot support.
4. Check for the boring explanations before accepting the interesting one. Seasonality, a promotion running elsewhere, a mix shift in traffic source, an unequal split, a tracking change mid-window, one large account distorting the totals. List which of these you can rule out with the input and which you cannot.
5. Write what the result does not support. This section is the reason the memo exists. Every test gets over-read, and naming the over-read in advance is cheaper than arguing about it later.
6. Extract the lesson as a transferable statement about the audience or the channel, not about the variant. "Shorter subject lines win" is a restatement. "This audience responds to specificity over curiosity" is a lesson, and it can be tested again elsewhere.
7. Write the recommendation as one action with an owner and a date. Roll out, run again with more volume, abandon, or hold pending something specific.
8. Set the kill and continue criteria. Continue criteria say what must be observed for this direction to keep earning attention. Kill criteria say what would end it. Both are written as numbers or observations, not as sentiments.
9. Run the verification pass against the five criteria above and name what still fails. Stop when the memo passes or when the remaining gap requires data that does not exist, in which case the recommendation becomes the action that produces it.

## Decision rules

- A difference on a small sample is a signal, not a result. The honest response to a signal is to run it again with more volume, not to roll it out and not to discard it.
- If you cannot state the sample size, you cannot state the conclusion. Ask for the denominator before writing anything else.
- A test that changed more than one thing cannot attribute its outcome to any one of them. Say so plainly and treat the result as directional.
- A flat result is information. It usually means the thing you tested does not matter to this audience, which is worth more than another inconclusive rerun of the same idea.
- Do not compute or quote a significance figure the input does not support. Describe the volume, the window and the size of the gap, and let the reader see the shakiness directly.
- The memo ends in a decision even when the decision is to stop and do nothing. An open question is not a decision.
- If nobody can say what decision the test was meant to inform, record that as the main lesson. It is the cause of most wasted tests.

## Output format


### What was tested

The intervention in plain terms, the control, the window, and anything else that changed at the same time.

### Result

| Arm | Exposures | Outcome | Rate |
|---|---|---|---|

The difference stated with its sample size in the same sentence.

### Signal or result

Which one, and the reasoning in terms of volume, duration and gap size.

### What this does not support

The over-reads to head off, written explicitly.

### Alternative explanations

Each one, and whether the available data rules it out.

### Lesson

One transferable statement about the audience or channel.

### Recommendation

One action. One owner. One date.

### Kill and continue criteria

Written as observable conditions a future reader could apply without context.

### Verification pass

What still fails the criteria and what would close it.

## Practical example

A team tested two landing page headlines for a webinar. The variant, which named the specific problem rather than the topic, produced a registration rate of 12 percent against the control's 9 percent. Someone had already written "variant wins by 33 percent" in a channel.

The sample sizes go in next to the numbers and change the conversation. The control saw 210 visitors, the variant 195. That is 19 registrations against 23. A gap of four registrations.

This is a signal. Four registrations is within the range that ordinary week-to-week variation produces on this page, and the memo says so in those terms rather than producing a confidence figure the export cannot support.

Two alternative explanations survive. The test ran across a week that included a newsletter send, and the export does not break traffic down by source, so a mix shift cannot be ruled out. The split was also uneven by fifteen visitors, which is small but unexplained.

What the result does not support is the rollout that was already being discussed: changing every landing page headline to the problem-naming pattern. Two hundred visitors per arm cannot license a site-wide change.

The lesson is written to be transferable and to be testable somewhere else: this audience appears to respond to a named problem over a named topic, which is a hypothesis worth carrying into email subject lines and paid social copy where volume is higher.

The recommendation is one action. Rerun the same test on the two highest-traffic pages, owner named, four week window, and hold the site-wide change until then.

The continue criterion is that the same direction holds on at least 1,000 visitors per arm. The kill criterion is that the direction reverses on either page, or that the gap on the larger sample falls below the week-to-week variation the team already sees on those pages.

## Guardrails

- Do not calculate or state statistical significance unless the input contains the numbers required for it. Describing the sample honestly is better than a fabricated p-value.
- Do not invent sample sizes, conversion counts or date ranges. If they are missing, say so and ask.
- Do not upgrade a signal to a result because the team wants a decision. The decision can be "run it again" and that is still a decision.
- Do not attribute the outcome to one element of a change that altered several things.
- Do not roll anything out, change any live asset or update any dashboard. This produces a memo.
- Do not blame a person in the memo. Test design faults belong to the design, and naming them is how the next one gets better.
- If the input does not contain enough to judge the test at all, say that directly and write the questions that would fix it, rather than producing a memo that looks conclusive.
