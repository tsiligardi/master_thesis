import json
def compute_G(number,energy_ev):
    return number*100/energy_ev
#saving results to .josn. Already computing G-values

def save_out(results,path_to_save,meta):
    total_energy_ev= float(results.total_energy_deposit)*1000
    records = []
    for t, species_dict in results.species.items():
        for name, v in species_dict.items():
            records.append({
                "time": float(t),
                "species": name,
                "number": float(v["number"]),#number of counts
                "G": compute_G(float(v["number"]),total_energy_ev),#computing G value
                "sum_g": float(v["sum_g"]),#sum of g value
                "sum_g2": float(v["sum_g2"]),#sum of g value squared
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
        json.dump(out, f, indent=2)
    print('Saved')