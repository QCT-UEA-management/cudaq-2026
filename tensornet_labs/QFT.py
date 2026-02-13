import cudaq
import numpy as np
import time
from typing import List
import argparse
import json

p = argparse.ArgumentParser()
p.add_argument('-n', '--nqubits', type=int, required=True, help='number of qubits')
p.add_argument('-m', '--method', type=str, required=True, help='Sets CUDAQ method, e.g. nvidia for state-vector or tensornet-mps.')
p.add_argument('-mbond', '--maxbond', type=int, required=False, help='CUDAQ tensornet-mps maxbonds parameter.')
args = p.parse_args()

nqubits = args.nqubits
method = args.method
maxbond = args.maxbond

cudaq.set_target(method)

@cudaq.kernel
def quantum_fourier_transform(input_state: List[int]):
    '''Args:
    input_state (list[int]): specifies the input state to be Fourier transformed.  '''

    qubit_count = len(input_state)

    # Initialize qubits.
    qubits = cudaq.qvector(qubit_count)

    # Initialize the quantum circuit to the initial state.
    for i in range(qubit_count):
        if input_state[i] == 1:
            x(qubits[i])

    # Apply Hadamard gates and controlled rotation gates.
    for i in range(qubit_count):
        h(qubits[i])
        for j in range(i + 1, qubit_count):
            angle = (2 * np.pi) / (2**(j - i + 1))
            cr1(angle, [qubits[j]], qubits[i])

np.random.seed(0)
state = np.random.randint(0, 2, nqubits).tolist()
kernel = quantum_fourier_transform(state)
t0 = time.perf_counter()
state = cudaq.get_state(quantum_fourier_transform, state)
t1 = time.perf_counter()

runtime = t1-t0
state = np.array(state)

output = {
    "method": method,
    "maxbond": maxbond, 
    "statevector": [
        {"real": float(z.real), "imag": float(z.imag)}
        for z in state
    ],
    "runtime": float(runtime)
}

print(json.dumps(output)) # Take care that this is the only printed object, if it is not, json.loads will throw an error. 