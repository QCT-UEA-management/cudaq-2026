import cudaq
import numpy as np
import itertools
from typing import List

# Prepare a computational basis state |input_state>
@cudaq.kernel
def prepare_basis_state(input_state: List[int]):
    n = len(input_state)
    q = cudaq.qvector(n)
    for i in range(n):
        if input_state[i] == 1:
            x(q[i])

# QFT building block U_k (acts on an existing register)
@cudaq.kernel
def apply_Uk(qubits: cudaq.qview, k: int):
    n = len(qubits)

    h(qubits[k])

    for m in range(k + 1, n):
        angle = (2 * np.pi) / (2 ** (m - k + 1))
        cr1(angle, [qubits[m]], qubits[k])

# Full QFT circuit operating on an already-prepared state
@cudaq.kernel
def qft(init_state: cudaq.State):
    qubits = cudaq.qvector(init_state)
    n = len(qubits)

    for k in range(n):
        apply_Uk(qubits, k)

    # Final bit-reversal (standard QFT convention)
    for i in range(n // 2):
        swap(qubits[i], qubits[n - i - 1])


if __name__ == "__main__":
    # Select execution backend
    cudaq.set_target("qpp-cpu")  # or "nvidia"

    # Example input basis state
    input_state = [0, 1, 1]

    # Prepare the initial state in a separate kernel
    init_state = cudaq.get_state(prepare_basis_state, input_state)

    # Visualize the QFT circuit acting on the prepared state
    print(cudaq.draw(qft, init_state))

    # Execute QFT and fetch the resulting statevector
    state = cudaq.get_state(qft, init_state)

    print("\nAmplitudes:\n")
    n = len(input_state)
    bitstrings = ["".join(bits) for bits in itertools.product("01", repeat=n)]
    amps = state.amplitudes(bitstrings)

    for b, amp in zip(bitstrings, amps):
        print(f"|{b}>: {amp}   (p={abs(amp)**2:.6g})")
