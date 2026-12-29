# Empirical studies

[← README](../README.md) · 17 entries, newest first

_Measurement studies and analyses of how LLMs write kernels._

## 2026

- **Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.06798)
  - **Institution:** NVIDIA
  - **Type:** Empirical study · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench, FlashInfer-Bench, CUDABench
- **Agent Memory Scaling Laws for Verified Trainium Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.04978)
  - **Institution:** AWS, Princeton University
  - **Type:** Empirical study · **Kernel:** `Rust` `NKI` · **Hardware:** AWS Neuron
- **Understanding the Impact of Tolerance Threshold in Automated GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.40607)
  - **Institution:** Chinese University of Hong Kong, East China Normal University
  - **Type:** Empirical study · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **The Price of Control: An Empirical Study of Programming Representations and Profiling for LLM-Driven GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.39995) [![Stars](https://img.shields.io/github/stars/taratt/kernelscape)](https://github.com/taratt/kernelscape)
  - **Institution:** University of Toronto
  - **Type:** Empirical study · **Kernel:** `Triton` `CuTe` `CUDA` `PTX` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Beyond Speedups: Capability, Correctness, and Coverage in Agentic Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.15895) [![Blog](https://img.shields.io/badge/Blog-Gimlet_Labs-blue)](https://gimletlabs.ai/blog/beyond-speedups-agentic-kernel-generation)
  - **Institution:** Gimlet Labs
  - **Type:** Empirical study · **Kernel:** `HIP` · **Hardware:** NVIDIA, AMD · **Benchmark:** KernelBench
- **KernelMutate: Mutation-Guided Validation of Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.15441) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/ZIYUANLI-star/KernelMutate)
  - **Institution:** Southeast University, Beijing Tongming Lake Information Technology Application Innovation Center, University of Texas at Dallas, Fudan University, Peking University
  - **Type:** Empirical study · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **KernelAudit: Contract-Aware Auditing of Validators for LLM-Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.15506) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/ZIYUANLI-star/KernelAudit)
  - **Institution:** Southeast University, Beijing Tongming Lake Information Technology Application Innovation Center, University of Texas at Dallas, Fudan University, Peking University
  - **Type:** Empirical study · **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBenchX, TritonBench, robust-kbench
- **Correct First, Fast Second: What a Local 7B Code Model Can and Cannot Do for GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.12079) [![Stars](https://img.shields.io/github/stars/pango0/KernelBench-Agentic)](https://github.com/pango0/KernelBench-Agentic)
  - **Institution:** National Taiwan University
  - **Type:** Empirical study · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **JustGoal: With Only a Goal, the AI Baseline Is Above the Expert Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.36434) [![Stars](https://img.shields.io/github/stars/OpenBMB/JustGoal)](https://github.com/OpenBMB/JustGoal)
  - **Institution:** Tsinghua University, ModelBest, Harbin Institute of Technology, University of Chinese Academy of Sciences
  - **Type:** Empirical study · **Kernel:** `Triton` `CUDA` `CuTe` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **What Language Should LLMs Write GPU Kernels In? Disentangling Abstraction Level from Resource Level** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://openreview.net/forum?id=9Ppcp9PK8i)
  - **Institution:** Pusan National University, Electronics and Telecommunications Research Institute
  - **Type:** Empirical study · **Kernel:** `CUDA` `PTX` `Triton` `TileLang` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **RESOLVE: Language-Agnostic Validation of GPU Kernels Through Testing, Reduction, and Proof** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.05683)
  - **Institution:** UC Riverside, Math Inc., Microsoft Research
  - **Type:** Empirical study · **Kernel:** `CUTLASS` `Triton` `Gluon` · **Hardware:** NVIDIA
- **DLRM-Bench: How Much of a Real Workload Can LLM-Generated GPU Kernels Actually Reach?** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.21058) [![Stars](https://img.shields.io/github/stars/gauravapiscean/kernel-headroom)](https://github.com/gauravapiscean/kernel-headroom)
  - **Type:** Empirical study · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **A Self-Growing Evaluation Methodology for NPU Operators with Theory-Derived Performance Upper Bounds** [![Withdrawn](https://img.shields.io/badge/OpenReview-withdrawn-lightgrey)](https://openreview.net/forum?id=c6L1TukNbo) [![Code](https://img.shields.io/badge/Code-GitCode-blue)](https://gitcode.com/cann/cann-bench)
  - **Type:** Empirical study · **Hardware:** Ascend
- **Technical Report: AI-Assisted Gated DeltaNet Optimization on NVIDIA Blackwell** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.16831) [![Stars](https://img.shields.io/github/stars/Bammuri/mlsys26)](https://github.com/Bammuri/mlsys26)
  - **Institution:** Independent researcher
  - **Type:** Empirical study · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **The Correctness Illusion in LLM-Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.20128) [![Stars](https://img.shields.io/github/stars/skelf-labs/gpuemu)](https://github.com/skelf-labs/gpuemu) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/skelf-labs/gpuemu-corpus)
  - **Institution:** Arizona State University
  - **Type:** Empirical study · **Kernel:** `Triton` · **Hardware:** NVIDIA

## 2025

- **LLM-Powered Code Analysis and Optimization for Gaussian Splatting Kernels** [![arXiv](https://img.shields.io/badge/arXiv-25.09-red)](https://arxiv.org/abs/2509.25626)
  - **Institution:** North Carolina State University
  - **Type:** Empirical study · **Hardware:** NVIDIA
- **Tutoring LLM into a Better CUDA Optimizer** [![Euro-Par 2025](https://img.shields.io/badge/Euro--Par-25-green)](https://arxiv.org/abs/2510.16933) [![Stars](https://img.shields.io/github/stars/matyas-brabec/2025-europar-llm)](https://github.com/matyas-brabec/2025-europar-llm)
  - **Institution:** Charles University
  - **Type:** Empirical study · **Kernel:** `CUDA` · **Hardware:** NVIDIA
