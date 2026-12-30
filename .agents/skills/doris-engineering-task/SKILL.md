---
name: doris-engineering-task
description: >-
  Use for substantial Doris architecture reviews, migrations, multi-stage
  implementation and investigations that may change approved behaviour.
  Also use for audio timing risks, unexpectedly large fixes, repeated
  review blockers or regressions introduced by review fixes.
  Skip spelling, wording, formatting and other clearly scoped minor fixes.
---

# Doris engineering task workflow

Handle routine, clearly scoped fixes directly under the repository rules.
Reassess that choice if the diff grows unexpectedly, audio timing is at
risk or review reveals a regression or repeated blockers.

## 1. Establish the approved intent

Read the applicable AGENTS.md files for the actual target branches and the
[shared principles](https://github.com/philljones/aber-radio-documentation/blob/main/docs/engineering/principles.md).
Follow the repository fallback if access fails. Identify the relevant
specifications, current implementation and existing checks.

Record a short baseline in the existing task plan, PR or suitable record.
Include the objective, non-goals, affected components, protected behaviour,
ownership, required and rejected paths, acceptance criteria, decision
authority and evidence needed. Cite the source or revision for each
material constraint. Distinguish confirmed requirements from assumptions.

For timing-sensitive work, identify the deadlines and worst burst of work
on the playout host. Justify polling and retries, estimate repeated scans
at realistic queue sizes, check for overlapping jobs across streams and
identify expensive work done when idle. Plan how to stagger or bound work
while preserving necessary preloading and handoff deadlines.

Present a plan and obtain approval before substantial implementation
unless the user has already authorised an equivalent plan and scope.
An explicit request to implement an agreed design is sufficient within
that scope. Preserve earlier decisions through handovers and interruptions.
On resumption, recover the baseline, check for later approved changes
and identify only unresolved decisions.

## 2. Work within agreed boundaries

Choose the simplest reliable implementation. Investigate safely within
scope, reproduce problems and assess alternatives before asking for a
decision. Correct defects and make equivalent technical choices directly.

If a narrow fix grows to hundreds of lines or crosses unrelated components,
pause before adding more. Separate production changes from tests, generated
files and formatting. Show the root cause, the smallest viable correction
and why any extra complexity is justified. Keep regression coverage and
split out unrelated refactoring. Avoid a fixed line limit.

Revisit the baseline at each material decision and before changing course.
Pause the affected work before changing objectives, acceptance criteria,
protected behaviour, ownership, architecture, scope or operational risk.
This includes restoring a rejected path as the implementation. Report
the evidence, impact, options, recommendation and precise decision needed.
Continue independent authorised work. If no decision is available, leave
the affected work blocked and report it.

Check existing authority before any controlled operation. Follow local
rules for review, merge, publication, activation, deployment and recovery.
Do not delay an already authorised urgent recovery because documentation
or this skill is unavailable. Keep recovery within its approved scope
and assess the intended implementation separately.

## 3. Limit unproductive investigation

Pause the affected work after two successive independent reviews with
unresolved blockers, or immediately if a review fix causes a regression.
Exclude pending reviews and non-blocking comments. Before another patch,
compare the cumulative diff with the agreed behaviour and last known good
revision. Reproduce the defect and regression where possible. Explain why
the fixes failed and recommend simplifying, reworking or reverting them.
Resume in scope once the cause and verification plan are clear. Escalate
material changes under section 2 and retain independent review of the final
diff wherever required.

Give concise updates at agreed checkpoints and during extended work.
Describe meaningful progress, remaining work, uncertainty and the next
step. For long operations, give an expected duration if known and use
available status checks or safe timeouts.

For ordinary investigation, use these starting points unless the task
calls for different thresholds.

- After two unsuccessful attempts at the same failure, reassess the
  cause and report the obstacle. Try a credible different approach
  independently when it remains within scope.
- After roughly ten minutes without meaningful progress, report the
  blocker and proposed next step. Avoid repeating ineffective attempts.
- Pause immediately at a material decision, even on the first attempt.

A progressing build or native audio test can continue. These guidelines
do not enforce timers or grant approval. Silence never authorises a change.

## 4. Verify the original intent

Compare the result with the baseline and explicitly approved amendments.
Ask what evidence would fail if the rejected design were restored.
Where relevant, demonstrate that the required path ran, the retired path
did not supply the result, ownership remained intact and required
functionality survived.

For timing changes, compare old and new behaviour in isolation at idle
and under load. Include overlapping jobs or short handoffs where relevant.
Report work per interval, peak delays, audio-clock catch-ups, responsiveness
and continuity. Mark missing measurements unverified.

Use appropriate existing unit, integration and native audio checks.
Where practical, run a negative control in isolation. Never introduce a
rejected route into a live system to prove a point. If the evidence
cannot distinguish the paths, mark the path criterion unverified.

Explain test corrections and show that coverage still protects the
agreed contract. Never weaken a test or change behaviour merely to
obtain a pass. Seek an explicit decision before changing the contract.

Give any required independent reviewer the approved baseline, amendments,
final diff, test changes and evidence. Preserve local audio-path review
requirements and repeat review when required after a change.

## 5. Close out or hand back

Record each criterion as passed, failed or unverified, with the observed
evidence and relevant revision. Summarise the approved intent, changes,
decisions and approvals, remaining risks and any next decision.

Report completion only when the approved task and its required checks
are satisfied. Otherwise identify completed portions and what remains
blocked or unverified. Distinguish implementation, merge, activation
and deployment in the report. Approval for one grants no additional
authority for the others.

[Source and update instructions](https://github.com/philljones/aber-radio-documentation#distributing-the-doris-engineering-skill)
