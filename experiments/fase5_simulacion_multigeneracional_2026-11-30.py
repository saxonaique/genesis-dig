"""
Génesis DIG — Fase 5
Simulación multigeneracional por umbral de intensidad
Autor: José María Pérez Rodríguez (JMPR)

Versión experimental reproducible. No incorpora memoria.
Convenciones:
- Umbral de intensidad: 0.45.
- Distancia euclídea en el plano (Afinidad, Intensidad).
- Cada unidad participa como máximo en una pareja por ronda.
- Se procesan las unidades elegibles en orden de población.
- La población se congela al inicio de cada ronda; las hijas esperan
  hasta la ronda siguiente.
- La hija recibe la media de A, I y T de los valores al inicio de ronda.
- Solo la generadora reduce su intensidad a la mitad.
- Las unidades progenitoras permanecen en la población.
"""
from math import hypot

INITIAL_UNITS = [
    ("TA1",  0.357667, 0.590000, 0.558667),
    ("TA2",  0.441000, 0.473333, 0.399333),
    ("TA3",  0.484667, 0.506667, 0.514333),
    ("TA4",  0.611000, 0.423333, 0.470000),
    ("TB1", -0.663333, 0.455000, 0.263333),
    ("TB2", -0.586667, 0.403333, 0.281667),
    ("TB3", -0.673333, 0.451000, 0.278333),
    ("TB4", -0.663333, 0.455333, 0.263333),
    ("TC1", -0.030000, 0.050000, 0.380000),
    ("TC2", -0.150000, 0.000000, 0.560000),
    ("TC3", -0.030000, 0.050000, 0.380000),
    ("TC4", -0.150000, 0.000000, 0.560000),
]

THRESHOLD = 0.45
MAX_ROUNDS = 20

def simulate():
    population = [
        {"id": uid, "A": a, "I": intensity, "T": t}
        for uid, a, intensity, t in INITIAL_UNITS
    ]
    all_events = []
    summaries = []

    for round_number in range(1, MAX_ROUNDS + 1):
        snapshot = [unit.copy() for unit in population]
        live_by_id = {unit["id"]: unit for unit in population}
        eligible = [u for u in snapshot if u["I"] >= THRESHOLD]
        used = set()
        daughters = []
        events = []

        for generator in eligible:
            gid = generator["id"]
            if gid in used:
                continue

            candidates = [
                u for u in snapshot
                if u["id"] != gid and u["id"] not in used
            ]
            if not candidates:
                continue

            partner = min(
                candidates,
                key=lambda u: (
                    hypot(generator["A"] - u["A"],
                          generator["I"] - u["I"]),
                    u["id"],
                ),
            )
            pid = partner["id"]
            used.update((gid, pid))

            daughter_id = f"R{round_number}N{len(daughters) + 1}"
            daughter = {
                "id": daughter_id,
                "A": (generator["A"] + partner["A"]) / 2,
                "I": (generator["I"] + partner["I"]) / 2,
                "T": (generator["T"] + partner["T"]) / 2,
            }
            daughters.append(daughter)

            parent = live_by_id[gid]
            before = parent["I"]
            parent["I"] = before / 2

            events.append({
                "round": round_number,
                "generator": gid,
                "partner": pid,
                "daughter": daughter_id,
                "distance_AI": hypot(
                    generator["A"] - partner["A"],
                    generator["I"] - partner["I"],
                ),
                "generator_I_before": before,
                "generator_I_after": parent["I"],
                "daughter_A": daughter["A"],
                "daughter_I": daughter["I"],
                "daughter_T": daughter["T"],
            })

        population.extend(daughters)
        all_events.extend(events)
        summaries.append({
            "round": round_number,
            "population_start": len(snapshot),
            "eligible_start": len(eligible),
            "births": len(events),
            "population_end": len(population),
        })

        if not events:
            break

    return population, summaries, all_events

if __name__ == "__main__":
    population, summaries, events = simulate()
    print("RESUMEN")
    for row in summaries:
        print(row)
    print("\nEVENTOS")
    for row in events:
        print(row)
    print(f"\nUnidades finales: {len(population)}")
    print(f"Nuevas unidades: {len(events)}")
