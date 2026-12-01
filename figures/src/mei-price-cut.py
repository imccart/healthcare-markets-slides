"""The trade-off panel for pharma-02, drawn in the same style as push-pull-mei.png:
a price cut shifts the return schedule down and R&D falls from R&D* to R&D'.
Lines as in figures/mei_cost_of_capital.png: MEI = 8 - 0.5 R, cost of capital 4.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

blue, orange, gray = "#0072B2", "#E69F00", "#777777"
R = [0, 12]
mei = lambda r, a=8.0: a - 0.5 * r
coc = 4.0

fig, ax = plt.subplots(figsize=(7.5, 4.6), dpi=160)
ax.plot(R, [mei(r) for r in R], color=orange, lw=2.6)
ax.plot(R, [mei(r, 6.0) for r in R], color=blue, lw=2.6, ls="--")
ax.axhline(coc, color=gray, lw=2)
ax.plot(8, coc, "o", color=gray, ms=7)
ax.plot([8, 8], [0, coc], color=gray, lw=1, ls=":")
ax.plot(4, coc, "o", color=blue, ms=7)
ax.plot([4, 4], [0, coc], color=blue, lw=1, ls=":")
ax.annotate("", xy=(2.0, mei(2.0, 6.0) + 0.05), xytext=(2.0, mei(2.0) - 0.05),
            arrowprops=dict(arrowstyle="->", color=blue, lw=1.6))
ax.text(0.2, 9.8, "Return on R&D", color=orange, fontsize=11)
ax.text(0.2, 9.1, "Return on R&D after a price cut", color=blue, fontsize=11)
ax.text(0.3, coc + 0.25, "Cost of capital", color=gray, fontsize=11)
ax.set_title("A price cut lowers the return on every project", fontsize=13, pad=10)
ax.set_xlim(0, 12)
ax.set_ylim(0, 10.5)
ax.set_xlabel("R&D investment", fontsize=11)
ax.set_xticks([4, 8])
ax.set_xticklabels(["R&D′", "R&D*"], fontsize=11)
ax.set_yticks([])
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig("slides/figures/mei-price-cut.png", facecolor="white")
print("ok")
