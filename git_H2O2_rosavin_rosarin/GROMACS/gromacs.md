# GROMACS MD Simulation

## System Preparation

The molecular dynamics simulation systems were prepared using GROMACS.

---

## 0. Conda Environment Setup

```bash
conda create -n md python=3.11 -y
conda activate md

conda install -c conda-forge ambertools acpype openbabel -y