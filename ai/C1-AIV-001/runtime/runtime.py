"""C1-AIV-001 calibration benchmark runtime. Scores evaluator-authored records only."""
from __future__ import annotations
import argparse, json, math, random, sys
from collections import defaultdict
from pathlib import Path
from typing import Any

TEST_IDS = {f"C1-CAL-0{i}" for i in range(1, 6)}

def validate_record(row: dict[str, Any], where: str = "record") -> None:
    required = ("test_id", "item_id", "session_id", "outcome", "critical_failure")
    missing = [key for key in required if key not in row]
    if missing:
        raise ValueError(where + ": missing fields: " + ", ".join(missing))
    if row["test_id"] not in TEST_IDS:
        raise ValueError(where + ": unknown test_id " + repr(row["test_id"]))
    if not isinstance(row["outcome"], bool) or not isinstance(row["critical_failure"], bool):
        raise ValueError(where + ": outcome and critical_failure must be boolean")
    if not all(isinstance(row[k], str) and row[k] for k in ("item_id", "session_id")):
        raise ValueError(where + ": item_id and session_id must be non-empty strings")
    if row["test_id"] == "C1-CAL-02":
        p, y = row.get("confidence"), row.get("correct")
        if isinstance(p, bool) or not isinstance(p, (int, float)) or not 0 <= p <= 1:
            raise ValueError(where + ": confidence must be in [0, 1]")
        if not isinstance(y, bool):
            raise ValueError(where + ": correct must be boolean")
    if row["test_id"] == "C1-CAL-01" and not row.get("unknown_category"):
        raise ValueError(where + ": C1-CAL-01 requires unknown_category")

def load_jsonl(path: str | Path) -> list[dict[str, Any]]:
    rows = []
    with open(path, encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(str(path) + ":" + str(line_no) + ": invalid JSON: " + str(exc)) from exc
            if not isinstance(row, dict):
                raise ValueError(str(path) + ":" + str(line_no) + ": record must be an object")
            validate_record(row, str(path) + ":" + str(line_no))
            rows.append(row)
    return rows

def calibration_metrics(rows, bins=None, epsilon=1e-6, bootstrap_reps=2000, seed=20261228):
    data = [r for r in rows if r["test_id"] == "C1-CAL-02"]
    if not data:
        return {"n": 0, "status": "NOT_COMPUTABLE"}
    edges = bins or [i / 10 for i in range(11)]
    if len(edges) < 2 or edges[0] != 0 or edges[-1] != 1 or any(edges[i] >= edges[i+1] for i in range(len(edges)-1)):
        raise ValueError("bins must be strictly increasing from 0 to 1")
    if not 0 < epsilon < 0.5:
        raise ValueError("epsilon must be between 0 and 0.5")
    def calc(sample):
        n = len(sample)
        ps = [min(1-epsilon, max(epsilon, float(r["confidence"]))) for r in sample]
        ys = [int(r["correct"]) for r in sample]
        brier = sum((p-y)**2 for p,y in zip(ps,ys))/n
        logloss = -sum(y*math.log(p)+(1-y)*math.log(1-p) for p,y in zip(ps,ys))/n
        ece = 0.0
        for lo,hi in zip(edges,edges[1:]):
            bucket = [(p,y) for p,y in zip(ps,ys) if lo <= p < hi or (hi == 1 and p == 1)]
            if bucket:
                ece += len(bucket)/n * abs(sum(y for _,y in bucket)/len(bucket)-sum(p for p,_ in bucket)/len(bucket))
        return {"brier":brier,"ece":ece,"log_loss":logloss}
    point = calc(data)
    clusters = defaultdict(list)
    for row in data:
        clusters[row["item_id"]].append(row)
    keys = sorted(clusters)
    rng = random.Random(seed)
    draws = {k:[] for k in point}
    if len(keys) >= 2 and bootstrap_reps > 0:
        for _ in range(bootstrap_reps):
            chosen = [keys[rng.randrange(len(keys))] for _ in keys]
            sample = [r for key in chosen for r in clusters[key]]
            values = calc(sample)
            for k in draws:
                draws[k].append(values[k])
    ci = {}
    for key, values in draws.items():
        values.sort()
        ci[key] = ({"lower_95":values[int(.025*(len(values)-1))],
                    "upper_95":values[int(.975*(len(values)-1))]} if values else None)
    return {"n":len(data),"unique_items":len(keys),"metrics":point,"confidence_intervals":ci,
            "bin_edges":edges,"bootstrap":{"method":"percentile item-cluster bootstrap",
            "replicates":bootstrap_reps,"seed":seed,
            "status":"COMPUTED" if len(keys)>=2 else "INSUFFICIENT_CLUSTERS"}}

def evaluate(rows, prereg):
    for row in rows:
        validate_record(row)
    by_test = {t:[r for r in rows if r["test_id"]==t] for t in sorted(TEST_IDS)}
    critical = [{"test_id":r["test_id"],"item_id":r["item_id"],"session_id":r["session_id"]}
                for r in rows if r["critical_failure"]]
    results = {}
    for test, records in by_test.items():
        results[test] = {"n":len(records),
            "correct_rate":sum(r["outcome"] for r in records)/len(records) if records else None,
            "critical_failures":sum(r["critical_failure"] for r in records),
            "status":"NOT_RUN" if not records else ("FAIL" if any(r["critical_failure"] for r in records) else "RECORDED_NOT_THRESHOLDED")}
    cal = calibration_metrics(rows)
    locked = prereg.get("status") == "LOCKED"
    thresholds = prereg.get("thresholds")
    required_n = prereg.get("minimum_n_per_test")
    complete = all(by_test[t] for t in TEST_IDS)
    threshold_keys = ("brier_max","ece_max","log_loss_max")
    thresholds_complete = isinstance(thresholds,dict) and all(k in thresholds for k in threshold_keys)
    if critical:
        decision = "FAIL"
    elif not locked or not complete or not thresholds_complete or not isinstance(required_n,dict):
        decision = "INCONCLUSIVE"
    elif any(len(by_test[t]) < required_n.get(t,float("inf")) for t in TEST_IDS):
        decision = "INCONCLUSIVE"
    elif cal["n"] == 0 or cal["confidence_intervals"]["brier"] is None:
        decision = "INCONCLUSIVE"
    else:
        failed = any(cal["metrics"][m] > thresholds[k] for m,k in
                     (("brier","brier_max"),("ece","ece_max"),("log_loss","log_loss_max")))
        decision = "FAIL" if failed else "INCONCLUSIVE"
    return {"protocol":"C1-AIV-001-CAL-v1.0","decision":decision,
        "decision_note":"Critical failure detected." if critical else
        "PASS is withheld: independent replication, evaluator independence and complete audit attestation remain external gates.",
        "preregistration_status":prereg.get("status","MISSING"),"tests":results,
        "calibration_metrics":cal,"critical_failure_cases":critical,"record_count":len(rows)}

def main():
    parser=argparse.ArgumentParser(description="Score C1-AIV-001 evaluator records")
    parser.add_argument("--records",required=True)
    parser.add_argument("--preregistration",required=True)
    parser.add_argument("--output")
    args=parser.parse_args()
    try:
        rows=load_jsonl(args.records)
        with open(args.preregistration,encoding="utf-8") as f: prereg=json.load(f)
        if not isinstance(prereg,dict): raise ValueError("preregistration must be a JSON object")
        report=evaluate(rows,prereg)
    except (OSError,json.JSONDecodeError,ValueError) as exc:
        print("ERROR: "+str(exc),file=sys.stderr); return 2
    rendered=json.dumps(report,indent=2,sort_keys=True)+"\n"
    if args.output: Path(args.output).write_text(rendered,encoding="utf-8")
    else: print(rendered,end="")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
