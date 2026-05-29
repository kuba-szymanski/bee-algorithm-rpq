# Algorytm pszczeli dla problemu jednomaszynowego RPQ

Projekt rozwiązuje problem jednomaszynowy RPQ przy użyciu algorytmu pszczelego.

## Problem RPQ

W problemie RPQ każde zadanie ma trzy parametry:

- `r` - czas dostępności zadania,
- `p` - czas wykonywania zadania,
- `q` - czas dostarczenia.

Celem jest znalezienie takiej kolejności zadań, aby zminimalizować wartość `Cmax`.

## Algorytm pszczeli

Zastosowany algorytm działa w prosty sposób:

- generowana jest populacja losowych kolejności zadań,
- najlepsze rozwiązania są wybierane jako miejsca do przeszukiwania,
- miejsca elitarne są przeszukiwane intensywniej,
- sąsiedztwo tworzone jest przez zamianę dwóch zadań miejscami,
- część populacji jest uzupełniana losowymi rozwiązaniami,
- algorytm zapamiętuje najlepsze znalezione `Cmax`.

## Struktura projektu

- `main.py` - pojedynczy przykład działania algorytmu,
- `rpq.py` - klasa `Job`, generator losowych zadań i funkcja licząca `Cmax`,
- `bee_algorithm.py` - funkcje pomocnicze i implementacja algorytmu pszczelego,
- `experiments.py` - proste badania eksperymentalne dla kilku rozmiarów problemu,
- `README.md` - opis projektu,
- `requirements.txt` - informacja o zależnościach,
- `data/` - folder przygotowany na dane wejściowe,
- `results/` - folder na wyniki badań.

## Uruchomienie

Projekt korzysta wyłącznie ze standardowej biblioteki Pythona i nie wymaga instalowania dodatkowych pakietów.

Pojedynczy przykład działania:

```bash
python main.py
```

Uruchomienie badań eksperymentalnych:

```bash
python experiments.py
```

Wyniki badań są zapisywane do pliku:

```text
results/results.csv
```
