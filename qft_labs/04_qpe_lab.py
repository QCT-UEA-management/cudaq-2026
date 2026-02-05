import cudaq
import numpy as np
from typing import Callable

# 1. Your QFT from earlier (or the IQFT from your example)
@cudaq.kernel
def qft_kernel(qubits: cudaq.qview):
    n = len(qubits)
    for k in range(n):
        h(qubits[k])
        for m in range(k + 1, n):
            angle = (2 * np.pi) / (2 ** (m - k + 1))
            cr1(angle, qubits[m], qubits[k])

# 2. General QPE Kernel
@cudaq.kernel
def generalized_qpe(t: int, n: int, 
                    state_prep: Callable[[cudaq.qview], None], 
                    unitary_op: Callable[[cudaq.qview], None]):
    
    # Allocate all qubits: t counting + n state
    q = cudaq.qvector(t + n)
    counting_reg = q.front(t)
    state_reg = q.back(n)

    # Prepare the eigenstate |u> (acts on n qubits)
    state_prep(state_reg)

    # Superposition on counting qubits
    h(counting_reg)

    # Controlled Unitary iterations
    for i in range(t):
        for _ in range(2**i):
            # Using the functional cudaq.control for better compatibility
            cudaq.control(unitary_op, [counting_reg[i]], state_reg)

    # Inverse QFT
    cudaq.adjoint(qft_kernel, counting_reg)

    # Measure only the counting register
    mz(counting_reg)

# 3. Test Application: 2-qubit state preparation
@cudaq.kernel
def prepare_multi_qubit_state(q: cudaq.qview):
    # Prepare |11>
    x(q[0])
    x(q[1])

@cudaq.kernel
def multi_qubit_unitary(q: cudaq.qview):
    # Apply a T gate to both qubits
    t(q[0])
    t(q[1])

if __name__ == "__main__":
    t_bits = 4
    n_bits = 2 # Scaling to 2 state qubits
    
    print(f"Running QPE with {t_bits} counting bits...")

    #print(cudaq.draw(generalized_qpe, t_bits, n_bits, 
    #                      prepare_multi_qubit_state, multi_qubit_unitary))

    result = cudaq.sample(generalized_qpe, t_bits, n_bits, 
                          prepare_multi_qubit_state, multi_qubit_unitary)
    
    print(f"Resulting counts: {result}")
    
    # Validation
    most_prob = result.most_probable()
    # T-gate on |1> is 1/8 phase. Two T-gates on |11> is 1/8 + 1/8 = 1/4 (0.25)
    print(f"Most probable bitstring: {most_prob}")
    print(f"Estimated phase: {int(most_prob, 2) / (2**t_bits)}")