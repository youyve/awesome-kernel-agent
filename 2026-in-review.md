# Kernel agents in 2026

[← Awesome Kernel Agent](README.md) · [Browse all 2026 entries](browse/year-2026.md) · Snapshot through 29 December 2026

A kernel ran **1.10× as fast** in isolation. After the team put it into vLLM, **throughput fell 55%**. The [Assay authors](https://arxiv.org/abs/2612.31832) traced the loss to one instruction form that led the driver to reserve 3 GiB of memory the engine could otherwise use for its KV cache.

That reversal makes a useful test for reading this year's papers. What did the agent learn, what did the evaluator check, and did the gain survive integration?

## What the catalog covers

| First public release | [2025](browse/year-2025.md) | [2026](browse/year-2026.md) |
| --- | ---: | ---: |
| Kernel agents | 43 | 163 |
| Benchmarks | 5 | 44 |
| General-purpose systems with kernel results | 2 | 41 |
| Applications | 0 | 20 |
| Infrastructure and tools | 2 | 19 |
| Empirical studies | 2 | 15 |
| **All entries** | **54** | **302** |

The [catalog](data/entries.yaml) counts each entry once by first public release. [KDA](https://github.com/NVlabs/kda), for example, appears in May, even though its [paper](https://arxiv.org/abs/2612.38337) came out in December. Coverage has expanded over time, so the counts reflect both new work and what we found. Benchmark papers can share tasks, as [PortBench](https://arxiv.org/abs/2612.31395) and [Dragstrip](https://arxiv.org/abs/2612.21036) do.

The 163 kernel agents include 65 agentic workflows, 41 trained models, 29 search and evolution systems, 26 open-source or industry systems without papers, and 2 single-pass or developer tools. Of the 160 agents with hardware tags, 116 list NVIDIA, 23 list Ascend and 15 list AMD. Seventeen list more than one hardware family.

## Where the agent learns

In February, [CUDA Agent](https://arxiv.org/abs/2602.24286) used verification and profiling to train a model through reinforcement learning. [Dr. Kernel](https://arxiv.org/abs/2602.05885) showed how much the selection rule still mattered after training. On a KernelBench Level 2 subset, 31.6% of Dr. Kernel-14B’s final answers reached at least 1.2× the speed of the Torch reference. Choosing the best answer across all turns raised that share to 47.8%.

[ARTISAN](https://arxiv.org/abs/2612.36066) kept the model weights fixed. Its agent compared its attempts with expert kernels, measured which decisions mattered on the device, and turned those findings into tools and guides for new tasks. The authors tested the approach on Trainium and Tenstorrent hardware.

Reusing that work changes the cost calculation. [RSI-Kernel](https://arxiv.org/abs/2612.33075) accounts for about 16 million tokens spent learning a search policy up front. When comparing two agents, ask how many future kernels will share that expense and how many device runs each new task needs.

## What counts as passing?

In April, [Cursor and NVIDIA](https://cursor.com/blog/multi-agent-kernels) used SOL-ExecBench to optimize 235 kernels drawn from over 124 open-source models. At that scale, the tests an agent runs after each edit determine which candidates it keeps. Three evaluations illustrate the risks of relying on a single pass rate.

| Question | What the authors measured |
| --- | --- |
| Did the agent match a shipped optimization? | On 160 [SWE-KERNEL-BENCH](https://arxiv.org/abs/2612.21630) tasks, the best system produced correct kernels on 92% and matched or beat the merged implementation on 58%. |
| Did a passing kernel execute safely? | [Correct but Unsafe](https://arxiv.org/abs/2612.06798) found memory or thread safety violations in roughly one in seventeen passing kernels. Half the violations arose on inputs outside the test set. |
| Did the port preserve the computation? | All 500 generated Trainium kernels in [RACER2, Table 4](https://arxiv.org/pdf/2612.32508#page=10) passed a three-input numerical check. Against the Triton references, the verifier classified 357 as equivalent and 20 as inequivalent. It left 123 unresolved. |

On a new device, it also matters **when** a kernel first passes. In [C2A-Kernel-Bench](https://arxiv.org/abs/2612.44332), the top four agents spent a median of 10–23% of their time budget reaching a working Ascend port. On the tasks each agent solved, further optimization yielded geometric mean speedups of 2.41–4.05× over its first passing version.

## What survives deployment?

In one [EvoServe experiment](https://arxiv.org/pdf/2612.27311#page=16), masking cut kernel time from 5.06 to 4.58 ms. Median serving throughput barely moved, from 2.15 to 2.14 queries per second. [AMMO](https://arxiv.org/abs/2612.15505) gives readers a way to investigate such outcomes. For each of four vLLM deployments, the authors describe the conditions that activate the optimized path and measure latency or throughput in that deployment.

For a result worth reproducing, look for **the baseline and shapes**, **the search budget**, **the checks applied to the winning kernel**, and **a measurement in the target application**. In the Assay example, that last measurement changed which kernel you would want to keep.
