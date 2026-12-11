# Created and owned by Shoukhin.
"""Compare idle and loaded RTT distributions without running probes."""
import argparse
import json
import math
from statistics import median

MAX_SAMPLES=100000

def summarize(values,minimum):
    if not isinstance(values,list) or len(values)>MAX_SAMPLES:
        raise ValueError("invalid sample array")
    good=[]
    for v in values:
        if v is None:continue
        if type(v) not in (int,float) or not math.isfinite(v) or not 0<=v<=10**12:
            raise ValueError("invalid RTT")
        good.append(v)
    good.sort()
    n=len(good)
    total=len(values)
    return {"sample_count":total,"successful_count":n,"loss_count":total-n,
            "loss_percent":100*(total-n)/total if total else None,
            "median_ms":median(good) if n else None,
            "p95_ms":good[(95*n+99)//100-1] if n else None,
            "sufficient":n>=minimum}

def compare(data):
    if not isinstance(data,dict):raise ValueError("object required")
    minimum=data.get("minimum_successes",5)
    if type(minimum) is not int or not 1<=minimum<=MAX_SAMPLES:
        raise ValueError("invalid minimum successful samples")
    idle=summarize(data.get("idle"),minimum)
    rows={}
    for name in ("download","upload"):
        if name not in data:continue
        row=summarize(data[name],minimum)
        enough=idle["sufficient"] and row["sufficient"]
        row.update(comparable=enough,
                   median_excess_ms=row["median_ms"]-idle["median_ms"] if enough else None,
                   p95_excess_ms=row["p95_ms"]-idle["p95_ms"] if enough else None)
        rows[name]=row
    if not rows:raise ValueError("at least one loaded phase required")
    return {"minimum_successes":minimum,"idle":idle,"loaded":rows,
            "all_phases_comparable":all(r["comparable"] for r in rows.values())}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:data=json.load(f)
        print(json.dumps(compare(data),indent=2,allow_nan=False))
    except (OSError,ValueError,OverflowError):p.error("invalid measurement inventory")
if __name__=="__main__":main()
