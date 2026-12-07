import csv, glob, os, statistics, sys
root = sys.argv[1]
rows = []
for p in sorted(glob.glob(os.path.join(root, "*-seed*", "per-type.csv"))):
    series, seed = os.path.basename(os.path.dirname(p)).split("-seed")
    for r in csv.DictReader(open(p)):
        r["series"], r["seed"] = series, int(seed)
        rows.append(r)
def f(r, k):
    try: return float(r[k])
    except (KeyError, ValueError): return float("nan")
out = []
groups = {}
for r in rows:
    groups.setdefault((r["series"], r["policy"], r["type"]), []).append(r)
for (s, pol, typ), rs in sorted(groups.items()):
    p99 = [f(r, "end_to_end_p99_us") for r in rs]
    p999 = [f(r, "end_to_end_p99_9_us") for r in rs]
    thr = [f(r, "window_throughput_txn_s") for r in rs]
    rej = [f(r, "rejected") for r in rs]
    low = sum(1 for r in rs if r.get("end_to_end_p99_9_low_sample") == "True")
    out.append({
        "series": s, "policy": pol, "type": typ, "runs": len(rs),
        "p99_us_median": statistics.median(p99), "p99_us_min": min(p99), "p99_us_max": max(p99),
        "p99.9_us_median": statistics.median(p999), "p99.9_low_sample_runs": low,
        "throughput_txn_s_mean": statistics.mean(thr),
        "throughput_sd": statistics.stdev(thr) if len(thr) > 1 else 0.0,
        "rejected_mean": statistics.mean(rej),
        "end_to_end_n_mean": statistics.mean(f(r, "end_to_end_n") for r in rs)})
if not out:
    sys.exit("no per-type.csv found under " + root)
with open(os.path.join(root, "summary.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(f"{'series':8}{'policy':14}{'type':9}{'runs':>5}{'p99 med':>10}{'min':>9}{'max':>9}{'thr/s':>10}{'rej':>7}")
for o in out:
    print(f"{o['series']:8}{o['policy']:14}{o['type']:9}{o['runs']:>5}{o['p99_us_median']:>10.1f}{o['p99_us_min']:>9.1f}{o['p99_us_max']:>9.1f}{o['throughput_txn_s_mean']:>10.0f}{o['rejected_mean']:>7.1f}")
print("wrote", os.path.join(root, "summary.csv"))
