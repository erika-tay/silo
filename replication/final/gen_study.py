import json, os, sys
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
orders = {1:"WCS",2:"CSW",3:"SWC",4:"WSC",5:"SCW",6:"CWS"}
pol = {"W":"wait","C":"cooperative","S":"linux-signal"}
cpus = [0,1,2,3,4,5,6,7]
for series, interval in (("main",10000),("control",1)):
    for seed, order in orders.items():
        cfg = {
          "name": f"{series}-seed{seed}",
          "format": "queued",
          "policy": "wait",
          "yield_interval": interval,
          "variants": [{"workers":8,"warehouses":8,"policy":pol[c],
                        "worker_cpus":cpus,"producer_cpu":8,"numa_node":0} for c in order],
          "repeats": 1,
          "phases_s": {"warmup":5,"measurement":30,"drain_limit":30},
          "timeout_s": 900,
          "queue": {"first_seed":seed,"interval_us":1000,"batch_per_worker":4,
                    "global_capacity_per_worker":4,"worker_capacity":4,
                    "q2_variant":"q2_min_stock_v1"},
          "starvation_threshold": 100
        }
        with open(os.path.join(out, f"{series}-seed{seed}.json"),"w") as f:
            json.dump(cfg, f, indent=2)
print("wrote", len(os.listdir(out)), "configs")
