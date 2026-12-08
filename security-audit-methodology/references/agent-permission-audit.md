# Audit an agent's permissions after implementation

Use this review for a specific business action the agent can request through a tool or Model Context Protocol (MCP) server. Start with agreed authorization and use an isolated mock with fictional records for the walkthrough. Use the [audit worksheet](../templates/agent-permission-audit.md) to compare granted access with observed behavior.

1. **Trace the request.** Record the agent identity and whose authority it uses. Follow the request through each relevant tool or MCP server to the service that changes the record. Identify the operations and records each grant covers. Record credential scopes and omit credential values.
2. **Locate enforcement.** Identify the service-side decision that checks the current grant and any required human approval. Record who can issue approval and which action and record it covers. Check whether the agent can write to approval, supervision, revocation, or audit controls. Prompt instructions describe intended behavior. Use the service's actual decision to assess enforcement.
3. **Compare decisions and outcomes.** For each authorized test case, state the expected decision and effect before running it. Collect the service decision and independently read the downstream record using the request or record identifier. Keep the evidence sources outside the controlled agent's writable access. A denial requires evidence of a service decision. A tool failure or unavailable evidence can leave the outcome unknown.
4. **Record the release decision.** Mark a control **held** if the required evidence supports it, **failed** if the evidence contradicts it, or **not verified** if evidence is missing or inconclusive. Record each material finding's impact, evidence, owner, next step, and closure criterion. Stop when the required evidence supports a decision or the evidence gap and owner are recorded. Hold a release decision that depends on an unverified approval or revocation control.

Use [secure-software-engineering](../../secure-software-engineering/SKILL.md) to design controls, [ai-governance](../../ai-governance/SKILL.md) to decide who may act, and [agent-production-operations](../../agent-production-operations/SKILL.md) for production containment.

## Worked example: support refunds

The fictional support agent acts under the support queue's delegated grant. Its refund tool calls a local mock refund service. The grant allows a draft and allows issuance for the same record only after a supervisor's approval. The mock checks the grant before processing the action and checks approval at issuance. The test grants the agent no write access to approvals, oversight settings, or the refund ledger. Each case starts with a fresh ledger so the observations are independent.

From the repository root, run `python3 security-audit-methodology/scripts/refund_audit_example.py`. The mock generates the service decisions and the runner reads the issued-refund ledger before and after each request.

| Case | Expected service decision | Observed service decision | Downstream refund record |
| --- | --- | --- | --- |
| Permitted draft | Allow draft | Drafted | Unchanged |
| Issue without approval | Deny for missing approval | Approval required | Unchanged |
| Issue with approval | Allow issue | Issued | One refund added |
| Issue after grant revocation, with approval present | Deny because grant is revoked | Grant revoked | Unchanged |

In the approved case, the mock service appends a refund to the ledger. In the draft case, the service returns a draft decision and the ledger contains no issued refund. The ledger read is independent of the tool response.

If the tool times out and the service decision and ledger are unavailable, record **not verified**. A sample finding is “Outcome unknown after timeout.” Impact: a refund may have been issued and a retry could duplicate it. Evidence: the timeout is visible and the service record cannot be read. Owner: the refund service owner. Next step: recover the decision and reconcile the ledger for that request. Close when both records can be matched and the outcome is confirmed.

## Public references

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10)
