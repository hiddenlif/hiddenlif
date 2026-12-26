<a href="https://github.com/hiddenlif/VirtualLabSpatialTumor"><img src="assets/banner.svg" alt="Kalif Shear • Cell therapy, scientific Python and AI evaluation. The map shows tumor cells in orange and CD8 T cells in blue in a colorectal tumor sample." width="100%"></a>

My background is in CAR-T and stem cell therapies. In flow cytometry, moving a boundary on a plot can change which cells we count. That’s why I like building software that lets people trace a result back to the decisions behind it. Lately I’ve been testing how AI models handle those decisions in peer review.

## AI evaluation

### [ReviewBurden](https://github.com/hiddenlif/ReviewBurden)

A reviewer asks the authors to compare their method with another one. The comparison is missing. **Does the journal actually require it?**

I gave six language models 512 fictional cases. Each model saw the journal policy first in one version and the reviewer’s request first in the other. I counted a decision as correct only if the model got it right both times.

<a href="https://github.com/hiddenlif/ReviewBurden/blob/main/extension/by_answer.csv"><picture><source media="(max-width: 560px)" srcset="assets/review-burden-phone.svg"><img src="assets/review-burden.svg" width="100%" alt="Correct in both orders, out of 144 cases requiring work and 368 cases allowing authors to decline respectively. SmolLM2 1.7B 135 and 4, Qwen2.5 1.5B 143 and 0, Qwen2.5 3B 94 and 129, Phi-3.5 Mini 144 and 24, Mistral 7B 58 and 202, Qwen2.5 7B 144 and 55."></picture></a>

Qwen2.5 1.5B got **143 of 144** cases right when the journal required more work. Across the **368** cases where authors could decline, it never gave the correct answer twice.

[Read the study](https://github.com/hiddenlif/ReviewBurden/blob/main/PAPER.md) · [See the counts](https://github.com/hiddenlif/ReviewBurden/blob/main/extension/by_answer.csv) · [Check the protocol](https://github.com/hiddenlif/ReviewBurden/blob/main/extension/PROTOCOL.md)

### [Quality Record Bench](https://github.com/hiddenlif/QualityRecordBench)

An audit tool can flag the right invoice while citing another customer’s record. I built a benchmark that scores the decision separately from the evidence the tool cites.

I ran a version that ignored which customer a record belonged to and whether it counted under the rules. It made **384 correct decisions** across 1,024 synthetic development cases. Only **305** of those decisions came with exactly the right evidence.

[Read the study](https://github.com/hiddenlif/QualityRecordBench/blob/main/PAPER.md) · [Inspect the cases](https://github.com/hiddenlif/QualityRecordBench/blob/main/development/cases.jsonl)

## Scientific software and analysis

| Project | What I investigated |
| :--- | :--- |
| [RNA-seq Analysis](https://github.com/hiddenlif/RNASeqAnalysis) | What happens if you use test labels to choose genes? At 100 genes, that mistake raised average accuracy from 50% to 87.5% in one [label-swapping experiment](https://github.com/hiddenlif/RNASeqAnalysis/blob/main/PAPER.md). In the second dataset, accuracy stayed at 50%. |
| [Gene Expression Models](https://github.com/hiddenlif/GeneExpressionModels) | I tested a breast tumor classifier on [286 samples from another study](https://github.com/hiddenlif/GeneExpressionModels/blob/main/PAPER.md). It ranked tumors well (AUROC 0.912). At the 0.5 cutoff it missed 30 of 209 tumors labeled estrogen receptor positive. |
| [Spatial Tumor Atlas](https://github.com/hiddenlif/VirtualLabSpatialTumor) | I used the dataset behind the header map to reconstruct missing protein measurements. In [24 of 82 trials](https://github.com/hiddenlif/VirtualLabSpatialTumor/blob/main/PAPER.md), a more accurate reconstruction gave a worse estimate of how often cells above a marker threshold were near tumor cells. |
| [Lab Data Reconciliation](https://github.com/hiddenlif/LabDataReconciliation) | I built a Python tool that traces conflicting lab results back to their source rows. A [second study](https://github.com/hiddenlif/LabDataReconciliation/blob/main/PAPER.md) uses synthetic invoices to measure the cost of automatically breaking ties between records. |

## Testing coding agents

I write tasks for a public command-line benchmark and review other contributors’ reference solutions. My independent [Lab Data Recovery](https://github.com/hiddenlif/LabDataRecovery) task asks an agent to repair a Python application that uses SQLite. The repaired app must still reproduce earlier reports.

<details>
<summary><b>RL environment study</b> · How does an agent choose its next diagnostic test?</summary>

<a id="rl-environment-study"></a>

I built a simulated debugging environment. An agent gets three tests to identify a hidden fault or decide the program works. It sees each test result as it goes. Only the final diagnosis earns a reward.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/debugging-study-dark.svg"><img src="assets/debugging-study-light.svg" alt="Correct diagnoses ranged from 79.8% to 81.2% across three learned policies. The best fixed test set scored 56.4%. An adaptive decision tree scored 81.2%." width="100%"></picture>

The strongest learned policy matched the adaptive decision tree at 81.2% to one decimal place. Each training run produced a policy that consistently missed a different fault.

I trained a PyTorch policy with two 64-unit hidden layers and a learned value baseline. For each of three random seeds, I ran 600 Adam updates of 256 episodes on one CPU thread. That adds up to 460,800 training episodes. I evaluated each policy on the same 12,288 held-out episodes. Per-seed scores and run logs remain unpublished.

</details>

<details>
<summary><b>More projects</b> · Cell therapy notebooks, virtual labs and scientific coding tasks</summary>

### Cell therapy and cytometry

- [Biology Problems](https://github.com/hiddenlif/BiologyProblems) contains six worked notebooks on synthetic cell therapy data. Topics include counting uncertainty and how samples from the same donor can end up on both sides of a train/test split.
- [Cytometry Gating](https://github.com/hiddenlif/CytometryGating) checks how gates transfer between openCyto and FlowKit on public data. I’ve checked the software transfer. Biological accuracy still needs validation.
- [iPSC Bioreactor](https://github.com/hiddenlif/VirtualLabIPSCBioreactor) is a local app for investigating sensor faults and making quality decisions in a simulated stem cell culture.

### Scientific tasks for agents

The public repositories include the assignments and starter code. I keep the reference solutions, held-out cases and graders private. These exercises use synthetic data.

| Area | Tasks |
| :--- | :--- |
| Measurement | [Flow cytometry](https://github.com/hiddenlif/VirtualLabFlowCytometry) · [Vector copy number](https://github.com/hiddenlif/VirtualLabVectorCopyNumber) · [Potency assay qualification](https://github.com/hiddenlif/PotencyAssayQualification) |
| Experiment design | [Single-cell studies](https://github.com/hiddenlif/VirtualLabSingleCellDesign) · [Thermodynamic design](https://github.com/hiddenlif/VirtualLabThermodynamicDesign) · [Voltage clamp](https://github.com/hiddenlif/VirtualLabClampProtocol) |
| Analysis and control | [Binding kinetics](https://github.com/hiddenlif/ITCBindingKinetics) · [Photochemical control](https://github.com/hiddenlif/VirtualLabPhotochemicalControl) |

</details>

---

<sub>I drew the header map from cell positions and types in region 49A of the [Schürch et al. dataset](https://doi.org/10.17632/mpjzbtfgfr.1) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).</sub>
