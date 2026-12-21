# Optimization Benchmark Report: <Target>

- **Date:** `YYYY-MM-DD`
- **Target Metric / SLO:** `<metric, unit, percentile, target>`
- **Workload & Environment:** `<hardware, OS, runtime, dataset size, concurrency>`

## 1. Bottleneck Hypothesis

- **Profiler / Evidence:** `<EXPLAIN ANALYZE, flamegraph, Nsight, heap diff>`
- **Dominant Constraint:** `CPU` | `Memory` | `HBM Bandwidth` | `Disk I/O` | `Network` | `Lock Contention` | `DB Scan`
- **Theoretical Ceiling:** `<Amdahl's law / roofline estimate>`

## 2. Change Applied

Describe the single isolated change made and confirm behavioral equivalence.

## 3. Before vs. After Measurements

| Metric | Baseline (Before) | Candidate (After) | Delta | Notes / Variance |
| :--- | ---: | ---: | ---: | :--- |
| Median latency | | | | |
| p95 latency | | | | |
| p99 latency | | | | |
| Throughput | | | | |
| Memory / VRAM | | | | |
| Error rate | | | | |
| Estimated Cost | | | | |

## 4. Trade-Offs & Correctness Check

- **Correctness Tests:** `<exact command & result>`
- **New Complexity / Risks:** `<memory trade-off, cache staleness, tail variance>`
- **Verdict:** `Keep` | `Revert` | `Iterate`
