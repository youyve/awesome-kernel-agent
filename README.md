# Awesome Kernel Agent [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Last Commit](https://img.shields.io/github/last-commit/youyve/awesome-kernel-agent)](https://github.com/youyve/awesome-kernel-agent/commits/main) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> The living map of LLM-driven kernel generation and optimization: agents, trained models, benchmarks, and industry systems across NVIDIA, AMD, Ascend, TPU, and more. Continuously updated.

[**2026 in review**](2026-in-review.md) · [Benchmark catalog](https://github.com/youyve/awesome-kernel-benchmark) · [Data](data/entries.yaml) · [Contributing](CONTRIBUTING.md)

**207 kernel agents** · **49 benchmarks** · **44 general-purpose systems** · **17 empirical studies** · **20 applications** · **21 tools** · research cutoff **2026-12-29**

## Browse

| Browse by | |
| --- | --- |
| **Type** | [Agentic workflows](browse/type-agentic-workflows.md) 82 · [Search and evolution](browse/type-search-and-evolution.md) 38 · [Trained kernel models](browse/type-trained-kernel-models.md) 52 · [Single-pass generation and developer tools](browse/type-single-pass-generation-and-developer-tools.md) 5 · [Open-source and industry systems](browse/type-open-source-and-industry-systems.md) 30 · [Benchmarks](browse/type-benchmarks.md) 49 · [General-purpose systems with kernel results](browse/type-general-purpose-systems-with-kernel-results.md) 44 · [Applications](browse/type-applications.md) 20 · [Infrastructure and tools](browse/type-infrastructure-and-tools.md) 21 · [Empirical studies](browse/type-empirical-studies.md) 17 |
| **Hardware** | [NVIDIA](browse/hw-nvidia.md) 250 · [AMD](browse/hw-amd.md) 41 · [Ascend](browse/hw-ascend.md) 36 · [Intel](browse/hw-intel.md) 3 · [Google TPU](browse/hw-google-tpu.md) 8 · [AWS Neuron](browse/hw-aws-neuron.md) 10 · [Apple](browse/hw-apple.md) 8 · [CPU](browse/hw-cpu.md) 7 · [RISC-V](browse/hw-risc-v.md) 8 · [Mobile GPU](browse/hw-mobile-gpu.md) 4 · [Meta MTIA](browse/hw-meta-mtia.md) 2 · [Moore Threads](browse/hw-moore-threads.md) 2 · [Cambricon](browse/hw-cambricon.md) 1 · [Tenstorrent](browse/hw-tenstorrent.md) 2 · [T-Head PPU](browse/hw-t-head-ppu.md) 3 · [Hygon DCU](browse/hw-hygon-dcu.md) 2 · [Cerebras](browse/hw-cerebras.md) 1 · [Biren](browse/hw-biren.md) 1 · [MetaX](browse/hw-metax.md) 1 · [Research accelerators](browse/hw-research-accelerators.md) 4 · [Other](browse/hw-other.md) 2 |
| **Kernel language** | [CUDA](browse/lang-cuda.md) 134 · [Triton](browse/lang-triton.md) 100 · [Ascend C](browse/lang-ascend-c.md) 22 · [HIP](browse/lang-hip.md) 21 · [CuTe](browse/lang-cute.md) 16 · [PTX](browse/lang-ptx.md) 15 · [TileLang](browse/lang-tilelang.md) 14 · [CUTLASS](browse/lang-cutlass.md) 13 · [NKI](browse/lang-nki.md) 8 · [TVM](browse/lang-tvm.md) 4 · [Other](browse/lang-other.md) 24 |
| **Benchmark** | [KernelBench](browse/bench-kernelbench.md) 101 · [FlashInfer-Bench](browse/bench-flashinfer-bench.md) 24 · [SOL-ExecBench](browse/bench-sol-execbench.md) 19 · [TritonBench](browse/bench-tritonbench.md) 16 · [CANN-Bench](browse/bench-cann-bench.md) 7 · [MultiKernelBench](browse/bench-multikernelbench.md) 6 · [NPUKernelBench](browse/bench-npukernelbench.md) 5 · [KernelBench-Verified](browse/bench-kernelbench-verified.md) 3 |
| **Year** | [2026](browse/year-2026.md) 302 · [2025](browse/year-2025.md) 54 · [2024 and earlier](browse/year-2024-and-earlier.md) 2 |
| **Everything** | [All entries on one page](browse/all.md) |

**Badges:** ![arXiv](https://img.shields.io/badge/arXiv-YY.MM-red) preprint · ![Venue](https://img.shields.io/badge/Venue-YY-green) accepted at a peer-reviewed conference or workshop · ![OpenReview](https://img.shields.io/badge/OpenReview-YY.MM-lightgrey) submission without a confirmed venue · ![Blog](https://img.shields.io/badge/Blog-Org-blue) blog or technical report · ![Stars](https://img.shields.io/badge/stars-live-white) GitHub stars, updated automatically

## Contents

- [**Kernel agents**](#kernel-agents) (207)
  - **2026** — [Dec](#2026-12) 12 · [Nov](#2026-11) 4 · [Oct](#2026-10) 8 · [Sep](#2026-09) 34 · [Aug](#2026-08) 16 · [Jul](#2026-07) 8 · [Jun](#2026-06) 13 · [May](#2026-05) 20 · [Apr](#2026-04) 9 · [Mar](#2026-03) 21 · [Feb](#2026-02) 9 · [Jan](#2026-01) 9
  - **2025** — [Dec](#2025-12) 8 · [Nov](#2025-11) 8 · [Oct](#2025-10) 9 · [Sep](#2025-09) 2 · [Aug](#2025-08) 1 · [Jul](#2025-07) 5 · [Jun](#2025-06) 4 · [May](#2025-05) 4 · [Feb](#2025-02) 2
  - **2023** — [Nov](#2023-11) 1
- [**Benchmarks**](#benchmarks) (49)
- **Context** — [General-purpose systems with kernel results](#general-purpose-systems-with-kernel-results) (44) · [Applications](#applications) (20) · [Infrastructure and tools](#infrastructure-and-tools) (21) · [Empirical studies](#empirical-studies) (17)
- **Resources** — [Evaluation integrity and reward hacking](#evaluation-integrity-and-reward-hacking) · [Competitions and leaderboards](#competitions-and-leaderboards) · [Datasets](#datasets) · [Representations and infrastructure](#representations-and-infrastructure)

_Every section is a timeline: newest first, grouped by the month of first public release (arXiv v1, OpenReview submission, blog post, or repository)._

## Kernel agents

_LLM systems whose main contribution is generating or optimizing kernels. Filter by type, hardware, kernel language, or benchmark with **Browse** above._

### 2026-12

- **SUPACODER: A Biren GPU Kernel Agent with Execution-Feedback Reinforcement Learning** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.42596)
  - **Institution:** Biren Technology
  - **Type:** Trained model · **Kernel:** `SUPA T-Mode` · **Hardware:** Biren
- **Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.37458)
  - **Institution:** Trinity College Dublin
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **RSI-Kernel: Understanding the "Recursive" in Recursive Self-Improvement: Lessons from Automated Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.33075) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://tasselszcx.github.io/RSI-Kernel/)
  - **Institution:** Meituan, Imperial College London
  - **Type:** Search & evolution
- **CuVerFlo: An Agentic Harness for Generating Formally Verified Rust CUDA Kernels** [![ICSE Workshop 2027](https://img.shields.io/badge/ICSE_Workshop-27-green)](https://arxiv.org/abs/2612.29125) [![Stars](https://img.shields.io/github/stars/meunaught/CuVerFlo)](https://github.com/meunaught/CuVerFlo)
  - **Institution:** University of Dhaka, BUET, University of Pennsylvania, University of Virginia
  - **Type:** Agentic workflow · **Kernel:** `Rust CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, KernelBench-Verified
- **MEAKO: Bundle Within, Hand Off Across: Decision Ownership for LLM Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.23217)
  - **Institution:** Carnegie Mellon University
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, TritonBench
- **KernelFuser: Automating Kernel Fusion with LLM Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.21258) [![Stars](https://img.shields.io/github/stars/WenbinWang12/KernelFuser)](https://github.com/WenbinWang12/KernelFuser) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://wenbinwang12.github.io/KernelFuser/) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/facebookresearch/ads_model_kernel_library)
  - **Institution:** The Ohio State University, Meta
  - **Type:** Agentic workflow · **Kernel:** `Triton` `TLX` `Helion` · **Hardware:** NVIDIA
- **QiMeng-KernelAgent: Closing the Feedback-Action Loop for High-Performance Kernel Generation** [![AAAI 2027](https://img.shields.io/badge/AAAI-27-green)](https://arxiv.org/abs/2612.18369)
  - **Institution:** Institute of Software (CAS), University of Chinese Academy of Sciences, Institute of Computing Technology (CAS)
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench, KernelBench
- **AscendLLM: Agentic Post-Training for Ascend Kernel Generation and Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.09625) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://gitcode.com/HuaweiCodeModelTeam/AscendLLM)
  - **Institution:** Huawei
  - **Type:** Trained model · **Kernel:** `Ascend C` · **Hardware:** Ascend · **Benchmark:** CANN-Bench
- **SKS: Speculative Kernel Search with Budget-Aware Backup Valuation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.07459) [![Stars](https://img.shields.io/github/stars/wyffffff/speculative-kernel-search)](https://github.com/wyffffff/speculative-kernel-search)
  - **Institution:** Hunan University
  - **Type:** Search & evolution · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **SALTyRN: An End-to-End Tool for Verified and Optimized Neon-to-RVV Kernel Translation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.01113) [![Stars](https://img.shields.io/github/stars/keaganchern/SALTyRN-AE)](https://github.com/keaganchern/SALTyRN-AE)
  - **Institution:** UC Berkeley
  - **Type:** Agentic workflow · **Kernel:** `RVV` · **Hardware:** RISC-V
- **infer-climb** [![Stars](https://img.shields.io/github/stars/Sudhendra/infer-climb)](https://github.com/Sudhendra/infer-climb) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/Sudhendra/infer-climb-inkling2s-v4-ceiling) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/Sudhendra/infer-climb-sft-v1)
  - *Trains adapters for multi-turn kernel optimization with supervised fine-tuning and reinforcement learning using GPU timing and correctness checks.*
  - **Type:** Open-source / industry system · **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **EvoInf-EvoKernel** [![Stars](https://img.shields.io/github/stars/infinigence/EvoInf-EvoKernel)](https://github.com/infinigence/EvoInf-EvoKernel)
  - *Coordinates coding agents in isolated workspaces, shares GPU access and tracks the best measured kernel across agent handoffs.*
  - **Institution:** Infinigence
  - **Type:** Open-source / industry system · **Kernel:** `Triton` `TileLang` `CuTe` `CUDA` `PTX` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench

### 2026-11

- **CompoundingKernel: Self-Improving from Zero to First** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.19230) [![Artifacts](https://img.shields.io/badge/Artifacts-HuggingFace-lightgrey)](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)
  - **Institution:** Amazon
  - **Type:** Search & evolution · **Kernel:** `CUDA` `CuTe` `Triton` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.04104) [![Stars](https://img.shields.io/github/stars/ucb-bar/ModelBlaster)](https://github.com/ucb-bar/ModelBlaster)
  - **Institution:** NVIDIA, UC Berkeley
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `OpenCL` `RVV` · **Hardware:** NVIDIA, Mobile GPU, RISC-V · **Benchmark:** KernelBench, SOL-ExecBench
- **KernelSeek: Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.03517) [![Stars](https://img.shields.io/github/stars/Snowflake-AI-Research/flash-cuda)](https://github.com/Snowflake-AI-Research/flash-cuda) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://kernelseek.github.io/)
  - **Institution:** Snowflake, Carnegie Mellon University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **MetaX Kernel Agent** [![Stars](https://img.shields.io/github/stars/neverthee/metax-kernel-agent)](https://github.com/neverthee/metax-kernel-agent)
  - *A coding agent runs kernel experiments on a MetaX C500 and a separate reviewer checks the recorded results before a candidate can replace the baseline.*
  - **Type:** Open-source / industry system · **Hardware:** MetaX

### 2026-10

- **A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.38329) [![Stars](https://img.shields.io/github/stars/bgchun-fs/multi-agent-kernel-gen-loop)](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)
  - **Institution:** Fluidstack
  - **Type:** Search & evolution · **Kernel:** `furiosa-opt` · **Hardware:** Other
- **Auto-KForge: Agentic Kernel Generation for Heterogeneous AI Accelerators** [![MICRO Workshop 2026](https://img.shields.io/badge/MICRO_Workshop-26-green)](https://arxiv.org/abs/2612.25255)
  - **Institution:** Gimlet Labs
  - **Type:** Agentic workflow · **Kernel:** `HIP` · **Hardware:** NVIDIA, AMD · **Benchmark:** KernelBench
- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.31034) [![Code](https://img.shields.io/badge/Code-GitHub-blue)](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)
  - **Institution:** Huawei
  - **Type:** Agentic workflow · **Kernel:** `Ascend C` · **Hardware:** Ascend · **Benchmark:** CANN-Bench
- **How to Train Your Little Dragon: Teaching a Small Language Model to Construct and Refine GPU Optimization Scripts** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.20980) [![Stars](https://img.shields.io/github/stars/Anna-Bele/How-To-Train-Your-Little-Dragon)](https://github.com/Anna-Bele/How-To-Train-Your-Little-Dragon)
  - **Institution:** UC San Diego, Amazon
  - **Type:** Trained model · **Kernel:** `TVM` · **Hardware:** NVIDIA
- **VibeKernel: Long-Horizon GPU Kernel Optimization with General-Purpose Coding Agents** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://openreview.net/forum?id=WIihTnl976)
  - **Institution:** ETH Zurich
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench, SOL-ExecBench
- **Vessel: High-Utilization Megakernels by Construction** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://openreview.net/forum?id=ZCNEnKYAIc) [![Code](https://img.shields.io/badge/Code-Anonymous-lightgrey)](https://anonymous.4open.science/r/vessel-artifact-5CE8)
  - **Type:** Single-pass / tooling · **Hardware:** NVIDIA
- **TileCas: Cascading Kernel Development Across Programming Abstractions** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.14740) [![Stars](https://img.shields.io/github/stars/TongmingLAIC/tilecas)](https://github.com/TongmingLAIC/tilecas)
  - **Institution:** Fudan University, University of Texas at Dallas, Peking University, Beijing Tongming Lake Information Technology Application Innovation Center
  - **Type:** Agentic workflow · **Kernel:** `TileLang` `Ascend C` `HIP` · **Hardware:** AMD, Ascend · **Benchmark:** KernelBench
- **ATRL: Compaction-Aware Reinforcement Learning For Ascend Triton Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.23950)
  - **Institution:** Huawei
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** Ascend · **Benchmark:** KernelBench, NPUKernelBench

### 2026-09

- **Triton AI Compiler (TAIC): AI as a Compiler: Compiling Triton kernels without the Triton compiler** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.36800) [![Stars](https://img.shields.io/github/stars/francois141/triton_ai_compiler)](https://github.com/francois141/triton_ai_compiler)
  - **Institution:** Stanford University, EPFL
  - **Type:** Agentic workflow · **Kernel:** `PTX` · **Hardware:** NVIDIA
- **SAGE: From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.35568)
  - **Institution:** Fudan University, University of Science and Technology of China, Huawei
  - **Type:** Agentic workflow · **Hardware:** Ascend · **Benchmark:** NPUKernelBench
- **AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.35140) [![Stars](https://img.shields.io/github/stars/areal-project/AReaL-TIK)](https://github.com/areal-project/AReaL-TIK)
  - **Institution:** Hong Kong University of Science and Technology, University of Cambridge, Ant Group, Reflection AI
  - **Type:** Agentic workflow · **Hardware:** NVIDIA
- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.33074) [![Stars](https://img.shields.io/github/stars/kcxain/KernelZero)](https://github.com/kcxain/KernelZero) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/collections/kcxain/kernelzero)
  - **Institution:** Institute of Computing Technology (CAS), University of Chinese Academy of Sciences, Institute of Software (CAS), Institute of AI for Industries (CAS)
  - **Type:** Trained model · **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **KernelOPT: Dispatch-Aware Agentic Search for GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.30059) [![Stars](https://img.shields.io/github/stars/TorchedHat/KernelOPT)](https://github.com/TorchedHat/KernelOPT)
  - **Institution:** Red Hat
  - **Type:** Search & evolution · **Kernel:** `Triton` `Helion` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **SynKer: Synthesize, Kernelize, Reinforce — Teaching GPU Kernel Generation to Small Language Models** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=nZQqqpYQ0Y)
  - **Type:** Trained model · **Hardware:** NVIDIA
- **REPAIR: Learning What to Optimize for Efficient Ascend Kernels** [![Withdrawn](https://img.shields.io/badge/OpenReview-withdrawn-lightgrey)](https://openreview.net/forum?id=hn8g8PZY5F)
  - **Type:** Trained model · **Hardware:** Ascend · **Benchmark:** MultiKernelBench
- **KernelMaster: Agentic GPU Kernel Optimization from Semantics to Execution** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=rIc8lSAsw0) [![Code](https://img.shields.io/badge/Code-Anonymous-lightgrey)](https://anonymous.4open.science/r/KernelMaster-4A2B)
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **Hardware-in-the-Loop RL for OpenCL Optimization on Mobile GPUs** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=Ktya9054vX)
  - **Type:** Trained model · **Kernel:** `OpenCL` · **Hardware:** NVIDIA, Mobile GPU
- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.04998) [![Stars](https://img.shields.io/github/stars/OpenBMB/ForgeKernel)](https://github.com/OpenBMB/ForgeKernel)
  - **Institution:** Tsinghua University, ModelBest, University of Chinese Academy of Sciences, Harbin Institute of Technology
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `CuTe` · **Hardware:** NVIDIA, Ascend · **Benchmark:** CANN-Bench, SOL-ExecBench, FlashInfer-Bench
- **EvoKe: Progressive Hierarchical Evolution for Structural Exploration in Ascend C Kernel Synthesis** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=iatY8aCCHw)
  - **Type:** Search & evolution · **Kernel:** `Ascend C` · **Hardware:** Ascend
- **Seeing Sparsity: Pattern-Guided Agents for Hardware-Adaptive SpMV Optimization** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=tDhF7c1KMz)
  - **Type:** Trained model · **Hardware:** NVIDIA, AMD
- **ProcessKernel: Calibrated Process Supervision for GPU Kernel Generation** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=gO1SLMPGbi) [![Code](https://img.shields.io/badge/Code-Anonymous-lightgrey)](https://anonymous.4open.science/r/ProcessKernel-733C)
  - **Type:** Search & evolution · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **ModelParts: Model-Grounded Tasks and Roofline Rewards for Training Kernel Agents on Emerging Accelerators** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=yUa4J3DuzA)
  - **Type:** Trained model · **Kernel:** `NKI` · **Hardware:** AWS Neuron
- **KernelMosaic: An Open Dataset and Agentic Framework for CUDA Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.14604)
  - **Institution:** City University of Hong Kong
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **EvokeAgent: A Hardware-Aware, Knowledge-Base-Co-Driven Self-Evolving Agent System for GPU Kernel Optimization** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=wu2vgmepgJ)
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Evok: Evidence-Centric Multi-Agent Framework for GPU Kernel Generation** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=1iwOWSLQDb)
  - **Type:** Agentic workflow · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **BeliefOPT: Recursive Self-Evolving Agents for Autonomous Research** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=8tlQHDNJxM)
  - **Type:** Agentic workflow · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **AutoProfiler: Less is more: learning what to profile for GPU kernel optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.36576) [![Stars](https://img.shields.io/github/stars/Satissss/AutoProfiler)](https://github.com/Satissss/AutoProfiler)
  - **Institution:** Renmin University of China, University of International Business and Economics
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **AscendAgent: Evolving Context to Fit the Harness in CANN Kernel Optimization** [![Withdrawn](https://img.shields.io/badge/OpenReview-withdrawn-lightgrey)](https://openreview.net/forum?id=gtuspdBfQo)
  - **Type:** Search & evolution · **Hardware:** NVIDIA, Ascend · **Benchmark:** CANN-Bench, KernelBench, MultiKernelBench, TritonBench
- **Glueball: Agentic Generation and Verification of Hardware-Aware Gluon Kernels** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=4Lpg8unVZd)
  - **Type:** Agentic workflow · **Kernel:** `Gluon` · **Hardware:** NVIDIA
- **CUDACoach: Guiding CUDA Kernel Optimization with Diverse Strategies Learned from Verified Code** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=QiCosML9uw)
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **AscendEvolve: Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.27588)
  - **Institution:** Shenzhen Loop Area Institute, Guangzhou University, Shanghai Jiao Tong University, Southwestern University of Finance and Economics, Chinese University of Hong Kong (Shenzhen)
  - **Type:** Search & evolution · **Kernel:** `Ascend C` · **Hardware:** Ascend · **Benchmark:** CANN-Bench
- **SABER: Semantic Abstraction Boundaries for Efficient Refinement of Sparse GPU Kernels** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=ayAwDugvxo)
  - **Type:** Agentic workflow · **Hardware:** NVIDIA
- **DitronGen: Compiler–LLM Coordination for Adaptive Kernel Generation and Computation–Communication Overlap** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=UHZ5QcK1kW)
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** NVIDIA
- **FlashVector: Agent for Hierarchical Model Serving Stack Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.17391)
  - **Institution:** Stanford University, Unity Vector AI Team
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** NVIDIA, CPU
- **Distill Before You Measure: Dual Pruning for Evaluation-Efficient GPU Kernel Optimization** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=PJTW1QziqP)
  - **Type:** Search & evolution · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Structure Before Tuning: Two-Stage Search for LLM-Generated GPU Kernels** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=zUPEDRs09x)
  - **Type:** Search & evolution · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench, SOL-ExecBench
- **RVVCoder: ISA-Grounded LLMs for High-Performance RISC-V Vector Kernel Generation** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=Xi1nczXKQL)
  - **Type:** Trained model · **Kernel:** `RVV` · **Hardware:** RISC-V
- **ARTISAN: Unlocking LLM Kernel Optimization on Hardware Agents Have Yet to Master** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.36066)
  - **Institution:** UCLA, University of Wisconsin–Madison, Amazon
  - **Type:** Agentic workflow · **Kernel:** `NKI` `TT-Lang` · **Hardware:** AWS Neuron, Tenstorrent
- **ForgeMegakernel: A General Framework for Efficient Auto-Regressive Model Decode Megakernels** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.12379)
  - **Institution:** Tsinghua University, University of Chinese Academy of Sciences, ModelBest
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **Argus: A GPU Tooling Framework for Automating Cross-Layer Performance Analysis** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.12299)
  - **Institution:** Princeton University, UC San Diego, Meta
  - **Type:** Agentic workflow · **Hardware:** NVIDIA
- **KernelCompass: Traversing the Feasible Resource Space of the Target GPU Toward a Task-Contracted Objective** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=RkwGoFufl8)
  - **Type:** Agentic workflow · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **ServingStudio** [![Stars](https://img.shields.io/github/stars/SyFI-ServingStudio/ServingStudio)](https://github.com/SyFI-ServingStudio/ServingStudio) [![Blog](https://img.shields.io/badge/Blog-UW-blue)](https://syfi.cs.washington.edu/blog/2026-09-24-introducing-servingstudio/) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/sgl-project/sglang/pull/38560)
  - *Agent workbench that uses serving simulation, kernel profiling and hardware validation to implement kernel and serving-stack improvements.*
  - **Institution:** University of Washington · SyFI Lab
  - **Type:** Open-source / industry system · **Hardware:** NVIDIA

### 2026-08

- **Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.25570)
  - **Institution:** City University of Hong Kong, Huawei
  - **Type:** Agentic workflow · **Hardware:** Ascend, RISC-V
- **FABRICA: Agentic CUDA-to-CSL Translation and Optimization for Wafer-Scale Systems** [![SC Workshop 2026](https://img.shields.io/badge/SC_Workshop-26-green)](https://sc26.supercomputing.org/proceedings/workshops/workshop_pages/ws_aaihpc109.html) [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.25124)
  - **Institution:** University of Minnesota, Argonne National Laboratory, University of Chicago
  - **Type:** Trained model · **Kernel:** `CSL` · **Hardware:** Cerebras
- **LLM4LLM: Bridging Kernel Benchmarks and Real Deployment via Closed-Loop Agentic Optimization** [![EMNLP 2026](https://img.shields.io/badge/EMNLP-26-green)](https://aclanthology.org/2026.emnlp-main.859/) [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.21836) [![Stars](https://img.shields.io/github/stars/hzeng2000/LLM4LLM)](https://github.com/hzeng2000/LLM4LLM)
  - **Institution:** Xidian University, Zhongguancun Academy
  - **Type:** Agentic workflow · **Kernel:** `Triton` `CUDA` `TileLang` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **HIERA: Workload-Aware Planning Across Implementation Spaces for GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.21157)
  - **Institution:** Shanghai Jiao Tong University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **AsmEvo: Agentic Assembly-Level Optimization of AMD GPU Kernels with Functional Equivalence Verification** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.20711)
  - **Institution:** AMD, Southern University of Science and Technology
  - **Type:** Agentic workflow · **Kernel:** `AMDGPU ISA` · **Hardware:** AMD · **Benchmark:** KernelBench
- **RLEK: Reinforcement Learning from Environment Knowledge** [![OpenReview](https://img.shields.io/badge/OpenReview-26.08-lightgrey)](https://openreview.net/forum?id=trHfIrhMk3)
  - **Type:** Trained model · **Hardware:** NVIDIA
- **KernelWeaver: A Shape-Aware Kernel Agent for GPU Kernel Optimization** [![Withdrawn](https://img.shields.io/badge/OpenReview-withdrawn-lightgrey)](https://openreview.net/forum?id=SaboBZsQiW)
  - **Type:** Agentic workflow · **Hardware:** NVIDIA
- **PTXBench: Benchmarking and Adapting LLMs for GPU Kernel Optimization with Architecture-specific PTX** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://arxiv.org/abs/2608.17379) [![Stars](https://img.shields.io/github/stars/zhang677/PTXBench)](https://github.com/zhang677/PTXBench) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/collections/Genghan/ptxbench-qwen36-27b-sft-series) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/AccRL/accrl-training) [![Blog](https://img.shields.io/badge/Blog-Stanford_University-blue)](https://zhang677.github.io/blog_md/ptxbench.html)
  - **Institution:** Stanford University, Carnegie Mellon University, RadixArk
  - **Type:** Trained model · **Kernel:** `CUDA` `PTX` `Triton` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **KernelArc: A Multi-Agent Framework for GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.17071)
  - **Institution:** AI Labs, imec
  - **Type:** Search & evolution · **Kernel:** `CUDA` `PTX` `Triton` `CUTLASS` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.12629) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/flashinfer-ai/flashinfer/issues/4254)
  - **Institution:** NVIDIA, Carnegie Mellon University
  - **Type:** Agentic workflow · **Kernel:** `CAKE IR` `CUDA` `PTX` · **Hardware:** NVIDIA
- **SparseDitto: An Agentic Sparse Compilation Framework through Architecture-Aware Synthesis on GPUs** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.05033)
  - **Institution:** University of Minnesota, Northeastern University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **LEAP: Lean Environment-Feedback via Adaptive Pruning for Code RL in GPU Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.01804)
  - **Institution:** Moore Threads AI
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **DRDebug: Don't Regenerate, Debug: A Domain-Specific Agent for Repairing Near-Miss Accelerator Kernels** [![AAAI 2027](https://img.shields.io/badge/AAAI-27-green)](https://arxiv.org/abs/2608.02712) [![Stars](https://img.shields.io/github/stars/Shenxiu-WU/DRDebug)](https://github.com/Shenxiu-WU/DRDebug) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://shenxiu-wu.github.io/DRDebug/)
  - **Institution:** City University of Hong Kong, Huawei
  - **Type:** Agentic workflow · **Kernel:** `Ascend C` · **Hardware:** Ascend · **Benchmark:** NPUKernelBench, CANN-Bench
- **Contour: Extensible Mapping Surfaces for Agentic Accelerator Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.00894)
  - **Institution:** University of Michigan, University of Texas at Austin, University of Glasgow
  - **Type:** Agentic workflow · **Hardware:** Research accelerators
- **ForgeStencil: Automating Per-Case Stencil Specialization from Kernels to 100+ Real Applications** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.06694) [![Stars](https://img.shields.io/github/stars/OpenBMB/ForgeStencil)](https://github.com/OpenBMB/ForgeStencil)
  - **Institution:** OpenBMB
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **CUDA-Harness: Harnessing Agentic CUDA Kernel Generation and Optimization from Natural Language** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.00058)
  - **Institution:** Shanghai Jiao Tong University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA

### 2026-07

- **AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.26661)
  - **Institution:** City University of Hong Kong, Hong Kong Yuwin Technology
  - **Type:** Search & evolution · **Kernel:** `Ascend C` · **Hardware:** Ascend
- **Compiler-Grounded Hierarchical Diagnosis for LLM-Based Triton Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.23089) [![Code](https://img.shields.io/badge/Code-GitCode-blue)](https://gitcode.com/cann/cannbot-skills)
  - **Institution:** Huawei
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** Ascend · **Benchmark:** NPUKernelBench
- **CUDAPerf: Multi-turn RL with Structural and Performance Aware Rewards for CUDA Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.20908)
  - **Institution:** Iowa State University, Cisco AI Research
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Harness Engineering for LLM-Driven GPU Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.17979) [![Stars](https://img.shields.io/github/stars/syhya/mlsys26-flashinfer-contest)](https://github.com/syhya/mlsys26-flashinfer-contest)
  - **Institution:** Baidu
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `Triton` `CUTLASS` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **SHADB: From Custom-Fit to Portable: Bridging the Gap Between Synthesized and Engineered GPU Query Execution** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.07632) [![Stars](https://img.shields.io/gitlab/stars/dislab%2FSHADB?gitlab_url=https%3A%2F%2Fgitlab.eurecom.fr)](https://gitlab.eurecom.fr/dislab/SHADB)
  - **Institution:** EURECOM
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `HIP` · **Hardware:** NVIDIA, AMD
- **NKI-Agent: Domain-Specific Fine-Tuning and Agentic Tool Use for Neuron Kernel Generation** [![ICML Workshop 2026](https://img.shields.io/badge/ICML_Workshop-26-green)](https://arxiv.org/abs/2607.04395) [![Stars](https://img.shields.io/github/stars/aws-samples/sample-ATX-custom-NKI-Agent)](https://github.com/aws-samples/sample-ATX-custom-NKI-Agent)
  - **Institution:** AWS
  - **Type:** Trained model · **Kernel:** `NKI` · **Hardware:** AWS Neuron · **Benchmark:** NKIGen-Bench
- **Hawk: Harnessing Hardware-Aware Knowledge for High-Performance NPU Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.01590)
  - **Institution:** Sun Yat-sen University, GBA National Technology Innovation Center, Peng Cheng Laboratory
  - **Type:** Trained model · **Kernel:** `Ascend C` · **Hardware:** Ascend · **Benchmark:** CANN-Bench, MultiKernelBench
- **GEAK v4** [![Stars](https://img.shields.io/github/stars/AMD-AGI/GEAK)](https://github.com/AMD-AGI/GEAK) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://rocm.docs.amd.com/projects/geak/en/latest/) [![Blog](https://img.shields.io/badge/Blog-AMD-blue)](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)
  - *AMD's multi-agent kernel optimizer spans HIP, Triton, FlyDSL, TileLang and Composable Kernel.*
  - **Institution:** AMD-AGI
  - **Type:** Open-source / industry system · **Kernel:** `HIP` `Triton` `FlyDSL` `TileLang` `Composable Kernel` · **Hardware:** AMD

### 2026-06

- **Experience Graphs: The Data Foundation for Self-Improving Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.29823)
  - **Institution:** Meta, University of Maryland
  - **Type:** Trained model
- **EGG: An Expert-Guided Agent Framework for Kernel Generation** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/han26h.html) [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.26758)
  - **Institution:** Beihang University, Shanghai Jiao Tong University, Tsinghua University, Approaching.AI
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, TritonBench
- **KernelPro: Optimizing CUDA like a Human: Micro-Profiling Tools as Expert Surrogates for LLM-Based GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.26453) [![Artifacts](https://img.shields.io/badge/Artifacts-arXiv-lightgrey)](https://arxiv.org/abs/2606.26453)
  - **Institution:** AWS, Siemens, University of Minnesota
  - **Type:** Search & evolution · **Kernel:** `CUDA` `CUTLASS` `CuTe` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **SpecGen: Accelerating Agentic Kernel Optimization with Speculative Generation** [![PPoPP 2027](https://img.shields.io/badge/PPoPP-27-green)](https://arxiv.org/abs/2606.17518) [![Stars](https://img.shields.io/github/stars/guojihu-hana/SpecGen)](https://github.com/guojihu-hana/SpecGen) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://agent4infra-lab.github.io/specgen-app/)
  - **Institution:** Fudan University, Shanghai Jiao Tong University, Shanghai AI Laboratory, Hong Kong University of Science and Technology, CUHK, SenseTime Research
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Hawkeye: Hardware-Aware GPU Kernel Optimization with Minimal Supervision** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/sydney/poster/155018)
  - **Type:** Agentic workflow · **Hardware:** NVIDIA
- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.16497) [![Stars](https://img.shields.io/github/stars/GAIR-NLP/daVinci-kernel)](https://github.com/GAIR-NLP/daVinci-kernel)
  - **Institution:** Shanghai Innovation Institute, Shanghai Jiao Tong University, GAIR
  - **Type:** Trained model · **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **AutoMegaKernel: A Statically-Checked Agent Harness for Self-Retargeting Megakernel Synthesis** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.09682) [![Code archived](https://img.shields.io/badge/Code-archived-lightgrey)](https://github.com/RightNow-AI/AutoMegaKernel)
  - **Institution:** RightNow AI (YC)
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **AgentCompile: An LLM-Guided Compiler for Direct CUDA Inference** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.07665) [![Stars](https://img.shields.io/github/stars/veneno1213822/AgentCompile)](https://github.com/veneno1213822/AgentCompile)
  - **Institution:** City University of Hong Kong (Dongguan), City University of Hong Kong
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **MusaCoder: Native GPU Kernel Generation with Full-Stack Training on Moore Threads GPU** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.04847) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/MooreThreads/MusaCoder-27B)
  - **Institution:** Moore Threads
  - **Type:** Trained model · **Kernel:** `MUSA C` `CUDA` · **Hardware:** NVIDIA, Moore Threads · **Benchmark:** KernelBench
- **MoziFlux** [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/BiSheng-Compiler-Agents/MoziFlux)
  - *Apache-2.0 Hermes-driven Triton-Ascend optimizer with CANN/cannsim local and remote gates, an episode store, a 100-task KernelBench L1 corpus, and checked-in optimized kernels with per-task reports.*
  - **Institution:** BiSheng-Compiler-Agents
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** Ascend
- **MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation** [![ICML Workshop 2026](https://img.shields.io/badge/ICML_Workshop-26-green)](https://arxiv.org/abs/2607.20501) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/amazon-science/ModularKernelEvolution)
  - **Institution:** University of British Columbia, AWS
  - **Type:** Search & evolution · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench, KernelBench
- **Kernel Forge: An Agent Harness for LLM-based Generation and Optimization of CUDA Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.24762) [![Stars](https://img.shields.io/github/stars/TheJoshBrod/KernelForge)](https://github.com/TheJoshBrod/KernelForge)
  - **Institution:** University of Michigan
  - **Type:** Search & evolution · **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA, AMD
- **Atrex Kernel Agent (AKA): Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.14541) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/alibaba/atrex-kernel-agent)
  - **Institution:** ATREX Team, Alibaba Group
  - **Type:** Agentic workflow · **Kernel:** `FlyDSL` `Triton` `CUDA` `Gluon` `CUTLASS` `CuTe` `TileLang` · **Hardware:** NVIDIA, AMD, T-Head PPU

### 2026-05

- **GPU Forecasters: Language Models as Selective Surrogates for Kernel Runtime Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.31464) [![Stars](https://img.shields.io/github/stars/codezakh/gpu-forecasters)](https://github.com/codezakh/gpu-forecasters) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/codezakh/gpu-forecasters-gpt-oss-20b-correctness-brier) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/codezakh/gpu-forecasters-puct-search-events)
  - **Institution:** University of North Carolina at Chapel Hill, Allen Institute for AI, Johns Hopkins University, University of Texas at Austin
  - **Type:** Trained model · **Hardware:** NVIDIA
- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization** [![EMNLP 2026](https://img.shields.io/badge/EMNLP-26-green)](https://aclanthology.org/2026.emnlp-main.531/) [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.29734)
  - **Institution:** University of Chinese Academy of Sciences, Institute of Automation (CAS), Zhongguancun Academy, Renmin University of China, XinZhuAI
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **KLineage: Recovering the Missing When of Kernel Optimization by Deoptimizing Experts** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.28213) [![Stars](https://img.shields.io/github/stars/ict-agent/klineage)](https://github.com/ict-agent/klineage)
  - **Institution:** Institute of Computing Technology (CAS), University of Chinese Academy of Sciences, Xi'an Jiaotong University
  - **Type:** Agentic workflow · **Hardware:** NVIDIA, Ascend · **Benchmark:** KernelBench, MultiKernelBench
- **Step-TP: A Grounded, Step-Level Dataset with Chain-of-Thought Reasoning for LLM-Guided Tensor Program Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.25954) [![Stars](https://img.shields.io/github/stars/LIUMENGFAN-gif/StepTP)](https://github.com/LIUMENGFAN-gif/StepTP)
  - **Institution:** University of Hong Kong, Ant Group, University of Science and Technology of China
  - **Type:** Trained model · **Kernel:** `TVM` · **Hardware:** NVIDIA
- **CODA: Rewriting Transformer Blocks as GEMM-Epilogue Programs** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/atlanta/poster/153802) [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.19269) [![Stars](https://img.shields.io/github/stars/open-lm-engine/coda-kernels)](https://github.com/open-lm-engine/coda-kernels)
  - **Institution:** MIT, Princeton University, Meta, Together AI
  - **Type:** Agentic workflow · **Kernel:** `CODA` · **Hardware:** NVIDIA
- **AlphaEvolve for FHE on TPUs: Adapting AlphaEvolve to Optimize Fully Homomorphic Encryption on TPUs** [![ISCA Workshop 2026](https://img.shields.io/badge/ISCA_Workshop-26-green)](https://arxiv.org/abs/2605.14718)
  - **Institution:** Google
  - **Type:** Search & evolution · **Kernel:** `JAX` · **Hardware:** Google TPU
- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.30359)
  - **Institution:** Chinese University of Hong Kong, Huawei
  - **Type:** Search & evolution · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **KEET: Explaining Performance of GPU Kernels Using LLM Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.04467)
  - **Institution:** University of Maryland, NVIDIA, Lawrence Livermore National Laboratory
  - **Type:** Single-pass / tooling · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **CuBridge: An LLM-Based Framework for Understanding and Reconstructing High-Performance Attention Kernels** [![ACL 2026](https://img.shields.io/badge/ACL-26-green)](https://aclanthology.org/2026.acl-long.500/) [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.05023)
  - **Institution:** Shanghai Jiao Tong University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **Qwen3.7-Max Autonomous Kernel Optimization** [![Blog](https://img.shields.io/badge/Blog-Qwen-blue)](https://qwen.ai/blog?id=qwen3.7)
  - *Qwen3.7-Max wrote, profiled and optimized SGLang's Extend Attention kernel on a T-Head ZW-M890 PPU without hardware documentation or example kernels.*
  - **Institution:** Alibaba (Qwen Team)
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** T-Head PPU
- **MoE-Kernel-Agent: Full-Agent Technical Write-up** [![Stars](https://img.shields.io/github/stars/Jerry2423/MoE-Kernel-Agent)](https://github.com/Jerry2423/MoE-Kernel-Agent)
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **KernelBrain: Coarse-to-Fine, Budget-Aware Search for Agentic GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.02611)
  - **Institution:** Microsoft
  - **Type:** Search & evolution · **Kernel:** `Triton` · **Hardware:** NVIDIA
- **KDA: Kernel Design Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.38337) [![Stars](https://img.shields.io/github/stars/NVlabs/kda)](https://github.com/NVlabs/kda)
  - **Institution:** Nunchux, Carnegie Mellon University, NVIDIA, MIT, RadixArk, Databricks, Nebius, University of Washington
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `CuTe` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench, SOL-ExecBench
- **KDA-Pilot** [![Stars](https://img.shields.io/github/stars/BBuf/KDA-Pilot)](https://github.com/BBuf/KDA-Pilot)
  - *Evidence-first autonomous SGLang kernel-optimization campaigns with production baselines, strict correctness gates, NCU/KernelWiki evidence, and replayable logs.*
  - **Institution:** RadixArk
  - **Type:** Open-source / industry system · **Kernel:** `Triton` `CUDA` `CUTLASS` · **Hardware:** NVIDIA
- **FlashInfer MLSys 2026 GDN Kernel - Team Kachua** [![Report](https://img.shields.io/badge/Report-26.05-blue)](https://github.com/flashinfer-ai/mlsys26-contest/blob/2f87893/writeups/Kachua-GDN-Agent-Assisted.pdf) [![Stars](https://img.shields.io/github/stars/romitjain/kachua-mlsys)](https://github.com/romitjain/kachua-mlsys)
  - **Type:** Agentic workflow · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **Houmao Agentic Kernel Optimization: Agentic Kernel Optimization: Generating State-of-the-Art GPU Kernels Without Hand-Written CUDA** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.14560) [![Stars](https://img.shields.io/github/stars/igamenovoer/houmao)](https://github.com/igamenovoer/houmao) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/CodeGandee/flashinfer-bench-starter-kit/tree/main/solution/cuda)
  - **Institution:** Intellifusion
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `CUTLASS` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **cuda-opt-agent** [![Stars](https://img.shields.io/github/stars/KernelFlow-ops/cuda-opt-agent)](https://github.com/KernelFlow-ops/cuda-opt-agent)
  - *LangGraph-orchestrated agent for CUDA kernel optimization with an nvcc compile+correctness gate, adaptive 3-phase NCU profiling, and multi-GPU hyperparameter search.*
  - **Type:** Open-source / industry system · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **Auto GPU Kernel: Autonomous Kernel Discovery for DeepSeek Sparse Attention** [![Stars](https://img.shields.io/github/stars/Dogacel/auto-gpu-kernel)](https://github.com/Dogacel/auto-gpu-kernel)
  - **Institution:** fal
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **AMDKernelVault: Large-Scale Datasets and Agentic Training for AMD GPU Kernel Optimization** [![EMNLP Findings 2026](https://img.shields.io/badge/EMNLP_Findings-26-green)](https://aclanthology.org/2026.findings-emnlp.1493/) [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.12471) [![Stars](https://img.shields.io/github/stars/AMD-AGI/AMDKernelVault)](https://github.com/AMD-AGI/AMDKernelVault) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/amd/AIG-Datasets)
  - **Institution:** AMD
  - **Type:** Trained model · **Kernel:** `HIP` `Triton` · **Hardware:** AMD · **Benchmark:** KernelBench, TritonBench
- **AKO4X: AKO: Agentic Kernel Optimization** [![Stars](https://img.shields.io/github/stars/TongmingLAIC/AKO4X)](https://github.com/TongmingLAIC/AKO4X)
  - **Institution:** TLAIC
  - **Type:** Open-source / industry system · **Kernel:** `Triton` `CUDA` `TileLang` `CUTLASS` `CuTe` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench

### 2026-04

- **LEGO: An LLM-Enabled Hierarchical Optimizer for Tensor Computation Graphs with Structure-Aware Search and Compositional Synthesis** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/xu26cf.html) [![Stars](https://img.shields.io/github/stars/mmt-at/LEGO)](https://github.com/mmt-at/LEGO)
  - **Institution:** Institute of Computing Technology (CAS), University of Chinese Academy of Sciences, University of New South Wales, University of Leeds
  - **Type:** Search & evolution · **Hardware:** NVIDIA
- **FACT: Compositional Kernel Synthesis with a Three-Stage Agentic Workflow** [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.26666)
  - **Institution:** Virginia Tech
  - **Type:** Agentic workflow · **Kernel:** `CUTLASS` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **AdaExplore: Failure-Driven Adaptation and Diversity-Preserving Search for Efficient Kernel Generation** [![COLM Workshop 2026](https://img.shields.io/badge/COLM_Workshop-26-green)](https://arxiv.org/abs/2604.16625) [![Stars](https://img.shields.io/github/stars/StigLidu/AdaExplore)](https://github.com/StigLidu/AdaExplore)
  - **Institution:** Carnegie Mellon University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench, KernelBench, TritonBench
- **Ave: Guiding Agentic GPU Optimization Using Data-Flow Invariants** [![SOSP 2026](https://img.shields.io/badge/SOSP-26-green)](https://arxiv.org/abs/2604.18616) [![Stars](https://img.shields.io/github/stars/causalflow-ai/avelang)](https://github.com/causalflow-ai/avelang)
  - **Institution:** CausalFlow, Hong Kong University of Science and Technology, University of Chinese Academy of Sciences, UC Riverside, Tsinghua University, Stanford University
  - **Type:** Agentic workflow · **Kernel:** `HIP` · **Hardware:** AMD · **Benchmark:** KernelBench
- **Cursor Multi-Agent Kernel Optimization** [![Blog](https://img.shields.io/badge/Blog-Cursor-blue)](https://cursor.com/blog/multi-agent-kernels) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/anysphere/kernel-optimization-results)
  - *A planner coordinated parallel agents to optimize 235 kernels from over 124 open-source models on 27 NVIDIA B200 GPUs using SOL-ExecBench.*
  - **Institution:** Cursor, NVIDIA
  - **Type:** Open-source / industry system · **Kernel:** `CUDA` `CUTLASS` `CuTe` `PTX` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **Record-Remix-Replay: Hierarchical GPU Kernel Optimization using Evolutionary Search** [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.11109) [![Stars](https://img.shields.io/github/stars/llnl/Mneme)](https://github.com/llnl/Mneme)
  - **Institution:** Lawrence Livermore National Laboratory
  - **Type:** Search & evolution · **Hardware:** NVIDIA, AMD
- **CuTeGen: An LLM-Based Agentic Framework for Generation and Optimization of High-Performance GPU Kernels using CuTe** [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.01489) [![Stars](https://img.shields.io/github/stars/taratt/cutegen)](https://github.com/taratt/cutegen)
  - **Institution:** University of Toronto, Standard Kernel
  - **Type:** Agentic workflow · **Kernel:** `CuTe` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **TileGym** [![Stars](https://img.shields.io/github/stars/NVIDIA/TileGym)](https://github.com/NVIDIA/TileGym) [![Blog](https://img.shields.io/badge/Blog-NVIDIA-blue)](https://developer.nvidia.com/blog/automating-gpu-kernel-translation-with-ai-agents-cutile-python-to-cutile-jl)
  - *LLM agent 'skill' auto-translating cuTile Python kernels to cuTile.jl (Julia) in one validated pass (17 rules, static validator).*
  - **Institution:** NVIDIA
  - **Type:** Open-source / industry system · **Kernel:** `cuTile` · **Hardware:** NVIDIA
- **Neuron Agentic Development** [![Stars](https://img.shields.io/github/stars/aws-neuron/neuron-agentic-development)](https://github.com/aws-neuron/neuron-agentic-development) [![Blog](https://img.shields.io/badge/Blog-AWS-blue)](https://aws.amazon.com/blogs/machine-learning/stop-hand-tuning-kernels-how-neuron-agentic-development-accelerates-aws-trainium-optimizations/)
  - *Open-source agent/skill toolkit for the NKI kernel lifecycle: authoring, debugging, profiling, performance optimization, and API migration on Trainium and Inferentia.*
  - **Institution:** AWS
  - **Type:** Open-source / industry system · **Kernel:** `NKI` · **Hardware:** AWS Neuron

### 2026-03

- **muCUTLASS + Speed-of-Light Guidance: Efficient Agentic GPU Kernel Optimization with a Compact Domain-Specific Language and Speed-of-Light Guidance** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/sydney/poster/148269) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.29010)
  - **Institution:** NVIDIA, Stanford University
  - **Type:** Agentic workflow · **Kernel:** `CUTLASS` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization** [![ICML Workshop 2026](https://img.shields.io/badge/ICML_Workshop-26-green)](https://arxiv.org/abs/2603.28342) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://github.com/InternLM/Kernel-Smith)
  - **Institution:** Shanghai AI Laboratory
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Liger Kernel Skills** [![Code](https://img.shields.io/badge/Code-GitHub-blue)](https://github.com/linkedin/Liger-Kernel/tree/main/.agents/skills)
  - *Agent workflows generate Triton kernels from PyTorch references, integrate them into Liger Kernel, and profile and optimize existing operators.*
  - **Institution:** LinkedIn
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** NVIDIA
- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/atlanta/poster/153311) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.24517)
  - **Institution:** NVIDIA
  - **Type:** Search & evolution · **Kernel:** `CUDA` `PTX` · **Hardware:** NVIDIA
- **AscendOptimizer: Episodic Agent for Ascend NPU Operator Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.23566)
  - **Institution:** East China Normal University, Tongji University
  - **Type:** Agentic workflow · **Kernel:** `Ascend C` · **Hardware:** Ascend
- **DRTriton: Large-Scale Synthetic Data Driven Reinforcement Learning for Triton Kernel Generation** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/atlanta/poster/148751) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.21465) [![Stars](https://img.shields.io/github/stars/Optimization-AI/DRTriton)](https://github.com/Optimization-AI/DRTriton) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/siqi00/DRTriton) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/siqi00/DRTriton-Data)
  - **Institution:** Texas A&M University, Oracle
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search** [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.21331) [![Code archived](https://img.shields.io/badge/Code-archived-lightgrey)](https://github.com/RightNow-AI/autokernel)
  - **Institution:** RightNow AI (YC)
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA
- **KernelFoundry: Hardware-Aware Evolutionary GPU Kernel Optimization** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/wiedemann26a.html) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.12440)
  - **Institution:** Intel
  - **Type:** Search & evolution · **Kernel:** `SYCL` `CUDA` · **Hardware:** NVIDIA, Intel · **Benchmark:** KernelBench
- **EvoKernel: Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/zheng26h.html) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.10846) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://evokernel.zhuo.li/)
  - **Institution:** Shanghai Jiao Tong University
  - **Type:** Trained model · **Kernel:** `Ascend C` · **Hardware:** Ascend · **Benchmark:** KernelBench
- **KernelSkill: KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms** [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.10085) [![Stars](https://img.shields.io/github/stars/0satan0/KernelMem)](https://github.com/0satan0/KernelMem)
  - **Institution:** Beihang University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, TritonBench
- **CUDAMaster: Making LLMs Optimize Multi-Scenario CUDA Kernels Like Experts** [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.07169) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://hanyx2021.github.io/MSKernelBenchDemo/)
  - **Institution:** Tsinghua University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **StitchCUDA: An Automated Multi-Agents End-to-End GPU Programing Framework with Rubric-based Agentic Reinforcement Learning** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/li26jc.html) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.02637) [![Stars](https://img.shields.io/github/stars/UMN-APEX-Lab/StitchCUDA)](https://github.com/UMN-APEX-Lab/StitchCUDA)
  - **Institution:** University of Minnesota
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **CUCo: An Agentic Framework for Compute and Communication Co-design** [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.02376) [![Stars](https://img.shields.io/github/stars/UT-InfraAI/cuco)](https://github.com/UT-InfraAI/cuco)
  - **Institution:** University of Texas at Austin
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **DSL-Monkeys: Self-Generated In-Context Examples for Low-Resource GPU DSL Kernels** [![ICLR Workshop 2026](https://img.shields.io/badge/ICLR_Workshop-26-green)](https://openreview.net/forum?id=2yS4j1C3zi)
  - **Institution:** Stanford University, Together AI
  - **Type:** Trained model · **Kernel:** `TileLang` `ThunderKittens` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Standard Kernel** [![Blog](https://img.shields.io/badge/Blog-Standard_Kernel-blue)](https://standardkernel.com/blog/announcing-our-seed-round-is-kernel-generation-solved/)
  - *Hybrid program-analysis + LLM reasoning at the PTX layer across Triton / TileLang / ThunderKittens / CUTLASS.*
  - **Institution:** Standard Kernel
  - **Type:** Open-source / industry system · **Kernel:** `PTX` · **Hardware:** NVIDIA
- **ROCm Hyperloom** [![Stars](https://img.shields.io/github/stars/AMD-AGI/Hyperloom)](https://github.com/AMD-AGI/Hyperloom) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://rocm.docs.amd.com/projects/hyperloom/en/latest/index.html) [![Blog](https://img.shields.io/badge/Blog-AMD-blue)](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/AMD-AGI/Hyperloom/tree/79856335c65047ac11264132167def97047f83e5/.cursor/skills/inference-optimization/results/qwen3-14b-mi355x)
  - *Multi-agent inference optimization across serving settings, framework source, and generated GPU kernels, with independent end-to-end measurement and a reusable recipe knowledge base.*
  - **Institution:** AMD
  - **Type:** Open-source / industry system · **Kernel:** `HIP` `Triton` `FlyDSL` · **Hardware:** AMD
- **PyTorch KernelAgent** [![Stars](https://img.shields.io/github/stars/meta-pytorch/KernelAgent)](https://github.com/meta-pytorch/KernelAgent) [![Blog](https://img.shields.io/badge/Blog-PyTorch-blue)](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)
  - *5-agent system (Profiler / Judge / Analyze / Orchestrator / Benchmark) + NCU + roofline.*
  - **Institution:** Meta
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **MaxKernel: Agentic Kernel Generation for TPUs** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://arxiv.org/abs/2609.04523) [![Code](https://img.shields.io/badge/Code-GitHub-blue)](https://github.com/AI-Hypercomputer/accelerator-agents/tree/main/maxkernel/adk) [![Dataset](https://img.shields.io/badge/Dataset-GitHub-yellow)](https://github.com/AI-Hypercomputer/accelerator-agents/tree/main/JAXBench) [![Blog](https://img.shields.io/badge/Blog-Google-blue)](https://discuss.google.dev/t/maxkernel-automating-pallas-kernel-generation-and-optimization-via-agentic-systems/366686) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/AI-Hypercomputer/accelerator-agents/tree/main/maxkernel/evaluation)
  - **Institution:** Google, Google DeepMind
  - **Type:** Search & evolution · **Kernel:** `Pallas` `JAX` · **Hardware:** Google TPU
- **CANNBot Skills** [![Code](https://img.shields.io/badge/Code-GitCode-blue)](https://gitcode.com/cann/cannbot-skills) [![Changelog](https://img.shields.io/badge/Changelog-GitCode-blue)](https://gitcode.com/cann/cannbot-skills/blob/master/CHANGELOG.md)
  - *CANNBot skills guide agents through designing, implementing, reviewing and testing Ascend operators in Ascend C, Catlass, PyPTO, TileLang and Triton.*
  - **Institution:** Huawei CANN
  - **Type:** Open-source / industry system · **Kernel:** `Ascend C` `Catlass` `PyPTO` `TileLang` `Triton` · **Hardware:** Ascend
- **AscendOpGenAgent** [![Stars](https://img.shields.io/github/stars/Just-it/AscendOpGenAgent)](https://github.com/Just-it/AscendOpGenAgent) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/Just-it/AscendOpGenAgent/tree/main/archive_tasks)
  - *Claude Code agent and skill workflows generate and validate Triton-Ascend and Ascend C operators, with batch evaluation and an AutoResearch plan/edit/evaluate/keep-or-discard loop.*
  - **Type:** Open-source / industry system · **Kernel:** `Triton` `Ascend C` · **Hardware:** Ascend
- **AKO / AKO4ALL** [![Stars](https://img.shields.io/github/stars/TongmingLAIC/AKO4ALL)](https://github.com/TongmingLAIC/AKO4ALL) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://tongminglaic.github.io/AKO/)
  - *Generic coding-agent harness for kernel optimization.*
  - **Institution:** TLAIC
  - **Type:** Open-source / industry system · **Kernel:** `Triton` `CUDA` `TileLang` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench

### 2026-02

- **CUDA Agent: Large-Scale Agentic RL for High-Performance CUDA Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.24286) [![Stars](https://img.shields.io/github/stars/BytedTsinghua-SIA/CUDA-Agent)](https://github.com/BytedTsinghua-SIA/CUDA-Agent) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/BytedTsinghua-SIA/CUDA-Agent-Ops-6K) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://cuda-agent.github.io/)
  - **Institution:** ByteDance, Tsinghua University
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model** [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.19128) [![Stars](https://img.shields.io/github/stars/caoshiyi/K-Search)](https://github.com/caoshiyi/K-Search)
  - **Institution:** UC Berkeley
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning** [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.14293) [![Stars](https://img.shields.io/github/stars/NVlabs/KernelBlaster)](https://github.com/NVlabs/KernelBlaster)
  - **Institution:** NVIDIA, UC Berkeley
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **OptiML: An End-to-End Framework for Program Synthesis and CUDA Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.12305)
  - **Institution:** Iowa State University
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **DICE: Diffusion Large Language Models Excel at Generating CUDA Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.11715) [![Stars](https://img.shields.io/github/stars/deadlykitten4/DICE)](https://github.com/deadlykitten4/DICE)
  - **Institution:** Westlake University
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Makora: Fine-Tuning GPT-5 for GPU Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.11000)
  - **Institution:** Makora
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Surprisal-Guided Selection: Compute-Optimal Test-Time Strategies for Execution-Grounded Code Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.07670) [![Stars](https://img.shields.io/github/stars/jbarnes850/test-time-training)](https://github.com/jbarnes850/test-time-training) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/Jarrodbarnes/KernelBench-RLVR-120b)
  - **Institution:** Arc Intelligence
  - **Type:** Trained model · **Benchmark:** KernelBench
- **DR. KERNEL: Reinforcement Learning Done Right for Triton Kernel Generations** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/liu26fd.html) [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.05885) [![Stars](https://img.shields.io/github/stars/hkust-nlp/KernelGYM)](https://github.com/hkust-nlp/KernelGYM)
  - **Institution:** Hong Kong University of Science and Technology
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Apex** [![Stars](https://img.shields.io/github/stars/AMD-AGI/Apex)](https://github.com/AMD-AGI/Apex)
  - *Apex profiles LLM serving workloads on AMD GPUs and uses coding agents to optimize bottleneck kernels, checking compilation, correctness and speedup.*
  - **Institution:** AMD
  - **Type:** Open-source / industry system · **Kernel:** `HIP` `Triton` · **Hardware:** AMD

### 2026-01

- **AscendCraft: Automatic Ascend NPU Kernel Generation via DSL-Guided Transcompilation** [![arXiv](https://img.shields.io/badge/arXiv-26.01-red)](https://arxiv.org/abs/2601.22760)
  - **Institution:** Nanjing University, Huawei
  - **Type:** Agentic workflow · **Kernel:** `Ascend C` · **Hardware:** Ascend · **Benchmark:** MultiKernelBench
- **SparseRL: Mastering Sparse CUDA Generation through Pretrained Models and Deep Reinforcement Learning** [![ICLR 2026](https://img.shields.io/badge/ICLR-26-green)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/32400dbdd8b99abe47a49e43dcb1fcf5-Abstract-Conference.html) [![Stars](https://img.shields.io/github/stars/QiWu-NCIC/SparseRL)](https://github.com/QiWu-NCIC/SparseRL)
  - **Institution:** Institute of Computing Technology (CAS), University of Chinese Academy of Sciences, Hong Kong University of Science and Technology
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **A Two-Stage GPU Kernel Tuner Combining Semantic Refactoring and Search-Based Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.01-red)](https://arxiv.org/abs/2601.12698)
  - **Institution:** Nankai University, Beijing Institute of Computer Technology and Applications
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **AscendKernelGen: LLM-Driven Kernel Generation for NPUs** [![ACL Findings 2026](https://img.shields.io/badge/ACL_Findings-26-green)](https://aclanthology.org/2026.findings-acl.1533/) [![arXiv](https://img.shields.io/badge/arXiv-26.01-red)](https://arxiv.org/abs/2601.07160) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/AscendKernelGen/KernelGen-LM-MoE-30B) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/AscendKernelGen/Ascend-COT-v1)
  - **Institution:** Peng Cheng Laboratory
  - **Type:** Trained model · **Kernel:** `Ascend C` · **Hardware:** Ascend · **Benchmark:** NPUKernelBench
- **Xe-Forge: Multi-Stage LLM-Powered Kernel Optimization for Intel GPU** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.26118) [![Stars](https://img.shields.io/github/stars/IntelLabs/X-Forge)](https://github.com/IntelLabs/X-Forge)
  - **Institution:** Intel Labs
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** Intel · **Benchmark:** KernelBench
- **TT-Lang + Claude Skills** [![Stars](https://img.shields.io/github/stars/tenstorrent/tt-lang)](https://github.com/tenstorrent/tt-lang)
  - *Python-embedded DSL for Tenstorrent hardware with AI codegen in the loop.*
  - **Institution:** Tenstorrent
  - **Type:** Open-source / industry system · **Kernel:** `TT-Lang` · **Hardware:** Tenstorrent
- **GEAK-Triton v2** [![Stars](https://img.shields.io/github/stars/AMD-AGI/GEAK)](https://github.com/AMD-AGI/GEAK) [![Blog](https://img.shields.io/badge/Blog-AMD-blue)](https://rocm.blogs.amd.com/artificial-intelligence/geak-agents-family/README.html)
  - *Extension of the GEAK family for AMD GPUs.*
  - **Institution:** AMD-AGI
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** AMD
- **GEAK-HIP** [![Stars](https://img.shields.io/github/stars/AMD-AGI/GEAK)](https://github.com/AMD-AGI/GEAK) [![Blog](https://img.shields.io/badge/Blog-AMD-blue)](https://rocm.blogs.amd.com/software-tools-optimization/geak-hip-optimizations/README.html)
  - *GEAK extension for iterative HIP-kernel optimization on AMD GPUs.*
  - **Institution:** AMD-AGI
  - **Type:** Open-source / industry system · **Kernel:** `HIP` · **Hardware:** AMD
- **CUDAnalyst: Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/chong26b.html) [![Stars](https://img.shields.io/github/stars/yuxuan-z19/cudanalyst)](https://github.com/yuxuan-z19/cudanalyst)
  - **Institution:** Tsinghua University, Beijing National Research Center for Information Science and Technology
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench

### 2025-12

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta** [![ISCA 2026](https://img.shields.io/badge/ISCA-26-green)](https://arxiv.org/abs/2512.23236) [![Blog](https://img.shields.io/badge/Blog-Meta-blue)](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)
  - **Institution:** Meta
  - **Type:** Trained model · **Kernel:** `CUDA` `Triton` `TileLang` `CUTLASS` `HIP` · **Hardware:** NVIDIA, Meta MTIA · **Benchmark:** KernelBench
- **AKG-AGENT: AKG kernel Agent: A Multi-Agent Framework for Cross-Platform Kernel Synthesis** [![arXiv](https://img.shields.io/badge/arXiv-25.12-red)](https://arxiv.org/abs/2512.23424) [![Code](https://img.shields.io/badge/Code-GitHub-blue)](https://github.com/mindspore-ai/akg/tree/master/akg_agents)
  - **Institution:** Huawei, Hunan University
  - **Type:** Agentic workflow · **Kernel:** `Triton` `TileLang` `Ascend C` `CUDA` · **Hardware:** NVIDIA, Ascend, CPU · **Benchmark:** KernelBench
- **PEAK: A Performance Engineering AI-Assistant for GPU Kernels Powered by Natural Language Transformations** [![arXiv](https://img.shields.io/badge/arXiv-25.12-red)](https://arxiv.org/abs/2512.19018)
  - **Institution:** Stanford University, Microsoft Research
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `HIP` · **Hardware:** NVIDIA, AMD
- **cuPilot: A Strategy-Coordinated Multi-agent Framework for CUDA Kernel Evolution** [![DAC 2026](https://img.shields.io/badge/DAC-26-green)](https://arxiv.org/abs/2512.16465) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/champloo2878/cuPilot-Kernels)
  - **Institution:** Southeast University, Tsinghua University, Tsing Micro
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **GPU Kernel Optimization Beyond Full Builds: An LLM Framework with Minimal Executable Programs** [![PAKDD 2026](https://img.shields.io/badge/PAKDD-26-green)](https://arxiv.org/abs/2512.22147)
  - **Institution:** Xi'an Jiaotong University
  - **Type:** Agentic workflow · **Hardware:** NVIDIA, Hygon DCU
- **TritonForge: Profiling-Guided Framework for Automated Triton Kernel Optimization** [![ICSE Workshop 2026](https://img.shields.io/badge/ICSE_Workshop-26-green)](https://conf.researchr.org/details/icse-2026/llm4code-2026-papers/17/TritonForge-Profiling-Guided-Framework-for-Automated-Triton-Kernel-Optimization) [![arXiv](https://img.shields.io/badge/arXiv-25.12-red)](https://arxiv.org/abs/2512.09196) [![Stars](https://img.shields.io/github/stars/RLsys-Foundation/TritonForge)](https://github.com/RLsys-Foundation/TritonForge)
  - **Institution:** RLsys Foundation
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** NVIDIA, AMD · **Benchmark:** TritonBench
- **TritorX: Agentic Operator Generation for ML ASICs** [![arXiv](https://img.shields.io/badge/arXiv-25.12-red)](https://arxiv.org/abs/2512.10977)
  - **Institution:** Meta
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** Meta MTIA
- **CUDA-L2: Surpassing cuBLAS Performance for Matrix Multiplication through Reinforcement Learning** [![arXiv](https://img.shields.io/badge/arXiv-25.12-red)](https://arxiv.org/abs/2512.02551) [![Stars](https://img.shields.io/github/stars/ornith-ai/CUDA-L2)](https://github.com/ornith-ai/CUDA-L2)
  - **Institution:** DeepReinforce
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA

### 2025-11

- **Automated Design Optimization via Strategic Search with Large Language Models** [![arXiv](https://img.shields.io/badge/arXiv-25.11-red)](https://arxiv.org/abs/2511.22651)
  - **Institution:** University of Michigan
  - **Type:** Agentic workflow · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **QiMeng-Kernel: Macro-Thinking Micro-Coding Paradigm for LLM-Based High-Performance GPU Kernel Generation** [![AAAI 2026](https://img.shields.io/badge/AAAI-26-green)](https://ojs.aaai.org/index.php/AAAI/article/view/40155) [![arXiv](https://img.shields.io/badge/arXiv-25.11-red)](https://arxiv.org/abs/2511.20100) [![Stars](https://img.shields.io/github/stars/QiMeng-IPRC/QiMeng-Kernel)](https://github.com/QiMeng-IPRC/QiMeng-Kernel)
  - **Institution:** Institute of Computing Technology (CAS)
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, TritonBench
- **KernelBand: Steering LLM-based Kernel Optimization via Hardware-Aware Multi-Armed Bandits** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/ran26b.html) [![arXiv](https://img.shields.io/badge/arXiv-25.11-red)](https://arxiv.org/abs/2511.18868) [![Stars](https://img.shields.io/github/stars/TongmingLAIC/KernelBand)](https://github.com/TongmingLAIC/KernelBand)
  - **Institution:** Peking University
  - **Type:** Search & evolution · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** TritonBench
- **Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems** [![MLSys 2026](https://img.shields.io/badge/MLSys-26-green)](https://mlsys.org/2026/papers/70f7474e-72d3-5275-ad02-764b3e4716c9) [![arXiv](https://img.shields.io/badge/arXiv-25.11-red)](https://arxiv.org/abs/2511.16964) [![Stars](https://img.shields.io/github/stars/pike-project/pike)](https://github.com/pike-project/pike) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/knagaitsev/pike-data-compressed)
  - **Institution:** Northwestern University, Lawrence Berkeley National Laboratory
  - **Type:** Agentic workflow · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization** [![MLSys 2026](https://img.shields.io/badge/MLSys-26-green)](https://mlsys.org/2026/papers/77bdba65-7717-5286-97ce-5b3d1ef45e33) [![arXiv](https://img.shields.io/badge/arXiv-25.11-red)](https://arxiv.org/abs/2511.15915) [![Stars](https://img.shields.io/github/stars/zhang677/AccelOpt)](https://github.com/zhang677/AccelOpt)
  - **Institution:** Stanford University, AWS
  - **Type:** Agentic workflow · **Kernel:** `NKI` · **Hardware:** AWS Neuron · **Benchmark:** FlashInfer-Bench
- **PRAGMA: A Profiling-Reasoned Multi-Agent Framework for Automatic Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-25.11-red)](https://arxiv.org/abs/2511.06345)
  - **Institution:** Beihang University
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **KForge: LLM-Driven Cross-Platform Kernel Generation for AI Accelerators** [![ISCA Workshop 2026](https://img.shields.io/badge/ISCA_Workshop-26-green)](https://arxiv.org/abs/2606.02963)
  - **Institution:** Gimlet Labs
  - **Type:** Agentic workflow · **Kernel:** `Triton` `CUDA` `CUTLASS` `HIP` `SYCL` `Metal` · **Hardware:** NVIDIA, AMD, Intel, Apple · **Benchmark:** KernelBench
- **KernelFalcon** [![Blog](https://img.shields.io/badge/Blog-PyTorch-blue)](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/)
  - *Predecessor of PyTorch KernelAgent.*
  - **Institution:** Meta
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench

### 2025-10

- **CudaForge: An Agent Framework with Hardware Feedback for CUDA Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-25.11-red)](https://arxiv.org/abs/2511.01884) [![Stars](https://img.shields.io/github/stars/OptimAI-Lab/CudaForge)](https://github.com/OptimAI-Lab/CudaForge)
  - **Institution:** University of Minnesota
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Integrating Performance Tools in Model Reasoning for GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-25.10-red)](https://arxiv.org/abs/2510.17158)
  - **Institution:** Lawrence Livermore National Laboratory, University of Maryland
  - **Type:** Trained model · **Hardware:** NVIDIA
- **STARK: Strategic Team of Agents for Refining Kernels** [![ICLR 2026](https://img.shields.io/badge/ICLR-26-green)](https://iclr.cc/virtual/2026/poster/10007471) [![arXiv](https://img.shields.io/badge/arXiv-25.10-red)](https://arxiv.org/abs/2510.16996)
  - **Institution:** Meta
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **TritonRL: Training LLMs to Think and Code Triton Without Cheating** [![COLM 2026](https://img.shields.io/badge/COLM-26-green)](https://arxiv.org/abs/2510.17891)
  - **Institution:** Carnegie Mellon University, Amazon
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, TritonBench
- **ConCuR: Conciseness Makes State-of-the-Art Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-25.10-red)](https://arxiv.org/abs/2510.07356) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/lkongam/KernelCoder) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/lkongam/ConCuR) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://lkongam.github.io/ConCuR/)
  - **Institution:** Hong Kong University of Science and Technology
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models** [![arXiv](https://img.shields.io/badge/arXiv-25.10-red)](https://arxiv.org/abs/2510.03760)
  - **Institution:** City University of Hong Kong
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Opal: A Modular Framework for Optimizing Performance using Analytics and LLMs** [![arXiv](https://img.shields.io/badge/arXiv-25.10-red)](https://arxiv.org/abs/2510.00932)
  - **Institution:** Texas State University, University of Novi Sad
  - **Type:** Single-pass / tooling · **Hardware:** NVIDIA, AMD
- **ReGraphT: From Large to Small: Transferring CUDA Optimization Expertise via Reasoning Graph** [![ICLR 2026](https://img.shields.io/badge/ICLR-26-green)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c4e40d310af1be55f2c0f32cb16a9a16-Abstract-Conference.html) [![Stars](https://img.shields.io/github/stars/blacknickwield/ReGraphT)](https://github.com/blacknickwield/ReGraphT)
  - **Institution:** Institute of Computing Technology (CAS), University of Chinese Academy of Sciences, South China University of Technology
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **KernelGen (Flagos)** [![Stars](https://img.shields.io/github/stars/flagos-ai/kernelgen)](https://github.com/flagos-ai/kernelgen) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://kernelgen.flagos.io/)
  - *Interactive kernel generation platform.*
  - **Institution:** Flagos
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** NVIDIA

### 2025-09

- **EoK: Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models** [![arXiv](https://img.shields.io/badge/arXiv-25.09-red)](https://arxiv.org/abs/2509.14265) [![Stars](https://img.shields.io/github/stars/Optima-CityU/Evolution_of_Kernels)](https://github.com/Optima-CityU/Evolution_of_Kernels)
  - **Institution:** City University of Hong Kong
  - **Type:** Search & evolution · **Hardware:** RISC-V
- **Astra: A Multi-Agent System for GPU Kernel Performance Optimization** [![NeurIPS Workshop 2025](https://img.shields.io/badge/NeurIPS_Workshop-25-green)](https://arxiv.org/abs/2509.07506) [![Stars](https://img.shields.io/github/stars/Anjiang-Wei/Astra)](https://github.com/Anjiang-Wei/Astra)
  - **Institution:** Stanford University
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA

### 2025-08

- **SwizzlePerf: Hardware-Aware LLMs for GPU Kernel Performance Optimization** [![NeurIPS Workshop 2025](https://img.shields.io/badge/NeurIPS_Workshop-25-green)](https://arxiv.org/abs/2508.20258)
  - **Institution:** Harvard University, AMD
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** AMD

### 2025-07

- **GEAK: Introducing Triton Kernel AI Agent & Evaluation Benchmarks** [![arXiv](https://img.shields.io/badge/arXiv-25.07-red)](https://arxiv.org/abs/2507.23194) [![Stars](https://img.shields.io/github/stars/AMD-AGI/GEAK)](https://github.com/AMD-AGI/GEAK)
  - **Institution:** AMD-AGI
  - **Type:** Agentic workflow · **Kernel:** `Triton` · **Hardware:** AMD · **Benchmark:** TritonBench
- **CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning** [![ICLR 2026](https://img.shields.io/badge/ICLR-26-green)](https://iclr.cc/virtual/2026/poster/10007945) [![arXiv](https://img.shields.io/badge/arXiv-25.07-red)](https://arxiv.org/abs/2507.14111) [![Stars](https://img.shields.io/github/stars/ornith-ai/CUDA-L1)](https://github.com/ornith-ai/CUDA-L1)
  - **Institution:** DeepReinforce
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Kevin: Multi-Turn RL for Generating CUDA Kernels** [![ICLR 2026](https://img.shields.io/badge/ICLR-26-green)](https://iclr.cc/virtual/2026/poster/10006612) [![arXiv](https://img.shields.io/badge/arXiv-25.07-red)](https://arxiv.org/abs/2507.11948)
  - **Institution:** Cognition
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **AutoTriton: Automatic Triton Programming with Reinforcement Learning in LLMs** [![arXiv](https://img.shields.io/badge/arXiv-25.07-red)](https://arxiv.org/abs/2507.05687) [![Stars](https://img.shields.io/github/stars/AI9Stars/AutoTriton)](https://github.com/AI9Stars/AutoTriton)
  - **Institution:** Tsinghua University (THUNLP), AI9Stars
  - **Type:** Trained model · **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, TritonBench
- **QiMeng-Attention: SOTA Attention Operator is generated by SOTA Attention Algorithm** [![ACL Findings 2025](https://img.shields.io/badge/ACL_Findings-25-green)](https://aclanthology.org/2025.findings-acl.446/) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/QiMeng-IPRC/QiMeng-Attention)
  - **Institution:** Institute of Computing Technology (CAS)
  - **Type:** Single-pass / tooling · **Kernel:** `CUDA` · **Hardware:** NVIDIA

### 2025-06

- **GPU Kernel Scientist: An LLM-Driven Framework for Iterative Kernel Optimization** [![ICML Workshop 2025](https://img.shields.io/badge/ICML_Workshop-25-green)](https://arxiv.org/abs/2506.20807)
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **CUDA-LLM: LLMs Can Write Efficient CUDA Kernels** [![arXiv](https://img.shields.io/badge/arXiv-25.06-red)](https://arxiv.org/abs/2506.09092)
  - **Institution:** Shanghai Jiao Tong University
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **QiMeng-MuPa: Mutual-Supervised Learning for Sequential-to-Parallel Code Translation** [![NeurIPS 2025](https://img.shields.io/badge/NeurIPS-25-green)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d34f0c1158c1b8c4fcbe8fb2dbf0c552-Abstract-Conference.html) [![Stars](https://img.shields.io/github/stars/QiMeng-IPRC/QiMeng-MuPa)](https://github.com/QiMeng-IPRC/QiMeng-MuPa) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/collections/kcxain/qimeng-mupa) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/kcxain/BabelTower)
  - **Institution:** Institute of Computing Technology (CAS), University of Chinese Academy of Sciences, Institute of Microelectronics (CAS), Institute of Software (CAS)
  - **Type:** Trained model · **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **IntelliPerf** [![Stars](https://img.shields.io/github/stars/AMDResearch/intelliperf)](https://github.com/AMDResearch/intelliperf)
  - *Profiling-guided LLM framework for AMD GPUs.*
  - **Institution:** AMD Research
  - **Type:** Open-source / industry system · **Kernel:** `HIP` `Triton` · **Hardware:** AMD

### 2025-05

- **Autocomp: A Powerful and Portable Code Optimizer for Tensor Accelerators** [![NeurIPS Workshop 2025](https://img.shields.io/badge/NeurIPS_Workshop-25-green)](https://arxiv.org/abs/2505.18574) [![Stars](https://img.shields.io/github/stars/ucb-bar/autocomp)](https://github.com/ucb-bar/autocomp)
  - **Institution:** UC Berkeley
  - **Type:** Search & evolution · **Hardware:** NVIDIA, AWS Neuron, Research accelerators · **Benchmark:** KernelBench
- **QiMeng-TensorOp: One-Line Prompt is Enough for High-Performance Tensor Operator Generation with Hardware Primitives** [![IJCAI 2025](https://img.shields.io/badge/IJCAI-25-green)](https://ijcai.org/proceedings/2025/783) [![arXiv](https://img.shields.io/badge/arXiv-25.05-red)](https://arxiv.org/abs/2505.06302) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/QiMeng-IPRC/QiMeng-TensorOp)
  - **Institution:** Institute of Computing Technology (CAS)
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA, RISC-V
- **QiMeng-Xpiler: Transcompiling Tensor Programs for Deep Learning Systems with a Neural-Symbolic Approach** [![OSDI 2025](https://img.shields.io/badge/OSDI-25-green)](https://www.usenix.org/conference/osdi25/presentation/dong) [![arXiv](https://img.shields.io/badge/arXiv-25.05-red)](https://arxiv.org/abs/2505.02146) [![Stars](https://img.shields.io/github/stars/QiMeng-IPRC/QiMeng-Xpiler)](https://github.com/QiMeng-IPRC/QiMeng-Xpiler)
  - **Institution:** Institute of Computing Technology (CAS), University of Science and Technology of China, Cambricon
  - **Type:** Agentic workflow · **Kernel:** `CUDA` `HIP` · **Hardware:** NVIDIA, AMD, CPU, Cambricon
- **KernelLLM** [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/facebook/KernelLLM)
  - *Llama 3.1 8B fine-tuned on KernelBook (~25K torch-triton pairs).*
  - **Institution:** Meta
  - **Type:** Open-source / industry system · **Kernel:** `Triton` · **Hardware:** NVIDIA

### 2025-02

- **QiMeng-GEMM: Automatically Generating High-Performance Matrix Multiplication Code by Exploiting Large Language Models** [![AAAI 2025](https://img.shields.io/badge/AAAI-25-green)](https://ojs.aaai.org/index.php/AAAI/article/view/34461) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/QiMeng-IPRC/QiMeng-GEMM)
  - **Institution:** Institute of Computing Technology (CAS)
  - **Type:** Search & evolution · **Kernel:** `CUDA` · **Hardware:** NVIDIA, RISC-V
- **AI CUDA Engineer: Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization** [![arXiv](https://img.shields.io/badge/arXiv-25.09-red)](https://arxiv.org/abs/2509.14279) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)
  - **Institution:** Sakana AI
  - **Type:** Agentic workflow · **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench

### 2023-11

- **VSCuda: LLM based CUDA extension for Visual Studio Code** [![SC Workshop 2023](https://img.shields.io/badge/SC_Workshop-23-green)](https://doi.org/10.1145/3624062.3624064)
  - **Institution:** UC Riverside
  - **Type:** Single-pass / tooling · **Kernel:** `CUDA` · **Hardware:** NVIDIA

## Benchmarks

_Benchmarks and datasets for evaluating LLM-generated kernels. The companion [awesome-kernel-benchmark](https://github.com/youyve/awesome-kernel-benchmark) catalogs 150+ benchmarks with a methodology scorecard._

### 2026-12

- **C2A-Kernel-Bench: Benchmarking Continuous Kernel Evolution for CUDA-to-Ascend Migration** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.44332) [![Stars](https://img.shields.io/github/stars/TinyTigerPan/C2A-Kernel-Bench)](https://github.com/TinyTigerPan/C2A-Kernel-Bench) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://tinytigerpan.github.io/c2a-kernel-bench-web/)
  - **Institution:** Zhejiang University, University of Chinese Academy of Sciences
  - **Kernel:** `Ascend C` · **Hardware:** Ascend
- **RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.23623) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/Novix-Lab/RSI-Index) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://rsi-index.sh/)
  - **Institution:** Novix Lab, University of Hong Kong, Chinese University of Hong Kong, Central South University, Institute of Computing Technology (CAS), University of Chinese Academy of Sciences, Cornell University, Hong Kong University of Science and Technology
  - **Kernel:** `Triton` · **Hardware:** NVIDIA
- **KernelRank: Benchmarking LLM Kernel Optimization for RSI Infrastructure across GPU, PPU, and NPU** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.24105) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://kernelrank.github.io/)
  - **Institution:** Zhejiang University, Li Auto, Nankai University, KAUST, HiRun
  - **Kernel:** `CUDA` `Ascend C` · **Hardware:** NVIDIA, T-Head PPU, Ascend
- **VitaKernels: Unlocking Hidden Speedups in Scientific AI via Agentic GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.22237) [![Stars](https://img.shields.io/github/stars/xinwuye/VitaKernels)](https://github.com/xinwuye/VitaKernels)
  - **Institution:** University of Hong Kong, AbIntelli, Chinese University of Hong Kong, IDEA, Chinese Academy of Sciences, Fudan University, Alibaba, Tsinghua University
  - **Kernel:** `Triton` `CUDA` · **Hardware:** NVIDIA
- **Dragstrip: Measuring GPU Optimization by Coding Agents as Pass Rates Approach Saturation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.21036)
  - **Institution:** National University of Singapore, Nanyang Technological University, VinUniversity
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.05286) [![Stars](https://img.shields.io/github/stars/bytedance/KACoBench)](https://github.com/bytedance/KACoBench) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://kacobench.github.io/)
  - **Institution:** ByteDance Seed, Chinese University of Hong Kong (Shenzhen), Hong Kong University of Science and Technology, Shenzhen Loop Area Institute, Shenzhen Research Institute of Big Data
  - **Kernel:** `Triton` · **Hardware:** NVIDIA
- **AscendInfraBench: Benchmarking Coding Agents for Full-Lifecycle LLM Infrastructure Engineering on Ascend NPUs** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=GcVg0CLYhd&noteId=CAXhG8mmfa) [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.03065) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://ascendinfrabench.github.io/)
  - **Institution:** Huawei, Zhejiang University, Northeastern University
  - **Kernel:** `Ascend C` `Triton` · **Hardware:** Ascend

### 2026-11

- **AscendGYM: A Cost-Aware Kernel Optimization Benchmark for Real-World Workloads on Ascend NPUs** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.17621) [![Stars](https://img.shields.io/github/stars/SLAI-AITP-Team/AscendGYM)](https://github.com/SLAI-AITP-Team/AscendGYM) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/SLAI-AITP/AscendGYM) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://slai-aitp-team.github.io/AscendGYM/)
  - **Institution:** Shenzhen Loop Area Institute
  - **Kernel:** `Ascend C` · **Hardware:** Ascend
- **PortBench: Measuring the Gap Between Correctness and Speed in CPU-to-GPU Code Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.31395)
  - **Institution:** National University of Singapore, Nanyang Technological University, VinUniversity
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **PallasBench: Can Agents Beat Expert TPU Kernels?** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.31396)
  - **Institution:** Google
  - **Kernel:** `Pallas` · **Hardware:** Google TPU

### 2026-10

- **EdgeKernelBench: Unified LLM-Driven Kernel Generation for Edge Backends** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=ANZI83pUJW&noteId=aiqMeSQa1h) [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.24648) [![Stars](https://img.shields.io/github/stars/pillor9/EdgeKernelBench)](https://github.com/pillor9/EdgeKernelBench) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://pillor9.github.io/EdgeKernelBench/)
  - **Institution:** Westlake University, Zhejiang University
  - **Kernel:** `TVM` · **Hardware:** Mobile GPU
- **CANN Bench 2: Evolving a Hardware-Anchored Kernel Benchmark to the Frontier** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.04382) [![Stars](https://img.shields.io/github/stars/hicann/cann-bench)](https://github.com/hicann/cann-bench)
  - **Institution:** Huawei, Nanjing University
  - **Kernel:** `Ascend C` · **Hardware:** Ascend
- **AscendArena: Can Coding Agents Optimize Production-Grade NPU Kernels?** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.25206) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://ascend-arena.kernelhive.ai/)
  - **Institution:** East China Normal University, Shenzhen Loop Area Institute, Shenzhen Research Institute of Big Data, Autokernel (Shenzhen), Chinese University of Hong Kong (Shenzhen)
  - **Kernel:** `Ascend C` · **Hardware:** Ascend
- **HPCAgent-Bench: A Framework for Sound Benchmarking of Code-Optimizing Agents, Harnesses, and Skills** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.20673) [![Stars](https://img.shields.io/github/stars/spcl/HPCAgent-Bench)](https://github.com/spcl/HPCAgent-Bench)
  - **Institution:** ETH Zurich, Institute of High Performance Computing (A\*STAR)
  - **Hardware:** NVIDIA, AMD
- **MetaKernelBench: Measuring GPU Kernel Knowledge Transfer Beyond Code** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.05014) [![Stars](https://img.shields.io/github/stars/YIGE24/MetaKernelBench)](https://github.com/YIGE24/MetaKernelBench) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://yige24.github.io/MetaKernelBench/)
  - **Institution:** Westlake University, Shanghai Jiao Tong University, Zhejiang University
  - **Kernel:** `CuTe` `TIRx` · **Hardware:** NVIDIA
- **D2K-Bench: Can LLM Agents Turn Expert Designs into Efficient GPU Kernels?** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.03226) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/QwenLM/D2K-Bench)
  - **Institution:** Hong Kong University of Science and Technology, Alibaba, University of Science and Technology of China
  - **Hardware:** NVIDIA

### 2026-09

- **TileBench: A Controlled Benchmark for Performance Evaluation and Bottleneck Diagnosis of Tile-Based Programming Models** [![AACL Findings 2026](https://img.shields.io/badge/AACL_Findings-26-green)](https://aclanthology.org/2026.findings-aacl.109/) [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.29067) [![Stars](https://img.shields.io/github/stars/Deep-Learning-Profiling-Tools/Tilebench)](https://github.com/Deep-Learning-Profiling-Tools/Tilebench)
  - **Institution:** George Mason University
  - **Kernel:** `Triton` `cuTile` · **Hardware:** NVIDIA
- **SparseKernelBench: A Benchmark for Sparse GPU Computation** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=7LsexQFZfO)
  - **Hardware:** NVIDIA
- **QKernelBench: Benchmarking LLMs for Quantized GPU Kernel Generation** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=TwxNTmH7Fu)
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **MegaKernelBench: A System-Level Benchmark for Megakernel Generation and Optimization** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=PwSoG2iTIm)
  - **Hardware:** NVIDIA
- **SWE-KERNEL-BENCH: A Live Benchmark for GPU Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.21630) [![Stars](https://img.shields.io/github/stars/IBM/swe-kernel-bench)](https://github.com/IBM/swe-kernel-bench)
  - **Institution:** IBM Research
  - **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA
- **KernelShift: Benchmarking Kernel Optimization Across Evolving Hardware** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.29590) [![Stars](https://img.shields.io/github/stars/cmu-l3/kernel-shift)](https://github.com/cmu-l3/kernel-shift) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/l3lab/KernelShift) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://cmu-l3.github.io/kernel-shift/)
  - **Institution:** Carnegie Mellon University, Arm
  - **Kernel:** `C++` · **Hardware:** CPU, Apple
- **KernelAudit: Can LLM-Generated GPU Kernels Be Both Reliable and Competitive on Real-World Workloads?** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=yTa4gvQUGG) [![Code](https://img.shields.io/badge/Code-Anonymous-lightgrey)](https://anonymous.4open.science/r/kernelaudit-BD8D)
  - **Hardware:** NVIDIA
- **AutoTuneBench: Trustworthy Measurement for Agent Auto-Tuning of LLM Serving Engines** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.18123) [![Stars](https://img.shields.io/github/stars/li-ch/autotunebench)](https://github.com/li-ch/autotunebench)
  - **Institution:** harnets.ai
  - **Hardware:** NVIDIA, Apple
- **KernelQuest: Red-Teaming the Reward: A Verifier and Benchmark for Triton Kernel Optimization Agents** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://arxiv.org/abs/2611.38125) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://labs.turing.com/benchmarks/kernelquest) [![Blog](https://img.shields.io/badge/Blog-Turing_Enterprises_Inc.-blue)](https://www.turing.com/blog/kernelquest-benchmark-ai-agents-triton-kernels)
  - **Institution:** Turing Enterprises Inc.
  - **Kernel:** `Triton` · **Hardware:** NVIDIA

### 2026-08

- **RealisticTritonBench: A Benchmark for Triton-Kernel Generation in Real-World AI Frameworks** [![ASE 2026](https://img.shields.io/badge/ASE-26-green)](https://arxiv.org/abs/2608.12004) [![Stars](https://img.shields.io/github/stars/ZJU-CTAG/RealisticTritonBench)](https://github.com/ZJU-CTAG/RealisticTritonBench)
  - **Institution:** Zhejiang University, Nanjing University, Huawei, Chongqing University
  - **Kernel:** `Triton` · **Hardware:** NVIDIA
- **Gaming Without an Attacker: Benchmark Fingerprinting in LLM-Driven Search Under Selection Pressure** [![COLM Workshop 2026](https://img.shields.io/badge/COLM_Workshop-26-green)](https://arxiv.org/abs/2608.08722) [![Stars](https://img.shields.io/github/stars/vicgalle/kernel-fingerprinting)](https://github.com/vicgalle/kernel-fingerprinting)
  - **Institution:** Komorebi AI Technologies
  - **Kernel:** `Metal` · **Hardware:** Apple

### 2026-07

- **KernelGenBench: Can LLMs and Agents Write Efficient Kernels Across Operator Sources and Hardware Platforms?** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=G6Ykbaslw9&noteId=sK3kEvDqdj) [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.27231) [![Stars](https://img.shields.io/github/stars/flagos-ai/KernelGenBench)](https://github.com/flagos-ai/KernelGenBench)
  - **Institution:** Beijing Normal University, Beijing Academy of Artificial Intelligence, Beijing Jiaotong University, Institute of Automation (CAS), Peking University
  - **Kernel:** `Triton` · **Hardware:** NVIDIA, Moore Threads, Hygon DCU, Other

### 2026-06

- **ParallelKernelBench: Can LLMs Write Fast Multi-GPU Kernels?** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/sydney/poster/139064) [![Stars](https://img.shields.io/github/stars/togethercomputer/ParallelKernelBench)](https://github.com/togethercomputer/ParallelKernelBench)
  - **Kernel:** `CUDA` `Triton` `ParallelKittens` · **Hardware:** NVIDIA
- **KernelBench-Verified: Do LLM-Generated Kernels Actually Beat PyTorch?** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.16241) [![Stars](https://img.shields.io/github/stars/facebookresearch/kernel_bench_verified)](https://github.com/facebookresearch/kernel_bench_verified) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://scalingintelligence.stanford.edu/kernelbenchverifiedleaderboard/)
  - **Institution:** Meta, Stanford University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA

### 2026-05

- **SciKernelBench: Evaluating LLM Kernels for Higher-Order Autodiff and Scientific Residuals** [![ICML Workshop 2026](https://img.shields.io/badge/ICML_Workshop-26-green)](https://openreview.net/forum?id=iywEUhqGmH) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/SciKernelBench/SciKernelBench)
  - **Institution:** Yandex School of Data Analysis, Applied AI Institute, GigaCode Research Center, ITMO University, Mohamed bin Zayed University of Artificial Intelligence
- **PassNet: Scaling Large Language Models for Graph Compiler Pass Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.29357) [![Stars](https://img.shields.io/github/stars/PaddlePaddle/PassNet)](https://github.com/PaddlePaddle/PassNet) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/PassNet/PassNet) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://paddlepaddle.github.io/PassNet/leaderboard.html)
  - **Institution:** Baidu
  - **Hardware:** NVIDIA
- **FastKernels: Benchmarking GPU Kernel Generation in Production** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=ny2OH3jQ7q&noteId=vIij7JZoxG) [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.23215) [![Stars](https://img.shields.io/github/stars/Snowflake-AI-Research/fastkernels)](https://github.com/Snowflake-AI-Research/fastkernels)
  - **Institution:** Snowflake, Carnegie Mellon University, UC San Diego, Independent researcher
  - **Hardware:** NVIDIA
- **AgentKernelArena: Benchmarking Performance and Generalization of AI Coding Agents on GPU Kernels Optimization** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/paris/poster/139376) [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.16819) [![Stars](https://img.shields.io/github/stars/AMD-AGI/AgentKernelArena)](https://github.com/AMD-AGI/AgentKernelArena)
  - **Institution:** AMD
  - **Kernel:** `HIP` `Triton` · **Hardware:** AMD
- **Metal-Sci: A Scientific Compute Benchmark for Evolutionary LLM Kernel Search on Apple Silicon** [![ICML Workshop 2026](https://img.shields.io/badge/ICML_Workshop-26-green)](https://arxiv.org/abs/2605.09708) [![Stars](https://img.shields.io/github/stars/vicgalle/metal-sci-kernels)](https://github.com/vicgalle/metal-sci-kernels)
  - **Institution:** Komorebi AI Technologies
  - **Kernel:** `Metal` · **Hardware:** Apple
- **CUDABeaver: Benchmarking LLM-Based Automated CUDA Debugging** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/atlanta/poster/139244) [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.08455) [![Stars](https://img.shields.io/github/stars/UMN-APEX-Lab/CUDABeaver)](https://github.com/UMN-APEX-Lab/CUDABeaver)
  - **Institution:** University of Minnesota
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **KernelBenchX: A Comprehensive Benchmark for Evaluating LLM-Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.04956) [![Stars](https://img.shields.io/github/stars/BonnieW05/KernelBenchX)](https://github.com/BonnieW05/KernelBenchX) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/BonnieWang/KernelBenchX)
  - **Kernel:** `Triton` · **Hardware:** NVIDIA
- **JAXBench: Benchmarking Autonomous TPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.20466) [![Code](https://img.shields.io/badge/Code-GitHub-blue)](https://github.com/AI-Hypercomputer/accelerator-agents/tree/main/JAXBench)
  - **Institution:** Harvard University, Google, UC Berkeley, Google DeepMind
  - **Hardware:** Google TPU
- **CANN Bench: Benchmarking Agent Generated Kernels against Real NPU and Algorithmic Limits** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.20518) [![Dataset](https://img.shields.io/badge/Dataset-GitHub-yellow)](https://github.com/hicann/cann-bench/tree/master/archives/season1)
  - **Institution:** Huawei
  - **Kernel:** `Ascend C` · **Hardware:** Ascend

### 2026-03

- **SOL-ExecBench: Speed-of-Light Benchmarking for Real-World GPU Kernels Against Hardware Limits** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/atlanta/poster/139395) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.19173) [![Stars](https://img.shields.io/github/stars/NVIDIA/SOL-ExecBench)](https://github.com/NVIDIA/SOL-ExecBench) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/nvidia/SOL-ExecBench) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://research.nvidia.com/benchmarks/sol-execbench)
  - **Institution:** NVIDIA
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **MobileKernelBench: Can LLMs Write Efficient Kernels for Mobile Devices?** [![ICLR Workshop 2026](https://img.shields.io/badge/ICLR_Workshop-26-green)](https://arxiv.org/abs/2603.11935) [![Stars](https://img.shields.io/github/stars/zeezou-isee/MobileKernelBench_git)](https://github.com/zeezou-isee/MobileKernelBench_git) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/Jhnony/Mobilekernelbench) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://zeezou-isee.github.io/Mobilekernelbench/)
  - **Institution:** Zhejiang University, Westlake University, Hong Kong University of Science and Technology, Universiti Teknologi Malaysia, Alibaba
  - **Hardware:** Mobile GPU

### 2026-02

- **KernelCraft: Benchmarking for Agentic Close-to-Metal Kernel Generation on Emerging Hardware** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/nie26c.html) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://kernelcraft-cam.github.io/)
  - **Institution:** University of Cambridge, Imperial College London, AMD, University of Edinburgh
  - **Kernel:** `Assembly` · **Hardware:** NVIDIA, AMD, Google TPU, RISC-V, Research accelerators
- **CUDABench: Benchmarking LLMs for Text-to-CUDA Generation** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/sydney/poster/148268) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.02236) [![Stars](https://img.shields.io/github/stars/CUDA-Bench/CUDABench)](https://github.com/CUDA-Bench/CUDABench) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/CUDABench/CUDABench-Set)
  - **Institution:** Shanghai Jiao Tong University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA

### 2026-01

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems** [![MLSys 2026](https://img.shields.io/badge/MLSys-26-green)](https://proceedings.mlsys.org/paper_files/paper/2026/file/37e44c4b5321605735be9761f9b758fc-Paper-Conference.pdf) [![Stars](https://img.shields.io/github/stars/flashinfer-ai/flashinfer-bench)](https://github.com/flashinfer-ai/flashinfer-bench) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/flashinfer-ai/flashinfer-trace) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://bench.flashinfer.ai/)
  - **Institution:** University of Washington, Carnegie Mellon University, NVIDIA, UC Berkeley, Independent researcher
  - **Hardware:** NVIDIA

### 2025-09

- **TritonGym: A Benchmark for Agentic LLM Workflows in Triton GPU Code Generation** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/guan26d.html) [![Stars](https://img.shields.io/github/stars/yil384/TritonGym)](https://github.com/yil384/TritonGym)
  - **Kernel:** `Triton` · **Hardware:** NVIDIA

### 2025-07

- **MultiKernelBench: A Multi-Platform Benchmark for Kernel Generation** [![ASE 2026](https://img.shields.io/badge/ASE-26-green)](https://arxiv.org/abs/2507.17773) [![Stars](https://img.shields.io/github/stars/wzzll123/MultiKernelBench)](https://github.com/wzzll123/MultiKernelBench)
  - **Institution:** Nanjing University, Zhejiang University
  - **Hardware:** NVIDIA, Ascend, Google TPU

### 2025-06

- **HPCTransCompile: An AI Compiler Generated Dataset for High-Performance CUDA Transpilation and LLM Preliminary Exploration** [![arXiv](https://img.shields.io/badge/arXiv-25.06-red)](https://arxiv.org/abs/2506.10401) [![Stars](https://img.shields.io/github/stars/PJLAB-CHIP/HPCTransCompile)](https://github.com/PJLAB-CHIP/HPCTransCompile)
  - **Institution:** Tongji University, Shanghai Artificial Intelligence Laboratory, Tsinghua University

### 2025-02

- **TritonBench: Benchmarking Large Language Model Capabilities for Generating Triton Operators** [![ACL Findings 2025](https://img.shields.io/badge/ACL_Findings-25-green)](https://aclanthology.org/2025.findings-acl.1183/) [![Stars](https://img.shields.io/github/stars/thunlp/TritonBench)](https://github.com/thunlp/TritonBench) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/collections/LiShangZ/tritonbench)
  - **Institution:** Tianjin University, Harbin Institute of Technology, Hong Kong University of Science and Technology (Guangzhou), Tsinghua University
  - **Kernel:** `Triton` · **Hardware:** NVIDIA
- **KernelBench: Can LLMs Write Efficient GPU Kernels?** [![ICML 2025](https://img.shields.io/badge/ICML-25-green)](https://proceedings.mlr.press/v267/ouyang25a.html) [![Stars](https://img.shields.io/github/stars/ScalingIntelligence/KernelBench)](https://github.com/ScalingIntelligence/KernelBench) [![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow)](https://huggingface.co/datasets/ScalingIntelligence/KernelBench)
  - **Institution:** Stanford University, Princeton University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA

## General-purpose systems with kernel results

_General agents, optimizers, or code models whose evaluations include kernel tasks._

### 2026-12

- **AGEN-Compiler: An Agent-Assisted Meta-Compiler for Neural Network Accelerators** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.29913)
  - **Institution:** Stanford University, NVIDIA
  - **Kernel:** `NKI` · **Hardware:** Research accelerators, AWS Neuron · **Benchmark:** NKIBench

### 2026-11

- **MLEvolver: Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.28244) [![Stars](https://img.shields.io/github/stars/HKUST-KnowComp/MLEvolver)](https://github.com/HKUST-KnowComp/MLEvolver)
  - **Institution:** Hong Kong University of Science and Technology, University of Tokyo, National Taiwan University, NVIDIA
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench

### 2026-10

- **Evolving Agent Teams** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/atlanta/poster/153181) [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.36848) [![Stars](https://img.shields.io/github/stars/caoshiyi/EAT)](https://github.com/caoshiyi/EAT) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/caoshiyi/eat-kernels)
  - **Institution:** UC Berkeley
  - **Kernel:** `CUDA` `CuTe` `HIP` · **Hardware:** NVIDIA, AMD, Apple · **Benchmark:** FlashInfer-Bench
- **Organon: From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.33046) [![Stars](https://img.shields.io/github/stars/cheikh025/Organon)](https://github.com/cheikh025/Organon)
  - **Institution:** Huawei
- **An important Bottleneck in LLM Optimizers: Principle-Level Local Optima** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.24291)
  - **Institution:** University of Manchester, University of Chinese Academy of Sciences, Zhongguancun Academy, NVIDIA, XinZhuAI, Honda Research Institute Europe
- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.18083) [![Stars](https://img.shields.io/github/stars/areal-project/AReaL-RSI)](https://github.com/areal-project/AReaL-RSI)
  - **Institution:** Ant Group, Zhejiang University, Hong Kong University of Science and Technology
  - **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **HarnessTTT: Learn to Optimize Harness at Test-Time for Scientific Discovery** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=T4I5nd5qHf&noteId=s4XDhBrFvF) [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.17370) [![Stars](https://img.shields.io/github/stars/SaFo-Lab/HarnessTTT)](https://github.com/SaFo-Lab/HarnessTTT) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://gray311.github.io/harnessrl/) [![Artifacts](https://img.shields.io/badge/Artifacts-HuggingFace-lightgrey)](https://huggingface.co/datasets/gray311/HarnessRL)
  - **Institution:** University of Wisconsin-Madison, NVIDIA, Johns Hopkins University, Stanford University, Meta
- **AutoEnvScaling: Automating the Data Flywheel with Terminal Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.14163) [![Stars](https://img.shields.io/github/stars/MSR-Orchard/AutoEnvScaling)](https://github.com/MSR-Orchard/AutoEnvScaling) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://microsoft.github.io/Orchard-Agentic/autoenvscaling/)
  - **Institution:** Northeastern University, Microsoft, Stanford University, University of Washington, University of North Carolina at Chapel Hill
- **UTT: Universal Textual Teaching for LLMs** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.12114) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://alexlu99.github.io/UTT/)
  - **Institution:** Westlake University
- **SkillMorph: Trajectory-Guided Fault Localization for Agent Skill Evolution** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.11858)
  - **Institution:** Nanjing University, Hong Kong Polytechnic University
- **Stateless Language Agents: Scaling Long-Horizon Automated Research** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.07625) [![Stars](https://img.shields.io/github/stars/Alex-q-z/stateless-language-agents)](https://github.com/Alex-q-z/stateless-language-agents)
  - **Institution:** Stanford University, Carnegie Mellon University, University of Washington, SambaNova Systems, UC Berkeley
  - **Kernel:** `Triton` · **Benchmark:** SOL-ExecBench
- **Guidance-TTT: Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.06269)
  - **Institution:** MIT, Singapore-MIT Alliance for Research and Technology, Hong Kong Polytechnic University, ByteDance, National University of Singapore, Stanford University, University of Washington, UC Berkeley, Tsinghua University

### 2026-09

- **PCPO: Self-Evolving Algorithm-Design Agents: Escaping In-Context Evolutionary Stagnation via Population-Curated Policy Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.38757)
  - **Institution:** Nanjing University, Huawei
- **CliffCompaction: Cost-Efficient Compaction for Long-Horizon Coding Agents** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=9xIhJWqfbr&noteId=7juDKWXumt) [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.26779) [![Stars](https://img.shields.io/github/stars/nguyenvuthientrang/cliffcompaction)](https://github.com/nguyenvuthientrang/cliffcompaction)
  - **Institution:** Carnegie Mellon University, Bosch
  - **Kernel:** `CUDA`
- **Test-Time Compute Scales Better with Parallel Agent Teams** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=ZweFYN4Dy1&noteId=x54WcIofSr) [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.09798) [![Stars](https://img.shields.io/github/stars/modal-projects/parallel-agent-teams-scaling)](https://github.com/modal-projects/parallel-agent-teams-scaling)
  - **Institution:** Duke University, Modal Labs, Princeton University, New York University
  - **Hardware:** NVIDIA · **Benchmark:** KernelBench.com, KernelBench-Verified
- **REL: Recursive Experience Learning: As Agents Learn, Worlds Evolve** [![OpenReview](https://img.shields.io/badge/OpenReview-26.09-lightgrey)](https://openreview.net/forum?id=pR1aRoteXn)
- **AutoScaffold: AI-Guided Scaffolding for Reinforcement Learning of Language Models** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=KPRr8wWiqO&noteId=VG4sfnEPsA) [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.14515)
  - **Institution:** University of Minnesota, JPMorgan AI Research
  - **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **LC-DFT: Allocate, Don't Just Rank: Reducing Redundancy in Test-Time Search for Scientific Discovery** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.21499) [![Stars](https://img.shields.io/github/stars/test-time-search/discovery-frontier)](https://github.com/test-time-search/discovery-frontier) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://test-time-search.github.io/discovery-frontier/)
  - **Institution:** Texas A&M University
  - **Kernel:** `Triton` · **Hardware:** NVIDIA
- **DuoDiscover: Scaling Autonomous Discovery Beyond the Evaluation Bottleneck** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=8ToDSnOfqT&noteId=VN1y7uuntr) [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.17184) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://duodiscover.github.io/) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/FlashML-org/FreeToken/pull/619)
  - **Institution:** Google, UC Berkeley, Stanford University
  - **Hardware:** NVIDIA, Google TPU · **Benchmark:** SOL-ExecBench, FA4, JAXBench, TPU-Inference
- **Dream-RSI: Recursive Self-Improvement through Evolving Worlds** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=9WcfDMfDue&noteId=fkskm1Sivi) [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.14858) [![Stars](https://img.shields.io/github/stars/google-research/dream-rsi)](https://github.com/google-research/dream-rsi) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://www.dream-rsi.com/)
  - **Institution:** Google, Google DeepMind, University of Maryland, University of Virginia
  - **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBench

### 2026-08

- **EvoMem: Memory-Augmented Evolution for Code Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.10795)
  - **Institution:** Applied AI Institute, Lomonosov Moscow State University
  - **Kernel:** `Triton` · **Hardware:** NVIDIA
- **Argus: A General-Purpose Agentic Reasoning Runtime for Long-Horizon Tasks** [![arXiv](https://img.shields.io/badge/arXiv-26.08-red)](https://arxiv.org/abs/2608.05144) [![Stars](https://img.shields.io/github/stars/microsoft/ArgusAgent)](https://github.com/microsoft/ArgusAgent) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://argusbot.cn/)
- **iCoder-27B: Recursive AI-Led Development of Frontier Industrial Coding Model** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.29626) [![Stars](https://img.shields.io/github/stars/bingreeky/iCoder)](https://github.com/bingreeky/iCoder) [![Model](https://img.shields.io/badge/Model-HuggingFace-yellow)](https://huggingface.co/i-Coder/iCoder-27B)
  - **Institution:** Shanghai Jiao Tong University, National University of Singapore, DP Technology, Endless Frontier
  - **Kernel:** `Triton`

### 2026-07

- **ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.19321) [![Stars](https://img.shields.io/github/stars/aisa-group/ResearchArena)](https://github.com/aisa-group/ResearchArena)
  - **Institution:** ELLIS Institute Tübingen, Max Planck Institute for Intelligent Systems, Tübingen AI Center, ETH Zurich, University of Amsterdam
  - **Kernel:** `CUDA`

### 2026-06

- **Foundry: Host-Owned Trust and Memory for Long-Horizon Agent Swarms** [![ICML Workshop 2026](https://img.shields.io/badge/ICML_Workshop-26-green)](https://openreview.net/forum?id=MWLIRDa4DC)
  - **Institution:** UC Berkeley, Together AI, Stanford University, University of Texas at Austin
- **AutoLab: Can Frontier Models Solve Long-Horizon Auto Research and Engineering Tasks?** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.05080) [![Stars](https://img.shields.io/github/stars/autolabhq/autolab)](https://github.com/autolabhq/autolab) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://autolab.moe/)
  - **Institution:** University of Washington, Bake AI, UC San Diego, University of Notre Dame, University of Waterloo, NVIDIA, Google, MIT-IBM Computing Research Lab, National University of Singapore, Stanford University, Independent researcher, Princeton University, UC Santa Barbara, MIT
  - **Kernel:** `CUDA`

### 2026-05

- **SIA: Self Improving AI with Harness & Weight Updates** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.27276) [![Stars](https://img.shields.io/github/stars/hexo-ai/sia)](https://github.com/hexo-ai/sia)
  - **Institution:** Hexo Labs, University of Oxford
- **Prior Knowledge or Search? A Study of LLM Agents in Hardware-Aware Code Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.19782)
  - **Institution:** Applied AI Institute, ITMO University, Yandex School of Data Analysis
  - **Kernel:** `CUDA` `TVM`
- **SkillEvolver: Skill Learning as a Meta-Skill** [![arXiv](https://img.shields.io/badge/arXiv-26.05-red)](https://arxiv.org/abs/2605.10500)
  - **Institution:** Beijing Jiaotong University, Tsinghua University

### 2026-04

- **SimpleTES: Structured Scaling of AI Discovery Across Diverse Scientific Domains** [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.19341) [![Stars](https://img.shields.io/github/stars/wq-will/SimpleTES)](https://github.com/wq-will/SimpleTES) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://www.wq-will.com/simpletes)
  - **Institution:** Stanford University, Peking University, Tsinghua University, Hong Kong University of Science and Technology (Guangzhou)
  - **Hardware:** NVIDIA
- **TurboEvolve: Towards Fast and Robust LLM-Driven Program Evolution** [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.18607)
  - **Institution:** Hong Kong University of Science and Technology (Guangzhou), Institute of Deep Perception Technology (JITRI)

### 2026-03

- **SemRep: Generative Code Representation Learning with Code Transformations** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/li26fj.html) [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.13640)
  - **Institution:** University of Chicago, University of Illinois Urbana-Champaign, Columbia University, Microsoft
- **Reward Hacking in Self-Improving Code Agents** [![ICLR Workshop 2026](https://img.shields.io/badge/ICLR_Workshop-26-green)](https://openreview.net/forum?id=ikrQWGgxYg)
  - **Institution:** Weco AI
- **POLCA: Stochastic Generative Optimization with LLM** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/ren26l.html) [![Stars](https://img.shields.io/github/stars/rlx-lab/POLCA)](https://github.com/rlx-lab/POLCA)
  - **Institution:** University of Wisconsin-Madison, Google DeepMind, Google
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **InCoder-32B-Thinking: Industrial Code World Model for Thinking** [![EMNLP 2026](https://img.shields.io/badge/EMNLP-26-green)](https://aclanthology.org/2026.emnlp-main.1827/) [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.03144) [![Stars](https://img.shields.io/github/stars/CSJianYang/Industrial-Coder)](https://github.com/CSJianYang/Industrial-Coder)
  - **Institution:** Beihang University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, TritonBench
- **AlphaLab: Autonomous Multi-Agent Research Across Optimization Domains with Frontier LLMs** [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.08590) [![Code](https://img.shields.io/badge/Code-GitHub-blue)](https://github.com/morganstanley/MSML/tree/ecff6184ab96102b189df8fba16f949a65356ee5/projects/alpha-lab) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://brendanhogan.github.io/alphalab-paper/)
  - **Institution:** Morgan Stanley
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench

### 2026-02

- **optimize_anything: A Universal API for Optimizing any Text Parameter** [![CAIS 2026](https://img.shields.io/badge/CAIS-26-green)](https://arxiv.org/abs/2605.19633) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://github.com/gepa-ai/gepa) [![Blog](https://img.shields.io/badge/Blog-UC_Berkeley-blue)](https://gepa.dev/blog/2026/02/18/introducing-optimize-anything/)
  - **Institution:** UC Berkeley, MIT
  - **Kernel:** `CUDA`
- **Aster: Autonomous Scientific Discovery over 20x Faster Than Existing Methods** [![arXiv](https://img.shields.io/badge/arXiv-26.02-red)](https://arxiv.org/abs/2602.07040) [![Stars](https://img.shields.io/github/stars/aster-ai-labs/announcing-results)](https://github.com/aster-ai-labs/announcing-results) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://www.asterlab.ai/)
  - **Institution:** Aster AI Labs
  - **Hardware:** NVIDIA

### 2026-01

- **PACEvolve: Enabling Progress-Aware Consistent Evolution** [![ICLR Workshop 2026](https://img.shields.io/badge/ICLR_Workshop-26-green)](https://arxiv.org/abs/2601.10657) [![Stars](https://img.shields.io/github/stars/google/pacevolve)](https://github.com/google/pacevolve)
  - **Institution:** University of Wisconsin-Madison, Google, Google DeepMind, UC San Diego
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **MaxCode: A Max-Reward Reinforcement Learning Framework for Automated Code Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.01-red)](https://arxiv.org/abs/2601.05475)
  - **Institution:** Johns Hopkins University, AWS
  - **Kernel:** `CUDA` · **Benchmark:** KernelBench
- **TTT-Discover: Learning to Discover at Test Time** [![ICML 2026](https://img.shields.io/badge/ICML-26-green)](https://proceedings.mlr.press/v306/yuksekgonul26a.html) [![Stars](https://img.shields.io/github/stars/test-time-training/discover)](https://github.com/test-time-training/discover) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://test-time-training.github.io/discover/)
  - **Institution:** Stanford University, UC San Diego, Together AI, Astera Institute, NVIDIA
  - **Hardware:** NVIDIA, AMD

### 2025-10

- **The FM Agent** [![arXiv](https://img.shields.io/badge/arXiv-25.10-red)](https://arxiv.org/abs/2510.26144) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://github.com/baidubce/FM-Agent)
  - **Institution:** Baidu

### 2025-06

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery** [![arXiv](https://img.shields.io/badge/arXiv-25.06-red)](https://arxiv.org/abs/2506.13131) [![Stars](https://img.shields.io/github/stars/google-deepmind/alphaevolve_results)](https://github.com/google-deepmind/alphaevolve_results)
  - **Institution:** Google DeepMind

### 2024-11

- **RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts** [![ICML 2025](https://img.shields.io/badge/ICML-25-green)](https://icml.cc/virtual/2025/poster/46519) [![arXiv](https://img.shields.io/badge/arXiv-24.11-red)](https://arxiv.org/abs/2411.15114) [![Code archived](https://img.shields.io/badge/Code-archived-lightgrey)](https://github.com/METR/RE-Bench)
  - **Institution:** METR
  - **Kernel:** `Triton`

## Applications

_Domain systems where LLM-written kernels are part of the development or evaluation._

### 2026-12

- **Vibe-LCAO-DFT: Fast GPU hybrid DFT for metal-containing devices at thousand-atom scale, written by an AI agent** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.44744)
  - **Institution:** Tohoku University, Preferred Networks Inc.
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **FastRSI Technical Report: Fast, Non-Intrusive Recursive Self-Improvement on Production Inference Engines** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.45300)
  - **Institution:** Alibaba Group
  - **Kernel:** `Triton` · **Hardware:** NVIDIA
- **Assay: Agents Propose, Code Disposes Large Gate-Guarded Autonomous Optimization of LLM Inference Throughput** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.31832)
  - **Institution:** Trinity College Dublin
  - **Kernel:** `Triton` `CUDA` · **Hardware:** NVIDIA
- **EvoServe: Evolving LLM Inference Serving Systems through Recursive Self-Improvement** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.27311)
  - **Institution:** Peking University, Kuaishou Technology
  - **Hardware:** NVIDIA
- **RedRSI-Serve: A Trustworthy, High-Efficiency, and Self-Evolving Multi-Agent RSI System for Production LLM Serving** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.18163) [![Stars](https://img.shields.io/github/stars/redai-studio/RedRSI-Serve)](https://github.com/redai-studio/RedRSI-Serve) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://redai-studio.github.io/RedRSI-Serve/)
  - **Institution:** Xiaohongshu, Peking University, Shanghai Jiao Tong University, University of Electronic Science and Technology of China
  - **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA, Ascend
- **FleetRSI: Scaling Recursive Self-Improvement for LLM Serving via Agent-GPU Disaggregation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.16214)
  - **Institution:** Xiaohongshu, Peking University, Shanghai Jiao Tong University
  - **Kernel:** `Triton` `CUDA` · **Hardware:** NVIDIA, Ascend
- **ACEMD Engine: AI agents write the fastest GPU molecular dynamics engine** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.15283) [![Stars](https://img.shields.io/github/stars/Acellera/acemd-engine)](https://github.com/Acellera/acemd-engine)
  - **Institution:** Universitat Pompeu Fabra, ICREA, Acellera Labs
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **Armil: Verifiable Recursive Self-Improvement of AI Infrastructure** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.11567) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://www.armil.cc/) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/INTOSYN/aritheia)
  - **Institution:** INTOSYN AI Labs, University of British Columbia, Microsoft, University of Toronto
  - **Kernel:** `Triton` · **Hardware:** NVIDIA, Google TPU · **Benchmark:** VRSI-Bench
- **RSInfer: Rethinking Inference Infrastructure When AI Agents Become the Systems Engineers** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.05815) [![Stars](https://img.shields.io/github/stars/open-agent-infra/RSInfer)](https://github.com/open-agent-infra/RSInfer)
  - **Institution:** Hong Kong University of Science and Technology, Alibaba Group
  - **Kernel:** `Triton` `CUDA`
- **μSmith: An Agentic Factory for the Fastest Specialized LLM Serving Engines** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.02898)
  - **Institution:** NVIDIA, University of Toronto
  - **Kernel:** `CUDA` `PTX` `CuTe` `CAKE` · **Hardware:** NVIDIA

### 2026-11

- **EDAGoat: An EDA-Aware Agent for Project-Level GPU Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.27196)
  - **Institution:** Chinese University of Hong Kong
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA

### 2026-10

- **Migrating a Legacy Scientific Application with an AI Coding Agent: NICAM from Fortran to Kokkos** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.41313)
  - **Institution:** University of Tokyo, National Institute for Environmental Studies
  - **Kernel:** `Kokkos` · **Hardware:** NVIDIA, AMD
- **FOMTools: Development and AI-Assisted Code Generation for First-Order Methods** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.26743) [![Stars](https://img.shields.io/github/stars/stellatogrp/fomtools)](https://github.com/stellatogrp/fomtools)
  - **Institution:** MIT, Princeton University
  - **Kernel:** `C` `CUDA` · **Hardware:** NVIDIA, Apple
- **Architecting for Hardware Diversity: Meta's End-to-End Co-Design for High-Performance AI Training on AMD GPUs** [![MICRO 2026](https://img.shields.io/badge/MICRO-26-green)](https://arxiv.org/abs/2610.22230)
  - **Institution:** Meta, AMD

### 2026-09

- **Agent-written tapeless adjoints: a rule-constrained writer-reviewer procedure for hand-style reverse-mode automatic differentiation in C++ and CUDA** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.26419) [![Stars](https://img.shields.io/github/stars/greandrew/tad)](https://github.com/greandrew/tad)
  - **Institution:** University of Hertfordshire, RWTH Aachen University
  - **Kernel:** `C++` `CUDA` · **Hardware:** CPU, NVIDIA · **Benchmark:** GradBench

### 2026-08

- **AMMO: A Fast Kernel Is Not a Ship: Field Lessons from Agentic Optimization in vLLM** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.15505) [![Stars](https://img.shields.io/github/stars/amazon-science/ammo)](https://github.com/amazon-science/ammo)
  - **Institution:** AWS
  - **Kernel:** `Triton` · **Hardware:** NVIDIA

### 2026-07

- **Per Astronomix ad Astra: High-Order Differentiable (Magneto)hydrodynamics with Energy-Conserving Self-Gravity** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.18176) [![Stars](https://img.shields.io/github/stars/leo1200/astronomix)](https://github.com/leo1200/astronomix)
  - **Kernel:** `Pallas`

### 2026-06

- **Sol Video Inference Engine: Agent-Native Full-Stack Acceleration Framework for Efficient Video Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.23743)
  - **Institution:** NVIDIA

### 2026-05

- **From Human Guidance to Autonomy: Agent Skill System for End-to-End LLM Deployment on Spatial NPUs** [![ISCA Workshop 2026](https://img.shields.io/badge/ISCA_Workshop-26-green)](https://arxiv.org/abs/2606.07586)
  - **Institution:** Cornell University, AMD
  - **Kernel:** `MLIR-AIR` · **Hardware:** AMD

### 2026-03

- **cuRoboV2: Dynamics-Aware Motion Generation with Depth-Fused Distance Fields for High-DoF Robots** [![arXiv](https://img.shields.io/badge/arXiv-26.03-red)](https://arxiv.org/abs/2603.05493) [![Stars](https://img.shields.io/github/stars/NVlabs/curobo)](https://github.com/NVlabs/curobo)
  - **Institution:** NVIDIA
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA

## Infrastructure and tools

_Benchmarking isolation, tracing, and kernel libraries used by agents._

### 2026-12

- **RACER2: Proving AI Kernels Equivalent Across Hardware Vendors** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.32508)
  - **Institution:** Northeastern University, Amazon
  - **Kernel:** `PTX` `AMDGPU LLVM IR` `NISA MLIR` · **Hardware:** NVIDIA, AMD, AWS Neuron · **Benchmark:** KernelBench
- **VeriTile: Machine-Checked Verification of Triton Kernels with LLM Agents** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.23724) [![Stars](https://img.shields.io/github/stars/VeriInfra-Lab/VeriTile)](https://github.com/VeriInfra-Lab/VeriTile)
  - **Institution:** ETH Zurich, Princeton University, University of Toronto
  - **Kernel:** `Triton` · **Hardware:** NVIDIA · **Benchmark:** VeriTileBench
- **CUDA X-Ray** [![Stars](https://img.shields.io/github/stars/aktor-lab/cuda-xray)](https://github.com/aktor-lab/cuda-xray)
  - *A CLI and coding agent skill that maps GPU hotspots to CUDA source, checks candidate outputs and compares kernel timings.*
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA
- **KCert: A Verified Optimizing Compiler for GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.18795) [![Stars](https://img.shields.io/github/stars/UT-InfraAI/kcert)](https://github.com/UT-InfraAI/kcert)
  - **Institution:** University of Texas at Austin
  - **Kernel:** `MLIR` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Revolta: A Multi-ISA Framework for Verifying Machine Learning Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.14258) [![Stars](https://img.shields.io/github/stars/francois141/revolta)](https://github.com/francois141/revolta)
  - **Institution:** Stanford University, EPFL
  - **Kernel:** `PTX` `AMDGPU ISA` `NKI` · **Hardware:** NVIDIA, AMD, AWS Neuron
- **WeaveProfiler: Automated Intra-Kernel GPU Profiling for Modern AI Workloads** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.06990) [![Stars](https://img.shields.io/github/stars/ziyuhuang123/WeaveProfiler)](https://github.com/ziyuhuang123/WeaveProfiler)
  - **Institution:** Shanghai Jiao Tong University, Fudan University, Lenovo, Shanghai TokMach Technology
  - **Kernel:** `CUDA` `HIP` `Triton` `CuTe` · **Hardware:** NVIDIA, AMD

### 2026-11

- **KernelArmor: End-to-End Agentic System for Establishing Memory and Thread Safety for CUDA** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.18754)
  - **Institution:** NVIDIA, Stanford University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench, SOL-ExecBench
- **Warpline: Binary-Level Tracing and Unified Evidence for Agentic GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.04331)
  - **Institution:** George Mason University, NVIDIA
  - **Kernel:** `Triton` `CuTe` `CUDA` `PTX` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench
- **LARK: Lean-Assisted Reasoning for LLM-Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.02028)
  - **Institution:** Imperial College London, University of Cambridge, Quettaflop AI, University of Edinburgh, EPFL
  - **Kernel:** `PTX` `CUDA` `HIP` · **Hardware:** NVIDIA, AMD · **Benchmark:** KernelCraft

### 2026-10

- **Lean and VerCors GPU Verification: Proving LLM-Generated GPU Kernels Correct and Safe: Floating-Point Verification in Lean and VerCors** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.24548) [![Stars](https://img.shields.io/github/stars/archiebrowne/gpu-kernel-verification)](https://github.com/archiebrowne/gpu-kernel-verification)
  - **Institution:** Imperial College London, Logos Research
  - **Kernel:** `CUDA` · **Hardware:** CPU · **Benchmark:** KernelBench
- **Agentic Kernel Library for ROCm (AKLR)** [![Stars](https://img.shields.io/github/stars/AMD-AGI/AKLR)](https://github.com/AMD-AGI/AKLR)
  - *ROCm inference library with a harness for agents to submit kernels for correctness checks and timing against AITER before deployment.*
  - **Institution:** AMD
  - **Hardware:** AMD

### 2026-09

- **KREX: Concurrent Kernel Benchmarking on Shared GPUs via Region-Granular Exclusivity** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.30057)
  - **Institution:** Hong Kong University of Science and Technology, Alibaba
  - **Hardware:** NVIDIA, AMD
- **Xtrace: High-Fidelity GPU Intra-Kernel Tracing via Binary-Level Instruction Splicing** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.28769) [![Project](https://img.shields.io/badge/Project-Page-blue)](https://g-watch.github.io/) [![Artifacts](https://img.shields.io/badge/Artifacts-g--watch.github.io-lightgrey)](https://g-watch.github.io/en/open-traces/)
  - **Institution:** National University of Singapore, Meta
  - **Hardware:** NVIDIA, AMD
- **BIEvolve: God Does Not Play Dice: Enforcing Batch Invariance in Agentic Kernel Generation** [![ICLR 2027](https://img.shields.io/badge/ICLR-27-green)](https://openreview.net/forum?id=hvO7ZzQiqG&noteId=4eAgEb8Wpp) [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.36623) [![Stars](https://img.shields.io/github/stars/STAR-Computing/BIEvolve)](https://github.com/STAR-Computing/BIEvolve)
  - **Institution:** George Mason University, National University of Singapore
  - **Hardware:** NVIDIA · **Benchmark:** KernelBench.com, FlashInfer-Bench

### 2026-07

- **Kaizen: Metamorphic Fuzzing and Differential Testing for LLM-Translated HPC Applications** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.04058) [![Stars](https://img.shields.io/github/stars/ANSWER-OSU/Kaizen-Replication-Package)](https://github.com/ANSWER-OSU/Kaizen-Replication-Package)
  - **Institution:** Oregon State University, Oak Ridge National Laboratory
  - **Kernel:** `OpenMP` · **Hardware:** NVIDIA, CPU · **Benchmark:** HeCBench

### 2026-06

- **SOLAR: AI-Powered Speed-of-Light Performance Analysis** [![NeurIPS 2026](https://img.shields.io/badge/NeurIPS-26-green)](https://neurips.cc/virtual/2026/loc/sydney/poster/155686) [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.26383) [![Stars](https://img.shields.io/github/stars/NVlabs/SOLAR)](https://github.com/NVlabs/SOLAR)
  - **Institution:** NVIDIA
  - **Hardware:** NVIDIA · **Benchmark:** KernelBench

### 2026-04

- **Kernel Contracts: A Specification Language for ML Kernel Correctness Across Heterogeneous Silicon** [![arXiv](https://img.shields.io/badge/arXiv-26.04-red)](https://arxiv.org/abs/2604.22032) [![Stars](https://img.shields.io/github/stars/cv700/ashiba-verify)](https://github.com/cv700/ashiba-verify)
  - **Institution:** Ashiba Research
  - **Hardware:** NVIDIA, AMD, Apple

### 2026-01

- **TileOPs (TOPS)** [![Stars](https://img.shields.io/github/stars/tile-ai/TileOPs)](https://github.com/tile-ai/TileOPs)
  - *Spec-driven operator library: AI agents read declarative manifests (signatures, workloads, roofline formulas), generate TileLang kernels, and self-validate against Speed-of-Light bounds.*
  - **Institution:** tile-ai
  - **Kernel:** `TileLang` · **Hardware:** NVIDIA
- **Magpie** [![Stars](https://img.shields.io/github/stars/AMD-AGI/Magpie)](https://github.com/AMD-AGI/Magpie)
  - *An MCP server lets agents check correctness, compare runtimes, and profile GPU kernels through ROCm and NVIDIA tooling.*
  - **Institution:** AMD
  - **Kernel:** `HIP` `CUDA` · **Hardware:** AMD, NVIDIA

### 2025-10

- **TileLang-Ascend** [![Stars](https://img.shields.io/github/stars/tile-ai/tilelang-ascend)](https://github.com/tile-ai/tilelang-ascend)
  - *Adapter layer connecting TileLang to the Ascend backend (not an agent).*
  - **Institution:** tile-ai
  - **Kernel:** `TileLang` · **Hardware:** Ascend

### 2025-03

- **IntelliKit** [![Stars](https://img.shields.io/github/stars/AMDResearch/intellikit)](https://github.com/AMDResearch/intellikit)
  - *LLM-ready profiling toolkit for AMD GPUs.*
  - **Institution:** AMD Research
  - **Kernel:** `HIP` · **Hardware:** AMD

## Empirical studies

_Measurement studies and analyses of how LLMs write kernels._

### 2026-12

- **Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.06798)
  - **Institution:** NVIDIA
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** SOL-ExecBench, FlashInfer-Bench, CUDABench
- **Agent Memory Scaling Laws for Verified Trainium Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.04978)
  - **Institution:** AWS, Princeton University
  - **Kernel:** `Rust` `NKI` · **Hardware:** AWS Neuron

### 2026-11

- **Understanding the Impact of Tolerance Threshold in Automated GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.40607)
  - **Institution:** Chinese University of Hong Kong, East China Normal University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **The Price of Control: An Empirical Study of Programming Representations and Profiling for LLM-Driven GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.39995) [![Stars](https://img.shields.io/github/stars/taratt/kernelscape)](https://github.com/taratt/kernelscape)
  - **Institution:** University of Toronto
  - **Kernel:** `Triton` `CuTe` `CUDA` `PTX` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **Beyond Speedups: Capability, Correctness, and Coverage in Agentic Kernel Generation** [![arXiv](https://img.shields.io/badge/arXiv-26.12-red)](https://arxiv.org/abs/2612.15895) [![Blog](https://img.shields.io/badge/Blog-Gimlet_Labs-blue)](https://gimletlabs.ai/blog/beyond-speedups-agentic-kernel-generation)
  - **Institution:** Gimlet Labs
  - **Kernel:** `HIP` · **Hardware:** NVIDIA, AMD · **Benchmark:** KernelBench
- **KernelMutate: Mutation-Guided Validation of Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.15441) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/ZIYUANLI-star/KernelMutate)
  - **Institution:** Southeast University, Beijing Tongming Lake Information Technology Application Innovation Center, University of Texas at Dallas, Fudan University, Peking University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **KernelAudit: Contract-Aware Auditing of Validators for LLM-Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.15506) [![Code unavailable](https://img.shields.io/badge/Code-unavailable-lightgrey)](https://github.com/ZIYUANLI-star/KernelAudit)
  - **Institution:** Southeast University, Beijing Tongming Lake Information Technology Application Innovation Center, University of Texas at Dallas, Fudan University, Peking University
  - **Kernel:** `CUDA` `Triton` · **Hardware:** NVIDIA · **Benchmark:** KernelBenchX, TritonBench, robust-kbench
- **Correct First, Fast Second: What a Local 7B Code Model Can and Cannot Do for GPU Kernel Optimization** [![arXiv](https://img.shields.io/badge/arXiv-26.11-red)](https://arxiv.org/abs/2611.12079) [![Stars](https://img.shields.io/github/stars/pango0/KernelBench-Agentic)](https://github.com/pango0/KernelBench-Agentic)
  - **Institution:** National Taiwan University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA · **Benchmark:** KernelBench

### 2026-10

- **JustGoal: With Only a Goal, the AI Baseline Is Above the Expert Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.36434) [![Stars](https://img.shields.io/github/stars/OpenBMB/JustGoal)](https://github.com/OpenBMB/JustGoal)
  - **Institution:** Tsinghua University, ModelBest, Harbin Institute of Technology, University of Chinese Academy of Sciences
  - **Kernel:** `Triton` `CUDA` `CuTe` · **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench
- **What Language Should LLMs Write GPU Kernels In? Disentangling Abstraction Level from Resource Level** [![NeurIPS Workshop 2026](https://img.shields.io/badge/NeurIPS_Workshop-26-green)](https://openreview.net/forum?id=9Ppcp9PK8i)
  - **Institution:** Pusan National University, Electronics and Telecommunications Research Institute
  - **Kernel:** `CUDA` `PTX` `Triton` `TileLang` · **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **RESOLVE: Language-Agnostic Validation of GPU Kernels Through Testing, Reduction, and Proof** [![arXiv](https://img.shields.io/badge/arXiv-26.10-red)](https://arxiv.org/abs/2610.05683)
  - **Institution:** UC Riverside, Math Inc., Microsoft Research
  - **Kernel:** `CUTLASS` `Triton` `Gluon` · **Hardware:** NVIDIA

### 2026-09

- **DLRM-Bench: How Much of a Real Workload Can LLM-Generated GPU Kernels Actually Reach?** [![arXiv](https://img.shields.io/badge/arXiv-26.09-red)](https://arxiv.org/abs/2609.21058) [![Stars](https://img.shields.io/github/stars/gauravapiscean/kernel-headroom)](https://github.com/gauravapiscean/kernel-headroom)
  - **Hardware:** NVIDIA · **Benchmark:** KernelBench
- **A Self-Growing Evaluation Methodology for NPU Operators with Theory-Derived Performance Upper Bounds** [![Withdrawn](https://img.shields.io/badge/OpenReview-withdrawn-lightgrey)](https://openreview.net/forum?id=c6L1TukNbo) [![Code](https://img.shields.io/badge/Code-GitCode-blue)](https://gitcode.com/cann/cann-bench)
  - **Hardware:** Ascend

### 2026-07

- **Technical Report: AI-Assisted Gated DeltaNet Optimization on NVIDIA Blackwell** [![arXiv](https://img.shields.io/badge/arXiv-26.07-red)](https://arxiv.org/abs/2607.16831) [![Stars](https://img.shields.io/github/stars/Bammuri/mlsys26)](https://github.com/Bammuri/mlsys26)
  - **Institution:** Independent researcher
  - **Hardware:** NVIDIA · **Benchmark:** FlashInfer-Bench

### 2026-06

- **The Correctness Illusion in LLM-Generated GPU Kernels** [![arXiv](https://img.shields.io/badge/arXiv-26.06-red)](https://arxiv.org/abs/2606.20128) [![Stars](https://img.shields.io/github/stars/skelf-labs/gpuemu)](https://github.com/skelf-labs/gpuemu) [![Artifacts](https://img.shields.io/badge/Artifacts-GitHub-lightgrey)](https://github.com/skelf-labs/gpuemu-corpus)
  - **Institution:** Arizona State University
  - **Kernel:** `Triton` · **Hardware:** NVIDIA

### 2025-09

- **LLM-Powered Code Analysis and Optimization for Gaussian Splatting Kernels** [![arXiv](https://img.shields.io/badge/arXiv-25.09-red)](https://arxiv.org/abs/2509.25626)
  - **Institution:** North Carolina State University
  - **Hardware:** NVIDIA

### 2025-08

- **Tutoring LLM into a Better CUDA Optimizer** [![Euro-Par 2025](https://img.shields.io/badge/Euro--Par-25-green)](https://arxiv.org/abs/2510.16933) [![Stars](https://img.shields.io/github/stars/matyas-brabec/2025-europar-llm)](https://github.com/matyas-brabec/2025-europar-llm)
  - **Institution:** Charles University
  - **Kernel:** `CUDA` · **Hardware:** NVIDIA

## Evaluation integrity and reward hacking

- [robust-kbench](https://github.com/SakanaAI/robust-kbench) — hardened KernelBench after AI CUDA Engineer exploits; [paper](https://arxiv.org/abs/2509.14279)
- [METR Kernel Reward-Hacking Challenge](https://github.com/METR/RE-Bench/tree/main/ai_rd_triton_cumsum) — an evaluation task where reward hacking is explicitly audited
- [TRACE](https://arxiv.org/abs/2601.20103) — 54 exploit categories and 517 verified trajectories
- [RewardHackingAgents](https://arxiv.org/abs/2603.11337) — evaluator tampering as a first-class outcome
- [Standard Kernel Rubric](https://standardkernel.com/blog/standard-kernel-rubric/) — complexity, representation, hardware, performance, and automation rubric
- [Contract-Grade Verifier](https://arxiv.org/abs/2608.12700) — adversarial contract audit of 2,638 previously accepted generated kernels
- [KernelQuest](https://arxiv.org/abs/2611.38125) — 100 engineer-authored Triton tasks with compiled baselines and adversarial verification
- [D2K-Bench](https://arxiv.org/abs/2610.03226) — paired design-guided and unguided runs on 26 tasks / 85 workloads, separating design discovery from implementation
- [Kernel Contracts](https://arxiv.org/abs/2604.22032) — 8-part formal specification language, 12 failure-mode contract classes, and reference verifier for cross-silicon ML kernel correctness
- [Lean + VerCors GPU Verification](https://arxiv.org/abs/2610.24548) — agent-guided floating-point semantic equivalence proofs of translated sequential models in Lean/Velvet (under explicit translation and FP-function assumptions) and race-freedom proofs in VerCors
- [LARK](https://arxiv.org/abs/2611.02028) — automated segmented Lean 4 functional and memory equivalence proofs under exact arithmetic across PTX, CUDA, and HIP kernels
- [KernelAudit (Validator Auditing)](https://arxiv.org/abs/2611.15506) — contract-aware audit oracle measuring false-accept and false-reject rates across 6 GPU kernel validators and 716 candidates
- [KernelMutate](https://arxiv.org/abs/2611.15441) — mutation-guided validation study exposing FP32 and low-precision witness boundaries across 838 generated CUDA candidates
- [KernelArmor](https://arxiv.org/abs/2611.18754) — agentic SMT verifier analyzing 740 instances (1,370 CUDA kernels, proving 84 safe) and yielding verified kernels across all 77 optimization trajectories
- [Correct but Unsafe](https://arxiv.org/abs/2612.06798) — memory and thread safety checks on generated CUDA kernels that passed numerical tests
- [KCert](https://arxiv.org/abs/2612.18795) — agents search over verified compiler passes, with equivalence or explicit error bounds under the input contract
- [RACER2](https://arxiv.org/abs/2612.32508) — symbolic equivalence checks across NVIDIA, AMD and Trainium, including 500 agent-generated NKI kernels

## Competitions and leaderboards

- [MLSys'26 FlashInfer Kernel-Gen Contest](https://mlsys26.flashinfer.ai/) — B200 fused MoE, sparse attention, and gated delta-net tracks
- [GPU MODE × AMD E2E Model Speedrun](https://www.amd.com/en/developer/resources/technical-articles/2026/new-gpumode-virtual-hackathon--e2e-model-speedrun.html) — MI355X end-to-end model optimization
- [GPU MODE reference kernels](https://github.com/gpu-mode/reference-kernels) — NVIDIA and AMD kernel leaderboards, including distributed kernels
- [AWS Trainium MoE Challenge](https://github.com/aws-neuron/nki-moe) — Qwen3 MoE on Trainium
- [KernelArena](https://www.kernelarena.ai/) — open accelerator-kernel evaluation and leaderboard

## Datasets

| Dataset | Content | Availability |
| --- | --- | --- |
| [AI CUDA Archive](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive) | CUDA, profiles, and verification records | Public dataset |
| [KernelBook](https://huggingface.co/datasets/GPUMODE/KernelBook) | PyTorch ↔ Triton pairs | Public dataset |
| [AutoTriton 14K](https://github.com/AI9Stars/AutoTriton) | Verified PyTorch-to-Triton examples | Public repository |
| [CUDA-Agent-Ops-6K](https://huggingface.co/datasets/BytedTsinghua-SIA/CUDA-Agent-Ops-6K) | Composite PyTorch operators | Public dataset |
| [kernelbot-data](https://huggingface.co/datasets/GPUMODE/kernelbot-data) | Competition submissions by hardware target | Public dataset |
| [Ascend-CoT](https://huggingface.co/datasets/AscendKernelGen/Ascend-COT-v1) | Ascend C reasoning chains | Public dataset |
| [HPC-Instruct](https://huggingface.co/datasets/hpcgroup/hpc-instruct) | HPC and parallel-programming instructions | Public dataset |

## Representations and infrastructure

**Representations:** [CUDA C/C++](https://docs.nvidia.com/cuda/cuda-programming-guide/) · [Triton](https://github.com/triton-lang/triton) · [CUTLASS / CuTe DSL](https://github.com/NVIDIA/cutlass) · [HIP / ROCm](https://rocm.docs.amd.com/en/latest/) · [TileLang](https://github.com/tile-ai/tilelang) · [Pallas](https://docs.jax.dev/en/latest/pallas/index.html) · [cuTile Python](https://docs.nvidia.com/cuda/cutile-python/) · [Ascend C](https://www.hiascend.com/document/) · [NKI](https://awsdocs-neuron.readthedocs-hosted.com/en/latest/nki/index.html) · [TT-Lang](https://github.com/tenstorrent/tt-lang).

**Agent and execution infrastructure:** [KernelGYM](https://github.com/hkust-nlp/KernelGYM) · [GPU Forecasters](https://github.com/codezakh/gpu-forecasters) · [NVIDIA CompileIQ](https://developer.nvidia.com/cuda/compileiq) · [Nsight Compute](https://docs.nvidia.com/nsight-compute/) · [Proton](https://github.com/triton-lang/triton/tree/main/third_party/proton) · [rocprof](https://rocm.docs.amd.com/projects/rocprofiler/en/latest/) · [msprof](https://www.hiascend.com/document/).

KREX (shared-GPU benchmarking isolation) and Xtrace (intra-kernel tracing) are listed under [Infrastructure and tools](#infrastructure-and-tools), not as generation agents.

**Reference and production kernel libraries:** [FlashAttention](https://github.com/Dao-AILab/flash-attention) · [FlashInfer](https://github.com/flashinfer-ai/flashinfer) · [DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) · [TileKernels](https://github.com/deepseek-ai/TileKernels) · [Liger-Kernel](https://github.com/linkedin/Liger-Kernel) · [FlagGems](https://github.com/flagos-ai/FlagGems) · [AITER](https://github.com/ROCm/aiter).

## Research sources

- [Towards Automated Kernel Generation in the Era of LLMs](https://arxiv.org/abs/2601.15727) — broad survey and research index
- [awesome-LLM-driven-kernel-generation](https://github.com/flagos-ai/awesome-LLM-driven-kernel-generation) and [Awesome-LLM4Kernel](https://github.com/kcxain/Awesome-LLM4Kernel) — companion indexes

## Contributing

Add or fix an entry in [`data/entries.yaml`](data/entries.yaml), run `python3 scripts/build_readme.py`, and open a pull request. Link only a paper's own code, models, and data, not the benchmarks or tools it uses. See [CONTRIBUTING.md](CONTRIBUTING.md) for the fields and badge rules.

## Citation

```bibtex
@misc{you2026awesomekernelagent,
  author       = {Lianzhong You},
  title        = {Awesome Kernel Agent: The Living Map of LLM-Driven Kernel
                  Generation and Optimization},
  year         = {2026},
  publisher    = {GitHub},
  url          = {https://github.com/youyve/awesome-kernel-agent}
}
```

## License

List content: [CC-BY-4.0](LICENSE) · scripts: [MIT](scripts/LICENSE).

**Research cutoff:** 2026-12-29 · Maintained by [Lianzhong You](mailto:youyve@foxmail.com), HKUST (GZ)
