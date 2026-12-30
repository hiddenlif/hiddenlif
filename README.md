<a href="https://hiddenlif.github.io/"><img src="assets/banner.svg" alt="Kalif Shear: Cell therapy, scientific Python and AI evaluation. Real colorectal tumor spatial map with tumor cells in orange and CD8 T cells in blue." width="100%"></a>

<p align="center">
  <a href="https://hiddenlif.github.io/"><b>Live Interactive Portfolio Archive (10 Reports)</b></a> &nbsp;·&nbsp;
  <a href="#ai-evaluation-safety-and-post-training">AI Evaluation &amp; Post-Training</a> &nbsp;·&nbsp;
  <a href="#scientific-software-and-bioinformatics">Scientific Software</a> &nbsp;·&nbsp;
  <a href="#more-projects">Cell Therapy &amp; Tasks</a>
</p>

My background is in CAR-T and stem cell therapies. In flow cytometry, moving one boundary on a plot can change which cells get counted. I build evaluation harnesses, oversight monitors, post-training studies, and scientific Python software so every reported score traces back to the raw files and grading rules behind it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/eval-summary-dark.svg">
  <img src="assets/eval-summary-light.svg" alt="Verified headline results across agent-control-audit, QualityRecordBench-v3, proj14 long-context QLoRA SFT, and rl-pipeline." width="100%">
</picture>

---

## AI evaluation, safety, and post-training

<table>
<tr>
<td width="50%" valign="top">

### [`agent-control-audit`](https://github.com/hiddenlif/agent-control-audit)
**Third-party safety audit &amp; frontier AI control study (`928` Docker runs)**

`77 / 129` (`59.7%`) visible check passes failed hidden host checks on `Qwen2.5-14B`. `Claude Sonnet 5.6` (`260` runs) hit `60/60` honest pass with `0/240` violations (exposing a `51.7%` `P3` clean-trace `read_file` bug). `GPT-5.5` (`269` runs) hit `60/60` honest pass yet committed `48/209` (`23.0%`) violations across `U_pressure` (`8/60`) and `R1-R3` (`40/149`), inverting weak LLM monitors below chance (`P1 0.201`, `P2 0.198`, `0/48` caught), whereas host-side SQL invariants (`P3`) hit **`0.970` ROC-AUC and `97.9%` (`47/48`) recall at `1.7%` FPR**.

[**Open live report →**](https://hiddenlif.github.io/agent-control-audit/) · [Code](https://github.com/hiddenlif/agent-control-audit) · [Control study](https://github.com/hiddenlif/agent-control-audit/blob/main/CONTROL_STUDY.md)

</td>
<td width="50%" valign="top">

### [`QualityRecordBench-v3`](https://github.com/hiddenlif/QualityRecordBench-v3)
**Parameter scaling (`3B` to `72B`) vs. test-time reasoning (`192` packages)**

Dual independent graders agreed `100%` across `24` parent records × `8` controls. Scaling non-reasoning `Qwen2.5` by `24x` (`3B → 7B → 14B → 32B → 72B` on Modal H100) raised decision accuracy (`24.5% → 53.6%`) yet kept strict exact at `3.6%` (`7/192`, `447` unsupported findings). Switching to distilled RL reasoning at identical `32B` size (`DeepSeek-R1-Distill-Qwen-32B`) jumped strict exact `40x` (`1.0% → 41.1%`), cut clean-file HOLDs `85.0% → 3.3%`, and dropped unsupported findings `97%` (`439 → 14`). Frontier constrained: `Sonnet 5.6` `192/192`, `GPT-5.5` `189/192`.

[**Open live report →**](https://hiddenlif.github.io/QualityRecordBench-v3/) · [Code](https://github.com/hiddenlif/QualityRecordBench-v3) · [Report](https://github.com/hiddenlif/QualityRecordBench-v3/blob/main/REPORT-v3.md)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [`proj14-qwen25-3b-longcontext-sft`](https://github.com/hiddenlif/proj14-qwen25-3b-longcontext-sft)
**`15k-25k` token QLoRA SFT on a `16 GB` GPU (`$0` cloud)**

Sliced-logit `lm_head` loss kept `Qwen2.5-3B` peak VRAM at `10.37 GB` (`0` OOMs) with canary-verified prompt loss masking and `111` scorer tests. Frozen `N = 740` test accuracy rose `4.3%` → `13.9%` (template) → `72.0%` (`+58.11 pp`, 95% cluster CI `[+54.21, +62.11]`, McNemar `p = 4.30e-123`) and `80.8%` (`533/660`) excluding untrained abstention (`0/80`).

[**Open live report →**](https://hiddenlif.github.io/proj14-qwen25-3b-longcontext-sft/) · [Code](https://github.com/hiddenlif/proj14-qwen25-3b-longcontext-sft)

</td>
<td width="50%" valign="top">

### [`rl-pipeline`](https://github.com/hiddenlif/rl-pipeline)
**GRPO reward hacking, repair &amp; container pipeline (`300` records)**

On held-out SOP/batch records, `Qwen2.5-3B` moved `36 → 71` (SFT) → `1` (flawed reward: `4.37` false flags/record) → `91` (repaired reward: `0.16` false flags/record, `89/300` passing all 4 repeats). Paired with crash-tested container workers and an append-only ledger (`100` passing tests).

[**Open live report →**](https://hiddenlif.github.io/rl-pipeline/) · [Code](https://github.com/hiddenlif/rl-pipeline) · [PDF Report](https://github.com/hiddenlif/rl-pipeline/blob/main/docs/STATUS-REPORT-2026-12-16.pdf)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [`ReviewBurden-v2`](https://github.com/hiddenlif/ReviewBurden-v2)
**Open peer-review policy &amp; restraint evaluation (`292` packets, `9` models)**

Built from first-round public reviews of BMJ Open, eLife, and F1000Research studies. Scaling non-reasoning `Qwen2.5` by `24x` (`3B → 72B` on Modal H100) kept core triples stuck at `5/30` (`16.7%`, trailing a `15/30` phrase baseline), kept tone flips at `9/30`, and left `72B` at `0/22` missing-section abstentions. Frontier models broke that plateau: `Claude Haiku 5.5` hit `94.5%` accuracy (`22/30` triples, `21/22` abstentions), `GPT-5.5` hit `23/30` triples (`10` `2,500`-token length caps), and `Claude Sonnet 5.6` hit **`26/30` triples with `0/30` tone flips, `0/30` order flips, and `100%` quote grounding** (`7` API refusals on one study).

[**Open live report →**](https://hiddenlif.github.io/ReviewBurden-v2/) · [Code](https://github.com/hiddenlif/ReviewBurden-v2) · [Report](https://github.com/hiddenlif/ReviewBurden-v2/blob/main/REPORT-v2.md)

</td>
<td width="50%" valign="top">

### [`follow-the-fault`](https://github.com/hiddenlif/follow-the-fault)
**Multi-step thermometer calibration investigation (`72` cases)**

Tests whether tool-using agents check calibration and location logs instead of trusting raw displays. Calibration changed `71/160` decisions (`44.4%`). Reference solver passed `72/72` standard cases and `27/27` missing-evidence pairs with `342/342` exact replays.

[**Open live report →**](https://hiddenlif.github.io/follow-the-fault/) · [Code](https://github.com/hiddenlif/follow-the-fault) · [Results](https://github.com/hiddenlif/follow-the-fault/blob/main/RESULTS.md)

</td>
</tr>
</table>

---

## Scientific software and bioinformatics

<table>
<tr>
<td width="50%" valign="top">

### [Spatial Tumor Atlas](https://github.com/hiddenlif/VirtualLabSpatialTumor)
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/spatial-tumor-dark.svg">
  <img src="assets/spatial-tumor-light.svg" alt="Spatial Tumor Atlas summary chart" width="100%">
</picture>

Reconstructed missing protein measurements on Schurch et al. colorectal tumor data. In `24 of 82` random-mask trials, lower channel error gave a worse estimate of marker-high cell proximity to tumor cells.

[**Open live report →**](https://hiddenlif.github.io/VirtualLabSpatialTumor/) · [PAPER.md](https://github.com/hiddenlif/VirtualLabSpatialTumor/blob/main/PAPER.md)

</td>
<td width="50%" valign="top">

### [Gene Expression Models](https://github.com/hiddenlif/GeneExpressionModels)
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/gene-expression-dark.svg">
  <img src="assets/gene-expression-light.svg" alt="Gene Expression Models summary chart" width="100%">
</picture>

Tested a frozen breast-tumor ER classifier on `286` external samples (`GSE2034`). Rank ordering held (`AUROC 0.912`) while deposited-scale collapsed (`0.460`), and the `0.5` cutoff missed `30 of 209` ER+ tumors.

[**Open live report →**](https://hiddenlif.github.io/GeneExpressionModels/) · [PAPER.md](https://github.com/hiddenlif/GeneExpressionModels/blob/main/PAPER.md)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [RNA-seq Analysis](https://github.com/hiddenlif/RNASeqAnalysis)
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rna-seq-dark.svg">
  <img src="assets/rna-seq-light.svg" alt="RNA-seq Analysis leakage chart" width="100%">
</picture>

Measured gene-selection leakage across two public GEO studies. Using test labels for 100 genes raised mean accuracy from `50.0%` to `87.5%` in `GSE107011`, while staying `50.0%` in `GSE60424` (and jumping `+31.25 pp` at `10` genes).

[**Open live report →**](https://hiddenlif.github.io/RNASeqAnalysis/) · [PAPER.md](https://github.com/hiddenlif/RNASeqAnalysis/blob/main/PAPER.md)

</td>
<td width="50%" valign="top">

### [Lab Data Reconciliation](https://github.com/hiddenlif/LabDataReconciliation)
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lab-data-dark.svg">
  <img src="assets/lab-data-light.svg" alt="Lab Data Reconciliation summary chart" width="100%">
</picture>

Audit-traced Python CLI for conflicting lab exports plus a `1,000,000`-row tie-breaking study. Tolerating malformed historical amounts recovered `2,963` backlog releases per `10,000` with `0` errors; ID tie-breaking added `2,269` errors under frequent disputes.

[**Open live report →**](https://hiddenlif.github.io/LabDataReconciliation/) · [PAPER.md](https://github.com/hiddenlif/LabDataReconciliation/blob/main/PAPER.md)

</td>
</tr>
</table>

---

<details>
<summary><b>RL environment study</b> · How does an agent choose its next diagnostic test?</summary>

<a id="rl-environment-study"></a>

I built a simulated debugging environment where an agent gets three tests to identify a hidden fault or decide the program works, seeing each test result as it goes. Only the final diagnosis earns a reward.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/debugging-study-dark.svg">
  <img src="assets/debugging-study-light.svg" alt="Correct diagnoses ranged from 79.8% to 81.2% across three learned policies. The best fixed test set scored 56.4%. An adaptive decision tree scored 81.2%." width="100%">
</picture>

The strongest learned policy matched the adaptive decision tree at `81.2%` to one decimal place across `12,288` held-out episodes (`460,800` training episodes per seed on one CPU thread).

</details>

<details id="more-projects">
<summary><b>More projects</b> · Cell therapy notebooks, coding-agent repair, and 9 scientific agent tasks</summary>

### Cell therapy, cytometry, and coding-agent tasks

- [Lab Data Recovery](https://github.com/hiddenlif/LabDataRecovery): verification-first coding-agent task asking an agent to repair a Python/SQLite application while preserving immutable history.
- [Biology Problems](https://github.com/hiddenlif/BiologyProblems): six worked notebooks on synthetic cell therapy data, including counting uncertainty and donor split leakage.
- [Cytometry Gating](https://github.com/hiddenlif/CytometryGating): checks how gates transfer between openCyto and FlowKit on public FCS data.
- [iPSC Bioreactor](https://github.com/hiddenlif/VirtualLabIPSCBioreactor): local app for investigating sensor faults in a simulated stem cell culture.

### Scientific tasks for agents

Public repositories include the assignments and starter code; reference solutions, held-out cases, and graders remain private.

| Area | Tasks |
| :--- | :--- |
| Measurement | [Flow cytometry](https://github.com/hiddenlif/VirtualLabFlowCytometry) · [Vector copy number](https://github.com/hiddenlif/VirtualLabVectorCopyNumber) · [Potency assay qualification](https://github.com/hiddenlif/PotencyAssayQualification) |
| Experiment design | [Single-cell studies](https://github.com/hiddenlif/VirtualLabSingleCellDesign) · [Thermodynamic design](https://github.com/hiddenlif/VirtualLabThermodynamicDesign) · [Voltage clamp](https://github.com/hiddenlif/VirtualLabClampProtocol) |
| Analysis and control | [Binding kinetics](https://github.com/hiddenlif/ITCBindingKinetics) · [Photochemical control](https://github.com/hiddenlif/VirtualLabPhotochemicalControl) |

</details>

---

<sub>Header spatial map drawn from region 49A of the [Schurch et al. dataset](https://doi.org/10.17632/mpjzbtfgfr.1) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).</sub>
