from Gval_sim import time_dep_G
import json
import os
#simulation set up
#check this : https://opengate-python.readthedocs.io/en/master/user_guide/user_guide_reference_simulation.html#opengate.Simulation.number_of_threads for running multiple simulations
particle='e-'
energy_MeV=1
primaries=600
energy_loss_min_eV=10e3
time_step_model='IRT'
cores=1
seed=1234
def compute_G(number,energy_ev):
    return number*100/energy_ev
if __name__=='__main__':
    chem_actor=time_dep_G(particle=particle,energy_MeV=energy_MeV,primaries=primaries,energy_loss_min_eV=energy_loss_min_eV,time_step_model=time_step_model,seed=seed,cores=cores)
    results=chem_actor.results.get_data()
    molecule_data=chem_actor.molecule_counter.get_data()
    print(float(results.recorded_events))
    print(float(results.total_energy_deposit)/float(results.recorded_events))
    total_energy_ev= float(results.total_energy_deposit)*1000 #convert total energy deposit to eV
    records = []
    times=[]
    for t, species_dict in results.species.items():
        for name, v in species_dict.items():
            records.append({
                "time": float(t),
                "species": name,
                "number": float(v["number"]),#number of counts
                "G": compute_G(float(v["number"]),total_energy_ev),
                #"sum_g": float(v["sum_g"]),#sum of g value
                #"sum_g2": float(v["sum_g2"]),#sum of g value squared
            })

    out = {
        "meta": {
            "particle": particle,
            "energy_MeV": energy_MeV,
            "primaries": primaries,
            "energy_loss_min_eV": energy_loss_min_eV,
            "time_step_model": time_step_model,
            "chemistry_list": "G4EmDNAChemistry_option3",
            "physics": "G4EmDNAPhysics_option2",
            "time_unit": "ns (Geant4 internal)",
        },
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

    os.makedirs("outputs", exist_ok=True)
    base = f'{particle}_{energy_MeV}MeV_{time_step_model}_{primaries}prim'
    path_to_save = os.path.join('outputs', base + '.json')
    i = 1
    while os.path.exists(path_to_save):
        path_to_save = os.path.join('outputs', f'{base}_{i}.json')
        i += 1
    with open(path_to_save, "w") as f:
        json.dump(out, f, indent=2)