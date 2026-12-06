# Begin at the End: Decision Data Value Stream Map (DDVSM)

Replication materials for:

> Dickenson, K. S. (2026). *Begin at the End: Mapping Data Requirements for Business Decisions.* Manuscript submitted for publication.

The Decision Data Value Stream Map applies value stream mapping to the data initiative itself. An outcome layer links decisions to enterprise goals and their KPIs, and a decision, question, variable, and data-source cascade sits under each process step. It produces an a priori data specification for a supervised learning task, audits a candidate dataset for coverage gaps and inputs unavailable at prediction time, applies prediction-time validity and intervention-usefulness tests, and serves as a pre-modeling readiness gate. This repository reproduces the two public-data demonstrations reported in the paper.

## Contents

| Path | Purpose |
|---|---|
| `src/case_a_ecommerce.py` | Case A (e-commerce shipping): confirmation models, robustness check without post-delivery fields, threshold analysis, segment AUC by discount and Figure 3 panel A inputs. Uses all 10,999 records (v1.3); `--max-id 8999` reproduces v1.0 to v1.2 (`results/case_a_id_le_8999`) |
| `src/case_b_dataco.py` | Case B (DataCo): population rule, feature sets restricted to variables on the map, ablation, importance, intervention-usefulness test (Table 4) |
| `src/case_b_robustness.py` | Bootstrap 95% intervals for the nested feature sets and the First Class sensitivity check (Table 4) |
| `src/case_b_visibility.py` | Automated feature selection baseline (Table 5), temporal-window leakage and order-status proxy tests (Table 4) |
| `src/register_counts.py` | Computes coverage measures from `maps/variable_register.csv` |
| `src/make_figures.py` | Builds Figure 3 (what the confirmation models showed) from saved results |
| `maps/` | HTML sources for the map figures (Figures 1 and 2), the variable register with record steps and classes, and a renderer |
| `docs/method_comparison_evidence.md` | Source evidence, with page references, for the method comparison (Tables 1 and 5), including value stream mapping 4.0 and the Machine Learning Canvas |
| `notebooks/case_a_ann_walkthrough.ipynb` | Step-by-step notebook for the Case A neural network |
| `results/` | Outputs produced for the manuscript |
| `figures/` | Submission figures (vector PDF and high-resolution PNG) |
| `data/` | Download instructions; data are not redistributed |

## Reproducing the results

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Place the two datasets in data/ (see data/README.md), then:
python src/case_a_ecommerce.py --data data/Train.csv --out results/case_a
python src/case_b_dataco.py   --data data/DataCoSupplyChainDataset.csv --out results/case_b
python src/case_b_robustness.py --data data/DataCoSupplyChainDataset.csv --out results/case_b
python src/case_b_visibility.py --data data/DataCoSupplyChainDataset.csv --out results/case_b
python src/register_counts.py
python src/make_figures.py    --case-a results/case_a --case-b results/case_b --out figures
```

Case B trains neural networks on about 140,000 rows and takes several minutes; add `--skip-ann` for a faster run of the gradient boosted models only. Random seeds are fixed at 42. Results in the manuscript were produced with Python 3.13, pandas 3.0, NumPy 2.5, scikit-learn 1.9, and matplotlib 3.11; small numerical differences can occur with other library versions.

To re-render the map figures (optional), install Node.js and Playwright, then run `node maps/render_maps.js`.

## Key design choices

- **Case A** excludes `Gender` (no operational meaning). The main results retain the dataset as supplied; a robustness run removes `Customer_rating` and `Customer_care_calls`, which the map flags as unavailable at prediction time. The dataset has no timestamps, so their timing is assigned from the process map, which places them during or after delivery.
- **Record and usable steps.** Each variable's record step is the process step at which its value is created, taken from its source rather than from the map column where it is used. Its usable step is the step at which the value becomes usable to the planner or model. The public datasets carry no refresh or integration timing, so the register sets usable step equal to record step, an assumption that may overstate availability in a live operation. Master data and historical aggregates are available from Step 1. Prediction points are before carrier tender for Case A and order release for Case B.
- **Unavailable and post-outcome.** Inputs unavailable at prediction time are excluded from the predictor counts. Post-outcome fields, recorded after the outcome itself, are the narrower subset. Case B has four, and Case A's two flagged fields are classed as unavailable at prediction time rather than post-outcome.
- **Case B** removes canceled and suspected-fraud lines (no delivery outcome), uses a chronological split (train before 2017-04-22, test after), restricts feature sets to variables on the map, and derives workload variables from prior orders only. The naive feature set deliberately includes post-outcome fields to show the leakage the map detects. Every First Class line is late; a sensitivity run excludes First Class.

## Version history

- **v1.3** (scrub and full Case A data): Case A now uses all 10,999 records of the cited Kaggle file (earlier versions used IDs 1 to 8,999; those outputs are kept in `results/case_a_id_le_8999` and reproduce exactly with `--max-id 8999`); segment AUC by discount added; `register_counts.py` documents the coverage and unavailable-set definitions and reports specified variables usable only after the prediction point; method-comparison evidence updated with the primary Meudt et al. (2017) text, Value Stream 4.0 (Metternich, Meudt and Hartmann, 2025) chapters 4 and 5, the Machine Learning Canvas and GQM+Strategies (Basili et al., 2007), and Rokoss et al. intervention lead time (C6) revised from Yes to Partial; Table 1 evidence adds an enterprise-goal capability and a column crosswalk; Figures 1 and 2 gain an illustrative outcome layer (customer satisfaction, cost and cash linked to OTIF, cost per mile and trailer utilization, and days on hand); Figure 3 regenerated; JIM-era figures removed and the Case B map renamed to Figure 2; docstrings aligned with the manuscript. Case B results unchanged (rerun reproduces every file exactly).
- **v1.2** (terminology, no reanalysis): Case A's two flagged fields relabeled as unavailable at prediction time; `usable_step` column added to the variable register, set equal to record step; `register_counts.py` reports inputs unavailable at prediction time separately from post-outcome fields; Figure 1 legend and tally updated; article title updated. All numerical results are unchanged from v1.1.
- **v1.1** (revision): feature sets restricted to the map; variable register with record steps; record-step and timing badges on the maps; bootstrap intervals; First Class sensitivity; feature-selection, temporal-window and order-status tests; method-comparison evidence.
- **v1.0**: initial release.

## License and citation

Code is released under the MIT License (see `LICENSE`). Please cite the article and this repository (see `CITATION.cff`). The datasets remain subject to their original licenses.
