import cudaq
import numpy as np
from typing import List

# Reusable QFT block U_k (pure device kernel): acts on an existing register.
@cudaq.kernel
def apply_Uk(qubits: cudaq.qview, k: int):
    n = len(qubits)

    # Hadamard on target qubit k
    h(qubits[k])

    # Controlled phase rotations onto qubit k from qubits m>k
    for m in range(k + 1, n):
        angle = (2 * np.pi) / (2 ** (m - k + 1))
        cr1(angle, [qubits[m]], qubits[k])

# Entry-point kernel: allocates, prepares |input_state>, then applies QFT = U_{n-1}...U_0
@cudaq.kernel
def qft(input_state: List[int]):
    n = len(input_state)
    qubits = cudaq.qvector(n)

    # Prepare computational basis state
    for i in range(n):
        if input_state[i] == 1:
            x(qubits[i])  # type: ignore

    # Apply U_0, U_1, ..., U_{n-1}
    for k in range(n):
        apply_Uk(qubits, k)

    # Optional (but standard) final bit-reversal via swaps
    for i in range(n // 2):
        swap(qubits[i], qubits[n - i - 1])


if __name__ == "__main__":
    cudaq.set_target("nvidia")

    input_state = [1, 0, 0]
    print(cudaq.draw(qft, input_state))
