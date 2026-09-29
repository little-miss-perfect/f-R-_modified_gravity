"""
Template for the variables required by a new f(R) scenario.

Copy this directory, rename it according to the new model, and replace
the placeholders below with the quantities appropriate to that model.

The original version of this project was written in FORTRAN, where
initial conditions and model parameters were stored in external .dat
files. The existing Python scenarios retain that organization.

For a new scenario written directly in Python, however, it may be
simpler and clearer to define those values directly in this file.

External data files may still be used if there is a particular reason
to keep numerical data separate from the Python source code.
"""

import numpy as np


# ---------------------------------------------------------------------
# Initial conditions
# ---------------------------------------------------------------------
#
# The program expects seven initial conditions in the following order:
#
#     r0 = [n0, m0, R0, DR0, P0, Ms0, Mb0]
#
# where:
#
#     n0   = initial value of n
#     m0   = initial value of m
#     R0   = initial Ricci scalar
#     DR0  = initial derivative of the Ricci scalar
#     P0   = initial pressure
#     Ms0  = initial scalar mass
#     Mb0  = initial baryonic mass
#
# Replace the placeholders below with the appropriate values for the
# new scenario.


# n0 = ...
# m0 = ...
# R0 = ...
# DR0 = ...
# P0 = ...
# Ms0 = ...
# Mb0 = ...


# Once the values above have been defined, construct the initial
# condition vector:
#
# r0 = np.array(
#     [n0, m0, R0, DR0, P0, Ms0, Mb0],
#     dtype=float
# )


# ---------------------------------------------------------------------
# Matter / physical quantities required by the differential equations
# ---------------------------------------------------------------------
#
# The current Scenario object expects the following quantities.
#
# Define them according to the physical assumptions of the new model.


# rho = ...
# xrho = ...
# T = ...


# ---------------------------------------------------------------------
# Compatibility variable currently required by scenario_data.py
# ---------------------------------------------------------------------
#
# The current scenario loader expects every scenario to expose a
# variable named "mHS".
#
# This name originates in the Hu-Sawicki model and may not have a
# physical meaning for another f(R) model.
#
# Nevertheless, it currently has to be defined because
# shared/scenario_data.py expects it when constructing a Scenario.
#
# If the new model actually uses this quantity, give it its appropriate
# physical value. Otherwise, define a suitable compatibility value until
# the scenario loader is refactored.


# mHS = ...


# ---------------------------------------------------------------------
# Model-specific parameters
# ---------------------------------------------------------------------
#
# Define here any additional constants or parameters required by the
# particular f(R) model implemented in f_functions.py.
#
# Examples from existing scenarios include:
#
#     R_star
#     alpha_mir
#     lambda_staro
#     beta
#     c1
#     c2
#
# Do NOT define these merely because they appear in another scenario.
# Only include parameters that are actually required by the new model.
#
# Examples:
#
# R_star = ...
# alpha = ...
# beta = ...


# ---------------------------------------------------------------------
# Optional use of external data files
# ---------------------------------------------------------------------
#
# If a future scenario should obtain its values from external files
# instead of defining them directly above, the existing scenarios show
# one possible approach using os and pandas.
#
# In that case, imports such as:
#
#     import os
#     import pandas as pd
#
# may be added here as needed.
#
# They are intentionally not imported by this template because a
# Python-native scenario does not require external .dat files.
