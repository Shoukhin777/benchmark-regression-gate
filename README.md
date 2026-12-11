# benchmark-regression-gate

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Compare repeated performance measurements to catch regressions using medians and a configurable tolerance.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Baseline and candidate samples, direction, tolerance and minimum count |
| Output | Pass/fail gate and median-based regression percentage |
| Limits | Not a statistical significance test; comparable measurements are required. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py comparison.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Benchmark #Ci #Performance #Python #RegressionTesting #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
