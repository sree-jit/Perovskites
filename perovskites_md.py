
#!/usr/bin/env python3
"""
Perovskite Molecular Dynamics
ASE + MACE

Example: CsPbBr3

Requires a compatible trained MACE model.
"""

from pathlib import Path

from ase.io import read, Trajectory
from ase.md.langevin import Langevin
from ase.md.velocitydistribution import MaxwellBoltzmannDistribution
from ase import units

from mace.calculators import MACECalculator


INPUT = "output/CsPbBr3_supercell.cif"
MODEL = "input/perovskite_mace.model"

OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

TEMPERATURE = 300.0
TIMESTEP_FS = 1.0
TOTAL_STEPS = 10000


def run_md():

    atoms = read(INPUT)

    calculator = MACECalculator(
        model_paths=MODEL,
        device="cpu"
    )

    atoms.calc = calculator

    MaxwellBoltzmannDistribution(
        atoms,
        temperature_K=TEMPERATURE
    )

    dyn = Langevin(
        atoms,
        timestep=TIMESTEP_FS * units.fs,
        temperature_K=TEMPERATURE,
        friction=0.01 / units.fs
    )

    trajectory = Trajectory(
        OUTPUT / "perovskite_md.traj",
        "w",
        atoms
    )

    dyn.attach(
        trajectory.write,
        interval=10
    )

    dyn.run(TOTAL_STEPS)

    trajectory.close()

    print("MD simulation completed.")


if __name__ == "__main__":

    run_md()
