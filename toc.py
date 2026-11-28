import matplotlib.pyplot as plt
import numpy as np

conditions = ["1150", "2300", "4600", "1150", "2300", "4600", ""]
before = np.array([1150, 2300, 4600, 1150, 2300, 4600, 5000])
after = np.array([490, 630, 790, 330, 380, 420, 2200])
removal = before - after

x = np.arange(len(before))
width = 0.55

fig, ax = plt.subplots(figsize=(10.5, 6.2))

# Bottom = After; Top = Removal (Before - After), so total bar height = Before
ax.bar(x, removal, width, bottom=after, label="Before", color="#4C78A8")
ax.bar(x, after, width, label="Remaining", color="#F58518")

ax.set_ylabel("TOC Concentration (mg/L)")
#ax.set_title("TOC Concentration: After + Removal (Total = Before)")
ax.set_xticks(x)
ax.set_xticklabels(conditions, fontsize=9)
ax.tick_params(axis="x", length=0, pad=6)
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.4)

for i in range(len(x)):
    ax.text(
        x[i],
        after[i] / 2,
        f"{after[i]}",
        ha="center",
        va="center",
        color="white",
        fontsize=8,
        fontweight="bold",
    )
    ax.text(
        x[i],
        after[i] + removal[i] / 2,
        f"{before[i]}",
        ha="center",
        va="center",
        color="white",
        fontsize=8,
        fontweight="bold",
    )

# Adjust bottom margin to fit merged group labels and brackets cleanly
plt.subplots_adjust(bottom=0.22)

# Draw group brackets/lines and merged labels below x-axis
trans = ax.get_xaxis_transform()
line_y = -0.09
text_y = -0.14

groups = [
    (0, 2, "Thraustochytriaceae sp."),
    (3, 5, "Crypthecodinium cohnii"),
    (6, 6, "Control"),
]

for start, end, gname in groups:
    if start < end:
        ax.plot([start - 0.35, end + 0.35], [line_y, line_y], color="#333333", lw=1.2, transform=trans, clip_on=False)
        ax.plot([start - 0.35, start - 0.35], [line_y, line_y + 0.02], color="#333333", lw=1.2, transform=trans, clip_on=False)
        ax.plot([end + 0.35, end + 0.35], [line_y, line_y + 0.02], color="#333333", lw=1.2, transform=trans, clip_on=False)
        center = (start + end) / 2
        ax.text(center, text_y, gname, ha="center", va="top", fontsize=9.5, fontweight="bold", transform=trans, clip_on=False)
    else:
        ax.text(start, -0.05, gname, ha="center", va="top", fontsize=9.5, fontweight="bold", transform=trans, clip_on=False)

ax.set_ylim(0, max(before) * 1.1)
