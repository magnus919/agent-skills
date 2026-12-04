# AI workload reliability

Use this reference for user-facing inference and asynchronous training, evaluation or batch inference. Identify the served journey or durable output first. Use [production readiness](../../production-readiness/SKILL.md) for the launch decision packet, [ML engineering](../../ml-engineering/SKILL.md) for model qualification and quality measurement design, and [capacity and cost engineering](../../capacity-and-cost-engineering/SKILL.md) for supply and cost models.

## Serving evidence

| Question | Review evidence |
| --- | --- |
| Can the user receive useful output on time? | Define eligible requests at the client or consumer boundary. Measure acceptance, time to first meaningful token or result, deadline completion, and streaming stalls or truncation. Include timeouts, disconnects and empty responses under the declared eligibility and outcome rules. |
| Does the deployed model meet quality and safety expectations? | Keep observed service behavior and output quality visible separately. Agree with the model owner on a representative, versioned evaluation and production sampling plan, affected cohorts, sample coverage, treatment of abstentions and the response to a threshold breach. Route applicable safety constraints through launch review and test them directly. |
| Can the serving path degrade gracefully? | Compare by model revision, request size, region, accelerator pool, or dependency where those split risk. Measure queues and concurrency alongside client impact. Exercise a compatible fallback with its own quality threshold, capacity budget, routing rule and stop condition. Check that fallback behavior does not silently violate user or data requirements. |

If an HTTP request succeeds but the stream stalls, record the transport success and journey failure separately. Verify the affected client, model revision, and queue or dependency path. Require both service and quality evidence before expanding the rollout.

## Training and batch evidence

1. Define the useful outcome and deadline. Examples are durable training steps completed per allocated interval, usable training progress by deadline, or an evaluated dataset delivered by its freshness objective. Make the work unit, denominator, and time lost to waiting, checkpointing, retries or restarts explicit. Use utilization as a diagnostic.
2. Define the recovery point and expected time to resume. Run interruption and recovery using representative checkpoint size and storage conditions. Verify restored progress, checkpoint integrity and reproducibility requirements. Include a case where the newest checkpoint is unavailable or unusable.
3. Exercise the loss of a worker, pool, network path, or shared storage dependency as relevant. Qualify replacement hardware and topology with the actual workload, precision and software stack. Verify placement, headroom and fallback under reduced capacity before relying on a fleet-level assumption. State which workloads can be delayed to protect critical serving.
4. Confirm launch or transfer evidence with the service owner. Record model/data/configuration revisions, eligible workloads and cohorts, thresholds, saturation and recovery evidence, fallback authority, and the decision if evidence is missing.

**Worked example.** An eight-hour training run spends two hours restarting and reaches 60% of its required durable steps despite high accelerator utilization. Treat it as behind the progress objective. Measure useful progress and restart loss from the checkpoint and scheduler records, verify restart from an independent checkpoint, and estimate capacity or time needed to meet the deadline. If the deadline cannot be met within verified capacity, escalate the forecast and protect the serving reserve.

## Public source anchors

- [Second edition, chapter 20 preview](https://www.oreilly.com/library/view/site-reliability-engineering/9798341607675/ch20.html).
- [Google Cloud AI and ML reliability guidance](https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability) for workload-specific indicators and monitoring.
- [Google’s MLSys fleet goodput study](https://proceedings.mlsys.org/paper_files/paper/2026/hash/fbe2b2f74a2ece8070d8fb073717bda6-Abstract-Conference.html) and [Pathways resilient training documentation](https://docs.cloud.google.com/ai-hypercomputer/docs/workloads/pathways-on-cloud/resilient-training) for the measurement and checkpoint examples. Verify behavior for the selected workload and platform.
