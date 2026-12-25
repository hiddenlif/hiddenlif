<img src="assets/banner.svg" alt="Kalif Shear. Cell therapy, scientific Python and AI evaluation. Beside the name, a map of real cells from a colorectal tumor." width="100%">

I build tools that help scientists work with reliable data and defensible results. My background spans CAR-T and iPSC-derived cell therapies, flow cytometry, analytical development, QC/QA and scientific workflow automation. I also create and review scientific and software tasks for AI evaluation.

My work connects experimental judgment with reproducible analysis: define the question, preserve the evidence, test plausible alternatives and explain what the result supports.

## Selected results

Each card opens its project.

<p align="center">
  <a href="https://github.com/hiddenlif/GeneExpressionModels"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gene-expression-dark.svg"><img src="assets/gene-expression-light.svg" alt="Gene Expression Models: similar AUROC, but one model called no tumor ER-positive" width="410"></picture></a>
  <a href="https://github.com/hiddenlif/RNASeqAnalysis"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/rna-seq-dark.svg"><img src="assets/rna-seq-light.svg" alt="RNA-seq Analysis: choosing genes too early gave 57% accuracy on random labels" width="410"></picture></a>
  <a href="https://github.com/hiddenlif/QualityRecordBench"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/quality-records-dark.svg"><img src="assets/quality-records-light.svg" alt="Quality Record Bench: one fixed answer got 9 of 12 decisions right and 0 of 12 cases fully right" width="410"></picture></a>
  <a href="https://github.com/hiddenlif/LabDataReconciliation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/lab-data-dark.svg"><img src="assets/lab-data-light.svg" alt="Lab Data Reconciliation: 18 conflicting rows held 4 defensible results" width="410"></picture></a>
  <a href="https://github.com/hiddenlif/VirtualLabIPSCBioreactor"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/ipsc-bioreactor-dark.svg"><img src="assets/ipsc-bioreactor-light.svg" alt="Virtual Lab iPSC bioreactor: evidence-checking rules cut adverse exposure from 22 hours to 2.5" width="410"></picture></a>
  <a href="https://github.com/hiddenlif/VirtualLabSpatialTumor"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/spatial-tumor-dark.svg"><img src="assets/spatial-tumor-light.svg" alt="Virtual Lab spatial tumor atlas: rebuilding a hidden protein signal moved the answer from 71% to 92%" width="410"></picture></a>
</p>

## Benchmarks and reinforcement learning

I contribute tasks to a public command-line benchmark and peer-review reference solutions. My independent [Lab Data Recovery task](https://github.com/hiddenlif/LabDataRecovery) gives a public example of the kind of engineering work I evaluate. It asks an agent to repair a Python/SQLite application while preserving earlier results and the records that support them.

[Quality Record Bench](https://github.com/hiddenlif/QualityRecordBench/blob/main/REPORT.md) tests whether a correct decision comes with the right evidence. One fixed response got 9 of 12 decisions right and zero cases fully correct. In a separate pilot, all three models scored 12/12. Those scores cannot distinguish the models. One client also had read access to the key, although the recorded events show no file reads.

[ReviewBurden](https://github.com/hiddenlif/ReviewBurden) asks whether model readers can distinguish a valid criticism from a required revision. On one fictional paper, a reader got 16 of 17 decisions right by answering “no” every time. It missed the only required revision.

### RL environment study

Can an agent learn which test to run next when it gets feedback only on its final diagnosis? I built a synthetic debugging environment where a policy chooses three tests before it has to identify the hidden fault or decide that the program works correctly.

I trained a PyTorch policy with two 64-unit hidden layers and a learned value baseline. Each of three seeds ran for 600 Adam updates of 256 episodes on one CPU thread, for 460,800 training episodes in total. All three policies were evaluated on the same 12,288 held-out episodes.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/debugging-study-dark.svg"><img src="assets/debugging-study-light.svg" alt="Correct diagnoses: best fixed set of three tests 56.4%, learned policies 79.8% to 81.2%, adaptive decision tree 81.2%" width="100%"></picture>

| Diagnostic strategy | Correct diagnoses |
|---|---:|
| Best fixed set of three tests | 56.4% |
| Learned policies, across three seeds | 79.8% to 81.2% |
| Adaptive decision tree | 81.2% |

The chart summarizes the three runs. Per-seed scores and run logs are unpublished.

The learned policies improved on a fixed test set. The strongest matched the adaptive tree to one decimal place. Each seed consistently missed a different fault, a failure pattern that the aggregate score obscured.

## Project details

<details>
<summary><b>What each featured project demonstrates, with its status and data</b></summary>

| Featured project | What it demonstrates | Status and data |
|---|---|---|
| [Gene Expression Models](https://github.com/hiddenlif/GeneExpressionModels) | Freeze ER-status prediction pipelines in one study, then evaluate discrimination, probabilities and decisions in another. | Completed retrospective analysis; two public cohorts. |
| [RNA-seq Analysis](https://github.com/hiddenlif/RNASeqAnalysis) | Hold out donors, respect the unit of inference and demonstrate feature-selection leakage with a negative control. | Completed secondary analysis; public bulk RNA-seq data. |
| [Cytometry Gating](https://github.com/hiddenlif/CytometryGating) | Preserve public FCS provenance, inspect event plots and check gate transfer between openCyto and FlowKit. | Development project with executed engineering checks; biological gating performance unvalidated. |
| [Lab Data Reconciliation](https://github.com/hiddenlif/LabDataReconciliation) | Resolve revisions, duplicates, units and conflicting metadata with a traceable policy and an independent differential implementation. | Completed analysis and reusable CLI; synthetic exports. |
| [Potency Assay Qualification](https://github.com/hiddenlif/PotencyAssayQualification) | An AI coding task covering curve acceptance, relative potency, accuracy, precision and a study verdict. | Public task starter and three synthetic practice studies; reference and verifier private. |
| [Virtual Lab: flow cytometry](https://github.com/hiddenlif/VirtualLabFlowCytometry) | An AI task combining acquisition choices, controls, spillover unmixing, gates and rare-population uncertainty. | Interactive synthetic simulator; local reference and starter checks. |

</details>

## Virtual labs

Each virtual lab is a runnable simulator: choose a measurement, control or intervention, receive newly simulated evidence, and decide what it supports. Observations are synthetic unless a lab cites public source data.

### Interactive research labs

| Lab | What you do | Data and status |
|---|---|---|
| [Virtual Lab: iPSC bioreactor](https://github.com/hiddenlif/VirtualLabIPSCBioreactor) | Run an iPSC expansion-and-banking campaign in a local web app: request measurements, adjust perfusion, investigate instrument faults and make a simulated QC recommendation. | Synthetic, documented process model; not calibrated to experimental campaigns. Executed comparator study and tests included. |
| [Virtual Lab: spatial tumor atlas](https://github.com/hiddenlif/VirtualLabSpatialTumor) | Explore a measured 2D colorectal cancer atlas: quantify CD8-to-tumor proximity, reconstruct a masked protein channel and run conditional movement scenarios. | Public CODEX data (CC BY 4.0); movement is simulated and makes no clinical predictions. Executed investigation and tests included. |

### AI evaluation labs

These repositories publish the task statement, simulator, practice material and starter. Reference solutions, held-out cases and verifiers remain private.

| Lab | Required work | Lab type |
|---|---|---|
| [Virtual Lab: flow cytometry](https://github.com/hiddenlif/VirtualLabFlowCytometry) | Allocate controls and events, unmix signals, define gates and estimate rare-cell frequencies with intervals. | Interactive synthetic lab. |
| [Virtual Lab: vector copy number](https://github.com/hiddenlif/VirtualLabVectorCopyNumber) | Allocate digital PCR wells, DNA, controls and culture time across synthetic lots with inhibition and carryover. | Interactive synthetic lab. |
| [Virtual Lab: single-cell study design](https://github.com/hiddenlif/VirtualLabSingleCellDesign) | Budget donors, batches, cells and reads, then perform donor-aware treatment-effect analysis. | Interactive, simplified 40-gene count simulator. |
| [Virtual Lab: thermodynamic design](https://github.com/hiddenlif/VirtualLabThermodynamicDesign) | Choose calorimetry measurements and certify protein-lot responses while consuming stock. | Interactive synthetic lab. |
| [Virtual Lab: photochemical control](https://github.com/hiddenlif/VirtualLabPhotochemicalControl) | Interpret diagnostic readings and control a photoredox reactor under shared resource limits. | Interactive synthetic lab. |
| [Virtual Lab: clamp protocol](https://github.com/hiddenlif/VirtualLabClampProtocol) | Optimize an ordered voltage-clamp protocol across four disclosed synthetic ion-channel variants. | Prospective computational design. |

The evaluation-lab READMEs document local grader checks with a reference solution and an unchanged starter. Those checks establish bounded execution evidence. Measuring AI performance requires actual solver runs and a defined evaluation protocol. Simulation results also require separate empirical work before they support laboratory or clinical claims.

## Scientific AI evaluation tasks

These repositories publish the task statement, practice material and starter. Reference solutions, held-out cases and verifiers remain private. An unfinished starter is the intended input to an evaluation; it is labelled separately from a completed analysis.

| Task | Required work | Task type |
|---|---|---|
| [Reporter-Gene Potency Assay Qualification](https://github.com/hiddenlif/PotencyAssayQualification) | Qualify a potency assay using synthetic plate, dilution and liquid-handler records. Practice QA sign-offs are fictional scenario records. | Scientific coding task. |
| [Laboratory Data Recovery](https://github.com/hiddenlif/LabDataRecovery) | Repair a Python/SQLite application while preserving corrected evidence, queued analyses, historical reports and migration recovery. | Scientific software repair task; synthetic fixtures. |
| [ITC Binding Kinetics](https://github.com/hiddenlif/ITCBindingKinetics) | Infer binding and kinetic parameters from supplied synthetic calorimetry exports. | Fixed-data scientific analysis task. |

## Additional executed analysis cases

[Biology Problems](https://github.com/hiddenlif/BiologyProblems) contains six synthetic cell-therapy cases covering receptor binding, counting-bead uncertainty, rare-cell detection, absolute counts, technical replication and donor leakage. Executable notebooks, independent calculations, boundary checks and retained findings make the reasoning inspectable.

## How I approach quality

- Preserve source identity, units, sample relationships and analysis provenance.
- Keep preprocessing and model selection inside the appropriate validation boundary.
- Test malformed inputs, edge cases and biological constraints.
- Check important calculations against an independent formulation.
- Document uncertainty and distinguish computational checks from biological or clinical validation.

The repositories use public research data or explicitly synthetic examples. Each README describes reproducibility, attribution, execution status and limitations.

<sub>Banner: cell positions and types from [Schürch et al.](https://doi.org/10.17632/mpjzbtfgfr.1), used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and redrawn as a map of region 49A. `scripts/make_assets.py` draws the banner and cards from the projects' published result files. The debugging chart uses the results table on this page.</sub>
