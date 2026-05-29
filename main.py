import random

from bee_algorithm import bee_algorithm
from rpq import calculate_cmax, generate_random_jobs


def format_order(order):
    """Zwraca czytelny zapis kolejności zadań."""
    return " -> ".join(str(job.id) for job in order)


def print_jobs(jobs):
    """Wypisuje listę zadań w czytelnej formie."""
    for job in jobs:
        print(f"Zadanie {job.id}: r={job.r}, p={job.p}, q={job.q}")


def main():
    # Parametry przykładowej instancji oraz algorytmu.
    n = 10
    seed = 42
    iterations = 100
    population_size = 30

    # Losujemy zadania RPQ. Dzięki seed wynik generowania jest powtarzalny.
    jobs = generate_random_jobs(n, seed=seed)

    initial_order = jobs.copy()
    initial_cmax = calculate_cmax(initial_order)

    # Ustawiamy seed także dla algorytmu, aby cały przykład był powtarzalny.
    random.seed(seed)

    best_order, best_cmax, best_history = bee_algorithm(
        jobs,
        iterations=iterations,
        bees_count=population_size,
        selected_sites=5,
        elite_sites=2,
        recruited_bees=4,
        elite_recruited_bees=8,
    )

    print("Problem jednomaszynowy RPQ - algorytm pszczeli")
    print()
    print("Wygenerowane zadania:")
    print_jobs(jobs)
    print()
    print(f"Początkowa kolejność: {format_order(initial_order)}")
    print(f"Cmax początkowe: {initial_cmax}")
    print()
    print(f"Najlepsza znaleziona kolejność: {format_order(best_order)}")
    print(f"Najlepsze Cmax: {best_cmax}")
    print()
    print(f"Liczba wykonanych iteracji: {len(best_history)}")
    print(f"Pierwsza wartość z historii: {best_history[0]}")
    print(f"Ostatnia wartość z historii: {best_history[-1]}")


if __name__ == "__main__":
    main()
