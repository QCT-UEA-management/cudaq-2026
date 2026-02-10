import numpy as np
import os
import subprocess

ts = []
maxbonds = [1, 128]
########################
# --- Exercises ---
#Modify the following routine, such that:
#0) Test the boundaries of memory-demand of statevector- and tensornet backend. 
#1) Compare the runtime of nvidia vs tensornet-mps backend depending on the amount of maxbonds. 
#2) Observe the effect of maxbonds on the expectation value (The statevector backend will give you the reference value). 
#3) Observe the effect on runtime of switching to sampling for getting the expectation value. 
#4) Play around with the different Hamiltonians provided in time_evolution.py or define your own Hamiltonians. 

########################
# --- Time evolution ---
ts = []
maxbonds = [1, 128]
hamiltonians = ["all_to_all"]

for ham in hamiltonians:
    for maxbond in maxbonds:
        nqubits = 5
        method = "qpp-cpu" # tensornet-mps, nvidia, qpp-cpu
        nsteps = 1
        hamiltonian = ham # Options are short_range, long_range, all_to_all

        env = os.environ.copy()
        env["CUDAQ_MPS_MAX_BOND"] = f"{maxbond}"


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
        # result: list of printed lines
        result = completed.stdout.strip()#.splitlines()
        print(eval(result))
        print(eval(result)["times"])
        # assume last printed line is the timing

