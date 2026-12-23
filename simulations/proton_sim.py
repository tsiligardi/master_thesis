
import opengate as gate
from utils import save_out
import numpy as np
import os

def simulation(energy_MeV, primaries, particle):
    sim = gate.Simulation()

    # Define units
    cm = gate.g4_units.cm
    MeV = gate.g4_units.MeV
    um = gate.g4_units.um

    # Define world
    water_world = sim.world
    water_world.material = 'G4_WATER'
    water_world.size = [10 * cm] * 3

    # Define source
    source = sim.add_source('GenericSource', 'source')
    source.particle = particle
    source.energy.mono = energy_MeV * MeV
    source.position.type = 'point'
    source.position.translation = [0, 0, -2.499 * um]
    source.direction.type = "momentum"
    source.direction.momentum = [0, 0, 1]
    source.number_of_primaries = primaries

    # Define transport and kill volumes
    alive = gate.geometry.volumes.BoxVolume(name="alive")
    alive.size = [5 * um] * 3

    big_box = gate.geometry.volumes.BoxVolume(name="big_box")
    big_box.size = [10 * cm] * 3

    kill_volume = gate.geometry.volumes.subtract_volumes(big_box, alive)
    kill_volume.translation = [0, 0, 0]
    kill_volume.mother = water_world
    kill_volume.material = "G4_WATER"
    sim.add_volume(kill_volume)

    # Actors
    chem_actor = sim.add_actor('ChemicalCountingActor', 'chem_actor')
    chem_actor.attached_to = water_world
    chem_actor.times_to_record = np.logspace(-3, 3, 50)

    kill_actor = sim.add_actor("KillActor", "KillAct")
    kill_actor.attached_to = kill_volume

    # Physics and chemistry
    sim.physics_manager.physics_list_name = "G4EmStandardPhysics"
    sim.chemistry_manager.chemistry_list_name = "G4EmDNAChemistry_option3"
    sim.chemistry_manager.time_step_model = 'IRT'
    water_world.set_track_structure_em_physics("G4EmDNAPhysics_option2")

    # Other settings
    sim.physics_manager.apply_cuts = False
    chem_actor.reaction_counter.active = False
    sim.random_seed = 12345

    sim.run(start_new_process=True)
    print(kill_actor.number_of_killed_particles)

    return chem_actor, sim.chemistry_manager.time_step_model, sim.random_seed


path_base = os.path.join("output", "p_E_dependent")

if __name__ == '__main__':
    energies_MeV = [0.5,1.5,2.5,5,10,15]
    primaries = 100
    particle = 'proton'

    for energy in energies_MeV:
        chem_actor, time_step_model, seed = simulation(energy_MeV=energy, primaries=primaries, particle=particle)
        results = chem_actor.results.get_data()
        print(float(results.recorded_events))

        os.makedirs(path_base, exist_ok=True)
        base = f'{particle}_{energy}MeV_{time_step_model}_{primaries}prim'
        path_to_save = os.path.join(path_base, base + '.json')

        i = 1
        while os.path.exists(path_to_save):
            path_to_save = os.path.join(path_base, f'{base}_{i}.json')
            i += 1

        meta = {
            "particle": particle,
            "energy_MeV": energy,
            "primaries": primaries,
            "time_step_model": time_step_model,
            "chemistry_list": "G4EmDNAChemistry_option3",
            "physics": "G4EmDNAPhysics_option2",
            "time_unit": "ns (Geant4 internal)",
            "seed": seed
        }
        save_out(results, path_to_save, meta)
        print(f'Simulation at {energy} MeV completed')
