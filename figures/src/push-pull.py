"""Push and pull incentives in the MEI / cost-of-capital picture, for the
pharma-02 'Policy responses' slide. Same lines as figures/mei_cost_of_capital.png:
MEI = 8 - 0.5 R, cost of capital 4, so R&D* = 8.

Left panel: pull shifts the MEI schedule up (higher reward for success).
Right panel: push shifts the cost-of-capital line down (subsidized research).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

blue, orange, gray = "#0072B2", "#E69F00", "#777777"
R = [0, 12]
mei = lambda r, a=8.0: a - 0.5 * r
coc = 4.0

fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), dpi=160, sharey=True)

for ax, title in zip(axes, ["Pull: a higher reward for success", "Push: a subsidy to research"]):
    ax.plot(R, [mei(r) for r in R], color=orange, lw=2.6)
    ax.axhline(coc, color=gray, lw=2)
    ax.plot(8, coc, "o", color=gray, ms=7)
    ax.plot([8, 8], [0, coc], color=gray, lw=1, ls=":")
    ax.set_title(title, fontsize=13, pad=10)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10.5)
    ax.set_xlabel("R&D investment", fontsize=11)
    ax.set_xticks([8])
    ax.set_xticklabels(["R&D*"], fontsize=11)
    ax.set_yticks([])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

# pull: MEI shifts up by 1.5, new R&D = 11
ax = axes[0]
ax.plot(R, [mei(r, 9.5) for r in R], color=orange, lw=2.6, ls="--")
ax.plot(11, coc, "o", color=orange, ms=7)
ax.plot([11, 11], [0, coc], color=orange, lw=1, ls=":")
ax.annotate("", xy=(3.5, mei(3.5, 9.5) + 0.05), xytext=(3.5, mei(3.5) - 0.05),
            arrowprops=dict(arrowstyle="->", color=orange, lw=1.6))
ax.text(0.2, 9.8, "Return on R&D", color=orange, fontsize=11)
ax.text(0.3, coc + 0.25, "Cost of capital", color=gray, fontsize=11)
ax.set_xticks([8, 11])
ax.set_xticklabels(["R&D*", "R&D with pull"], fontsize=11)

# push: cost of capital falls to 2.5, new R&D = 11
ax = axes[1]
ax.axhline(2.5, color=blue, lw=2, ls="--")
ax.plot(11, 2.5, "o", color=blue, ms=7)
ax.plot([11, 11], [0, 2.5], color=blue, lw=1, ls=":")
ax.annotate("", xy=(3.5, 2.5 + 0.05), xytext=(3.5, coc - 0.05),
            arrowprops=dict(arrowstyle="->", color=blue, lw=1.6))
ax.text(0.2, 9.8, "Return on R&D", color=orange, fontsize=11)
ax.text(0.3, coc + 0.25, "Cost of capital", color=gray, fontsize=11)
ax.text(0.3, 2.5 - 0.65, "Cost of capital with subsidy", color=blue, fontsize=11)
ax.set_xticks([8, 11])
ax.set_xticklabels(["R&D*", "R&D with push"], fontsize=11)

fig.tight_layout()
fig.savefig("slides/figures/push-pull-mei.png", facecolor="white")
print("ok")
