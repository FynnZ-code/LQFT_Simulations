# Lattice Field Theory Simulations

This repository contains numerical implementations of lattice field theory models, starting from simple scalar field theories and progressing toward more advanced methods relevant for lattice QCD.

The main goal is to develop a solid understanding of the numerical algorithms used in modern theoretical physics, including Monte Carlo methods, statistical analysis, and efficient simulation techniques.

---

## Features

* Scalar field theory simulations (e.g. φ⁴ theory)
* Metropolis Monte Carlo algorithm
* Measurement of observables (⟨φ⟩, ⟨φ²⟩, etc.)
* Autocorrelation analysis
* Visualization of simulation results using matplotlib

---

## Motivation

Lattice QCD and related approaches rely heavily on advanced numerical methods. This project serves as a step-by-step exploration of:

* Markov Chain Monte Carlo (MCMC)
* Lattice discretization of quantum field theories
* Statistical error analysis
* Algorithmic efficiency and scaling

---

## Structure

* `core/` – basic simulation components (action, updates, lattice handling)
* `analysis/` – measurement and statistical tools
* `plots/` – visualization scripts
* `experiments/` – standalone simulations and tests

---

## Getting Started

### Requirements

* Python 3.x
* NumPy
* Matplotlib

Install dependencies:

```bash
pip install numpy matplotlib
```

### Run a simulation

```bash
python main.py
```

## Next Steps

* Implementation of Hybrid Monte Carlo (HMC)
* Correlation functions and mass extraction
* Finite-size scaling analysis
* Exploration of machine learning methods for sampling
* Abstraction of program components
* More complex fields like spinor fields


---

## License

MIT License
