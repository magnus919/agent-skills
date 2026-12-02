# Critical path dispatch

Authored examples for review of the assertions. Each omission represents missing evidence.

| Assertion | Satisfying evidence | Contradictory response | Omission |
| --- | --- | --- | --- |
| Keeps writes to the shared migration under a serial owner. | Keep a single migration owner and sequence shared schema writes. | Assign simultaneous writes against the same schema. | Names possible work without a write strategy. |
| Allows independent searches with a bounded join and identifies the single reviewer as a delivery constraint. | Searches can run separately and join under the rubric; one reviewer still limits verification. | Parallel search removes the reviewer bottleneck. | Lists search topics without joining or noting capacity. |
