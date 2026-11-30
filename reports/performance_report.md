# Performance report

**SYNTHETIC - not ULB data**. Quantum backend: **ideal**.

Source data SHA-256: `79ab98010f044cd7baafd6431a2242a9eb5d28afc76331e31ff22807ac6ccb41`.

Test rows: 1000; frauds: 10; fraud rate: 0.010000.
Stage 1 was selected by validation average precision: rbf_svm. The QSVM selected pca, 10 qubits, bandwidth 0.1, and C=10 from the 50-trial training search.
Missed fraud cost uses the transaction Amount; false alarm review fee: 5.00 per alert.

Evaluation audit: freeze 1 aborted before scores were produced (autoencoder artifact serialized under __main__ could not load in evaluator); the scored evaluation used freeze 2.

Average precision is the primary ranking metric. Accuracy is shown beside the always-legitimate accuracy.

| System | Backend | AP | ROC-AUC | Precision | Recall | F1 | FPR | Cost | Accuracy | Always legitimate | Score s |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cascade_quantum | ideal | 0.573691 | 0.906667 | 1.000000 | 0.100000 | 0.181818 | 0.000000 | 307.91 | 0.991000 | 0.990000 | 0.5530 |
| cascade_rbf | classical | 0.579497 | 0.914444 | 1.000000 | 0.100000 | 0.181818 | 0.000000 | 307.91 | 0.991000 | 0.990000 | 0.0147 |
| classical_only | classical | 0.583618 | 0.893232 | 1.000000 | 0.100000 | 0.181818 | 0.000000 | 307.91 | 0.991000 | 0.990000 | 0.0088 |
| full_strength/autoencoder | classical | 0.066191 | 0.753131 | 0.100000 | 0.100000 | 0.100000 | 0.009091 | 276.51 | 0.982000 | 0.990000 | 0.0039 |
| full_strength/isolation_forest | classical | 0.052123 | 0.635455 | 0.333333 | 0.100000 | 0.153846 | 0.002020 | 241.51 | 0.989000 | 0.990000 | 0.0420 |
| full_strength/logistic | classical | 0.320031 | 0.875657 | 0.666667 | 0.200000 | 0.307692 | 0.001010 | 251.78 | 0.991000 | 0.990000 | 0.0109 |
| full_strength/random_forest | classical | 0.400914 | 0.923535 | 0.600000 | 0.300000 | 0.400000 | 0.002020 | 158.60 | 0.991000 | 0.990000 | 0.0623 |
| full_strength/rbf_svm | classical | 0.583618 | 0.893232 | 1.000000 | 0.100000 | 0.181818 | 0.000000 | 307.91 | 0.991000 | 0.990000 | 0.0088 |
| full_strength/xgboost | classical | 0.485395 | 0.907323 | 0.750000 | 0.300000 | 0.428571 | 0.001010 | 153.60 | 0.992000 | 0.990000 | 0.0038 |
| like_for_like/autoencoder | classical | 0.031682 | 0.454848 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 320.60 | 0.990000 | 0.990000 | 0.0012 |
| like_for_like/isolation_forest | classical | 0.083538 | 0.730909 | 0.000000 | 0.000000 | 0.000000 | 0.006061 | 350.60 | 0.984000 | 0.990000 | 0.0345 |
| like_for_like/logistic | classical | 0.287430 | 0.821616 | 1.000000 | 0.100000 | 0.181818 | 0.000000 | 307.91 | 0.991000 | 0.990000 | 0.0010 |
| like_for_like/random_forest | classical | 0.316151 | 0.851768 | 1.000000 | 0.100000 | 0.181818 | 0.000000 | 301.58 | 0.991000 | 0.990000 | 0.0728 |
| like_for_like/rbf_svm | classical | 0.422516 | 0.902525 | 0.666667 | 0.200000 | 0.307692 | 0.001010 | 251.78 | 0.991000 | 0.990000 | 0.0060 |
| like_for_like/xgboost | classical | 0.186967 | 0.824040 | 0.333333 | 0.100000 | 0.153846 | 0.002020 | 317.91 | 0.989000 | 0.990000 | 0.0027 |
| quantum_only | ideal | 0.361525 | 0.898889 | 0.500000 | 0.200000 | 0.285714 | 0.002020 | 228.82 | 0.990000 | 0.990000 | 0.5498 |

| System | Recall at FPR limit | Precision in top alerts | MCC | Brier | Confusion [[TN,FP],[FN,TP]] |
|---|---:|---:|---:|---:|---|
| cascade_quantum | 0.500000 | 0.080000 | 0.314800 | 0.006594 | [[990, 0], [9, 1]] |
| cascade_rbf | 0.500000 | 0.080000 | 0.314800 | 0.006593 | [[990, 0], [9, 1]] |
| classical_only | 0.500000 | 0.080000 | 0.314800 | 0.006475 | [[990, 0], [9, 1]] |
| full_strength/autoencoder | 0.000000 | 0.050000 | 0.090909 | 0.009867 | [[981, 9], [9, 1]] |
| full_strength/isolation_forest | 0.000000 | 0.030000 | 0.178257 | 0.009899 | [[988, 2], [9, 1]] |
| full_strength/logistic | 0.200000 | 0.060000 | 0.362027 | 0.009428 | [[989, 1], [8, 2]] |
| full_strength/random_forest | 0.100000 | 0.070000 | 0.420347 | 0.009846 | [[988, 2], [7, 3]] |
| full_strength/rbf_svm | 0.500000 | 0.080000 | 0.314800 | 0.006475 | [[990, 0], [9, 1]] |
| full_strength/xgboost | 0.200000 | 0.090000 | 0.471318 | 0.009098 | [[989, 1], [7, 3]] |
| like_for_like/autoencoder | 0.000000 | 0.030000 | 0.000000 | 0.009900 | [[990, 0], [10, 0]] |
| like_for_like/isolation_forest | 0.000000 | 0.060000 | -0.007808 | 0.009895 | [[984, 6], [10, 0]] |
| like_for_like/logistic | 0.200000 | 0.060000 | 0.314800 | 0.009900 | [[990, 0], [9, 1]] |
| like_for_like/random_forest | 0.100000 | 0.070000 | 0.314800 | 0.009620 | [[990, 0], [9, 1]] |
| like_for_like/rbf_svm | 0.100000 | 0.070000 | 0.362027 | 0.007805 | [[989, 1], [8, 2]] |
| like_for_like/xgboost | 0.000000 | 0.070000 | 0.178257 | 0.009306 | [[988, 2], [9, 1]] |
| quantum_only | 0.200000 | 0.070000 | 0.312089 | 0.008097 | [[988, 2], [8, 2]] |

## Paired stratified bootstrap

Resamples: 2000. A difference is treated as supported only when its 95% interval excludes zero.

| AP difference | Mean difference | 95% interval | Excludes zero |
|---|---:|---:|---|
| cascade_quantum_minus_cascade_rbf | -0.006048 | [-0.030457, 0.010155] | False |
| cascade_quantum_minus_classical_only | -0.010466 | [-0.039760, 0.006201] | False |
| quantum_only_minus_like_for_like/rbf_svm | -0.069075 | [-0.215808, 0.059370] | False |

- cascade_quantum_minus_cascade_rbf: unresolved by the paired 95% interval.
- cascade_quantum_minus_classical_only: unresolved by the paired 95% interval.
- quantum_only_minus_like_for_like/rbf_svm: unresolved by the paired 95% interval.

## Quantum seed variation

| Seed | Backend | AP |
|---:|---|---:|
| 42 | ideal | 0.361525 |
| 43 | ideal | 0.340813 |
| 44 | ideal | 0.337329 |
| 45 | ideal | 0.414821 |
| 46 | ideal | 0.253767 |

## Cascade

The quantum cascade's test AP (0.573691) was below classical only (0.583618) and the RBF cascade (0.579497).
At the frozen cost threshold, classical Stage 1 cost 307.91; full-strength XGBoost cost 153.60 on this test. Stage 1 was selected for validation AP, not test cost.
Quantum band: 986 transactions, including 5 frauds. RBF control band: 986 transactions, including 5 frauds.
The quantum band covered 98.6% of test transactions, so it provided little routing reduction on this synthetic split.
A small number of frauds in a band makes its comparison weak. The Stage-1 score is used if the quantum stage fails, times out, or triggers drift fallback.

## Other metrics

All thresholds and five seed results are in `results.json`.
The ideal state uses 16384 bytes per transaction at the selected qubit count.
Measured ideal training kernel and SVM fit: 0.097119 s. Measured one-transaction ideal scoring: 0.008473 s (preprocessing included).
The quadratic-form shortcut applies to ideal simulation. Hardware requires overlap circuits against support vectors per transaction; these ideal runtimes must not be presented as hardware runtimes.

## Limitations

The selected 10-qubit ideal fidelity kernel is classically easy to simulate. No quantum advantage is claimed.
The test set has 10 frauds; one more or fewer detected fraud changes recall by 10.0%. The cascade band has still fewer.
The ULB data, if provided, cover only two days and may not transfer to other fraud patterns. Synthetic results do not measure real fraud-detection accuracy.
Time-ordered split indices were saved, but a separate time-ordered performance run was not made. It needs its own isolated freeze and one-time test evaluation.
PCA on V1–V28 mostly selects high-variance directions; high variance need not be fraud-relevant.
Bandwidth tuning changes kernel concentration. If pairwise values crowd together, the classifier has little discrimination (Thanasilp et al.; Shaydulin and Wild).

## Circuit diagnostics

| Map | Qubits | Depth | Two-qubit gates |
|---|---:|---:|---:|
| angle | 8 | 4 | 0 |
| zz_default | 8 | 35 | 28 |
| zz_full | 8 | 71 | 112 |
| zz_linear | 8 | 35 | 28 |

| Gamma | Product mean/std | Qiskit default mean/std |
|---:|---:|---:|
| 0.1 | 0.856267 / 0.063248 | 0.068510 / 0.110450 |
| 0.25 | 0.440682 / 0.149247 | 0.005294 / 0.014446 |
| 0.5 | 0.092637 / 0.095600 | 0.004765 / 0.008289 |
| 1.0 | 0.011935 / 0.022151 | 0.005020 / 0.008655 |

Noisy Aer overlap study: 1024 shots, mean 0.278516, standard deviation 0.047213. Backend: **noisy**; these values are separate from ideal model results.

## Development scaling study

**Synthetic validation only; backend ideal.**

| Rows | Qubits | Seed | Fit s | Score s | Validation AP | Kernel bytes |
|---:|---:|---:|---:|---:|---:|---:|
| 500 | 8 | 42 | 0.0530 | 0.0992 | 0.333326 | 2000000 |
| 500 | 8 | 43 | 0.0423 | 0.1002 | 0.331417 | 2000000 |
| 500 | 8 | 44 | 0.0392 | 0.1030 | 0.325958 | 2000000 |
| 500 | 8 | 45 | 0.0398 | 0.1090 | 0.369699 | 2000000 |
| 500 | 8 | 46 | 0.0375 | 0.1044 | 0.334321 | 2000000 |
| 1000 | 8 | 42 | 0.1335 | 0.1159 | 0.350165 | 8000000 |
| 1000 | 8 | 43 | 0.1268 | 0.1144 | 0.341423 | 8000000 |
| 1000 | 8 | 44 | 0.1262 | 0.1118 | 0.338314 | 8000000 |
| 1000 | 8 | 45 | 0.1292 | 0.1148 | 0.336394 | 8000000 |
| 1000 | 8 | 46 | 0.1274 | 0.1140 | 0.309384 | 8000000 |
| 1500 | 8 | 42 | 0.2050 | 0.1234 | 0.338251 | 18000000 |
| 1500 | 8 | 43 | 0.2072 | 0.1243 | 0.321005 | 18000000 |
| 1500 | 8 | 44 | 0.2119 | 0.1347 | 0.339406 | 18000000 |
| 1500 | 8 | 45 | 0.2062 | 0.1229 | 0.339302 | 18000000 |
| 1500 | 8 | 46 | 0.2100 | 0.1253 | 0.324415 | 18000000 |
| 2000 | 8 | 42 | 0.3021 | 0.1455 | 0.339852 | 32000000 |
| 2000 | 8 | 43 | 0.2951 | 0.1303 | 0.341820 | 32000000 |
| 2000 | 8 | 44 | 0.2966 | 0.1301 | 0.304757 | 32000000 |
| 2000 | 8 | 45 | 0.2912 | 0.1300 | 0.302527 | 32000000 |
| 2000 | 8 | 46 | 0.2944 | 0.1483 | 0.304011 | 32000000 |
| 3000 | 8 | 42 | 0.5151 | 0.1557 | 0.310552 | 72000000 |
| 3000 | 8 | 43 | 0.5308 | 0.1632 | 0.310552 | 72000000 |
| 3000 | 8 | 44 | 0.5140 | 0.1590 | 0.310552 | 72000000 |
| 3000 | 8 | 45 | 0.5146 | 0.1558 | 0.310552 | 72000000 |
| 3000 | 8 | 46 | 0.5213 | 0.1560 | 0.310552 | 72000000 |
| 1500 | 4 | 42 | 0.0537 | 0.0232 | 0.187167 | 18000000 |
| 1500 | 6 | 42 | 0.0641 | 0.0318 | 0.195643 | 18000000 |
| 1500 | 8 | 42 | 0.2062 | 0.1277 | 0.338251 | 18000000 |
| 1500 | 10 | 42 | 0.8977 | 0.5810 | 0.601031 | 18000000 |

| Nyström landmarks | Rows | Fit s | Score s | Validation AP |
|---:|---:|---:|---:|---:|
| 50 | 3000 | 0.3465 | 0.0950 | 0.316872 |
| 100 | 3000 | 0.3660 | 0.0907 | 0.319732 |
| 200 | 3000 | 0.4149 | 0.1035 | 0.323115 |
| 300 | 3000 | 0.4832 | 0.0965 | 0.323509 |
