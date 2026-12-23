# Concurrency and Performance Engineering

Load when diagnosing CPU, memory, scheduling, parallelism, contention, latency, throughput, or regressions.

## Concurrency model

- Processes: isolated address spaces; IPC and lifecycle have costs.
- Threads: shared memory and lower communication overhead; races and synchronization hazards.
- Async/event loops: efficient I/O multiplexing; CPU-bound work blocks the loop unless offloaded.
- Thread pools: bound blocking work; queue saturation and starvation must be observable.
- Atomics, locks, semaphores: choose based on invariants and contention; lock-free is not automatically faster.
- Lock-free algorithms: require memory-order correctness, ABA handling, and rigorous tests.
- Memory models: define visibility and ordering guarantees for a language/runtime; do not infer safety from one CPU.

## Correctness hazards

Define and test race conditions, deadlocks, livelock, starvation, priority inversion, cancellation races, reentrancy, and shared mutable state. Establish lock ordering and ownership. Use structured concurrency or explicit task lifetimes where supported.

## Performance method

1. Define user-visible metrics and representative workload.
2. Capture reproducible baseline and environment.
3. Profile before changing code; identify hot paths and allocation/lock/network costs.
4. Form one bottleneck hypothesis and change one variable.
5. Re-run correctness, load, and regression tests under comparable conditions.
6. Report distributions and uncertainty, not only averages.
7. Keep rollback simple and monitor after rollout.

Measure p50/p95/p99 latency, throughput, errors, CPU, memory/allocations, GC pauses, queue depth, lock wait, I/O, network, and cost. Use flame graphs, profilers, heap tools, and load generators appropriate to the runtime.

## Benchmark integrity

Record commit, compiler/runtime, dependency versions, hardware, OS/kernel, configuration, dataset/workload, warm-up, duration, concurrency, and measurement method. Avoid coordinated omission and unrealistic closed-loop load when production arrivals are open-loop. Repeat runs and report variance.

## Load test types

- Load: expected traffic.
- Stress: beyond expected capacity to find failure behavior.
- Spike: abrupt traffic changes.
- Soak: long duration to expose leaks and resource drift.
- Scalability: vary load/resources systematically to identify efficiency.

Do not optimize before correctness and baseline. Do not trade security, durability, consistency, or tail latency without explicit acceptance. A microbenchmark is not an end-to-end production result.
