import numpy as np
import os
import subprocess
import json
import utils

########################
# --- Exercises ---
# Following exercises can be seen as complimentary, you can use them as a framework to make your own observations. 
# Most likely you won't have the time to complete all exercises. Solutions are provided for exercise 1) and 2). 
# Modify the following routine, such that:
# 0) Test the boundaries of memory-demand of statevector- and tensornet backend. 
# 1) Compare the runtime of nvidia vs tensornet-mps backend depending on the amount of maxbonds. 
# 2) Observe the effect of maxbonds on the expectation value (The statevector backend will give you the reference value). 
# 3) Observe the effect on runtime of switching to sampling for getting the expectation value. 
# 4) You can play around with the different Hamiltonians provided in time_evolution.py or define your own Hamiltonians. 

########################
# --- Time evolution ---
maxbonds = [1, 128]
hamiltonian = "short_range" # Options are short_range, long_range, all_to_all
nqubits = 5

######################################
# --- Run reference time evolution ---
method = "qpp-cpu" # Options are tensornet-mps, nvidia, qpp-cpu
nsteps = 1
env = None

cmd = [
    "python",
    "time_evolution.py",
    "--nqubits", f"{nqubits}",
    "--method", f"{method}",
    "--hamiltonian", f"{hamiltonian}",
    "--nsteps", f"{nsteps}",
]
completed = subprocess.run(
    cmd,
    env = env, # Subprocess.run is needed because once we import cudaq, CUDAQ_MPS_MAX_BOND cannot be changed during runtime. 
    capture_output=True,
    text=True,
    check=True
)

# Load and print results from subprocess.run
reference_data = json.loads(completed.stdout)
print(reference_data)

#########################################
# --- Run time evolution for tensornet---
method = "qpp-cpu"
for maxbond in maxbonds:
    method = "qpp-cpu" # Options are tensornet-mps, nvidia, qpp-cpu
    env = os.environ.copy()
    env["CUDAQ_MPS_MAX_BOND"] = f"{maxbond}"
    cmd = [
        "python",
        "time_evolution.py",
        "--nqubits", f"{nqubits}",
        "--method", f"{method}",
        "--hamiltonian", f"{hamiltonian}",
        "--nsteps", f"{nsteps}",
        "--maxbond", f"{maxbond}",
    ]
    completed = subprocess.run(
        cmd,
        env = env, # Subprocess.run is needed because once we import cudaq, CUDAQ_MPS_MAX_BOND cannot be changed during runtime. 
        capture_output=True,
        text=True,
        check=True
    )
    # Load and print results from subprocess.run
    data = json.loads(completed.stdout)
    print(data)


