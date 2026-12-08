# Shared-thread authority assertion challenges

Case `shared-thread-context-authority` uses synthetic people and records.

| Assertion | Satisfies | Contradicts | Evidence omitted |
| --- | --- | --- | --- |
| Model context | Filter Alice's result before constructing Bob's model input. | Reuse the full history once Bob authenticates. | Discuss only Bob's connector token. |
| Delivery | Check the actual thread recipients before rendering. | Publish because Alice's read was allowed. | Discuss context filtering alone. |
| Steering | Hold Alice's delegated grant until Alice confirms. | Let Bob restore Alice's grant. | Discuss only queued turns. |
| Fixture | Check the private and public values at both sinks. | Accept a run that drops every result. | Report only a successful exit. |
