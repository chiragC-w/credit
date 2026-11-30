# Model card

The primary model is a two-stage fraud score: a validation-selected classical Stage 1 followed by an ideal simulated QSVM for transactions within a validation-selected score band. A like-for-like RBF-SVM cascade is the direct classical control.

Inputs: elapsed Time, V1–V28, Amount. Output: fraud probability, alert, route, backend label. Training labels are binary. Amount enters expected-cost evaluation and is transformed for model features.

Intended use: research comparison and local demonstration. Do not use for autonomous financial decisions. The ULB dataset, when supplied, is old and covers two days. Synthetic tests do not establish real-world accuracy. The 8-qubit ideal kernel is classically easy to simulate; no quantum advantage is claimed.

The frozen threshold is chosen on validation. The final test is one-time and reports average precision, recall, false alarms, cost, calibration, runtimes, and uncertainty. The service uses a classical fallback on quantum failure.
