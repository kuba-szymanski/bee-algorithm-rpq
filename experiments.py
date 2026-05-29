import csv
import os
import random
import time

from bee_algorithm import bee_algorithm
from rpq import generate_random_jobs


def run_experiments():
    """Uruchamia proste badania algorytmu pszczelego dla problemu RPQ."""
    n_values = [10, 20, 50]
    seeds = [1, 2, 3]

    iterations = 100
    bees_count = 30
    selected_sites = 5
    elite_sites = 2
    recruited_bees = 4
    elite_recruited_bees = 8

    # Upewniamy się, że folder na wyniki istnieje.
    os.makedirs("results", exist_ok=True)
    results_path = os.path.join("results", "results.csv")

    with open(results_path, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file, delimiter=";")

        writer.writerow(
            [
                "n",
                "seed",
                "iterations",
                "bees_count",
                "selected_sites",
                "elite_sites",
                "recruited_bees",
                "elite_recruited_bees",
                "best_cmax",
                "execution_time",
            ]
        )

        for n in n_values:
            for seed in seeds:
                # Generator zadań i algorytm dostają ten sam seed,
                # aby wyniki były łatwe do powtórzenia.
                jobs = generate_random_jobs(n, seed=seed)
                random.seed(seed)

                start_time = time.time()
                best_order, best_cmax, best_history = bee_algorithm(
                    jobs,
                    iterations=iterations,
                    bees_count=bees_count,
                    selected_sites=selected_sites,
                    elite_sites=elite_sites,
                    recruited_bees=recruited_bees,
                    elite_recruited_bees=elite_recruited_bees,
                )
                execution_time = time.time() - start_time

                writer.writerow(
                    [
                        n,
                        seed,
                        iterations,
                        bees_count,
                        selected_sites,
                        elite_sites,
                        recruited_bees,
                        elite_recruited_bees,
                        best_cmax,
                        execution_time,
                    ]
                )

                print(
                    f"n={n}, seed={seed}, "
                    f"best_cmax={best_cmax}, time={execution_time:.4f}s"
                )


if __name__ == "__main__":
    run_experiments()
