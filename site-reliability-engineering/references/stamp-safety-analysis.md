# Safety analysis for complex software systems

Use STPA for a proposed system or change when harmful interactions can arise from individually correct actions. Use CAST for a serious incident or near miss when a timeline and component diagnosis leave important questions about control, coordination, or feedback. Both use the STAMP system-theoretic model. Use the [incident-learning procedure](incident-learning.md) for the evidence, interview and sign-off requirements of retrospective work. A narrowly understood failure may need only the ordinary incident analysis.

## STPA before a change

1. **Scope the loss.** Name what must be protected, who experiences the loss, the hazardous system state, and the constraint that would prevent it. Define the operating conditions and system boundary. Keep a loss requiring prevention distinct from ordinary service availability budget consumption.
2. **Model the control and feedback.** Draw technical and human controllers, the processes they control, decision inputs, commands and feedback. Include shared dependencies, override authority, and assumptions each controller makes about state, freshness and other controllers.
3. **Examine control actions in context.** Ask what happens when a needed action is absent, a hazardous action is provided, an action is mistimed or out of order, or its duration is wrong. Name the operating context that makes each action unsafe. Apply duration questions to actions that persist.
4. **Explain credible scenarios and design constraints.** Consider delayed, contradictory or missing feedback, stale decision state, and commands that interact between controllers. Convert each selected scenario into a constraint with an owner, test, expected result, and decision if evidence is missing. Review with people who own the real controls.

**Example.** A traffic director moves checkout to a receiver at the same time as another controller drains that receiver for maintenance. Each command can satisfy its local guard. Loss is customer checkout failure during transfer. The joint hazard is moving traffic to capacity already committed to draining. Require both controllers to use a shared current view of the receiver’s availability and serialize incompatible actions within the same receiving pool. Test simultaneous commands and delayed feedback. The owner must show that the shift stops when availability cannot be established and that the defined degradation path remains usable.

## CAST after an event

1. **Assemble the evidence.** Record the loss, user impact, timeline, and operating conditions, with source pointers and gaps. Identify the controls and responsibilities in place at the time.
2. **Trace the system’s actions and feedback.** For each relevant controller or team, compare its expected role with what it could know, do, and observe. Include handoffs, local incentives, conflicting goals and how the system reached its state. Identify where the evidence supports each claim and where a human interview or other evidence is needed.
3. **Test competing explanations.** Identify what evidence would distinguish a causal finding from a plausible interpretation. Account for evidence that conflicts. Preserve effective controls and recovery practices. Have the human investigation owner validate the findings or keep them preliminary.
4. **Tie repairs to failed constraints.** Record an owner, priority, and test for each action. Verify both that the control works in the original context and that responders retain an effective recovery path.

**Example.** A configuration approval showed green based on a stale dependency check. An operator approved within policy and a downstream team acknowledged a later notification. Treat the timestamped check and the recorded approval as observations. Whether the operator saw the age of the check is a question for interface evidence or a human interview. Evaluate a freshness constraint enforced at publication and verify it using delayed and missing feedback. A reminder to approve more carefully leaves the underlying control open.

## Sources

- [MIT handbooks for STPA and CAST](https://psas.mit.edu/handbooks).
- [Falzone and Sloss on Google’s adoption of STAMP](https://www.usenix.org/publications/loginonline/evolution-sre-google).
- [Google Maps CAST presentation abstract](https://www.usenix.org/conference/srecon26americas/presentation/barroso).
- [Second edition, chapter 12 preview](https://www.oreilly.com/library/view/site-reliability-engineering/9798341607675/ch12.html).
- The checkout and configuration examples are synthetic catalog examples.
