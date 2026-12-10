import opengate as gate
from utils import save_out
import numpy as np

#Simulation set up
sim = gate.Simulation()

#Define units 
cm = gate.g4_units.cm
MeV = gate.g4_units.MeV
keV = gate.g4_units.keV

#Define world
water_world=sim.world()
water_world.material = 'G4_WATER'
water_world.size = [10*cm]* 3

#Define source
source=sim.add_source('GenericSource','source')
source.particle = 'e-'
source.energy.mono = 1*MeV
source.position.type = 'point'
source.position.translation = [0,0,0]
source.number_of_primaries=100 #Starting with 100 primaries

#Actors
chem_actor=sim.add_actor('ChemicalCountingActor','chem_actor')
chem_actor.attached_to = water_world
chem_actor.times_to_record= np.logspace(-3, 3, 50)

#Set up manag
if __name__=='__init__':
    sim.run()

    