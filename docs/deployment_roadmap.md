# Deployment roadmap

1. Supply the ULB CSV manually and run the full frozen evaluation once. Compare the full-strength Stage-1 model with both cascades and report paired intervals.
2. Validate on later, genuinely independent transaction data before any operational claim. Monitor fraud prevalence, missing fields, latency, calibration, and drift.
3. Package the frozen manifest and models in Docker. The service verifies hashes and falls back to Stage 1 when the quantum stage fails, times out, or triggers drift fallback.
4. Serve only on a protected internal network with organization-specific authentication and review workflow. The example API has no auth layer.
5. Hardware remains off. A hardware deployment would need overlap circuits per support vector per transaction, shot and noise studies, queueing, and a new freeze and independent evaluation. Ideal simulator latency is not a hardware estimate.
