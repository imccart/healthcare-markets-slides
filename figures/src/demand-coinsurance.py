"""Demand rotation under coinsurance, for the pharma-01 'Demand with insurance' slide.

Linear demand p = a - b q. With coinsurance alpha the patient pays alpha p, so the
seller faces p = (a - b q) / alpha, a steeper line through the same quantity
intercept. Marginal cost c. Monopoly prices (a + c)/2 and (a/alpha + c)/2.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

a, b, c, alpha = 100.0, 1.0, 20.0, 0.5
q_int = a / b

q_u = (a - c) / (2 * b)               # uninsured monopoly quantity
p_u = (a + c) / 2                     # uninsured monopoly price
q_i = (a - alpha * c) / (2 * b)       # insured monopoly quantity
p_i = (a / alpha + c) / 2             # insured monopoly price

blue, orange, gray = "#0072B2", "#E69F00", "#777777"

fig, ax = plt.subplots(figsize=(9, 5.2), dpi=160)

qs = [0, q_int]
ax.plot(qs, [a, 0], color=blue, lw=2.8)
ax.plot(qs, [a / alpha, 0], color=orange, lw=2.8)
ax.plot([0, q_int / 2], [a, 0], color=blue, lw=1.4, ls="--")
ax.plot([0, q_int / 2], [a / alpha, 0], color=orange, lw=1.4, ls="--")
ax.axhline(c, color=gray, lw=2)

for q, p, col in [(q_u, p_u, blue), (q_i, p_i, orange)]:
    ax.plot([0, q], [p, p], color=col, lw=1, ls=":")
    ax.plot([q, q], [0, p], color=col, lw=1, ls=":")
    ax.plot(q, p, "o", color=col, ms=7)

ax.text(62, 42, "Demand, no insurance", color=blue, fontsize=12, ha="left")
ax.text(44, 118, "Demand the seller faces\nwith 50% coinsurance", color=orange, fontsize=12, ha="left")
ax.text(28, 34, "MR", color=blue, fontsize=11)
ax.text(27, 84, "MR", color=orange, fontsize=11)

ax.set_xlim(0, q_int + 5)
ax.set_ylim(0, a / alpha + 12)
ax.set_xlabel("Quantity", fontsize=12)
ax.set_ylabel("Price the seller charges", fontsize=12)
ax.set_xticks([])
ax.set_yticks([c, p_u, p_i])
ax.set_yticklabels(["Marginal cost", "Monopoly price,\nno insurance", "Monopoly price\nwith coinsurance"], fontsize=11)
for lab, col in zip(ax.get_yticklabels(), [gray, blue, orange]):
    lab.set_color(col)
ax.tick_params(axis="y", length=0)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig("slides/figures/demand-coinsurance.png", facecolor="white")
print(p_u, p_i, q_u, q_i)
