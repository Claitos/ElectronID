## Bayesian method for DIS Electron ID for ePIC experiment

Repo used as development codebase for project on scattered electron ID using Bayesian PID methods.
Assumes running in current EIC shell environemnt and uses edm4eic data_model.

### Analysis overview

- **MC loop (`eID_MC.py`):** Matches reconstructed particles to the truth scattered electron and builds signal and background distributions for transverse momentum, E_cal-to-P_track ratio, isolation energy threshold for Calorimeter cluster, and PID likelihood for PID detectors.
- **Reconstructed loop (`eID_Rec.py`):** Uses those MC distributions in a Bayesian calculation to assign each selected reconstructed particle a scattered-electron probability.
- **Save Podio hist (`plot_podio.py`):** Saves a lot of histrograms about different raw podio collections used in the original Data Set. Usually for my initial developement and just messing around 
- **Plot Output (`plot_hists.py`):** Plot histograms procued by all other scirpts. Defines nice plotting routines

