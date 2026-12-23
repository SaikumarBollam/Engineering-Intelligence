# AI Systems Engineering Workflow

Use this workflow for production AI applications and inference systems, including LLM serving, retrieval, agents, GPU workloads, and model-backed APIs.

## 1. Establish workload requirements
Capture model/artifact identity and provenance; request and token distributions; concurrency and traffic peaks; quality requirements; SLOs for availability, TTFT, ITL/TPOT, end-to-end latency, throughput, and errors; hardware, memory, network, and budget; and data sensitivity, tenancy, and retention constraints.

Do not assume a benchmark from another model, hardware generation, batch size, or request distribution predicts this workload.

## 2. Map the serving path
Trace ingress, authentication, routing, tokenization, scheduling, prefill, decode, KV-cache allocation, sampling, streaming, post-processing, and telemetry. For retrieval or agents, include embedding, reranking, tool dispatch, external dependencies, and orchestration. Identify queueing, copies, synchronization, serialization, network hops, cache misses, and failure boundaries.

## 3. Establish a reproducible baseline
Record commit, image, runtime and driver versions, model revision, serving configuration, hardware, workload generator, warm-up, duration, and measurement method. Measure TTFT and end-to-end latency percentiles, ITL/TPOT, requests and output tokens per second, GPU utilization and memory, KV-cache occupancy, CPU/host/network/queue metrics, errors, and cost per successful task. Repeat runs and report variance.

## 4. Form bottleneck hypotheses
Classify likely limits as compute, memory bandwidth/capacity, scheduling, host overhead, networking, storage, or dependency-bound. Use profilers and traces; utilization alone does not prove a bottleneck. For GPU work inspect kernel timelines, occupancy, memory transactions, launch overhead, synchronization, and roofline position using tools supported by the target stack.

## 5. Change one variable at a time
Candidate areas include batching, admission control, sequence packing, KV-cache policy, prefix caching, quantization, speculative decoding, kernel fusion, parallelism, interconnect topology, and prefill/decode disaggregation. State the hypothesis, expected metric movement, quality and operational trade-offs; preserve a known-good configuration; run correctness and quality evaluations before performance comparisons.

## 6. Validate distributed and failure behavior
Test overload, slow workers, node loss, network partition, cache pressure, model load failure, cancellation, retries, and graceful shutdown. Check backpressure and bounded queues. Ensure retries do not duplicate side effects. Verify tenant isolation for prompts, retrieval indexes, caches, logs, and artifacts.

## 7. Secure the AI system
Threat-model model artifacts, adapters, datasets, prompts, retrieval content, tools, plugin/MCP servers, and telemetry. Enforce least privilege, egress restrictions, authentication, quotas, secret redaction, and approval for consequential tool actions. Treat retrieved documents and model output as untrusted data.

## 8. Report and operate
Provide a reproducible benchmark report, configuration diff, quality comparison, operational risks, rollback steps, and monitoring plan. Report actual measurements and test status; never claim a target was met without evidence.
