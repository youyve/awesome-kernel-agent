# Infrastructure and tools

[← README](../README.md) · 21 entries, newest first

_Benchmarking isolation, tracing, and kernel libraries used by agents._

## 2026

- **RACER2: Proving AI Kernels Equivalent Across Hardware Vendors** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.32508)
  - **Institution:** Northeastern University, Amazon
  - **Type:** Tool · **Kernel:** `PTX` `AMDGPU LLVM IR` `NISA MLIR` · **Hardware:** NVIDIA, AMD, AWS Neuron · **Benchmark:** KernelBench
- **VeriTile: Machine-Checked Verification of Triton Kernels with LLM Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.23724) [![Stars](https://img.shields.io/github/stars/VeriInfra-Lab/VeriTile)](https://github.com/VeriInfra-Lab/VeriTile)
  - **Institution:** ETH Zurich, Princeton University, University of Toronto
  - **Type:** Tool · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** VeriTileBench
- **CUDA X-Ray** [![Stars](https://img.shields.io/github/stars/aktor-lab/cuda-xray)](https://github.com/aktor-lab/cuda-xray)
  - *A CLI and coding agent skill that maps GPU hotspots to CUDA source, checks candidate outputs and compares kernel timings.*
  - **Type:** Tool · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **KCert: A Verified Optimizing Compiler for GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.18795) [![Stars](https://img.shields.io/github/stars/UT-InfraAI/kcert)](https://github.com/UT-InfraAI/kcert)
  - **Institution:** University of Texas at Austin
  - **Type:** Tool · **Kernel:** `MLIR` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Revolta: A Multi-ISA Framework for Verifying Machine Learning Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.14258) [![Stars](https://img.shields.io/github/stars/francois141/revolta)](https://github.com/francois141/revolta)
  - **Institution:** Stanford University, EPFL
  - **Type:** Tool · **Kernel:** `PTX` `AMDGPU ISA` `NKI` · **Hardware:** NVIDIA, AMD, AWS Neuron
- **WeaveProfiler: Automated Intra-Kernel GPU Profiling for Modern AI Workloads** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.06990) [![Stars](https://img.shields.io/github/stars/ziyuhuang123/WeaveProfiler)](https://github.com/ziyuhuang123/WeaveProfiler)
  - **Institution:** Shanghai Jiao Tong University, Fudan University, Lenovo, Shanghai TokMach Technology
  - **Type:** Tool · **Kernel:** `CUDA` `HIP` `Triton` `CuTe` · **Hardware:** NVIDIA, AMD
- **KernelArmor: End-to-End Agentic System for Establishing Memory and Thread Safety for CUDA** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.18754)
  - **Institution:** NVIDIA, Stanford University
  - **Type:** Tool · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, SOL-ExecBench
- **Warpline: Binary-Level Tracing and Unified Evidence for Agentic GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.04331)
  - **Institution:** George Mason University, NVIDIA
  - **Type:** Tool · **Kernel:** `Triton` `CuTe` `CUDA` `PTX` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **LARK: Lean-Assisted Reasoning for LLM-Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.02028)
  - **Institution:** Imperial College London, University of Cambridge, Quettaflop AI, University of Edinburgh, EPFL
  - **Type:** Tool · **Kernel:** `PTX` `CUDA` `HIP` · **Hardware:** NVIDIA, AMD · **Benchmark:** KernelCraft
- **Lean and VerCors GPU Verification: Proving LLM-Generated GPU Kernels Correct and Safe: Floating-Point Verification in Lean and VerCors** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.24548) [![Stars](https://img.shields.io/github/stars/archiebrowne/gpu-kernel-verification)](https://github.com/archiebrowne/gpu-kernel-verification)
  - **Institution:** Imperial College London, Logos Research
  - **Type:** Tool · **Kernel:** `CUDA` · **Hardware:** CPU · **Benchmark:** KernelBench
- **Agentic Kernel Library for ROCm (AKLR)** [![Stars](https://img.shields.io/github/stars/AMD-AGI/AKLR)](https://github.com/AMD-AGI/AKLR)
  - *ROCm inference library with a harness for agents to submit kernels for correctness checks and timing against AITER before deployment.*
  - **Institution:** AMD
  - **Type:** Tool · **Hardware:** AMD
- **KREX: Concurrent Kernel Benchmarking on Shared GPUs via Region-Granular Exclusivity** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.30057)
  - **Institution:** Hong Kong University of Science and Technology, Alibaba
  - **Type:** Tool · **Hardware:** NVIDIA, AMD
- **Xtrace: High-Fidelity GPU Intra-Kernel Tracing via Binary-Level Instruction Splicing** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.28769) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://g-watch.github.io/) [![Artifacts](https://img.shields.io/badge/Artifacts-g--watch.github.io-lightgrey)](https://g-watch.github.io/en/open-traces/)
  - **Institution:** National University of Singapore, Meta
  - **Type:** Tool · **Hardware:** NVIDIA, AMD
- **BIEvolve: God Does Not Play Dice: Enforcing Batch Invariance in Agentic Kernel Generation** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=hvO7ZzQiqG&noteId=4eAgEb8Wpp) [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.36623) [![Stars](https://img.shields.io/github/stars/STAR-Computing/BIEvolve)](https://github.com/STAR-Computing/BIEvolve)
  - **Institution:** George Mason University, National University of Singapore
  - **Type:** Tool · **Hardware:** NVIDIA · **Benchmark:** KernelBench.com, FlashInfer-Bench
- **Kaizen: Metamorphic Fuzzing and Differential Testing for LLM-Translated HPC Applications** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.04058) [![Stars](https://img.shields.io/github/stars/ANSWER-OSU/Kaizen-Replication-Package)](https://github.com/ANSWER-OSU/Kaizen-Replication-Package)
  - **Institution:** Oregon State University, Oak Ridge National Laboratory
  - **Type:** Tool · **Kernel:** `OpenMP` · **Hardware:** NVIDIA, CPU · **Benchmark:** HeCBench
- **SOLAR: AI-Powered Speed-of-Light Performance Analysis** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/sydney/poster/155686) [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.26383) [![Stars](https://img.shields.io/github/stars/NVlabs/SOLAR)](https://github.com/NVlabs/SOLAR)
  - **Institution:** NVIDIA
  - **Type:** Tool · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Kernel Contracts: A Specification Language for ML Kernel Correctness Across Heterogeneous Silicon** [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.22032) [![Stars](https://img.shields.io/github/stars/cv700/ashiba-verify)](https://github.com/cv700/ashiba-verify)
  - **Institution:** Ashiba Research
  - **Type:** Tool · **Hardware:** NVIDIA, AMD, Apple
- **TileOPs (TOPS)** [![Stars](https://img.shields.io/github/stars/tile-ai/TileOPs)](https://github.com/tile-ai/TileOPs)
  - *Spec-driven operator library: AI agents read declarative manifests (signatures, workloads, roofline formulas), generate TileLang kernels, and self-validate against Speed-of-Light bounds.*
  - **Institution:** tile-ai
  - **Type:** Tool · **Kernel:** `TileLang` · **Hardware:** NVIDIA
- **Magpie** [![Stars](https://img.shields.io/github/stars/AMD-AGI/Magpie)](https://github.com/AMD-AGI/Magpie)
  - *An MCP server lets agents check correctness, compare runtimes, and profile GPU kernels through ROCm and NVIDIA tooling.*
  - **Institution:** AMD
  - **Type:** Tool · **Kernel:** `HIP` `CUDA` · **Hardware:** AMD, NVIDIA

## 2025

- **TileLang-Ascend** [![Stars](https://img.shields.io/github/stars/tile-ai/tilelang-ascend)](https://github.com/tile-ai/tilelang-ascend)
  - *Adapter layer connecting TileLang to the Ascend backend (not an agent).*
  - **Institution:** tile-ai
  - **Type:** Tool · **Kernel:** `TileLang` · **Hardware:** Ascend
- **IntelliKit** [![Stars](https://img.shields.io/github/stars/AMDResearch/intellikit)](https://github.com/AMDResearch/intellikit)
  - *LLM-ready profiling toolkit for AMD GPUs.*
  - **Institution:** AMD Research
  - **Type:** Tool · **Kernel:** `HIP` · **Hardware:** AMD
