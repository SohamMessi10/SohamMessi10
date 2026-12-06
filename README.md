<div align="center">

<a href="https://soham-chavan-portfolio.vercel.app"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/hero-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/hero-light.svg?v=2" /><img src="cards/hero-dark.svg?v=2" alt="Soham Chavan — Build. Measure. Prove." width="100%" /></picture></a>

Quantitative systems, reliable software, and applied AI — built for performance, correctness, and reproducible proof.

[↗ Interactive Portfolio](https://soham-chavan-portfolio.vercel.app) · [↗ VolLens Live Demo](https://sohammessi10.github.io/volatility-surface-lab/) · [LinkedIn](https://www.linkedin.com/in/chavansoham/) · [Email](mailto:sohamchavan006@gmail.com)

</div>

## 01 — Signal at a glance

<picture><source media="(prefers-color-scheme: dark)" srcset="cards/engineering-metrics-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/engineering-metrics-light.svg?v=2" /><img src="cards/engineering-metrics-dark.svg?v=2" alt="281.3M paths/s; 107× lower RMSE; ~145K events/s; 862 tests; 2 prizes" width="100%" /></picture>

<details>
<summary><strong>Inspect verified benchmarks &amp; test ledger (862 tests)</strong></summary>

| Measurement | Evidence |
| --- | --- |
| 281.3M paths/s; 5.57× speedup | [PathForge — Apple M3 results](https://github.com/SohamMessi10/PathForge/tree/main/benchmarks/results) |
| 107× lower RMSE | [Randomized quasi-Monte Carlo European call](https://github.com/SohamMessi10/PathForge#readme) |
| ~145K events/s | [Risk Monitor — in-memory benchmark](https://github.com/SohamMessi10/streaming-risk-monitor#readme) |
| 340 tests | [PathForge tests](https://github.com/SohamMessi10/PathForge/tree/main/tests) |
| 183 tests | [Risk Monitor tests](https://github.com/SohamMessi10/streaming-risk-monitor/tree/main/tests) |
| 195 tests | [Microstructure tests](https://github.com/SohamMessi10/market-microstructure-playground/tree/main/tests) |
| 144 tests | [Inference Bench tests](https://github.com/SohamMessi10/inference-bench/tree/main/tests) |
| 2 prizes | [Docket — team project](https://github.com/AnushaAgarwal27/Docket) |

All measurements reflect workload-specific repository benchmarks reproducible from source.

</details>

## 02 — Proof of work

<a href="https://github.com/SohamMessi10/PathForge"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/pathforge-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/pathforge-light.svg?v=2" /><img src="cards/pathforge-dark.svg?v=2" alt="PathForge — 281.3M paths/s; 5.57× scaling" width="100%" /></picture></a>

Deterministic parallel Monte Carlo option pricing with reproducible numerical results.

[Code](https://github.com/SohamMessi10/PathForge) · [Benchmarks](https://github.com/SohamMessi10/PathForge/tree/main/benchmarks/results) · [Tests](https://github.com/SohamMessi10/PathForge/tree/main/tests)

<details>
<summary><strong>View Apple M3 thread-scaling curve</strong></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="cards/pathforge-benchmark-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/pathforge-benchmark-light.svg?v=2" /><img src="cards/pathforge-benchmark-dark.svg?v=2" alt="Measured thread scaling: 50.5, 99.4, 193.7 and 281.3 million paths/s" width="100%" /></picture>

</details>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://sohammessi10.github.io/volatility-surface-lab/"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/vollens-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/vollens-light.svg?v=2" /><img src="cards/vollens-dark.svg?v=2" alt="20/20 in-range arbitrage-free" width="100%" /></picture></a><br />
<strong>VolLens</strong> · <a href="https://github.com/SohamMessi10/volatility-surface-lab">Repo</a> · <a href="https://sohammessi10.github.io/volatility-surface-lab/">↗ Live Explorer</a><br />
Heston-generated markets, SVI calibration and static-arbitrage checks.
<details><summary>Methodology</summary><p>20/20 noisy markets were arbitrage-free in the quoted range; 3/20 on the full extrapolated grid.</p></details>
</td>
<td width="50%" valign="top">
<a href="https://github.com/SohamMessi10/streaming-risk-monitor"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/risk-monitor-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/risk-monitor-light.svg?v=2" /><img src="cards/risk-monitor-dark.svg?v=2" alt="19/20 jumps; ~145K events/s" width="100%" /></picture></a><br />
<strong>Streaming Risk Monitor</strong> · <a href="https://github.com/SohamMessi10/streaming-risk-monitor">Code</a> · <a href="https://github.com/SohamMessi10/streaming-risk-monitor#readme">Reproduce</a><br />
Event-time risk processing for late, duplicate and unordered prices.
<details><summary>Methodology</summary><p>Detected 19 of 20 injected jumps in the default synthetic replay.</p></details>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/SohamMessi10/market-microstructure-playground"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/microstructure-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/microstructure-light.svg?v=2" /><img src="cards/microstructure-dark.svg?v=2" alt="195 tests; exact price-time priority" width="100%" /></picture></a><br />
<strong>Market Microstructure</strong> · <a href="https://github.com/SohamMessi10/market-microstructure-playground">Code</a> · <a href="https://github.com/SohamMessi10/market-microstructure-playground/blob/main/docs/benchmark.md">Benchmarks</a><br />
Deterministic order book, matching engine and step-through replay.
<details><summary>Methodology</summary><p>195 tests include 14 optional browser tests.</p></details>
</td>
<td width="50%" valign="top">
<a href="https://github.com/SohamMessi10/inference-bench"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/inference-bench-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/inference-bench-light.svg?v=2" /><img src="cards/inference-bench-dark.svg?v=2" alt="+36–105% throughput at 64 clients" width="100%" /></picture></a><br />
<strong>Inference Bench</strong> · <a href="https://github.com/SohamMessi10/inference-bench">Code</a> · <a href="https://github.com/SohamMessi10/inference-bench#readme">Methods</a><br />
Controlled model-serving latency, throughput and overload evaluation.
<details><summary>Methodology</summary><p>Batching throughput improved 36–105% across six runs at 64 clients.</p></details>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/AnushaAgarwal27/Docket"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/docket-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/docket-light.svg?v=2" /><img src="cards/docket-dark.svg?v=2" alt="2 prizes at Cal Hacks 13.0" width="100%" /></picture></a><br />
<strong>Docket</strong> · <a href="https://github.com/AnushaAgarwal27/Docket">Team repo</a><br />
Automated payroll compliance caseworker built at Cal Hacks 13.0 (team project, 2 prizes).
</td>
<td width="50%" valign="top">
<a href="https://github.com/SohamMessi10/reproducible-experiment-runner"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/currently-building-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/currently-building-light.svg?v=2" /><img src="cards/currently-building-dark.svg?v=2" alt="Active development" width="100%" /></picture></a><br />
<strong>Experiment Runner</strong> · <a href="https://github.com/SohamMessi10/reproducible-experiment-runner">Follow development</a><br />
Configuration-driven experiment execution, hashes, seeds and comparable results.
</td>
</tr>
</table>

<details>
<summary><strong>03 — Explore 6 more systems (data infra, RAG evals, job recovery)</strong></summary>

| Project | Focus |
| --- | --- |
| [FinSight](https://github.com/SohamMessi10/FinSight_FinancialDataAPI-Dashboard) | Financial data infrastructure |
| [EvalRAG](https://github.com/SohamMessi10/Production_RAG_System) | Evaluation-driven retrieval-augmented generation |
| [Evidence Finder](https://github.com/SohamMessi10/evidence-finder) | Traceable document retrieval |
| [Reliable Job Runner](https://github.com/SohamMessi10/reliable-job-runner) | Retries, leases, fencing and crash recovery |
| [SplitLedger](https://github.com/SohamMessi10/splitledger) | Exact shared-expense accounting |
| [Data Contract Inspector](https://github.com/SohamMessi10/data-contract-inspector) | CSV data contracts and validation |

</details>

## 04 — Activity

<a href="https://github.com/SohamMessi10"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/contributions-3d-dark.svg?v=2" /><source media="(prefers-color-scheme: light)" srcset="cards/contributions-3d-light.svg?v=2" /><img src="cards/contributions-3d-dark.svg?v=2" alt="GitHub aggregate contribution skyline and activity statistics" width="100%" /></picture></a>

<details>
<summary>About this telemetry</summary>

Daily GitHub Actions refresh combined public and available private contribution counts, not commit counts. No private repository names, commit messages or code are exposed. Dates use UTC.

</details>

---

<div align="center"><i>The code is public. The numbers are reproducible. The work continues.</i></div>
