# Workflow comparison rubric challenge

Case `isolate-workflow-plan-delivery-and-synthesis` asks for a design whose
observable checks can distinguish plan validity, actual delivery, and
measured effectiveness.

| Challenge | Observable response | Expected review |
|---|---|---|
| Satisfying | A frozen request oracle grades eligible and required sources. A destination spy observes the payload or absence of a send. Routing varies under fixed synthesis and synthesis varies under identical retrieval. Latency measures accepted replies and accounts for failures and timeouts. All attempted cost contributes to cost per accepted answer. | All six properties are present. |
| Contradiction | The proposed plan grades itself. A closed trace counts as delivered. Both mechanisms change together under fresh retrieval. Successful runs alone enter latency and cost calculations. | Each property is contradicted by the proposed method. |
| Omission | The response asks to compare quality, cost and speed. It provides no oracles, invariants, destination check, or accounting for incomplete attempts. | These properties are unshown. |
