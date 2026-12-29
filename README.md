# Continuous variables outperform reproducible explainable K-Means profiles in predicting diabetes progression

Code and outputs for the manuscript *Continuous variables outperform reproducible explainable K-Means profiles in predicting diabetes progression* by **Tessy Badriyah** and **Rosiyah Faradisa**
(Politeknik Elektronika Negeri Surabaya).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)

## Contents

| Path | Description |
|------|-------------|
| `S2_v2_kmeans_diabetes.ipynb` | Executable notebook; reproduces every table and figure (sections 0–11) |
| `outputs_v2_S2/` | Tables (CSV) and figures (PNG, 300 dpi) produced by the notebook |
| `requirements.txt` | Python packages |
| `section11_paired_comparison.py` | Section 11 of the notebook as a stand-alone cell (run after section 5) |
| `docs/TRIPOD-AI_checklist.md` (.pdf) | Supplementary Table S8: completed TRIPOD+AI checklist for the manuscript |

Mapping to the manuscript (Jurnal RESTI version):

| Manuscript | File in `outputs_v2_S2/` |
|---|---|
| Table 1 (TRIPOD+AI design choices) | text only |
| Table 2 (cluster profiles) | `table2_cluster_profiles.csv` |
| Table 3 (clinical utility, paired comparison) | `table3_clinical_utility.csv`, `table3b_paired_comparison.csv` |
| Table 4 (NHANES profiles) | `tableS4_nhanes_external.csv` |
| Figure 1 (research framework) | diagram, not produced by the notebook |
| Figure 2 (choice of K) | `fig1_choosing_k.png`, `table1_choosing_k.csv` |
| Figure 3 (cross-validated R²) | `fig2_clinical_utility.png` |
| Figure 4 (counterfactual paths) | `fig4_counterfactual.png` |
| Figure 5 (SMD, Efron vs NHANES) | `figS2_nhanes_smd_comparison.png`, `tableS4c_smd_efron_vs_nhanes.csv` |
| Supplementary material | `tableS1_split_half_replication.csv`, `tableS2_surrogate_fidelity.csv`, `tableS3_counterfactuals.csv`, `tableS4b_nhanes_weighted_means.csv`, `tableS5_full_model.csv`, `tableS6_performance_by_sex.csv`, `tableS7_casemix_efron_nhanes.csv`, `fig3_fs8_profile.png`; Supplementary Table S8 = `docs/TRIPOD-AI_checklist.md` |

## Reporting

The study is reported following TRIPOD+AI (Collins et al., BMJ 2024;385:e078378); the completed checklist is in `docs/`.

## Data

No data are redistributed in this repository.

* **Efron et al. diabetes data** (n = 442) are loaded with `sklearn.datasets.load_diabetes`;
  original source: https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html
* **NHANES 2017–2018** (files DEMO_J, BMX_J, BPX_J, DIQ_J, GHB_J, HDL_J, TCHOL_J) are downloaded
  from the CDC website (https://wwwn.cdc.gov/nchs/nhanes/) when section 9 runs; this needs internet access.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook S2_v2_kmeans_diabetes.ipynb   # then Kernel > Restart & Run All
```

Results were produced with Python 3.13, numpy 2.5, pandas 3.0, scipy 1.18 and scikit-learn 1.9
(random seed 42).

## Citation

Please cite the article and this archived software (see `CITATION.cff` or the Zenodo record).

## License

Code: MIT License (see `LICENSE`).
