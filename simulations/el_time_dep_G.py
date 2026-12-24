import opengate as gate
from utils import save_out
import numpy as np
import os
#Simulation set up
sim = gate.Simulation()

#Define units 
cm = gate.g4_units.cm
MeV = gate.g4_units.MeV
keV = gate.g4_units.keV
km = gate.g4_units.km

#Define world
water_world=sim.world
water_world.material = 'G4_WATER'
water_world.size = [1*km]* 3

#Define source
source=sim.add_source('GenericSource','source')
source.particle = 'e-'
source.energy.mono = 0.999*MeV
source.position.type = 'point'
source.position.translation = [0,0,0]
source.direction.type = 'momentum'
source.direction.momentum = [0, 0, 1]
source.number_of_primaries=80

#Actors
chem_actor=sim.add_actor('ChemicalCountingActor','chem_actor')
chem_actor.attached_to = water_world
chem_actor.times_to_record= np.logspace(-3, 3, 50)
chem_actor.energy_loss_min = 10 * keV
chem_actor.energy_loss_max = 10.1 * keV
chem_actor.track_only_primary = True
chem_actor.primary_pdg_code = 11

#Managers
sim.physics_manager.physics_list_name = "G4EmStandardPhysics"
sim.chemistry_manager.chemistry_list_name = "G4EmDNAChemistry_option3"
sim.chemistry_manager.time_step_model = 'IRT'
water_world.set_track_structure_em_physics("G4EmDNAPhysics_option2")

#others
sim.physics_manager.apply_cuts = False #removing cut
chem_actor.reaction_counter.active = False #otherwise bug in Genat4DNA
sim.random_seed=12345 #Seed
path_base=os.path.join("output","e_time_dependent")#Base path to save the output

if __name__=='__main__':
    sim.run()
    results=chem_actor.results.get_data()
    print(float(results.recorded_events))
    os.makedirs(path_base, exist_ok=True)
    base = f'{source.particle}_{source.energy.mono/MeV}MeV_{sim.chemistry_manager.time_step_model}_{source.number_of_primaries[0]}prim'
    path_to_save = os.path.join(path_base, base + '.json')
    i = 1
    while os.path.exists(path_to_save):
        path_to_save = os.path.join(path_base, f'{base}_{i}.json')
        i += 1
    meta={
            "particle": source.particle,
            "energy_MeV": source.energy.mono/MeV,
            "primaries": source.number_of_primaries,
            "energy_loss_min_keV": chem_actor.energy_loss_min/keV,
            "energy_loss_max_keV": chem_actor.energy_loss_max/keV,
            "time_step_model": sim.chemistry_manager.time_step_model,
            "chemistry_list": "G4EmDNAChemistry_option3",
            "physics": "G4EmDNAPhysics_option2",
            "time_unit": "ns (Geant4 internal)",
            "seed":sim.random_seed
        }
    save_out(results,path_to_save,meta)
    