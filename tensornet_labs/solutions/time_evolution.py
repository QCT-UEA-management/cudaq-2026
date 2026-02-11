from os import times
import os
import numpy as np
import time
import matplotlib.pyplot as plt
import cudaq
from cudaq import spin
from utils import *
import argparse
import json

p = argparse.ArgumentParser()
p.add_argument('-n', '--nqubits', type=int, required=True, help='number of qubits')
p.add_argument('-m', '--method', type=str, required=True, help='Sets CUDAQ method, e.g. nvidia for state-vector or tensornet-mps.')
p.add_argument('-ham', '--hamiltonian', type=str, required=True, help='Sets the type of spin-Hamiltonian.')
p.add_argument('-nst', '--nsteps', type=int, required=True, help='Sets the amount of timesteps.')
p.add_argument('-mbond', '--maxbond', type=int, required=False, help='CUDAQ tensornet-mps maxbonds parameter.')

args = p.parse_args()

nqubits = args.nqubits
method = args.method
hamiltonian = args.hamiltonian
maxbond = args.maxbond

cudaq.set_target(method)


# Parameters
J = 1.0             # Interaction strength
h = 1.0             # Transverse field
nsteps = 1         # timesteps
dt = 0.1            # time

###
### Construct Hamiltonians ###
###

if hamiltonian == "short_range":
    H=construct_1D_TFIM(nqubits, J, h)
if hamiltonian == "long_range":
    H=long_range_TFIM(nqubits, J, h)
if hamiltonian == "all_to_all":
    H=all_to_all_ZZ(nqubits, J, h)

def time_evolution(nqubits, H, dt, nsteps, method="nvidia"):

    ########################################
    # --- Construct kernel for initial state preparation ---
    kernel = cudaq.make_kernel()
    qreg = kernel.qalloc(nqubits)
    prepare_initial_state(kernel, nqubits, qreg)

    ########################################
    # --- Construct kernel for timesteps ---
    if method == "tensornet-mps":
        for i in range(nsteps):
            exp_kernel_mps(kernel, nqubits, qreg, H, dt)
    for i in range(nsteps): 
        exp_kernel(kernel, nqubits, qreg, H, dt)

    ################################################################
    # --- compute expectation and return other benchmark metrics ---
    output = get_expectation(kernel, H, method=method)
    output["nqubits"] = nqubits
    return output

output = time_evolution(nqubits, H, dt, nsteps, method=method)
output["maxbond"] = maxbond

print(json.dumps(output)) # Take care that this is the only printed object, if it is not, json.loads will throw an error. 