# `material_and_methods.md`

```md
# Materials and Methods

## Molecular Docking and Molecular Dynamics Simulations

Molecular dynamics (MD) simulations of rosavin–H₂O₂ and rosarin–H₂O₂ complexes were performed using GROMACS to compare their interaction behaviors under identical thermodynamic conditions, including temperature and pressure.

The initial three-dimensional structures of rosavin and rosarin were obtained from PubChem:
  
  - rosavin (CAS: 84954-92-7)
- rosarin (CAS: 84954-93-8)

The molecular structures were subsequently prepared for molecular docking and MD simulations.

Prior to MD simulations, molecular docking was carried out using AutoDock Vina to generate initial binding poses between H₂O₂ and each ligand. The best-scoring docking conformations were selected as the starting structures for subsequent MD simulations.

The following complexes were independently simulated:
  
  - rosavin–H₂O₂
- rosarin–H₂O₂

All simulations were conducted under identical temperature and pressure conditions to enable direct comparison between the two systems.

Trajectory analyses were performed to evaluate:
  
  - H₂O₂ occupancy around ligand interaction regions
- minimum H₂O₂–ligand distances
- distance distribution profiles over simulation time

Comparative analyses between the rosavin and rosarin systems were conducted to assess differences in:
  
  - H₂O₂ binding stability
- spatial distribution
- interaction dynamics

All statistical analyses and data visualizations were performed using Python (version 3.13.12) within the PyCharm IDE (version 2025.3.3).
```
