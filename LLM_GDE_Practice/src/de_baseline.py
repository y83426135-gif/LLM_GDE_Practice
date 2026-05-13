import numpy as np
import matplotlib.pyplot as plt
from my_benchmark import rastrigin


def calculate_diversity(population, lower_bound, upper_bound):
    """
    Calculate normalized population diversity.
    """
    std_per_dimension = np.std(population, axis=0)
    mean_std = np.mean(std_per_dimension)
    search_range = upper_bound - lower_bound
    return mean_std / search_range


def run_baseline_experiments():
    param_list = [
        (0.3, 0.5),
        (0.3, 0.9),
        (0.5, 0.5),
        (0.5, 0.9),
        (0.8, 0.5),
        (0.8, 0.9),
    ]

    runs = 5

    for F, CR in param_list:
        print("------------------------------------")
        print(f"Testing F={F}, CR={CR}")
        print("------------------------------------")

        all_final_results = []
        all_histories = []
        all_diversities = []

        print(f"Starting {runs} independent runs.")

        for run in range(runs):
            print(f"\n--- Run {run + 1} ---")
            np.random.seed(run)

            pop_size = 100
            dim = 30
            lower_bound = -5.12
            upper_bound = 5.12
            max_evals = 50000
            eval_count = 0

            # Initialize the population uniformly in the search range.
            population = np.random.uniform(
                lower_bound,
                upper_bound,
                size=(pop_size, dim),
            )

            # Evaluate the initial population.
            fitness = np.array([rastrigin(individual) for individual in population])
            print("best_initial_fitness =", np.min(fitness))

            eval_count += pop_size

            # Record convergence and diversity histories.
            history = [np.min(fitness)]
            diversity_history = [
                calculate_diversity(population, lower_bound, upper_bound)
            ]

            generation = 0
            while eval_count < max_evals:
                for i in range(pop_size):
                    if eval_count >= max_evals:
                        break

                    candidates = []
                    for idx in range(pop_size):
                        if idx != i:
                            candidates.append(idx)

                    indices = np.random.choice(candidates, 3, replace=False)

                    # Mutation.
                    x1 = population[indices[0]]
                    x2 = population[indices[1]]
                    x3 = population[indices[2]]
                    mutant = x1 + F * (x2 - x3)
                    mutant = np.clip(mutant, lower_bound, upper_bound)

                    # Binomial crossover.
                    cross_point = np.random.random(dim) < CR
                    if not np.any(cross_point):
                        random_j = np.random.randint(0, dim)
                        cross_point[random_j] = True

                    trial = np.where(cross_point, mutant, population[i])

                    # Selection.
                    trial_fitness = rastrigin(trial)
                    eval_count += 1

                    if trial_fitness < fitness[i]:
                        population[i] = trial
                        fitness[i] = trial_fitness

                generation += 1
                history.append(np.min(fitness))
                diversity_history.append(
                    calculate_diversity(population, lower_bound, upper_bound)
                )

            best_index = np.argmin(fitness)
            best_fitness = fitness[best_index]

            all_final_results.append(best_fitness)
            all_histories.append(history)
            all_diversities.append(diversity_history)

        mean_result = np.mean(all_final_results)
        std_result = np.std(all_final_results)

        print("=== Final statistics over 5 runs ===")
        print("All final results:", all_final_results)
        print(f"Mean = {mean_result:.4f}")
        print(f"Std = {std_result:.4f}")

        mean_history = np.mean(all_histories, axis=0)
        mean_diversity = np.mean(all_diversities, axis=0)

        plt.figure()
        plt.plot(mean_history)
        plt.xlabel("Generation")
        plt.ylabel("Best Fitness")
        plt.title(f"DE on Rastrigin: F={F}, CR={CR} (Average of 5 runs)")
        plt.yscale("log")
        plt.grid(True)
        fig_name = f"results/history_baseline_rastrigin_F={F}_CR={CR}.png"
        plt.savefig(fig_name, dpi=300)
        history_name = f"results/history_baseline_rastrigin_F={F}_CR={CR}.npy"
        np.save(history_name, mean_history)
        plt.show()

        diversity_name = f"results/diversity_rastrigin_F={F}_CR={CR}.npy"
        np.save(diversity_name, mean_diversity)

        plt.figure()
        plt.plot(mean_diversity, linewidth=2)
        plt.xlabel("Generation")
        plt.ylabel("Mean Diversity over 5 runs")
        plt.title(f"Population Diversity on Rastrigin: F={F}, CR={CR}")
        plt.grid(True, linestyle=":", alpha=0.7)
        fig_name = f"results/diversity_rastrigin_F={F}_CR={CR}.png"
        plt.savefig(fig_name, dpi=300, bbox_inches="tight")
        plt.show()


if __name__ == "__main__":
    run_baseline_experiments()
