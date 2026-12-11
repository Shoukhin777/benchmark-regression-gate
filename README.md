# benchmark-regression-gate

Created and owned by Shoukhin.

Compare repeated benchmark samples with a median-based regression threshold and minimum sample-count gate.

## Usage (Python 3.10+)

```sh
python tool.py comparison.json
python -m unittest -v
```

Example JSON input:

```json
{
  "baseline": [
    100,
    102,
    98,
    101,
    99
  ],
  "candidate": [
    96,
    97,
    95,
    98,
    96
  ],
  "direction": "higher",
  "max_regression_percent": 5,
  "min_samples": 5
}
```

All samples must be finite positive numeric values; booleans and zero are rejected. Higher-is-better and lower-is-better metrics are supported. Regression is the percentage change in the unfavorable direction relative to the baseline median; a negative regression indicates an improvement. Pass when regression is at most the stated tolerance. Exit 0 for pass, 1 for regression and 2 for invalid or insufficient samples. This is a deterministic engineering gate, not a statistical significance test. Samples should come from comparable hardware, workload and environmental conditions. Input values and results may be sensitive; publish synthetic examples only.

## License
MIT. See LICENSE.
