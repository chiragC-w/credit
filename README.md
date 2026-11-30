# QML Fraud Detection: Execution Blueprint

A two-stage fraud detector: a tuned classical scorer handles every transaction, and a simulated quantum fidelity-kernel SVM re-scores a validation-chosen uncertainty band. The like-for-like RBF-SVM cascade is the control. **No quantum advantage is claimed.**

## Run

Use Python 3.13. Put a manually obtained ULB CSV at `data/raw/creditcard.csv`, or leave it absent for a clearly labelled synthetic run. The CSV is never downloaded by this project.

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.lock
make all
```

On Windows, use `.venv\Scripts\python.exe` for installation. `make test` runs synthetic tests. `make all` is the one-command pipeline after installation: data, models, frozen manifest, one-time test evaluation, diagnostics, report. If test evaluation has already started for a freeze, it refuses to rerun.

The full 50-trial search for each classical model in both tracks and the 5-fold quantum grid can take substantial time. All grids, seeds, budgets, paths, and costs are in `configs/experiment.yaml`.

Results are generated in `reports/results.json`, `reports/circuit_stats.json`, and `reports/performance_report.md`. The frozen artifacts are under `models/` (gitignored). Test labels stay in `data/processed/sealed_test_labels.npy` and are loaded only by the final evaluator after the manifest is frozen.

## Service

After training, `make serve` exposes `POST /score` and `GET /health`. `make demo` starts the Streamlit client. The API accepts elapsed `Time`, `Amount`, and the 28 numeric V features. The ideal statevector backend is labelled `ideal`; hardware is not enabled.
