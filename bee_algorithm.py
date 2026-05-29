import random

from rpq import calculate_cmax


def generate_random_solution(jobs):
    """Tworzy losową kolejność zadań."""
    return random.sample(jobs, len(jobs))


def generate_neighbor(order):
    """Tworzy sąsiada przez zamianę dwóch losowych zadań miejscami."""
    neighbor = order.copy()

    if len(neighbor) < 2:
        return neighbor

    first_index, second_index = random.sample(range(len(neighbor)), 2)
    neighbor[first_index], neighbor[second_index] = (
        neighbor[second_index],
        neighbor[first_index],
    )

    return neighbor


def bee_algorithm(
    jobs,
    iterations=100,
    bees_count=20,
    selected_sites=5,
    elite_sites=2,
    recruited_bees=4,
    elite_recruited_bees=8,
):
    """
    Prosta implementacja algorytmu pszczelego dla problemu RPQ.

    Populacja pszczół oznacza zestaw kolejności zadań. W każdej iteracji
    najlepsze miejsca są przeszukiwane przez sąsiadów, a reszta populacji
    jest uzupełniana losowymi rozwiązaniami.
    """
    if not jobs:
        return [], 0, []

    # Populacja początkowa składa się z losowych kolejności zadań.
    population = [generate_random_solution(jobs) for _ in range(bees_count)]

    best_order = min(population, key=calculate_cmax)
    best_cmax = calculate_cmax(best_order)
    best_history = []

    for _ in range(iterations):
        population.sort(key=calculate_cmax)

        current_best = population[0]
        current_best_cmax = calculate_cmax(current_best)

        if current_best_cmax < best_cmax:
            best_order = current_best.copy()
            best_cmax = current_best_cmax

        new_population = []
        sites_to_search = population[:selected_sites]

        for site_index, site in enumerate(sites_to_search):
            site_best = site.copy()
            site_best_cmax = calculate_cmax(site_best)

            # Najlepsze, elitarne miejsca dostają więcej pszczół zwiadowczych.
            recruits_count = (
                elite_recruited_bees
                if site_index < elite_sites
                else recruited_bees
            )

            for _ in range(recruits_count):
                neighbor = generate_neighbor(site)
                neighbor_cmax = calculate_cmax(neighbor)

                if neighbor_cmax < site_best_cmax:
                    site_best = neighbor
                    site_best_cmax = neighbor_cmax

            new_population.append(site_best)

        # Pozostałe pszczoły szukają nowych miejsc losowo.
        while len(new_population) < bees_count:
            new_population.append(generate_random_solution(jobs))

        population = new_population

        # Po każdej iteracji zapamiętujemy najlepszy wynik znaleziony do tej pory.
        current_best = min(population, key=calculate_cmax)
        current_best_cmax = calculate_cmax(current_best)

        if current_best_cmax < best_cmax:
            best_order = current_best.copy()
            best_cmax = current_best_cmax

        best_history.append(best_cmax)

    return best_order, best_cmax, best_history
