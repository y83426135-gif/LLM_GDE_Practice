import numpy as np
import matplotlib.pyplot as plt

param_list = [
    (0.3, 0.5),
    (0.3, 0.9),
    (0.5, 0.5),
    (0.5, 0.9),
    (0.8, 0.5),
    (0.8, 0.9),
]

# 1. Diversity comparison
plt.figure(figsize=(8, 5))

for F, CR in param_list:
    diversity_path = f"results/diversity_rastrigin_F={F}_CR={CR}.npy"
    diversity = np.load(diversity_path)

    plt.plot(
        diversity,
        label=f"F={F}, CR={CR}",
        linewidth=2
    )

plt.xlabel("Generation", fontsize=12)
plt.ylabel("Mean Population Diversity over 5 runs", fontsize=12)
plt.title("Population Diversity Comparison on Rastrigin", fontsize=14)
plt.legend(fontsize=9)
plt.grid(True, linestyle=":", alpha=0.7)
plt.savefig("results/diversity_comparison_rastrigin.png", dpi=300, bbox_inches="tight")
plt.show()


# 2. Parameter comparison
plt.figure(figsize=(8, 5))

for F, CR in param_list:
    history_path = f"results/history_baseline_rastrigin_F={F}_CR={CR}.npy"
    history = np.load(history_path)

    plt.plot(
        history,
        label=f"F={F}, CR={CR}",
        linewidth=2
    )

plt.xlabel("Generation", fontsize=12)
plt.ylabel("Mean Best Fitness over 5 runs", fontsize=12)
plt.title("Parameter Comparison of DE on Rastrigin", fontsize=14)
plt.legend(fontsize=9)
plt.grid(True, linestyle=":", alpha=0.7)
plt.savefig("results/parameter_comparison_rastrigin.png", dpi=300, bbox_inches="tight")
plt.show()


# 3. Comparison of DE variants
plt.figure(figsize=(8, 5))

BASELINE_DE = np.load("results/history_baseline_rastrigin_F=0.3_CR=0.5.npy")
ADVISOR_DE = np.load("results/history_rule_advisor_rastrigin.npy")
WILD_ADVISOR_DE = np.load("results/history_wild_rule_advisor_rastrigin.npy")

plt.plot(
    BASELINE_DE,
    label="Best Fixed DE",
    linewidth=2,
    linestyle="--"
)

plt.plot(
    ADVISOR_DE,
    label="Conservative Rule Advisor-DE",
    linewidth=2,
    linestyle=":"
)

plt.plot(
    WILD_ADVISOR_DE,
    label="Active Rule Advisor-DE",
    linewidth=2
)

plt.xlabel("Generation", fontsize=12)
plt.ylabel("Mean Best Fitness over 5 runs", fontsize=12)
plt.title("Comparison of DE Variants on Rastrigin", fontsize=14)
plt.legend(fontsize=10)
plt.grid(True, linestyle=":", alpha=0.7)
plt.savefig("results/comparison_de_variants_rastrigin.png", dpi=300, bbox_inches="tight")
plt.show()
