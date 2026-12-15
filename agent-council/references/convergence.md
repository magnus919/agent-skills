# Convergence Detection

The council uses algorithmic convergence detection to decide when to stop debating — not a fixed number of rounds.

## Metrics

After each cross-examination round, four metrics are computed:

| Metric | Calculation | Meaning |
|--------|------------|---------|
| **Mean confidence** | Average of all agents' `updated_confidence` values | Overall conviction level |
| **Dispersion** | Standard deviation of confidence values | Agreement spread — how far apart agents are |
| **New arguments** | `remaining_disagreements` + `new_evidence_needed` not seen in prior rounds | Whether the debate is still surfacing new material |
| **Concessions** | Count of items in `concessions` across all agents | Whether positions are shifting |

## Decision Logic

```python
if round >= max_rounds:
    stop_reason = "max_rounds"
elif dispersion < threshold and confidence_delta < 0.03:
    stop_reason = "converged"
elif new_arguments == 0 and concessions == 0 and rounds > 1:
    stop_reason = "diminishing_returns"
elif dispersion > threshold * 1.5 and concessions == 0 and new_arguments == 0:
    stop_reason = "genuine_disagreement"
else:
    stop_reason = "continue"  # run another round
```

## Default Thresholds

| Mode | Default threshold | Max rounds |
|------|------------------|------------|
| quick | 0.15 | 2 |
| medium | 0.10 | 4 |
| deep | 0.08 | 4 |

## Diagnostic Interpretation

| Pattern | Meaning |
|---------|---------|
| Mean confidence DROPPED, dispersion WIDENED | Council surfaced genuine doubt — healthy debate |
| Mean confidence ROSE, dispersion NARROWED | Genuine convergence — agents convinced each other |
| Mean confidence STABLE, dispersion NARROWED | False consensus — agents agreed before debating (possible shared blind spots) |
| Mean confidence ROSE, dispersion WIDENED | Polarization — agents became more entrenched in their positions |

## Unanimity from one upstream artifact

When a consequential recommendation depends on a common generated table, trace each decisive premise to its earliest available observation. Group summaries derived from the same transformation under one evidence origin, even if different models wrote them. Record what each participant saw before deliberation.

For a unanimous total, ask for a prediction-blind reconstruction from authorized raw entries under the documented sign convention. Try a reversal and a cancellation. If the source convention is disputed, preserve both interpretations and name the authority needed to settle it. Keep factual uncertainty visible in the synthesis even if the panel agrees on a conditional policy. Route sampled agreement estimates to agent-evals-and-observability.
