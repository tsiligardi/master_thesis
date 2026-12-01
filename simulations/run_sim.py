from Gval_sim import time_dep_G
import pickle
import os
import opengate

path_to_save = 'outputs'

if __name__ == '__main__':
    primaries = 20
    energy_loss_min_eV = 10e3

    res = time_dep_G(primaries=primaries, energy_loss_min_eV=energy_loss_min_eV)

    # Summary fields listed in the GATE docs for the 'results' output
    summary = res.results.get_data()
    fields = ['recorded_events', 'chemistry_starts', 'chemistry_stages',
              'reaction_count', 'killed_particles', 'aborted_events',
              'accumulated_primary_energy_loss', 'total_energy_deposit',
              'mean_restricted_let', 'std_restricted_let',
              'species', 'times_to_record']
    summary_dict = {f: getattr(summary, f, None) for f in fields}

    # Dict of structured arrays with fields 'time' and 'count'
    molecule_data = res.molecule_counter.get_data()

    out = {
        'summary': summary_dict,
        'molecule_counter': molecule_data,
        'settings': {
            'particle': 'e-',
            'energy_MeV': 1,
            'primaries': primaries,
            'energy_loss_min_eV': energy_loss_min_eV,
            'gate_version': getattr(opengate, '__version__', 'unknown'),
        },
    }

    os.makedirs(path_to_save, exist_ok=True)
    fname = os.path.join(path_to_save, f'Gval_e-_1MeV_{primaries}prim.pkl')
    with open(fname, 'wb') as f:
        pickle.dump(out, f)
    print('saved to', fname)

