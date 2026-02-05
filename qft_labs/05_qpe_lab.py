import os
import numpy as np
import cudaq
import openfermion
import openfermionpyscf
from openfermion.transforms import jordan_wigner, get_fermion_operator
from typing import Callable


# Pyscf reference
import pyscf
from pyscf import gto, scf, fci

# 1. Define the molecule
mol = gto.Mole()
mol.unit = 'A'
mol.atom = [('H', (0., 0., 0.)), ('H', (0., 0., 0.74))]
mol.basis = 'sto-3g'  # A minimal basis set
mol.build()

# 2. Nuclear Repulsion Energy
nuc_energy = mol.energy_nuc()

# 3. Hartree-Fock (HF) Calculation
mf = scf.RHF(mol)
hf_energy = mf.kernel()

# 4. Full Configuration Interaction (FCI) Calculation
cisolver = fci.FCI(mf)
fci_energy = cisolver.kernel()[0]

print("-" * 30)
print(f"Nuclear Repulsion Energy: {nuc_energy:.10f} a.u.")
print(f"Total HF Energy:          {hf_energy:.10f} a.u.")
print(f"Total FCI Energy:         {fci_energy:.10f} a.u.")
print(f"Correlation Energy:       {(fci_energy - hf_energy):.10f} a.u.")


@cudaq.kernel
def qft_kernel(qubits: cudaq.qview):
    n = len(qubits)
    for k in range(n):
        h(qubits[k])
        for m in range(k + 1, n):
            angle = (2 * np.pi) / (2 ** (m - k + 1))
            cr1(angle, qubits[m], qubits[k])

@cudaq.kernel
def evolution(qubits: cudaq.qview, coeffs: list[float], paulis: list[cudaq.pauli_word]):
    dt = 0.1
    for i in range(len(coeffs)):
        exp_pauli(coeffs[i] * dt, qubits, paulis[i])

@cudaq.kernel
def generalized_qpe(t: int, n: int, 
                    coeffs: list[float], 
                    paulis: list[cudaq.pauli_word]):
    
    q = cudaq.qvector(t + n)
    counting_reg = q.front(t)
    state_reg = q.back(n)
    
    x(state_reg[0])
    x(state_reg[1])
    #h(state_reg)
    h(counting_reg)

    for i in range(t):
        for _ in range(2**i):
            cudaq.control(evolution, [counting_reg[i]], state_reg, coeffs, paulis)

    cudaq.adjoint(qft_kernel, counting_reg)
    mz(counting_reg)

def construct_hamiltonian():
    geometry = [('H', (0., 0., 0.)), ('H', (0., 0., 0.74))]
    molecule = openfermionpyscf.run_pyscf(openfermion.MolecularData(geometry, 'sto3g', 1, 0))
    molecular_hamiltonian = molecule.get_molecular_hamiltonian()
    fermion_hamiltonian = get_fermion_operator(molecular_hamiltonian)
    qubit_hamiltonian = jordan_wigner(fermion_hamiltonian)
    return qubit_hamiltonian

qubit_ham = construct_hamiltonian()
spin_ham = cudaq.SpinOperator(qubit_ham)
qubit_set = {0, 1, 2, 3}
spin_ham = spin_ham.canonicalize(qubit_set)

h_coeffs = []
h_words = []
for term in spin_ham:
    h_coeffs.append(float(term.evaluate_coefficient().real))
    h_words.append(cudaq.pauli_word(term.get_pauli_word()))

t_bits = 12
n_bits = 4

result = cudaq.sample(generalized_qpe, t_bits, n_bits, h_coeffs, h_words, shots_count=2000)

# Postprocessing of results 
counts = result.values()
total_samples = sum(counts)

energies = []
probabilities = []

dt = 0.1

#print(f"{'Bitstring':<12} {'Phase':<10} {'Energy (Ha)':<15} {'Probability'}")
#print("-" * 50)


# =========================
# Plot QPE energy spectrum
# =========================
import matplotlib.pyplot as plt
from collections import defaultdict

# Correct energy unwrapping (U = exp(+i H dt))
def phase_to_energy(phase, dt):
    E = (2*np.pi/dt) * phase
    if phase > 0.5:
        E = (2*np.pi/dt) * (phase - 1.0)
    return E

# Accumulate probability per energy value
energy_prob = defaultdict(float)

for bitstring, count in result.items():
    k = int(bitstring, 2)
    phase = k / (2**t_bits)
    E = phase_to_energy(phase, dt)
    p = count / total_samples
    energy_prob[E] += p

# Sort energies
energies_sorted = np.array(sorted(energy_prob.keys()))
probs_sorted = np.array([energy_prob[E] for E in energies_sorted])

# QPE energy resolution (bin width)
dE = 2*np.pi / (dt * 2**t_bits)

plt.figure()
probs_plot = np.clip(probs_sorted, 1e-6, None)
plt.bar(energies_sorted, probs_plot, width=0.8*dE, align='center', label='QPE samples')
plt.yscale('log')
window = 0.5  # Ha on each side
plt.xlim(fci_energy - window, fci_energy + window)
plt.axvline(fci_energy, linestyle='--', color='black', label='FCI')

plt.xlabel("Energy (Ha)")
plt.ylabel("Probability")
plt.title("QPE Energy Spectrum")
plt.legend()
plt.tight_layout()
plt.savefig('qpe_energies.png', dpi=300)


idx_peak = np.argmax(probs_sorted)
E_peak = energies_sorted[idx_peak]
P_peak = probs_sorted[idx_peak]
print("Peak energy (Ha):", E_peak, "with probability:", P_peak)


