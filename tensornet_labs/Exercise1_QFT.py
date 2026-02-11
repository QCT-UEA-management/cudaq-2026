import numpy as np
import os
import subprocess

ts = []
maxbonds = [1, 128]
########################
# --- Exercises ---
# Modify the following routine, such that:
# 1) Observe the influence of using sampling vs. cudaq.get_state() on the run time of different backends. 

########################
# --- QFT ---
for mb in maxbonds:
    nqubits = 3
    method = "qpp-cpu" # tensornet-mps, nvidia, qpp-cpu
    maxbond = mb
    env = os.environ.copy()
    env["CUDAQ_MPS_MAX_BOND"] = f"{maxbond}"
    cmd = [
        "python",
        "QFT.py",
        "--nqubits", f"{nqubits}",
        "--method", f"{method}",
    ]
    completed = subprocess.run(
        cmd,
        env = env, # Subprocess.run is needed because once we import cudaq, CUDAQ_MPS_MAX_BOND cannot be changed during runtime. 
        capture_output=True,
        text=True,
        check=True
    )
    # result: list of printed lines
    result = completed.stdout.strip().splitlines()
    #print(result)
    # assume last printed line is the timing
    t = float(result[-1])
    ts.append(t)

    avg = np.mean(ts)
    print(avg)

