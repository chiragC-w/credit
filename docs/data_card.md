# Data card

Data type: **SYNTHETIC - not ULB data**.

Rows after exact deduplication: 5000. Fraud rows: 50. Exact duplicates removed: 0, including 0 frauds.

Source SHA-256: `79ab98010f044cd7baafd6431a2242a9eb5d28afc76331e31ff22807ac6ccb41` (generated CSV content for synthetic data, raw file for ULB). Missing/nonfinite values: none after validation.

The split is stratified 60/20/20 with seed 42; indices are saved and reused. A separate time ordered 60/20/20 split is saved for robustness. No validation or test resampling occurs.

`Time` is elapsed seconds from the first transaction, **not actual clock time**. Its sine/cosine transform uses a 24-hour period. `Amount` is transformed with log1p.

The always-legitimate accuracy computed from this dataset is 0.990000.
