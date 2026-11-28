import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import pandas as pd

raw = [
    ("TS-1150", 0, 1, 1, 1),
    ("TS-1150", 12, 2, 1, 5),
    ("TS-1150", 24, 10, 9, 7),
    ("TS-1150", 48, 17, 8, 12),
    ("TS-1150", 72, 9, 14, 12),

    ("TS-2300", 0, 1, 1, 1),
    ("TS-2300", 12, 8, 1, 2),
    ("TS-2300", 24, 11, 9, 11),
    ("TS-2300", 48, 18, 15, 15),
    ("TS-2300", 72, 13, 23, 13),

    ("TS-4600", 0, 1, 1, 1),
    ("TS-4600", 12, 2, 1, 3),
    ("TS-4600", 24, 7, 7, 11),
    ("TS-4600", 48, 14, 13, 7),
    ("TS-4600", 72, 17, 11, 4),

    ("Control", 0, 1, 1, 1),
    ("Control", 12, 14, 3, 5),
    ("Control", 24, 11, 20, 16),
    ("Control", 48, 30, 27, 22),
    ("Control", 72, 21, 25, 30),

    ("CC-1150", 0, 1, 1, 1),
    ("CC-1150", 12, 1, 1, 5),
    ("CC-1150", 24, 5, 12, 7),
    ("CC-1150", 48, 10, 11, 16),
    ("CC-1150", 72, 11, 10, 15),

    ("CC-2300", 0, 1, 1, 1),
    ("CC-2300", 12, 2, 3, 4),
    ("CC-2300", 24, 6, 6, 16),
    ("CC-2300", 48, 7, 17, 20),
    ("CC-2300", 72, 11, 14, 17),

    ("CC-4600", 0, 1, 1, 1),
    ("CC-4600", 12, 1, 3, 2),
    ("CC-4600", 24, 7, 4, 10),
    ("CC-4600", 48, 19, 5, 10),
    ("CC-4600", 72, 12, 12, 9),
]

df = pd.DataFrame(raw, columns=["Condition", "Time", "x1", "x2", "x3"])
df["Mean"] = df[["x1", "x2", "x3"]].mean(axis=1)
df["SD"] = df[["x1", "x2", "x3"]].std(axis=1, ddof=1)
df["Lower_err"] = np.minimum(df["SD"], df["Mean"] - 0.5).clip(lower=0)
df["Upper_err"] = df["SD"]

styles = [
    ("TS-1150", "#74C476", "o", "--"),
    ("TS-2300", "#31A354", "s", "-."),
    ("TS-4600", "#006D2C", "^", "-"),
    ("Control", "#00441B", "D", ":"),
    ("CC-1150", "#D99B66", "o", "--"),
    ("CC-2300", "#A65628", "s", "-."),
    ("CC-4600", "#5C2808", "^", "-"),
]

# Horizontal dodge offsets (in hours) around each time tick for non-zero time points
offsets = np.linspace(-1.5, 1.5, len(styles))

fig, ax = plt.subplots(figsize=(10.0, 6.2))

for (cond, color, marker, ls), dx in zip(styles, offsets):
    sub = df[df["Condition"] == cond].sort_values("Time").copy()
    x_pos = np.where(sub["Time"] == 0, 0.0, sub["Time"] + dx)
    ax.errorbar(
        x_pos,
        sub["Mean"],
        yerr=[sub["Lower_err"], sub["Upper_err"]],
        label=cond,
        color=color,
        marker=marker,
        linestyle=ls,
        linewidth=1.8,
        markersize=6.2,
        capsize=3,
        elinewidth=1.15,
        ecolor=color,
        alpha=0.92,
    )

ax.set_yscale("log", base=2)
ax.set_yticks([1, 2, 4, 8, 16, 32])
ax.get_yaxis().set_major_formatter(ticker.ScalarFormatter())
ax.set_ylim(0.8, 45)

# ax.set_title("Cell Number Over Time (Log2 Scale, Mean ± SD, Dodged)")
ax.set_xlabel("Time (h)")
ax.set_ylabel("Cell Number (log2 scale, Mean ± SD)")
ax.set_xticks([0, 12, 24, 48, 72])
ax.set_xlim(-2.5, 75.5)
ax.grid(True, which="major", linestyle="--", alpha=0.4)
ax.legend(title="Condition", loc="upper left", frameon=True, ncol=2)

plt.tight_layout()
plt.savefig("cell_number_log2_dodged.png", dpi=150)
print("Saved cell_number_log2_dodged.png")



##------
import numpy as np
import pandas as pd
from scipy import stats

raw = [
    ("TS-1150", 0, 1, 1, 1), ("TS-1150", 12, 2, 1, 5), ("TS-1150", 24, 10, 9, 7), ("TS-1150", 48, 17, 8, 12), ("TS-1150", 72, 9, 14, 12),
    ("TS-2300", 0, 1, 1, 1), ("TS-2300", 12, 8, 1, 2), ("TS-2300", 24, 11, 9, 11), ("TS-2300", 48, 18, 15, 15), ("TS-2300", 72, 13, 23, 13),
    ("TS-4600", 0, 1, 1, 1), ("TS-4600", 12, 2, 1, 3), ("TS-4600", 24, 7, 7, 11), ("TS-4600", 48, 14, 13, 7), ("TS-4600", 72, 17, 11, 4),
    ("Control", 0, 1, 1, 1), ("Control", 12, 14, 3, 5), ("Control", 24, 11, 20, 16), ("Control", 48, 30, 27, 22), ("Control", 72, 21, 25, 30),
    ("CC-1150", 0, 1, 1, 1), ("CC-1150", 12, 1, 1, 5), ("CC-1150", 24, 5, 12, 7), ("CC-1150", 48, 10, 11, 16), ("CC-1150", 72, 11, 10, 15),
    ("CC-2300", 0, 1, 1, 1), ("CC-2300", 12, 2, 3, 4), ("CC-2300", 24, 6, 6, 16), ("CC-2300", 48, 7, 17, 20), ("CC-2300", 72, 11, 14, 17),
    ("CC-4600", 0, 1, 1, 1), ("CC-4600", 12, 1, 3, 2), ("CC-4600", 24, 7, 4, 10), ("CC-4600", 48, 19, 5, 10), ("CC-4600", 72, 12, 12, 9),
]

df = pd.DataFrame(raw, columns=["Condition", "Time", "x1", "x2", "x3"])
long = df[df["Time"] > 0].melt(id_vars=["Condition", "Time"], value_vars=["x1", "x2", "x3"], var_name="Rep", value_name="Count")
long["Group"] = np.where(long["Condition"].str.startswith("TS"), "TC", np.where(long["Condition"].str.startswith("CC"), "CC", "Control"))
long["Conc"] = np.where(long["Group"].isin(["TC", "CC"]), long["Condition"].str.split("-").str[1], np.nan)

cond_order = ["TS-1150", "TS-2300", "TS-4600", "Control", "CC-1150", "CC-2300", "CC-4600"]
treat_order = ["TS-1150", "TS-2300", "TS-4600", "CC-1150", "CC-2300", "CC-4600"]

# 1. All 7 conditions (12-72h, n=12 each)
g7 = [long[long["Condition"] == c]["Count"].values for c in cond_order]
f7, p7 = stats.f_oneway(*g7)
h7, ph7 = stats.kruskal(*g7)

summary7 = long.groupby("Condition", sort=False)["Count"].agg(
    n="count", mean="mean", sd=lambda s: np.std(s, ddof=1), median="median", min="min", max="max"
).reindex(cond_order)
long["Rank7"] = stats.rankdata(long["Count"])
summary7["mean_rank"] = long.groupby("Condition", sort=False)["Rank7"].mean().reindex(cond_order)

print("=== 1. All 7 Conditions (12-72h, n=12 each) ===")
print(f"ANOVA: F={f7:.4f}, p={p7:.6f} | Kruskal-Wallis: H={h7:.4f}, p={ph7:.6f}")
print(summary7.round(2).to_string())

# 2. Control vs The Rest (12-72h, n=12 vs n=72)
ctrl = long[long["Condition"] == "Control"]["Count"].values
rest = long[long["Condition"] != "Control"]["Count"].values
t_cr, pt_cr = stats.ttest_ind(ctrl, rest, equal_var=False)
f_cr, pf_cr = stats.f_oneway(ctrl, rest)
u_cr, pu_cr = stats.mannwhitneyu(ctrl, rest, alternative="two-sided")
print(f"\n=== 2. Control vs Rest (12-72h) ===")
print(f"Control (n=12): {ctrl.mean():.2f}±{ctrl.std(ddof=1):.2f} (med {np.median(ctrl):.1f}) vs Rest (n=72): {rest.mean():.2f}±{rest.std(ddof=1):.2f} (med {np.median(rest):.1f})")
print(f"Welch t={t_cr:.4f}, p={pt_cr:.6f} | ANOVA F={f_cr:.4f}, p={pf_cr:.6f} | MW p={pu_cr:.6f}")

# 3. Excluding Control: 6 treatments (12-72h, n=12 each)
sub_tr = long[long["Condition"] != "Control"].copy()
g6 = [sub_tr[sub_tr["Condition"] == c]["Count"].values for c in treat_order]
f6, p6 = stats.f_oneway(*g6)
h6, ph6 = stats.kruskal(*g6)
print(f"\n=== 3. Excluding Control: 6 Treatments (12-72h, n=12 each) ===")
print(f"ANOVA: F={f6:.4f}, p={p6:.6f} | Kruskal-Wallis: H={h6:.4f}, p={ph6:.6f}")

# 4. Concentration effect (1150 vs 2300 vs 4600) in All TC+CC, TC only, CC only (12-72h)
for label, dsub in [("All TC + CC (12-72h, n=24/lvl)", sub_tr),
                    ("TC Separately (12-72h, n=12/lvl)", sub_tr[sub_tr["Group"] == "TC"]),
                    ("CC Separately (12-72h, n=12/lvl)", sub_tr[sub_tr["Group"] == "CC"])]:
    a = dsub[dsub["Conc"] == "1150"]["Count"].values
    b = dsub[dsub["Conc"] == "2300"]["Count"].values
    c = dsub[dsub["Conc"] == "4600"]["Count"].values
    fc, pfc = stats.f_oneway(a, b, c)
    hc, phc = stats.kruskal(a, b, c)
    rho, prho = stats.spearmanr(dsub["Conc"].astype(int), dsub["Count"])
    print(f"\n=== 4. {label} ===")
    print(f"  1150: {a.mean():.2f}±{a.std(ddof=1):.2f} (med {np.median(a):.1f}) | 2300: {b.mean():.2f}±{b.std(ddof=1):.2f} (med {np.median(b):.1f}) | 4600: {c.mean():.2f}±{c.std(ddof=1):.2f} (med {np.median(c):.1f})")
    print(f"  ANOVA F={fc:.4f}, p={pfc:.6f} | KW H={hc:.4f}, p={phc:.6f} | Spearman rho={rho:+.4f}, p={prho:.6f}")

# 5. TC vs CC (12-72h, n=36 each)
tc_12_72 = sub_tr[sub_tr["Group"] == "TC"]["Count"].values
cc_12_72 = sub_tr[sub_tr["Group"] == "CC"]["Count"].values
t_tc, pt_tc = stats.ttest_ind(tc_12_72, cc_12_72, equal_var=False)
u_tc, pu_tc = stats.mannwhitneyu(tc_12_72, cc_12_72, alternative="two-sided")
print(f"\n=== 5. TC vs CC (12-72h, n=36 each) ===")
print(f"TC: {tc_12_72.mean():.2f}±{tc_12_72.std(ddof=1):.2f} (med {np.median(tc_12_72):.1f}) vs CC: {cc_12_72.mean():.2f}±{cc_12_72.std(ddof=1):.2f} (med {np.median(cc_12_72):.1f})")
print(f"Welch t={t_tc:.4f}, p={pt_tc:.6f} | MW p={pu_tc:.6f}")