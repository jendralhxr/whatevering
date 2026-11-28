#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 22:22:47 2026

@author: rdx
"""

import matplotlib.pyplot as plt
import numpy as np

conditions = ["Control", "1150", "2300", "4600"]
tc_vals = [53.662, 23.629, 29.808, 20.315]
cc_vals = [np.nan, 20.494, 26.748, 16.619]

x = np.arange(len(conditions))
width = 0.36

fig, ax = plt.subplots(figsize=(8.5, 5.5))

bars_tc = ax.bar(
    x - width / 2,
    tc_vals,
    width,
    label="TC (Thraustochytriaceae)",
    color="#2E8B57",
    edgecolor="#1B4D3E",
    linewidth=1.0,
)

bars_cc = ax.bar(
    x[1:] + width / 2,
    cc_vals[1:],
    width,
    label="CC (Crypthecodinium cohnii)",
    color="#A65628",
    edgecolor="#5C2808",
    linewidth=1.0,
)

for bar in bars_tc:
    h = bar.get_height()
    ax.annotate(
        f"{h:.3f}",
        xy=(bar.get_x() + bar.get_width() / 2, h),
        xytext=(0, 4),
        textcoords="offset points",
        ha="center",
        va="bottom",
        fontsize=9,
        color="#1B4D3E",
        fontweight="bold",
    )

for bar in bars_cc:
    h = bar.get_height()
    ax.annotate(
        f"{h:.3f}",
        xy=(bar.get_x() + bar.get_width() / 2, h),
        xytext=(0, 4),
        textcoords="offset points",
        ha="center",
        va="bottom",
        fontsize=9,
        color="#5C2808",
        fontweight="bold",
    )

# Note missing CC at Control
ax.annotate(
    "(N/A)",
    xy=(x[0] + width / 2, 1.0),
    ha="center",
    va="bottom",
    fontsize=8.5,
    style="italic",
    color="#7F7F7F",
)

# ax.set_title("DHA Concentration Across Conditions (mg/g)")
ax.set_xlabel("Initial DOC Condition")
ax.set_ylabel("DHA Concentration (mg/g)")
ax.set_xticks(x)
ax.set_xticklabels(["Control", "1150 mg/L", "2300 mg/L", "4600 mg/L"])
ax.set_ylim(0, 62)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.legend(frameon=True)

plt.tight_layout()
