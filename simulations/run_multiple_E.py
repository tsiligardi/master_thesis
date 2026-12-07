from Gval_sim import simple_G_sim
import json
import os
import sys

from utils import save_out

particle='e-'
energies_MeV=[1,0.3,0.1,0.03,0.01,0.003,0.001]
primaries=600
energy_loss_min_eV=10e3
time_step_model='IRT'
cores=1
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1 #if no seed is passed when launching the script, set to 1

if __name__=='__main__':
    for energy_MeV in energies_MeV:
        chem_actor=simple_G_sim(particle=particle,energy_MeV=energy_MeV,primaries=primaries,energy_loss_min_eV=energy_loss_min_eV,time_step_model=time_step_model,seed=seed,cores=cores)
        results=chem_actor.results.get_data()
        print(float(results.recorded_events))
        path_base=os.path.join("output","e_LET_dependent")
        os.makedirs(path_base, exist_ok=True)
        base = f'{particle}_{energy_MeV}MeV_{time_step_model}_{primaries}_{seed}prim'
        path_to_save = os.path.join(path_base, base + '.json')
        i = 1
        while os.path.exists(path_to_save):
            path_to_save = os.path.join(path_base, f'{base}_{i}.json')
            i += 1
        meta={
                "particle": particle,
                "energy_MeV": energy_MeV,
                "primaries": primaries,
                "energy_loss_min_eV": energy_loss_min_eV,
                "time_step_model": time_step_model,
                "chemistry_list": "G4EmDNAChemistry_option3",
                "physics": "G4EmDNAPhysics_option2",
                "time_unit": "ns (Geant4 internal)",
                "seed":seed
            }
        save_out(results,path_to_save,meta)
        print(f'simulation at {energy_MeV} MeV concluded')