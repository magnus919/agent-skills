# Extreme Programming

Extreme Programming (XP) makes software easier to change by shortening customer
and engineering feedback together. A cross-functional team chooses the next
small story with someone who can decide product behavior, verifies it through
tests and integration, and uses the released behavior to decide what comes
next. The practices have changed across versions of XP. Select a combination
that addresses the actual delay and can run at a sustainable pace.
[Agile Alliance's Extreme Programming overview](https://agilealliance.org/glossary/xp/)

## Find the broken feedback loop

Trace a recent change from the first question about behavior to the first
reliable customer or production response. Identify the longest consequential
delay and the evidence that was unavailable during it. Inspect one completed
item and one still waiting. Choose a first trial from that diagnosis.

| What you observe | What to distinguish | First change to try |
|---|---|---|
| The code passes but customers reject the behavior | The examples could describe the wrong outcome, omit a boundary case, or assert the same assumption as the implementation. | Agree on a normal example and a difficult case with a customer representative before coding. Have another person supply a case from the business rule or prior behavior. Check that the behavior check detects the intended failure before it becomes a readiness signal. |
| Builds pass on branches and fail after merge | Branch tests can run against stale dependencies. Passing isolated checks can miss disagreements about data, configuration, or an interface. | Integrate a thin change against the shared baseline. Add a small check that exercises the implicated boundary. If the shared build breaks, find and fix or reverse the change before adding more unrelated work. |
| The team merges more often but waits longer for a trustworthy result | Total wait can grow from runner capacity, a flaky fixture, or a slow gate. These require different remedies. | Time queueing, execution, and reruns separately. Fix high-impact nondeterminism first. Run fast reliable checks at integration and keep slower required evidence at its governing gate. |
| Pairing improves output but an expert still handles every release or incident | The pair may share typing without transferring context, authority, or operational skill. | Have the learner explain the failure modes, run the checks, and lead a later change with an alternate peer. Verify that they can diagnose or recover it within the supported scope. |
| Releases become more frequent while complaints, corrective work, or recovery time rise | Compare like slices and denominators. More releases change the opportunity for failures. Repeated support reports can also point to one customer-facing fault. | Review release-linked failures and the affected customer journeys. Tighten the first missing feedback signal and reduce the next release's blast radius before expanding cadence. |

For integration and verification practices, see
[DORA's continuous integration](https://dora.dev/capabilities/continuous-integration/)
and [test automation](https://dora.dev/capabilities/test-automation/) guides.

## Combine practices around one slice

- **Behavior is uncertain.** Bring the decision-maker and developers together
  over a concrete example. Use an exploratory test or a small prototype when
  the question concerns usability. For a known rule, use test-first work
  and pair to surface reasoning before it becomes difficult to change.
- **Existing behavior is risky to change.** Characterize the behavior the
  business currently relies on. Build one behavior change and keep structural
  refactoring independently reviewable. If the system lacks a usable test
  seam, create just enough of one for the next small change and exercise the
  real boundary before release.
- **Integration is slow or unsafe.** Reduce change size, integrate frequently,
  and establish a short, reliable feedback path around shared behavior. If a
  behavior is incomplete, use a release control the team can inspect and
  retire. Keep the actual release or access decision visible.
- **The organization expects solo work or separate verification.** Pair where
  joint reasoning or knowledge transfer is valuable. Preserve independent
  verification where required. Use [delivery and quality](delivery-and-quality.md)
  to agree what the product needs before it can be released.

## When the first trial disappoints

At the review, check exposure before interpreting results. For example,
“two of six eligible changes used the new integration check” describes
adoption. It provides little evidence about what would happen if all six
used it. Ask what work skipped the check and why. Fix the adoption barrier
or limit the conclusion to the changes that used it.

If the practice ran and its direct signal improved, check the full customer
path and a quality or workload guardrail. A shorter build with longer review
queues calls for a change to review capacity, handoffs, or incoming work.
It gives little reason to tune the build again.

If the practice ran and a consequential guardrail worsened, stop expanding
the trial. Identify which failure appeared, and choose whether to resume with
a narrower slice, a stronger signal, or a different practice. Re-run a
representative change through the repaired path before increasing volume.
[Worked scenarios](worked-scenarios.md)
