
#!/usr/bin/env python3
"""
Perovskite Defect Formation Energy Calculator

Example: Bromide vacancy in CsPbBr3.

Energy convention:
n_i = N_defect - N_bulk

Positive n_i means atoms added.
Negative n_i means atoms removed.

For a neutral bromide vacancy:
n_Br = -1
"""

def defect_formation_energy(
    defect_energy,
    bulk_energy,
    chemical_potential_changes,
    charge=0,
    fermi_level=0.0,
    vbm=0.0,
    potential_alignment=0.0,
    correction_energy=0.0
):

    chemical_term = sum(
        count * chemical_potential
        for count, chemical_potential
        in chemical_potential_changes.values()
    )

    formation_energy = (
        defect_energy
        - bulk_energy
        - chemical_term
        + charge * (
            fermi_level
            + vbm
            + potential_alignment
        )
        + correction_energy
    )

    return formation_energy


if __name__ == "__main__":

    # Illustrative energies only, in eV.
    E_defect = -500.0
    E_bulk = -510.0

    # Br removed from the defective supercell.
    chemical_potentials = {
        "Br": (-1, -2.0)
    }

    energy = defect_formation_energy(
        E_defect,
        E_bulk,
        chemical_potentials
    )

    print("Perovskite Defect Analysis")
    print("--------------------------")
    print(f"Defect formation energy: {energy:.4f} eV")
