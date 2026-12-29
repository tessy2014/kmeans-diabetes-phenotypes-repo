# TRIPOD+AI checklist

Manuscript: *Continuous variables outperform reproducible explainable K-Means profiles in predicting diabetes progression*. Checklist: Collins GS, et al. TRIPOD+AI statement. *BMJ* 2024;385:e078378. D = development, E = evaluation. Item descriptions are abbreviated; see the original statement for the full wording.

Status codes:

- **Yes** = reported.
- **Partly** = reported, with the gaps explained.
- **NR = Not reported.** The item is relevant to the study, but the information does not exist in the source data. Examples: the dates and setting of data collection for the Efron et al. dataset, the treatments received by the patients and the way the progression outcome was assessed, none of which are documented in the original publication. The manuscript states this openly (Section 2.1), so these gaps reflect the source data, not omissions by the authors.
- **NA = Not applicable.** The item does not apply to the study design. Examples: class imbalance (the outcome is continuous, not a class); model updating (the model was not updated); heterogeneity across clusters (the derivation data come from a single source; in TRIPOD+AI, "clusters" means hospitals or data centres, not K-Means clusters).

| Section | Item | Topic (abbreviated) | Where reported | Status |
|--------|---|------------|------------|-------------|
| Title | 1 | Study type, population, outcome | Title (population: diabetes; method: K-Means profiles vs continuous variables; outcome: progression) | Yes |
| Abstract | 2 | TRIPOD+AI for Abstracts | Abstract | Yes |
| Introduction | 3a | Healthcare context, rationale, existing models | 1. Introduction, paragraphs 1–2 | Yes |
|  | 3b | Target population, intended purpose and users | 1. Introduction, paragraph 3 | Yes |
|  | 3c | Known health inequalities | 1. Introduction, paragraph 3 | Yes |
|  | 4 | Objectives (development and/or evaluation) | 1. Introduction, paragraph 4 | Yes |
| Methods – data | 5a | Data sources and representativeness | 2.1; 2.5; Figure 1 | Yes |
|  | 5b | Dates of accrual and follow-up | 2.1 (Efron: not documented); 2.5 (NHANES 2017–2018) | Partly / NR |
|  | 6a | Setting, country, centres | 2.1 (Efron: not documented); 2.5 (NHANES, USA) | Partly / NR |
|  | 6b | Eligibility criteria | 2.1; 2.5 | Yes |
|  | 6c | Treatments received | 2.1 (not recorded in source) | NR |
|  | 7 | Data pre-processing and quality checks | 2.1; 2.5 | Yes |
| Methods – outcome | 8a | Outcome definition and time horizon | 2.1 (one-year progression) | Yes |
|  | 8b | Qualifications of outcome assessors | 2.1 (not documented) | NR |
|  | 8c | Blinding of outcome assessment | 2.1 (not documented) | NR |
| Methods – predictors | 9a | Choice of initial predictors | 2.1, paragraph 2 | Yes |
|  | 9b | Predictor definitions and timing | 2.1; 2.5 | Yes |
|  | 9c | Qualifications of predictor assessors | Objective measurements | NA |
| Methods – sample size | 10 | Sample size and its adequacy | 2.3, paragraph 3 | Yes |
| Methods – missing data | 11 | Handling of missing data | 2.1; 2.5 | Yes |
| Methods – analysis | 12a | Data use, partitioning, no leakage | 2.2; 2.3; Algorithm 1 (clinical utility test) | Yes |
|  | 12b | Predictor transformation and scaling | 2.1; 2.3 | Yes |
|  | 12c | Model type, building, tuning, internal validation | 2.2 (Equations 1–3); 2.3; Algorithms 1–2 | Yes |
|  | 12d | Heterogeneity across clusters (centres) | Single-source derivation data | NA |
|  | 12e | Performance measures and plots | 2.2; 2.3 (R², MAE, Equation 4) | Yes |
|  | 12f | Model updating | 2.5 (no updating or recalibration) | Yes |
|  | 12g | How predictions were calculated in evaluation | 2.5 (nearest Efron centroid, no refitting) | Yes |
| Class imbalance | 13 | Class imbalance methods | Continuous outcome; no resampling | NA |
| Fairness | 14 | Approaches to fairness | 2.3 | Yes |
| Model output | 15 | Model output, risk groups, thresholds | 2.2; 3.3 (two risk clusters; assignment rule) | Yes |
| Dev vs evaluation | 16 | Differences between development and evaluation data | 2.5; 3.4; Table S7 | Yes |
| Ethics | 17 | Ethics approval and consent | Declarations – Ethics | Yes |
| Open science | 18a | Funding | Declarations – Funding | Yes (no specific funding) |
|  | 18b | Conflicts of interest | Declarations – Competing interests | Yes (none declared) |
|  | 18c | Protocol | Declarations – Protocol and registration | Yes (no protocol) |
|  | 18d | Registration | Declarations – Protocol and registration | Yes (not registered) |
|  | 18e | Data availability | Data and code availability | Yes |
|  | 18f | Code availability | Data and code availability (GitHub; Zenodo, https://doi.org/10.5281/zenodo.25750675) | Yes |
| PPI | 19 | Patient and public involvement | Declarations | Yes (none) |
| Results – participants | 20a | Participant flow and outcome counts | 2.1 (Efron, no exclusions); 3.4 (NHANES 9,254 → 1,066 → 877) | Yes |
|  | 20b | Participant characteristics | Table 2; Table 4 | Yes |
|  | 20c | Comparison with development data | 3.4; Figure 5; Table S7 | Yes |
| Results – development | 21 | Numbers of participants in each analysis | Tables 2–4; 3.2; 3.4 | Yes |
|  | 22 | Full model for new predictions | 3.3 (assignment inequality); Table S5 | Yes |
| Results – performance | 23a | Performance with uncertainty, key subgroups | Table 3 (95% range over folds); 3.2 and Table S6 (by sex) | Yes |
|  | 23b | Heterogeneity in performance across clusters | Single-source data | NA |
|  | 24 | Results of model updating | No updating | NA |
| Discussion | 25 | Overall interpretation, including fairness | 3.1–3.4 | Yes |
|  | 26 | Limitations | 3.5 | Yes |
|  | 27a | Handling poor-quality or missing inputs | 3.5, paragraph 2 | Yes |
|  | 27b | User interaction and expertise needed | 3.3 (rule applicable without software) | Yes |
|  | 27c | Future research | 3.5, paragraph 2 | Yes |

Note on applicability: TRIPOD+AI targets prediction model studies. This study combines unsupervised phenotyping with prediction of a continuous outcome; the checklist was applied to the prediction analyses (Section 2.5), to the specification and external application of the clustering model, and to the open-science items.
