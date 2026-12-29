# Paired comparison of cluster labels and continuous predictors on the same folds (manuscript Table 3)
# Uses `res` from section 5: for each model, an array of shape (50, 2) with R² and MAE per fold.
# All models were evaluated on identical folds (RepeatedKFold, 10 x 5, random_state=SEED), so differences are paired.
pairs = [("FS-2", "Cluster label from FS-2", "BMI + MAP (continuous)"),
         ("FS-8", "Cluster label from FS-8", "8 clinical variables (continuous)")]
rows = []
for fs, lab_name, cont_name in pairs:
    r2_lab, r2_cont = res[lab_name][:, 0], res[cont_name][:, 0]
    mae_lab, mae_cont = res[lab_name][:, 1], res[cont_name][:, 1]
    d_r2 = r2_cont - r2_lab           # positive = continuous better
    d_mae = mae_lab - mae_cont        # positive = continuous better (lower error)
    rows.append({"Feature set": fs,
                 "R² cluster label": r2_lab.mean(), "R² continuous": r2_cont.mean(),
                 "ΔR² mean": d_r2.mean(), "ΔR² 2.5%": np.percentile(d_r2, 2.5), "ΔR² 97.5%": np.percentile(d_r2, 97.5),
                 "Folds continuous better, R² (%)": 100 * (d_r2 > 0).mean(),
                 "MAE cluster label": mae_lab.mean(), "MAE continuous": mae_cont.mean(),
                 "ΔMAE mean": d_mae.mean(),
                 "Folds continuous better, MAE (%)": 100 * (d_mae > 0).mean(),
                 "Information lost by label (%)": 100 * (1 - r2_lab.mean() / r2_cont.mean())})
tab3b = pd.DataFrame(rows)
print("Paired comparison over 50 folds (ΔR² = continuous − label; ΔMAE = label − continuous; positive favours continuous)\n")
print(tab3b.round(3).T.to_string(header=False))
tab3b.round(4).to_csv(os.path.join(OUT, "table3b_paired_comparison.csv"), index=False)
