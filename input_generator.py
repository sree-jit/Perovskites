
#!/usr/bin/env python3
"""
Quantum ESPRESSO Input Generator
Perovskite Geometry Optimization

Example: CsPbBr3
"""

from pathlib import Path
from ase.io import read

INPUT = Path("output/CsPbBr3_supercell.cif")
OUTPUT = Path("output")

PSEUDO_DIR = Path("input/pseudopotentials")

PSEUDOS = {
    "Cs": "Cs.pbe-spn-kjpaw_psl.1.0.0.UPF",
    "Pb": "Pb.pbe-dn-kjpaw_psl.1.0.0.UPF",
    "Br": "Br.pbe-n-kjpaw_psl.1.0.0.UPF"
}

MASSES = {
    "Cs": 132.905,
    "Pb": 207.2,
    "Br": 79.904
}

def generate_input():

    atoms = read(INPUT)

    elements = sorted(set(atoms.get_chemical_symbols()))

    nat = len(atoms)

    content = f"""
&CONTROL
 calculation = 'vc-relax',
 prefix = 'cspbbr3',
 outdir = './tmp',
 pseudo_dir = '{PSEUDO_DIR.resolve()}',
 tstress = .true.,
 tprnfor = .true.,
/
&SYSTEM
 ibrav = 0,
 nat = {nat},
 ntyp = {len(elements)},
 ecutwfc = 60,
 ecutrho = 480,
 occupations = 'fixed',
/
&ELECTRONS
 conv_thr = 1.0d-8,
/
&IONS
 ion_dynamics = 'bfgs',
/
&CELL
 cell_dynamics = 'bfgs',
 press = 0.0,
/

ATOMIC_SPECIES
"""

    for element in elements:

        content += (
            f"{element} {MASSES[element]} "
            f"{PSEUDOS[element]}\n"
        )

    content += "\nCELL_PARAMETERS angstrom\n"

    for vector in atoms.cell.array:

        content += (
            f"{vector[0]:.10f} "
            f"{vector[1]:.10f} "
            f"{vector[2]:.10f}\n"
        )

    content += "\nATOMIC_POSITIONS crystal\n"

    for atom, position in zip(
        atoms,
        atoms.get_scaled_positions()
    ):

        content += (
            f"{atom.symbol} "
            f"{position[0]:.10f} "
            f"{position[1]:.10f} "
            f"{position[2]:.10f}\n"
        )

    content += """
K_POINTS automatic
2 2 2 0 0 0
"""

    filename = OUTPUT / "cspbbr3_vcrelax.in"

    filename.write_text(content)

    print("QE input generated:", filename)


if __name__ == "__main__":

    generate_input()
