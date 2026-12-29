# Kernel language: PTX

[← README](../README.md) · 15 entries, newest first

## 2026

- **RACER2: Proving AI Kernels Equivalent Across Hardware Vendors** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.32508)
  - **Institution:** Northeastern University, Amazon
  - **Type:** Tool · **Kernel:** `PTX` `AMDGPU LLVM IR` `NISA MLIR` · **Hardware:** NVIDIA, AMD, AWS Neuron · **Benchmark:** KernelBench
- **Revolta: A Multi-ISA Framework for Verifying Machine Learning Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.14258) [![Stars](https://img.shields.io/github/stars/francois141/revolta)](https://github.com/francois141/revolta)
  - **Institution:** Stanford University, EPFL
  - **Type:** Tool · **Kernel:** `PTX` `AMDGPU ISA` `NKI` · **Hardware:** NVIDIA, AMD, AWS Neuron
- **μSmith: An Agentic Factory for the Fastest Specialized LLM Serving Engines** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.02898)
  - **Institution:** NVIDIA, University of Toronto
  - **Type:** Application · **Kernel:** `CUDA` `PTX` `CuTe` `CAKE` · **Hardware:** NVIDIA
- **EvoInf-EvoKernel** [![Stars](https://img.shields.io/github/stars/infinigence/EvoInf-EvoKernel)](https://github.com/infinigence/EvoInf-EvoKernel)
  - *Coordinates coding agents in isolated workspaces, shares GPU access and tracks the best measured kernel across agent handoffs.*
  - **Institution:** Infinigence
  - **Type:** Open-source / industry system · **Kernel:** `Triton` `TileLang` `CuTe` `CUDA` `PTX` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **The Price of Control: An Empirical Study of Programming Representations and Profiling for LLM-Driven GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.39995) [![Stars](https://img.shields.io/github/stars/taratt/kernelscape)](https://github.com/taratt/kernelscape)
  - **Institution:** University of Toronto
  - **Type:** Empirical study · **Kernel:** `Triton` `CuTe` `CUDA` `PTX` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Warpline: Binary-Level Tracing and Unified Evidence for Agentic GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.04331)
  - **Institution:** George Mason University, NVIDIA
  - **Type:** Tool · **Kernel:** `Triton` `CuTe` `CUDA` `PTX` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **LARK: Lean-Assisted Reasoning for LLM-Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.02028)
  - **Institution:** Imperial College London, University of Cambridge, Quettaflop AI, University of Edinburgh, EPFL
  - **Type:** Tool · **Kernel:** `PTX` `CUDA` `HIP` · **Hardware:** NVIDIA, AMD · **Benchmark:** KernelCraft
- **What Language Should LLMs Write GPU Kernels In? Disentangling Abstraction Level from Resource Level** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://openreview.net/forum?id=9Ppcp9PK8i)
  - **Institution:** Pusan National University, Electronics and Telecommunications Research Institute
  - **Type:** Empirical study · **Kernel:** `CUDA` `PTX` `Triton` `TileLang` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Triton AI Compiler (TAIC): AI as a Compiler: Compiling Triton kernels without the Triton compiler** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.36800) [![Stars](https://img.shields.io/github/stars/francois141/triton_ai_compiler)](https://github.com/francois141/triton_ai_compiler)
  - **Institution:** Stanford University, EPFL
  - **Type:** Agentic workflow · **Kernel:** `PTX` · **Hardware:** NVIDIA
- **PTXBench: Benchmarking and Adapting LLMs for GPU Kernel Optimization with Architecture-specific PTX** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://arxiv.org/abs/2608.17379) [![Stars](https://img.shields.io/github/stars/zhang677/PTXBench)](https://github.com/zhang677/PTXBench) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/collections/Genghan/ptxbench-qwen36-27b-sft-series) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/AccRL/accrl-training) [![Blog](https://img.shields.io/badge/Blog-Stanford_University-blue)](https://zhang677.github.io/blog_md/ptxbench.html)
  - **Institution:** Stanford University, Carnegie Mellon University, RadixArk
  - **Type:** Trained model · **Kernel:** `CUDA` `PTX` `Triton` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **KernelArc: A Multi-Agent Framework for GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.17071)
  - **Institution:** AI Labs, imec
  - **Type:** Search & evolution · **Kernel:** `CUDA` `PTX` `Triton` `CUTLASS` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.12629) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/flashinfer-ai/flashinfer/issues/4254)
  - **Institution:** NVIDIA, Carnegie Mellon University
  - **Type:** Agentic workflow · **Kernel:** `CAKE IR` `CUDA` `PTX` · **Hardware:** NVIDIA
- **Cursor Multi-Agent Kernel Optimization** [![Blog](https://img.shields.io/badge/Blog-Cursor-blue)](https://cursor.com/blog/multi-agent-kernels) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/anysphere/kernel-optimization-results)
  - *A planner coordinated parallel agents to optimize 235 kernels from over 124 open-source models on 27 NVIDIA B200 GPUs using SOL-ExecBench.*
  - **Institution:** Cursor, NVIDIA
  - **Type:** Open-source / industry system · **Kernel:** `CUDA` `CUTLASS` `CuTe` `PTX` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/atlanta/poster/153311) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.24517)
  - **Institution:** NVIDIA
  - **Type:** Search & evolution · **Kernel:** `CUDA` `PTX` · **Hardware:** NVIDIA
- **Standard Kernel** [![Blog](https://img.shields.io/badge/Blog-Standard_Kernel-blue)](https://standardkernel.com/blog/announcing-our-seed-round-is-kernel-generation-solved/)
  - *Hybrid program-analysis + LLM reasoning at the PTX layer across Triton / TileLang / ThunderKittens / CUTLASS.*
  - **Institution:** Standard Kernel
  - **Type:** Open-source / industry system · **Kernel:** `PTX` · **Hardware:** NVIDIA
