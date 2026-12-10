
import json
import numpy as np


def numpy_converter(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, np.generic):
        return obj.item()
    raise TypeError(
        f"Object of type {type(obj).__name__} is not JSON serializable"
    )


def save_out(results, path_to_save, meta):
    total_energy_ev = float(results.total_energy_deposit) * 1000
    records = []

    for t, species_dict in results.species.items():
        for name, v in species_dict.items():
            records.append({
                "time": float(t),
                "species": name,
                "number": float(v["number"]),
                "sum_g": float(v["sum_g"]),
                "sum_g2": float(v["sum_g2"]),
            })

    out = {
        "meta": meta,
        "totals": {
            "recorded_events": int(results.recorded_events),
            "total_energy_deposit": float(results.total_energy_deposit),
            "accumulated_primary_energy_loss": float(results.accumulated_primary_energy_loss),
            "aborted_events": int(results.aborted_events),
            "killed_particles": int(results.killed_particles),
            "mean_restricted_let": float(results.mean_restricted_let),
            "std_restricted_let": float(results.std_restricted_let),
            "times_to_record": [float(x) for x in results.times_to_record],
        },
        "species_sums": records,
    }

    with open(path_to_save, "w") as f:
        json.dump(out, f, indent=2, default=numpy_converter)

    print("Saved")
