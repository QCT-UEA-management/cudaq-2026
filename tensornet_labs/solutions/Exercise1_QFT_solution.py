import numpy as np
import os
import subprocess
import json

ts = []
maxbonds = [1, 128]
########################
# --- Solution ---
# Modify the following routine, such that:
# 1) Compute the fidelity of the states obtained via tensornet-mps and statevector reference.depending on different maxbonds. Make the necessary modifications to the code in Exercise1_QFT.py and QFT.py. 


########################
# --- QFT ---
data = []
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
        "--maxbond", f"{maxbond}",
    ]
    completed = subprocess.run(
        cmd,
        env = env, # Subprocess.run is needed because once we import cudaq, CUDAQ_MPS_MAX_BOND cannot be changed during runtime. 
        capture_output=True,
        text=True,
        check=True
    )

    result = json.loads(completed.stdout)
    result["statevector"] = np.array(
    [complex(z["real"], z["imag"]) for z in result["statevector"]],
    dtype=complex
)
    data.append(result)


########################
# --- Reference data ---
method = "qpp-cpu" # nvidia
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

reference_data = json.loads(completed.stdout)
reference_data["statevector"] = np.array(
    [complex(z["real"], z["imag"]) for z in reference_data["statevector"]],
    dtype=complex
)

##########################
# --- Compute fidelity ---
phi_ref = reference_data["statevector"]
print(f"reference-runtime: {reference_data['runtime']}\n")
for i in data:
    print(f"Method: {i['method']}, maxbonds: {i['maxbond']}")
    phi = i["statevector"]
    fidelity = np.abs(np.vdot(phi_ref, phi))**2
    print(f"fidelity: {fidelity}")
    print(f"Runtime: {i['runtime']}\n")

