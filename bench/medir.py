"""Mide tramos() sobre un censo inventado.

Se ejecuta desde la raiz del repo:

    python -m bench.medir
"""
import random
import time
from datetime import date, timedelta

from edades import tramos


def main():
    rnd = random.Random(11)
    base = date(1930, 1, 1)
    gente = [base + timedelta(days=rnd.randrange(0, 34000))
             for _ in range(200000)]
    arranque = time.perf_counter()
    reparto = tramos(gente, hoy=date(2024, 1, 1))
    print("%d personas en %.3f s: %s"
          % (len(gente), time.perf_counter() - arranque, sorted(reparto)))


if __name__ == "__main__":
    main()
