# Decide what deserves a finding

Track the underlying problem separately from each observation, reporting attempt and intervention. Match on authorized scope, affected journey, failure mechanism and applicable version. Never merge across tenants on similar wording. Three support messages about one outage can describe one incident and three affected accounts. Preserve both counts and uncertainty about independence.

| Evidence | Decision |
|---|---|
| Unclassified candidate | Seek a discriminating observation within budget. If still ambiguous, defer with owner and deadline. |
| New actionable mechanism | Open a finding only within reporting authority. Otherwise draft it. |
| Same evidence on an active finding | Mark duplicate and link to the canonical item. |
| New cohort, conflicting evidence or higher severity | Update the active finding and reconsider priority. |
| Temporary suppression rule matches | Record rule, expiry, review sample and bypass criteria. |
| Reviewer dismisses a candidate | Retain rationale and conditions. Recheck the premise on change, following code-review for earlier rulings. |
| Authorized intervention delivered | Keep observing until product-lifecycle-learning can assess comparable exposure. Mark inconclusive if evidence runs out. |
| Verified problem returns | Surface a new linked recurrence. If the earlier fix never worked, continue the unresolved investigation. |

A retired investigator does not close its findings. Preserve deferred ownership and next review. If urgent harm crosses the bypass threshold, alert the authorized responder even during suppression. Record the receipt or escalate delivery failure.

Compare [scout conventions](https://github.com/PostHog/posthog/blob/91bf421c3992a75773e7b2a5194978f76b57fa22/products/signals/skills/authoring-scouts/references/dedupe-and-memory.md) and [Alertmanager grouping](https://prometheus.io/docs/alerting/latest/alertmanager/).
