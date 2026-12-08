from Gval_sim import simple_G_sim
import json
import os
import sys

from utils import save_out

particle='proton'
#energies_MeV=[100,50,10,5,2,1,0.5] #run until 5 MeV
#cutoff_distances=[20,15,8.1,6.2,4.3,3.3,2.5]
energies_MeV=[2,1,0.5]
cutoff_distances=[4.3,3.3,2.5]
primaries=100
time_step_model='IRT'
cores=1
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1 #if no seed is passed when launching the script, set to 1

if __name__=='__main__':
    for energy_MeV,distance_cut_um in zip(energies_MeV,cutoff_distances):
        chem_actor=simple_G_sim(particle=particle,energy_MeV=energy_MeV,primaries=primaries,time_step_model=time_step_model,seed=seed,cores=cores,distance_cut_um=distance_cut_um)
        results=chem_actor.results.get_data()
        print(float(results.recorded_events))
        path_base=os.path.join("output","proton_LET_dependent")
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
                "energy_loss_min_eV": None,
                "time_step_model": time_step_model,
                "distance cutoff": distance_cut_um,
                "chemistry_list": "G4EmDNAChemistry_option3",
                "physics": "G4EmDNAPhysics_option2",
                "time_unit": "ns (Geant4 internal)",
                "seed":seed
            }
        save_out(results,path_to_save,meta)
        print(f'simulation at {energy_MeV} MeV concluded')