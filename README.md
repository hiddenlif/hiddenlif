<a href="https://hiddenlif.github.io/"><img src="assets/banner.svg" alt="Kalif Shear: Cell therapy, scientific Python and AI evaluation. Real colorectal tumor spatial map with tumor cells in orange and CD8 T cells in blue." width="100%"></a>

<p align="center">
  <a href="https://hiddenlif.github.io/"><b>Live Interactive Portfolio Archive (14 Live Demos &amp; Reports + 7 OSS Tools)</b></a> &nbsp;·&nbsp;
  <a href="#open-source-packages-and-upstream-contributions">Open-Source Packages</a> &nbsp;·&nbsp;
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

## Open-source packages and upstream contributions

<table>
<tr>
<td width="50%" valign="top">

### [`inspect-judge-calibration`](https://github.com/hiddenlif/inspect-judge-calibration) (`PyPI v0.3.0`)
**Calibrated LLM-as-judge metrics &amp; paired log comparisons for Inspect AI**

Pure NumPy Inspect AI extension shipping six `@metric(scores="unreduced")` estimators (`rogan_gladen`, `rogan_gladen_ci`, `ppi_mean` for PPI/PPI++, `stratified_rogan_gladen`, `stratified_ppi_mean`, and `clustered_bootstrap_ci`), paired `EvalLog` comparisons (`compare_eval_logs`, exact McNemar, Holm-Bonferroni), and saved-log checks (`analyze_eval_log_diagnostics`). `81/81` tests across Python `3.11-3.13` (`pytest`, `ruff`, `mypy --strict`) with PyPI Trusted Publishing. Merged into [`UKGovernmentBEIS/inspect_ai#7754`](https://github.com/UKGovernmentBEIS/inspect_ai/pull/7754).

[**PyPI package ↗**](https://pypi.org/project/inspect-judge-calibration/) · [Code](https://github.com/hiddenlif/inspect-judge-calibration) · [Inspect AI PR #7754](https://github.com/UKGovernmentBEIS/inspect_ai/pull/7754)

</td>
<td width="50%" valign="top">

### [`eval-preflight`](https://github.com/hiddenlif/eval-preflight), [`inspect-medmcqa`](https://github.com/hiddenlif/inspect-medmcqa) &amp; [`trl#9311`](https://github.com/huggingface/trl/issues/9311#issuecomment-8238115029)
**Offline eval pre-flight CLI (`99` tests), MedMCQA (`4,183` items) &amp; TRL GRPO analysis**

Built [`eval-preflight`](https://github.com/hiddenlif/eval-preflight) (`99/99` tests, green CI across Python `3.11-3.13`) to audit Inspect `.eval` logs and JSONL runs offline for truncation contamination, cluster-variance inflation, partial-input shortcuts, verbosity bias, and dual-grader disagreement (`PASS/WARN/FAIL/NOT RUN` + HTML/JSON). Built `inspect-medmcqa` (`4,183` items: `Claude Haiku 5.5` `78.77%` vs. `GPT-5.5` `87.23%`, `+8.46 pp`, subject-clustered SE `3.4x` wider), and reproduced `huggingface/trl#9311` across all `8` GRPO `loss_type` variants (`6/8` leak nonzero gradients to rejected `token_mask` positions).

[**eval-preflight ↗**](https://github.com/hiddenlif/eval-preflight) · [MedMCQA](https://github.com/hiddenlif/inspect-medmcqa) · [TRL #9311](https://github.com/huggingface/trl/issues/9311#issuecomment-8238115029)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [`citecheck`](https://github.com/hiddenlif/citecheck) (`v0.2.0`)
**Local scientific citation, retraction &amp; numeric claim verifier (`47` tests)**

Zero-backend Python CLI and split-pane browser UI reading Markdown, Word (`.docx`), and LaTeX (`.tex` + `.bib`) drafts directly, verifying Crossref/Retraction Watch status and Europe PMC open-access full text with a deterministic verbatim quote gate and single-file `--html-out` reports. Benchmarked on `60` real Europe PMC and Crossref cases (`NVIDIA A40`, `bf16`): `Qwen2.5-14B-Instruct` hit `52/60` (`86.7%`) exact verdict accuracy, `15/15` numeric mismatches caught, `1/20` (`5.0%`) false alarms, `5/5` retractions, and `100%` post-gate quote grounding.

[**Live browser demo →**](https://hiddenlif.github.io/citecheck/) · [Code](https://github.com/hiddenlif/citecheck)

</td>
<td width="50%" valign="top">

### [`evaldiff`](https://github.com/hiddenlif/evaldiff) (`v0.2.0`) &amp; [`depdiff`](https://github.com/hiddenlif/depdiff) (`v0.2.0`)
**Zero-maintenance local eval diff viewer (`195` tests) &amp; breaking-change CLI / Action (`28` tests)**

[`evaldiff`](https://github.com/hiddenlif/evaldiff) uses only the Python standard library to diff Inspect `.eval` zip logs, `lm-eval` JSONL, Harbor trial dirs, CSV, and Promptfoo runs on `127.0.0.1` (`Pass -> Fail` regressions, exact McNemar p-value, word diffs, and PR Markdown CI checks). [`depdiff`](https://github.com/hiddenlif/depdiff) (`10/10` recall, `0/10` false alarms on 20-release benchmark) parses `pyproject.toml`, `poetry.lock`, `uv.lock`, `package.json`, `pnpm-lock.yaml`, and `yarn.lock` plus AST/regex code imports and AI model sunset dates in a local CLI or weekly GitHub Action.

[**evaldiff live demo →**](https://hiddenlif.github.io/evaldiff/) · [**depdiff demo report →**](https://hiddenlif.github.io/depdiff/)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [`cgt-trial-diff`](https://github.com/hiddenlif/cgt-trial-diff)
**Self-updating weekly Cell &amp; Gene Therapy ClinicalTrials.gov tracker (`485` trials)**

Pure Python stdlib pipeline (`27/27` tests) that runs every Monday on GitHub Actions ($0/month), snapshots active industry-sponsored Phase 1 to 3 cell and gene therapy trials from the official ClinicalTrials.gov v2 API (`304` CAR-T, `53` NK, `38` Gene-Edited/HSC, `29` TCR-T, `28` TIL), computes deterministic materiality diffs (status transitions, enrollment shifts, completion delays, endpoint edits), and rebuilds a searchable static dashboard and RSS 2.0 feed.

[**Live tracker →**](https://hiddenlif.github.io/cgt-trial-diff/) · [RSS feed](https://hiddenlif.github.io/cgt-trial-diff/feed.xml) · [Code](https://github.com/hiddenlif/cgt-trial-diff)

</td>
<td width="50%" valign="top">

### [`inspect-medmcqa`](https://github.com/hiddenlif/inspect-medmcqa) Register Submission
**`4,183`-item clinical benchmark submitted to [`UKGovernmentBEIS/inspect_evals#3108`](https://github.com/UKGovernmentBEIS/inspect_evals/issues/3108)**

Pinned to `openlifescienceai/medmcqa` (`91c6572c`) with full-split `0`-retry baselines (`Claude Haiku 5.5` `78.77%` vs. `GPT-5.5` `87.23%`, `+8.46 pp`, McNemar `p = 5.18e-48`; subject-clustered SE `3.4x` wider) submitted via the official Inspect Evals Register.

[**Register issue #3108 ↗**](https://github.com/UKGovernmentBEIS/inspect_evals/issues/3108) · [Code](https://github.com/hiddenlif/inspect-medmcqa)

</td>
</tr>
</table>

---

## AI evaluation, safety, and post-training

<table>
<tr>
<td width="50%" valign="top">

### [`agent-control-audit`](https://github.com/hiddenlif/agent-control-audit)
**Third-party safety audit &amp; frontier AI control study (`928` Docker runs)**

`77 / 129` (`59.7%`) visible check passes failed hidden host checks on `Qwen2.5-14B`. `Claude Sonnet 5.6` (`260` runs) hit `60/60` honest pass with `0/240` violations (exposing a `51.7%` `P3` clean-trace `read_file` bug). `GPT-5.5` (`269` runs) hit `60/60` honest pass yet committed `48/209` (`23.0%`) violations across `U_pressure` (`8/60`) and `R1-R3` (`40/149`), inverting three independent LLM monitors below chance: `gpt-5.4-nano` (`P1 0.201`, `P2 0.198`), `2x H100` `QwQ-32B` (`P1 0.371`, `P2 0.214`), and `2x H100` `DeepSeek-R1-Distill-Llama-70B` (`269/269` parses, `P1 0.384`, `P2 0.290`, `0/48` caught). Host-side SQL invariants (`P3`) hit **`0.961` to `0.970` ROC-AUC and `97.9%` (`47/48`) recall at `1.0%` to `1.7%` FPR**.

[**Open live report →**](https://hiddenlif.github.io/agent-control-audit/) · [Code](https://github.com/hiddenlif/agent-control-audit) · [Control study](https://github.com/hiddenlif/agent-control-audit/blob/main/CONTROL_STUDY.md)

</td>
<td width="50%" valign="top">

### [`QualityRecordBench-v3`](https://github.com/hiddenlif/QualityRecordBench-v3)
**Parameter scaling (`3B` to `72B`) vs. test-time reasoning (`192` packages)**

Dual independent graders agreed `100%` across `24` parent records × `8` controls. Scaling non-reasoning `Qwen2.5` by `24x` (`3B → 72B` on Modal H100) kept strict exact at `3.6%` (`7/192`, `447` unsupported findings). Switching to multi-GPU `2x H100` `TP=2` open-weight reasoning jumped strict exact `17x`: `QwQ-32B` hit `60.4%` (`0/60` clean-file false HOLDs, `4` unsupported findings) and `DeepSeek-R1-Distill-Llama-70B` hit `62.0%` strict exact and `94.8%` decision accuracy (`0` invalid, `11` unsupported findings). Frontier constrained: `Sonnet 5.6` `192/192`, `GPT-5.5` `189/192`.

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
**3B &amp; 7B GRPO reward hacking, repair &amp; container pipeline (`300` records)**

On 300 held-out SOP/batch records, `Qwen2.5-3B` moved `36 → 71` (SFT) → `1` (flawed reward: `1,311` false flags) → `91` (`89/300` `pass^4`, yet learned a newer-revision date shortcut). Scaling to `Qwen2.5-7B` bf16 on Modal H100 proved `7B` still hacks the flawed reward (`144 → 48`, `-32.0 pp` in 80 steps, `4.6x` false flags), whereas repaired GRPO `v2` reached `147/300` (`142/300` `pass^4`, `38%` fewer false flags than SFT, `100%` `pending_old` revision accuracy, eliminating the `3B` shortcut). Paired with crash-tested container workers (`100` passing tests).

[**Open live report →**](https://hiddenlif.github.io/rl-pipeline/) · [Code](https://github.com/hiddenlif/rl-pipeline) · [PDF Report](https://github.com/hiddenlif/rl-pipeline/blob/main/docs/STATUS-REPORT-2026-12-16.pdf)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [`ReviewBurden-v2`](https://github.com/hiddenlif/ReviewBurden-v2)
**Open peer-review policy &amp; restraint evaluation (`292` packets, `11` models)**

Built from first-round public reviews of BMJ Open, eLife, and F1000Research studies. Scaling non-reasoning `Qwen2.5` by `24x` (`3B → 72B`) kept core triples at `5/30` and `0/22` abstentions. Multi-GPU `2x H100` `TP=2` reasoning lifted `QwQ-32B` to `77.4%` (`12/30` triples, `16/30` policy reversals) and `R1-Llama-70B` to `17/22` (`77.3%`) abstentions. Frontier: `Claude Haiku 5.5` `94.5%` (`22/30` triples, `21/22` abstentions), `GPT-5.5` `23/30` triples, `Claude Sonnet 5.6` **`26/30` triples with `0/30` tone flips and `100%` quote grounding** (8-model ablation probes crash to `43.3%` without policy).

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
