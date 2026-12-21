# AI Infrastructure & GPU Serving Reference

**Research baseline:** `2026-12-20` | Load when designing, debugging, or optimizing GPU workloads, LLM inference serving, CUDA kernels, or distributed inference clusters.

## 1. Performance First Principles (Roofline Model)

LLM inference has two fundamentally different phases:

- **Prefill (Prompt processing)**: Processes all input tokens in parallel. Typically **compute-bound**; governs **Time-to-First-Token (TTFT)**.
- **Decode (Token generation)**: Generates one token per step sequentially while reading model weights and KV cache from HBM. Typically **memory-bandwidth-bound** at low/moderate batch sizes; governs **Inter-Token Latency (ITL)** and tokens/sec.

Measure arithmetic intensity, GPU SM utilization, HBM bandwidth utilization, and KV cache occupancy before selecting an optimization.

## 2. Serving Engines Comparison (`CORROBORATED`)

| Engine | Core Strength | Trade-offs | Best Fit |
| :--- | :--- | :--- | :--- |
| **vLLM** | PagedAttention, continuous batching, broad hardware support (NVIDIA, AMD ROCm, TPU, CPU), rapid day-zero model support | Slightly less aggressive static fusion than compiled engines | Default open-source production engine; multi-hardware fleets |
| **TensorRT-LLM** | Static graph compilation, aggressive kernel fusion, tuned FP8/INT4 paths on NVIDIA GPUs | Long compilation step; NVIDIA hardware lock-in; slower new-model onboarding | High-volume, stable models on all-NVIDIA hardware needing peak efficiency |
| **SGLang** | **RadixAttention** automatic radix-tree prefix KV cache reuse, fast constrained/structured decoding | Smaller ecosystem for niche hardware backends | Multi-turn agents, RAG, tool-calling loops, heavy shared prefixes |
| **NVIDIA Triton (+ Dynamo)** | Enterprise multi-model serving, pipelines (LLM + embeddings + reranker), orchestration across distributed GPU pools | Higher configuration and ops complexity | Enterprise fleets serving heterogeneous model pipelines |

## 3. Memory, KV Cache & Quantization

- **PagedAttention**: Partitions KV cache into fixed-size virtual blocks, eliminating contiguous-allocation fragmentation and raising batch concurrency.
- **Prefix caching / RadixAttention**: Reuses KV blocks for shared system prompts, few-shot examples, and multi-turn conversation histories.
- **Chunked prefill**: Interleaves large prompt chunks with decode iterations to limit head-of-line stalls and smooth ITL jitter.
- **KV cache quantization (FP8/INT8)**: Reduces KV footprint for long-context workloads; always validate accuracy/perplexity regressions on your actual eval suite (`EXPERIMENTAL` for sensitive reasoning tasks unless benchmarked).
- **Weight quantization**:
  - **FP8**: Strong accuracy/throughput balance on Hopper+ Tensor Cores.
  - **INT8 / INT4 (AWQ, GPTQ)**: Lowers VRAM footprint and HBM read pressure; measure quality degradation on domain benchmarks, especially code, math, and tool-calling JSON compliance.

## 4. Disaggregated Prefill-Decode Serving

- **When to use**: High-concurrency production clusters with long prompts and strict dual SLAs (low TTFT + smooth ITL).
- **How it works**: Separates prefill and decode onto dedicated GPU pools and transfers computed KV cache over high-bandwidth fabrics (NVLink, InfiniBand, RDMA, or NIXL transfer layers).
- **Trade-offs**: Eliminates prefill-induced decode stalls and allows asymmetric tuning/quantization, but adds routing, KV transfer latency, failure handling, and capacity-balancing complexity. Do not adopt on small single-node deployments.

## 5. Distributed Inference, CUDA & NCCL

- **Parallelism strategies**:
  - **Tensor Parallelism (TP)**: Splits layers intra-node across high-bandwidth NVLink; sensitive to all-reduce latency.
  - **Pipeline Parallelism (PP)**: Splits layers across nodes; improves memory capacity but adds bubble overhead and latency.
  - **Expert Parallelism (EP)**: Used for MoE models; requires balanced routing and fast all-to-all interconnects.
- **NCCL debugging**: Check topology (`nvidia-smi topo -m`), IB/RDMA interface binding, `NCCL_DEBUG=INFO` (only while reproducing), hung collectives, and mismatched library/driver versions.
- **CUDA fundamentals**: Optimize memory coalescing, shared memory bank conflicts, warp divergence, and occupancy; validate kernel changes with **Nsight Systems** (timeline/launch overhead) and **Nsight Compute** (roofline/SM bottlenecks).

## 6. Kubernetes GPU Workloads

- Use **NVIDIA GPU Operator** for drivers, device plugin, and DCGM metrics export.
- Match isolation to workload: **MIG** for strict hardware-fault/memory isolation on multi-tenant GPUs; time-slicing only for non-critical dev/low-burst workloads.
- Use **Dynamic Resource Allocation (DRA)** where supported by your Kubernetes version (verify maturity on your cluster—features vary across minor releases).
- Configure topology-aware scheduling, GPU-memory-aware readiness probes, generous model-load `startupProbe` timeouts, and cost/utilization alerts (avoid paying for idle H100/B200 VRAM).
