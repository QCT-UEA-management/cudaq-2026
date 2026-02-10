import cudaq
from cudaq import spin
import time

def plot_time_boxplot(time1, time2, title="Time Comparison", y_label="Time [s]",
                      label1="short range", label2="long range"):
    plt.figure(figsize=(8,5))
    
    # Create boxplot with custom labels
    plt.boxplot([time1, time2], labels=[label1, label2], patch_artist=True)
    
    # Styling
    plt.ylabel(y_label)
    plt.title(title)
    plt.grid(True, linestyle='--', alpha=0.5)
    
    # Save the figure
    plt.savefig("time_boxplot.png", dpi=300)
    n_qubits
    plt.show()

def construct_1D_TFIM(n_qubits, J, h):
    H = 0
    for i in range(n_qubits):
        next_i = (i + 1) % n_qubits  # Periodic boundary conditions
        H += -J * spin.z(i) * spin.z(next_i)
        H += -h * spin.x(i)
    return H

def long_range_TFIM(n_qubits, J, h):
    H = 0
    half = n_qubits // 2

    for i in range(n_qubits):
        nn = (i + 1) % n_qubits
        lr = (i + half) % n_qubits

        H += -J * spin.z(i) * spin.z(nn)
        H += -J * spin.z(i) * spin.z(lr)
        H += -h * spin.x(i)

    return H

def all_to_all_ZZ(n_qubits, J, h):
    H = 0
    for i in range(n_qubits):
        H += -h * spin.x(i)
        for j in range(i + 1, n_qubits):
            H += -J * spin.z(i) * spin.z(j)
    return H

def exp_kernel(kernel, n_qubits, qreg, H, dt):
    ''''
    This function appends the exponentiation of each term in the Hamiltonian H
    '''
    for term in H:
        coeff = term.evaluate_coefficient().real
        word  = term.get_pauli_word(pad_identities=n_qubits)
        kernel.exp_pauli(coeff*dt, qreg, word) # This already applies exp(i*coeff*word)

def exp_kernel_mps(kernel, n_qubits, qreg, H, dt):
    """
    MPS-friendly Trotter step for a 1D TFIM-like Hamiltonian.
    """

    x_terms = []
    zz_terms = []

    # --- classify terms ---
    for term in H:
        coeff = term.evaluate_coefficient().real
        word = term.get_pauli_word(pad_identities=n_qubits)

        if word.count("X") == 1:
            x_terms.append((coeff, word))
        elif word.count("Z") == 2:
            zz_terms.append((coeff, word))

    # --- layer 1: all X rotations (no entanglement growth) ---
    for coeff, word in x_terms:
        kernel.exp_pauli(coeff * dt, qreg, word)

    # --- layer 2: ZZ on even bonds ---
    for coeff, word in zz_terms:
        sites = [i for i, p in enumerate(word) if p == "Z"]
        i, j = sites
        if (i % 2) == 0:
            kernel.exp_pauli(coeff * dt, qreg, word)

    # --- layer 3: ZZ on odd bonds ---
    for coeff, word in zz_terms:
        sites = [i for i, p in enumerate(word) if p == "Z"]
        i, j = sites
        if (i % 2) == 1:
            kernel.exp_pauli(coeff * dt, qreg, word)

def prepare_initial_state(kernel, n_qubits, qreg):
    kernel.h(qreg[0])
    for i in range(1, n_qubits):
        kernel.cx(qreg[0], qreg[i])

def get_expectation(kernel, H, method="nvidia"):
    times = []
    cudaq.set_target("qpp-cpu")
    if method == "tensornet-mps":
        cudaq.set_target("tensornet-mps")
    t0 = time.perf_counter()
    expectation = cudaq.observe(kernel, H).expectation()
    t1 = time.perf_counter()
    times.append(t1 - t0)
    return {"times": times, "exp": expectation}