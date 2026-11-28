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