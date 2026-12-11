# Created and owned by Shoukhin.
"""Evaluate benchmark changes without running benchmarks."""
import argparse
import json
import math
import statistics
import sys

def _finite(value):
    if type(value) not in (int,float):
        raise ValueError("numeric value required")
    try:
        v=float(value)
    except OverflowError:
        raise ValueError("nonfinite number") from None
    if not math.isfinite(v):
        raise ValueError("nonfinite number")
    return v

def _samples(values,minimum):
    if not isinstance(values,list) or len(values)<minimum:
        raise ValueError("insufficient samples")
    result=[_finite(v) for v in values]
    if any(v<=0 for v in result):
        raise ValueError("samples must be positive")
    return result

def _median(values):
    s=sorted(values)
    mid=len(s)//2
    # Averaging this way avoids overflow for large positive values.
    return s[mid] if len(s)%2 else s[mid-1]+(s[mid]-s[mid-1])/2

def compare(baseline,candidate,direction,max_regression_percent,min_samples=5):
    if direction not in ("higher","lower"):
        raise ValueError("invalid metric direction")
    if type(min_samples) is not int or min_samples<2:
        raise ValueError("minimum sample count must be at least two")
    tolerance=_finite(max_regression_percent)
    if tolerance<0:
        raise ValueError("negative tolerance")
    before=_samples(baseline,min_samples)
    after=_samples(candidate,min_samples)
    b,c=_median(before),_median(after)
    change=(c-b)/b*100
    regression=-change if direction=="higher" else change
    if not math.isfinite(regression):
        raise ValueError("relative change exceeds numeric range")
    return {"passed":regression<=tolerance,
            "direction":direction,"baseline_count":len(before),
            "candidate_count":len(after),"baseline_median":b,
            "candidate_median":c,"regression_percent":regression,
            "max_regression_percent":tolerance}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            data=json.load(f)
        if not isinstance(data,dict):
            raise ValueError("object required")
        result=compare(data.get("baseline"),data.get("candidate"),
                       data.get("direction"),data.get("max_regression_percent"),
                       data.get("min_samples",5))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (OSError,ValueError):
        p.error("invalid comparison or insufficient samples")
    return 0 if result["passed"] else 1
if __name__=="__main__":
    sys.exit(main())
