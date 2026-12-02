from Gval_sim import time_dep_G

if __name__ == '__main__':

    actor_10keV = time_dep_G(
        particle='e-',
        energy_MeV=1,
        primaries=100,
        energy_loss_min_eV=10000,
        time_step_model='IRT'
    )

    # Summary diagnostics
    results = actor_10keV.results.get_data()

    print("\n--- SIMULATION DIAGNOSTICS ---")
    print("Total energy deposited:", results.total_energy_deposit)
    print("Accumulated primary energy loss:",
          results.accumulated_primary_energy_loss)
    print("Recorded events:", results.recorded_events)
    print("Killed particles:", results.killed_particles)
    print("Reaction count:", results.reaction_count)

    # Detailed molecule histories
    molecule_data = actor_10keV.molecule_counter.get_data()

    print("\n--- AVAILABLE SPECIES ---")
    print(list(molecule_data.keys()))

    # Hydrated electron history
    species_name = 'e_aq^-1'

    print("\n--- HYDRATED ELECTRON HISTORY ---")

    if species_name in molecule_data:
        electron_data = molecule_data[species_name]

        for time, count in zip(
            electron_data['time'],
            electron_data['count']
        ):
            print(f"Time: {time} | Count: {count}")

    else:
        print(f"{species_name} not found in molecule counter.")

    # All species histories
    print("\n--- ALL SPECIES HISTORIES ---")

    for species, data in molecule_data.items():
        print(f"\nSpecies: {species}")

        for time, count in zip(data['time'], data['count']):
            print(f"Time: {time} | Count: {count}")
    for name in [
    "chemistry_starts",
    "chemistry_stages",
    "pre_time_step_calls",
    "post_time_step_calls",
    "reaction_count",
    "recorded_events",
    "killed_particles",
    "accumulated_primary_energy_loss",
    "total_energy_deposit",]:
        print(f"{name}: {getattr(results, name, 'not available')}")