
#!/usr/bin/env python3
"""
Perovskite Crystal Structure Generator
======================================

Example: Cubic CsPbBr3

Structure:
ABX3 perovskite

A-site: Cs
B-site: Pb
X-site: Br

Software:
ASE, NumPy

Tasks:
1. Generate cubic perovskite structure.
2. Construct periodic supercell.
3. Export CIF and XYZ structures.
4. Prepare a starting geometry for DFT.
"""

from pathlib import Path
import numpy as np

from ase import Atoms
from ase.io import write


# ==========================================
# 1. CONFIGURATION
# ==========================================

MATERIAL = "CsPbBr3"

A_SITE = "Cs"
B_SITE = "Pb"
X_SITE = "Br"

LATTICE_CONSTANT = 5.87  # Angstrom; illustrative starting value

SUPERCELL = (2, 2, 2)

OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)


# ==========================================
# 2. BUILD CUBIC ABX3 STRUCTURE
# ==========================================

def build_perovskite():

    symbols = [
        A_SITE,
        B_SITE,
        X_SITE,
        X_SITE,
        X_SITE
    ]

    scaled_positions = [
        [0.0, 0.0, 0.0],  # A-site
        [0.5, 0.5, 0.5],  # B-site
        [0.5, 0.5, 0.0],  # X-site
        [0.5, 0.0, 0.5],
        [0.0, 0.5, 0.5]
    ]

    cell = np.eye(3) * LATTICE_CONSTANT

    atoms = Atoms(
        symbols=symbols,
        scaled_positions=scaled_positions,
        cell=cell,
        pbc=True
    )

    return atoms


# ==========================================
# 3. SUPERCELL GENERATION
# ==========================================

def generate_supercell(atoms):

    supercell = atoms.repeat(SUPERCELL)

    return supercell


# ==========================================
# 4. STRUCTURE EXPORT
# ==========================================

def export_structures(atoms):

    write(
        OUTPUT / f"{MATERIAL}_unitcell.cif",
        atoms
    )

    supercell = generate_supercell(atoms)

    write(
        OUTPUT / f"{MATERIAL}_supercell.cif",
        supercell
    )

    write(
        OUTPUT / f"{MATERIAL}_supercell.xyz",
        supercell
    )

    print("Material:", MATERIAL)
    print("Unit cell atoms:", len(atoms))
    print("Supercell atoms:", len(supercell))
    print("Chemical formula:", supercell.get_chemical_formula())

    print("Cell dimensions:")
    print(supercell.cell)

    return supercell


# ==========================================
# 5. MAIN
# ==========================================

if __name__ == "__main__":

    structure = build_perovskite()

    supercell = export_structures(structure)

    print("\nPerovskite structure generation completed.")
