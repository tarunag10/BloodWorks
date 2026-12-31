#!/usr/bin/env python3
"""Python implementation of the template engine (same algorithm) for comparison.

Run: python3 bench_baseline.py [n]
Prints the same JSON shape as `bloodstack bench n`.
"""
import bisect, json, sys, time

class Store:
    def __init__(self):
        self.keys = []
        self.vals = []
    def put(self, k, v):
        i = bisect.bisect_left(self.keys, k)
        if i < len(self.keys) and self.keys[i] == k:
            self.vals[i] = v
            return False
        self.keys.insert(i, k)
        self.vals.insert(i, v)
        return True
    def get(self, k):
        i = bisect.bisect_left(self.keys, k)
        if i < len(self.keys) and self.keys[i] == k:
            return self.vals[i]
        return None
    def scan(self, prefix):
        i = bisect.bisect_left(self.keys, prefix)
        out = []
        while i < len(self.keys) and self.keys[i].startswith(prefix):
            out.append((self.keys[i], self.vals[i]))
            i += 1
        return out

def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 50000
    keys = [f"key/{i}" for i in range(n)]
    t0 = time.perf_counter_ns()
    s = Store()
    for i in range(n):
        s.put(keys[i], f"value-{i}")
    t1 = time.perf_counter_ns()
    hits = 0
    for i in range(n):
        if s.get(keys[i]) is not None:
            hits += 1
    t2 = time.perf_counter_ns()
    rows = s.scan("key/")
    t3 = time.perf_counter_ns()
    print(json.dumps({"n": n, "hits": hits, "rows": len(rows), "put_ns": t1 - t0, "get_ns": t2 - t1, "scan_ns": t3 - t2}))

if __name__ == "__main__":
    main()
