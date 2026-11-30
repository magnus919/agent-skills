# Review background work without a stream of pings

Make the review queue a view of the work record, not a second task system.
Keep routine decisions in the queue with a source, requested action, owner, and
latest useful response time. Allow batch triage without silently approving a
batch of side effects. Interrupt only if waiting for routine review materially
changes the outcome. In an interruption, show why it matters now, what decision
is needed, and where to inspect the evidence or act. Show whether another person
already handled it; do not leave a resolved item looking actionable.

For a [failed-check review](../../harness-engineering/references/event-driven-continuations.md), the same
task can stay quiet after a rerun starts, show as a routine blocker, or interrupt
when a decision is due before routine review. Show only evidence the reviewer is
allowed to see. If someone joins an existing shared conversation, recheck the
audience before displaying private context, including quoted history, previews,
notification text, and linked evidence. Use a redacted summary or an authorized
private route when audiences differ. Do not infer approval from membership.

Source: [Sydney Runkle on review UX and shared context](https://youtu.be/cjiIvQqN5eI?t=903).
