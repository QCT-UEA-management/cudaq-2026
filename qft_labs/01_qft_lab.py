import cudaq
import numpy as np

@cudaq.kernel
def prepare_basis_state(input_state: list[int]):
    """
    Prepare a computational basis state |input_state> using X gates.
    Returns its simulator state via cudaq.get_state(prepare_basis_state, ...).
    """
    n = len(input_state)
    q = cudaq.qvector(n)
    for i in range(n):
        if input_state[i] == 1:
            x(q[i])

@cudaq.kernel
def Uk_kernel(init_state: cudaq.State, k: int):
    """
    Apply the QFT unitary block U_k (book indexing) to a *pre-prepared* state.
    """
    q = cudaq.qvector(init_state)  # allocate qubits from an existing cudaq.State

    h(q[k])
    n = len(q)
    for m in range(k + 1, n):
        angle = (2 * np.pi) / (2 ** (m - k + 1))
        cr1(angle, [q[m]], q[k])

# --- Choose backend
cudaq.set_target("qpp-cpu")  # or "nvidia"

# --- Input and target
input_state = [1, 1, 0, 0]
target_state = 0

# Prepare the initial state elsewhere:
init_state = cudaq.get_state(prepare_basis_state, input_state)

# Draw + execute Uk on that initial state
print(cudaq.draw(Uk_kernel, init_state, target_state))

state = cudaq.get_state(Uk_kernel, init_state, target_state)

if state.is_on_gpu():
    print("==> Running on GPU.")

print("\nSelected amplitudes:\n")
bitstrings = ["0000", "0100", "1000", "1100"]
amps = state.amplitudes(bitstrings)

for b, amp in zip(bitstrings, amps):
    print(f"|{b}>: {amp}   (p={abs(amp)**2:.6g})")
