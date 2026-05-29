# README

## Overview

This repository contains molecular docking and molecular dynamics (MD) simulation workflows used to compare the antioxidant interaction behavior of **rosavin** and **rosarin** toward hydrogen peroxide (H₂O₂). Experimental antioxidant assays indicated that rosavin exhibited stronger antioxidant activity than rosarin. To investigate the molecular basis underlying this difference, computational simulations were performed using docking and MD approaches.

The study focuses on the interaction stability, spatial distribution, and dynamic behavior of H₂O₂ around rosavin and rosarin under identical simulation conditions.

---
  
  ## Hypothesis
  
  Rosavin was hypothesized to exhibit stronger antioxidant-related interactions because it can form more stable intermolecular interactions, including:
  
* hydrogen bonding
* π-related interactions
* persistent non-covalent contacts

These interactions may contribute to improved reactive oxygen species (ROS) stabilization or stronger binding behavior.

In contrast, rosarin was expected to exhibit weaker or more transient interactions because:
  
  * it is structurally smaller
* it is more polar
* it lacks an extended aromatic interaction system

As a result, rosarin may show reduced interaction stability with H₂O₂ compared with rosavin.

---
  
  ## Computational Workflow
  
  ### 1. Structure Preparation
  
  Initial three-dimensional structures of:
  
  * rosavin (CAS: 84954-92-7)
* rosarin (CAS: 84954-93-8)

were obtained from PubChem.

The molecular structures were prepared for docking and MD simulations using standard geometry optimization and topology generation procedures.

---
  
  ### 2. Molecular Docking
  
  Prior to molecular dynamics simulations, molecular docking was performed using AutoDock Vina to generate initial binding poses between H₂O₂ and each ligand.

The following complexes were generated independently:
  
  * rosavin–H₂O₂
* rosarin–H₂O₂

The best-scoring docking conformations were selected as the starting structures for MD simulations.

---
  
  ### 3. Molecular Dynamics Simulations
  
  All MD simulations were carried out using GROMACS.

Each complex was simulated independently under identical thermodynamic conditions, including:
  
  * temperature
* pressure
* solvent environment
* simulation duration

The purpose of the simulations was to compare interaction dynamics between H₂O₂ and each ligand over time.

---
  
  ## Trajectory Analysis
  
  Simulation trajectories were analyzed to evaluate:
  
  * H₂O₂ occupancy around ligand interaction regions
* minimum H₂O₂–ligand distances
* distance distribution profiles
* interaction persistence over simulation time
* comparative interaction stability between systems

Comparative analyses were conducted to assess differences in:
  
  * binding stability
* spatial distribution
* interaction dynamics
* ROS-associated interaction behavior

---
  
  ## Data Analysis and Visualization
  
  All statistical analyses and visualization steps were performed using:
  
  * Python 3.13.12
* PyCharm (version 2025.3.3)

Python libraries were used for:
  
  * trajectory processing
* statistical analysis
* plotting and visualization
* distance distribution analysis

---
  
  ## Expected Interpretation
  
  The simulations are expected to support the experimental observation that rosavin exhibits stronger antioxidant activity than rosarin.

If rosavin maintains:
  
  * shorter average H₂O₂ distances
* higher occupancy near interaction regions
* more stable interaction profiles

this would suggest enhanced stabilization of ROS-related species compared with rosarin.

---
  
  ## Software
  
  * GROMACS
* AutoDock Vina
* PyCharm
* Python 3.13.12

---
  
  ## Notes
  
  This repository is intended for comparative computational analysis of rosavin and rosarin interaction behavior with hydrogen peroxide. The simulations were designed to reproduce identical environmental conditions for both systems to enable direct comparison of interaction stability and dynamics.
