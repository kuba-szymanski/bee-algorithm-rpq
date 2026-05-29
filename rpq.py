import random
from dataclasses import dataclass


@dataclass
class Job:
    """Pojedyncze zadanie w problemie RPQ."""

    id: int
    r: int  # czas dostępności zadania
    p: int  # czas wykonania zadania
    q: int  # czas dostarczenia / ogon zadania


def generate_random_jobs(n, r_max=50, p_max=20, q_max=50, seed=None):
    """
    Generuje losową listę zadań RPQ.

    Jeśli podano seed, generator zwróci te same zadania przy każdym
    uruchomieniu z takimi samymi parametrami.
    """
    random_generator = random.Random(seed)
    jobs = []

    for job_id in range(1, n + 1):
        job = Job(
            id=job_id,
            r=random_generator.randint(0, r_max),
            p=random_generator.randint(1, p_max),
            q=random_generator.randint(0, q_max),
        )
        jobs.append(job)

    return jobs


def calculate_cmax(order):
    """
    Liczy wartość Cmax dla podanej kolejności zadań.

    Maszyna może rozpocząć zadanie dopiero po jego czasie dostępności r.
    Po zakończeniu zadania doliczany jest ogon q, a Cmax jest największą
    wartością zakończenia z ogonem.
    """
    current_time = 0
    cmax = 0

    for job in order:
        start_time = max(current_time, job.r)
        finish_time = start_time + job.p
        current_time = finish_time

        cmax = max(cmax, finish_time + job.q)

    return cmax
