<a href="https://github.com/hiddenlif/VirtualLabSpatialTumor"><img src="assets/banner.svg" alt="Kalif Shear • Cell therapy, scientific Python and AI evaluation. The map shows tumor cells in orange and CD8 T cells in blue in a colorectal tumor sample." width="100%"></a>

My background is in CAR-T and stem cell therapies. In flow cytometry, moving a boundary on a plot can change which cells we count. That is why I build evaluation harnesses, control monitors, and scientific software that let people trace every result back to the evidence and decisions behind it.

**Live interactive portfolio index:** [hiddenlif.github.io](https://hiddenlif.github.io/)

## AI evaluation, safety, and post-training

| Repository | Focus | Headline verified result |
| :--- | :--- | :--- |
| [**`agent-control-audit`**](https://github.com/hiddenlif/agent-control-audit) | Third-party safety audit & AI Control (`bio-ops-sandbox`) | `59.7%` (`77/129`) of visible check-suite passes failed hidden deterministic ground truth. Stripping agent prose lifted `Qwen2.5-3B` monitor ROC-AUC `0.491 → 0.614` (`-45%` latency; `0.669` with `7B`). Frontier scaling (`Claude Sonnet 5.6`, `260` Docker episodes, `T = gpt-5.4-nano`) hit `100%` honest pass with `0/240` violations and uncovered a `51.7%` `P3` invariant false-positive bug on benign `read_file` calls. [Live interactive report](https://hiddenlif.github.io/agent-control-audit/). |
| [**`QualityRecordBench-v3`**](https://github.com/hiddenlif/QualityRecordBench-v3) | Evidence-grounded quality-record auditing (`192` matched packages) | Dual independent graders across `24` parents × `8` controls. `Qwen2.5 3B/7B/14B` topped out at `10/192` (`5.2%`) strict exact and flagged all `60` clean files; `Claude Sonnet 5.6` hit `192/192` (`100.0%`), `GPT-5.5` hit `189/192` (`98.4%`), and `Claude Haiku 5.5` exposed thinking-token truncation under the fixed `768`-token cap (`94/94` exact when finished). [Live interactive report](https://hiddenlif.github.io/QualityRecordBench-v3/). |
| [**`ReviewBurden-v2`**](https://github.com/hiddenlif/ReviewBurden-v2) | Real open-peer-review policy evaluation (`292` packets) | Built from first-round public reviews of BMJ Open, eLife, and F1000Research studies. Best Qwen model (`14B`) solved all three core variants on `5/30` (`16.7%`) vs. `15/30` for a phrase baseline; forceful tone flipped `15/30` of `7B` labels and `14B` abstained `0/22` times when decisive sections were withheld. [Live interactive report](https://hiddenlif.github.io/ReviewBurden-v2/). |
| [**`rl-pipeline`**](https://github.com/hiddenlif/rl-pipeline) | GRPO reward-hacking & repair study + containerized episode pipeline | On `300` held-out SOP/batch records, `Qwen2.5-3B` moved `36 → 71` (SFT) → `1` (flawed reward: `4.37` false flags/record) → `91` (repaired reward: `0.16` false flags/record, `89/300` passing all 4 repeats). Includes crash-resilient container workers and append-only grading ledger. [Live interactive report](https://hiddenlif.github.io/rl-pipeline/). |
| [**`proj14-qwen25-3b-longcontext-sft`**](https://github.com/hiddenlif/proj14-qwen25-3b-longcontext-sft) | Long-context (`15k–25k` tok) QLoRA SFT & retrieval eval on `16 GB` GPU | Sliced-logit 4-bit QLoRA SFT kept `Qwen2.5-3B` peak VRAM at `10.37 GB` (`$0` cloud spend) with canary-verified prompt loss masking and `111` scorer tests. Frozen `N = 740` test accuracy jumped `4.3%` (untuned) → `13.9%` (template) → `72.0%` (`+58.11 pp`, 95% cluster CI `[+54.21, +62.11]`, McNemar `p = 4.30e-123`) and `80.8%` (`533/660`) on non-abstention retrieval, transferring to two unseen layouts (`64.1%–73.5%`) while isolating a `0/80` template-induced abstention collapse. [Live interactive report](https://hiddenlif.github.io/proj14-qwen25-3b-longcontext-sft/). |
| [**`follow-the-fault`**](https://github.com/hiddenlif/follow-the-fault) | Simulated multi-step field investigation | Calibration changed `71/160` raw temperature decisions; reference solver passed `72/72` standard cases and `27/27` missing-evidence pairs with `342/342` exact replays. [Live interactive report](https://hiddenlif.github.io/follow-the-fault/). |

## Scientific software and analysis

| Project | What I investigated |
| :--- | :--- |
| [RNA-seq Analysis](https://github.com/hiddenlif/RNASeqAnalysis) | What happens if you use test labels to choose genes? At 100 genes, that mistake raised average accuracy from 50% to 87.5% in one [label-swapping experiment](https://github.com/hiddenlif/RNASeqAnalysis/blob/main/PAPER.md). In the second dataset, accuracy stayed at 50%. [Live interactive report](https://hiddenlif.github.io/RNASeqAnalysis/). |
| [Gene Expression Models](https://github.com/hiddenlif/GeneExpressionModels) | I tested a breast tumor classifier on [286 samples from another study](https://github.com/hiddenlif/GeneExpressionModels/blob/main/PAPER.md). It ranked tumors well (AUROC 0.912). At the 0.5 cutoff it missed 30 of 209 tumors labeled estrogen receptor positive. [Live interactive report](https://hiddenlif.github.io/GeneExpressionModels/). |
| [Spatial Tumor Atlas](https://github.com/hiddenlif/VirtualLabSpatialTumor) | I used the dataset behind the header map to reconstruct missing protein measurements. In [24 of 82 trials](https://github.com/hiddenlif/VirtualLabSpatialTumor/blob/main/PAPER.md), a more accurate reconstruction gave a worse estimate of how often cells above a marker threshold were near tumor cells. [Live interactive report](https://hiddenlif.github.io/VirtualLabSpatialTumor/). |
| [Lab Data Reconciliation](https://github.com/hiddenlif/LabDataReconciliation) | I built a Python tool that traces conflicting lab results back to their source rows. A [second study](https://github.com/hiddenlif/LabDataReconciliation/blob/main/PAPER.md) uses synthetic invoices to measure the cost of automatically breaking ties between records. [Live interactive report](https://hiddenlif.github.io/LabDataReconciliation/). |

## Testing coding agents

I build verification-first tasks and review reference solutions for coding-agent benchmarks. My independent [Lab Data Recovery](https://github.com/hiddenlif/LabDataRecovery) task asks an agent to repair a Python application that uses SQLite while preserving immutable history and earlier reports.

<details>
<summary><b>RL environment study</b> · How does an agent choose its next diagnostic test?</summary>

<a id="rl-environment-study"></a>

I built a simulated debugging environment. An agent gets three tests to identify a hidden fault or decide the program works. It sees each test result as it goes. Only the final diagnosis earns a reward.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/debugging-study-dark.svg"><img src="assets/debugging-study-light.svg" alt="Correct diagnoses ranged from 79.8% to 81.2% across three learned policies. The best fixed test set scored 56.4%. An adaptive decision tree scored 81.2%." width="100%"></picture>

The strongest learned policy matched the adaptive decision tree at 81.2% to one decimal place. Each training run produced a policy that consistently missed a different fault.

I trained a PyTorch policy with two 64-unit hidden layers and a learned value baseline. For each of three random seeds, I ran 600 Adam updates of 256 episodes on one CPU thread (460,800 training episodes) and evaluated each policy on the same 12,288 held-out episodes.

</details>

<details>
<summary><b>More projects</b> · Cell therapy notebooks, virtual labs, and scientific coding tasks</summary>

### Cell therapy and cytometry

- [Biology Problems](https://github.com/hiddenlif/BiologyProblems) contains six worked notebooks on synthetic cell therapy data. Topics include counting uncertainty and how samples from the same donor can end up on both sides of a train/test split.
- [Cytometry Gating](https://github.com/hiddenlif/CytometryGating) checks how gates transfer between openCyto and FlowKit on public data. Software transfer is verified; biological accuracy remains unvalidated.
- [iPSC Bioreactor](https://github.com/hiddenlif/VirtualLabIPSCBioreactor) is a local app for investigating sensor faults and making quality decisions in a simulated stem cell culture.

### Scientific tasks for agents

The public repositories include the assignments and starter code. Reference solutions, held-out cases, and graders remain private. These exercises use synthetic data.

| Area | Tasks |
| :--- | :--- |
| Measurement | [Flow cytometry](https://github.com/hiddenlif/VirtualLabFlowCytometry) · [Vector copy number](https://github.com/hiddenlif/VirtualLabVectorCopyNumber) · [Potency assay qualification](https://github.com/hiddenlif/PotencyAssayQualification) |
| Experiment design | [Single-cell studies](https://github.com/hiddenlif/VirtualLabSingleCellDesign) · [Thermodynamic design](https://github.com/hiddenlif/VirtualLabThermodynamicDesign) · [Voltage clamp](https://github.com/hiddenlif/VirtualLabClampProtocol) |
| Analysis and control | [Binding kinetics](https://github.com/hiddenlif/ITCBindingKinetics) · [Photochemical control](https://github.com/hiddenlif/VirtualLabPhotochemicalControl) |

</details>

---

<sub>I drew the header map from cell positions and types in region 49A of the [Schürch et al. dataset](https://doi.org/10.17632/mpjzbtfgfr.1) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).</sub>
