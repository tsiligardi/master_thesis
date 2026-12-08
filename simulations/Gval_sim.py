
import opengate as gate
import numpy as np
from opengate.actors.filters import GateFilterBuilder

def simple_G_sim(particle='e-',energy_MeV=1,primaries=1,energy_loss_min_eV=None,time_step_model='IRT',seed=None,cores=1,distance_cut_um=None):
    #Defining units
    cm=gate.g4_units.cm
    MeV=gate.g4_units.MeV
    eV=gate.g4_units.eV
    um=gate.g4_units.um

    #Set up simulation
    sim = gate.Simulation()
    sim.physics_manager.physics_list_name = "G4EmStandardPhysics"
    sim.chemistry_manager.chemistry_list_name = "G4EmDNAChemistry_option3"
    sim.chemistry_manager.time_step_model = time_step_model

    #Setting up a volume of 1cm^3
    water_box = sim.add_volume("Box", "water_box")
    water_box.material = "G4_WATER"
    water_box.size = [1 * cm] * 3
    water_box.set_track_structure_em_physics("G4EmDNAPhysics_option2")

    sample_times_ns = np.logspace(-3, 3, 50)

    #Adding a source at the centre of the cube
    source=sim.add_source('GenericSource',particle)
    source.number_of_primaries=primaries
    source.particle=particle
    source.energy.mono=energy_MeV*MeV
    source.position.type='point'
    source.position.translation=[0*cm,0*cm,0*cm]

    #Add a chemistry actor
    chem_actor=sim.add_actor('ChemicalCountingActor','chem_actor')
    chem_actor.attached_to = water_box
    chem_actor.times_to_record = sample_times_ns
    #energy cut-offs
    if (energy_loss_min_eV is not None) and (energy_loss_min_eV < energy_MeV*MeV/eV):
        chem_actor.energy_loss_min = energy_loss_min_eV * eV

    if distance_cut_um:
        #Defining a killing volume
        kill_slab=sim.add_volume("Box",'kill_slab')
        kill_slab.mother = water_box.name #The kill slab is a sub volume of the bigger water box
        kill_slab.material = "G4_WATER"
        thickness=0.1*um #thicnkess <<L
        kill_slab.size = [0.9*cm,0.9*cm,thickness]
        kill_slab.translation = [0,0,distance_cut_um*um+ thickness/2]
        #fixing the direction of the source, to make sure that it actually moves towards the slab
        source.direction.type = "momentum"
        source.direction.momentum = [0, 0, 1]
        #add a kill actor
        kill_actor = sim.add_actor("KillActor", "KillAct")
        kill_actor.attached_to = kill_slab
        F = GateFilterBuilder()
        kill_actor.filter = (F.ParticleName == particle) #Kills only this type of particle.
            
    sim.physics_manager.apply_cuts = False #removing cut
    chem_actor.reaction_counter.active = False #otherwise bug in Genat4DNA
    #fixing the seed
    if seed is not None:
        sim.random_seed=seed
    sim.number_of_threads = cores #set number of threads 
    sim.run(start_new_process=True)
    return chem_actor


