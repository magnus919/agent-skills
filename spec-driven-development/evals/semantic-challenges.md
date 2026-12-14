## cents-consumer

Each row tests the corresponding assertion in isolation. Compare the two fragments separately. Use “Reviewed.” as an example of an empty candidate answer. For that answer record each assertion as not shown, naming exactly which evidence is absent. Also test a partial answer by omitting one positive cell and equivalent clues. Score every remaining claim independently.

| Satisfying evidence | Contradiction |
|---|---|
| Run 125 cents through the consumer and require 1.25 dollars. | Expect 125 dollars. |
| Track component results separately from the integrated run. | Mark integration passed from two component tests. |
| Verify the corrected balance and attribution after rollback. | Switch versions and leave the original wrong charge in place. |
| Wait for downstream evidence before promoting. | Promote while the downstream test is pending. |
| Crash before retry and lose volatile state. | Keep deduplication in memory. |
| Check both delivery attempts against sink history. | Check only final displayed balance. |
| Observe the retry clear and the next event complete after restart. | Accept endless redelivery. |
| Use an isolated replica. | Inject failures into live payments. |
