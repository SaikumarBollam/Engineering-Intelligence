# Optimization Intelligence Workflow

Use this workflow when improving runtime performance, memory/CPU/GPU utilization, network latency, database query speed, concurrency, scalability, infrastructure cost, reliability, or developer productivity.

Load the relevant domain reference (`software-engineering.md`, `ai-infrastructure.md`, or `infrastructure-and-ops.md`). Record results using [optimization-benchmark.md](../assets/templates/optimization-benchmark.md).

## Measurement-First Procedure

1. **Define the target metric and SLO**: Specify exact units and percentiles (e.g., p95 latency in ms, throughput in req/s or tokens/s, RSS in MB, TTFT/ITL, query duration, \$/1M tokens, CI build time).
2. **Establish a reproducible baseline**: Measure the unmodified system under realistic, repeatable load. Record hardware, runtime versions, dataset size, concurrency, and warm-up vs. steady state.
3. **Profile to locate the real bottleneck**: Do not guess. Use the right profiler for the layer:
   - **Database**: `EXPLAIN (ANALYZE, BUFFERS)`, slow query logs, lock/wait stats, index selectivity.
   - **CPU / Runtime**: Flamegraphs, language profilers (`cProfile`/`py-spy`, `pprof`, `perf`, Node `--prof`/heap snapshots, `dotnet-trace`).
   - **Memory**: Allocation trackers, GC pause logs, heap diffs, RSS/PSS, leak checks.
   - **GPU / AI Inference**: NVIDIA Nsight Systems/Compute, kernel occupancy, roofline (compute-bound vs. memory-bandwidth-bound), KV cache utilization, batch size, prefill vs. decode split.
   - **Network / Distributed**: Distributed traces, connection pooling, DNS/TLS handshakes, serialization overhead, payload size, fan-out amplification.
4. **Formulate a bottleneck hypothesis**: Quantify the theoretical ceiling (Amdahl's law, I/O vs. CPU vs. bandwidth limits) so effort targets the dominant cost.
5. **Apply one targeted change at a time**: Keep optimizations isolated so each impact is attributable and reversible. Preserve correctness and API contracts.
6. **Re-benchmark under identical conditions**: Compare before vs. after across multiple runs (median, p95, p99, error rate, resource usage). Verify output equivalence with tests.
7. **Evaluate trade-offs**: Check whether latency gains increased memory, cost, tail variance, code complexity, or failure modes. Discard optimizations that fail to pay for their complexity.
8. **Document and protect against regressions**: Record baseline, change, measurements, and residual bottlenecks; add benchmarks or regression alerts where warranted.

## Hard Rules

- **Measure before and after.** Never claim a performance improvement without concrete measurements.
- **Correctness before speed.** Verify outputs match before accepting a faster path.
- **Avoid premature optimization.** Optimize proven bottlenecks, not hypothetical micro-costs.

## Verification Checklist

- [ ] Baseline and post-change metrics collected under identical conditions.
- [ ] Real bottleneck identified via profiling/traces (not intuition).
- [ ] Correctness tests pass after optimization.
- [ ] Trade-offs (complexity, memory, cost, tail latency) honestly reported.
