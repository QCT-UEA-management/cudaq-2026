
# Lab 02 — Building the Full Quantum Fourier Transform (QFT)

In this lab, you construct the **full Quantum Fourier Transform (QFT)** by composing reusable building blocks. Instead of implementing the entire circuit monolithically, the QFT is assembled from smaller unitary blocks (U_k), illustrating both the mathematical structure of the QFT and best practices for writing modular CUDA-Q kernels.

---

## CUDA-Q API elements used in this lab

### Reusable kernels and `cudaq.qview`

The kernel `apply_Uk` is written as a **pure device kernel** that operates on an existing quantum register passed as a `cudaq.qview`. This allows the same QFT block (U_k) to be reused inside other kernels without re-allocating qubits.

Key idea:

* `cudaq.qvector(n)` allocates qubits
* `cudaq.qview` provides a view onto already-allocated qubits

---

### Kernel composition

The kernel `qft` allocates and prepares the quantum register, then applies:
$$
\mathrm{QFT} = U_{n-1} \cdots U_1 U_0
$$
by calling `apply_Uk` inside a loop. This demonstrates structured kernel composition in CUDA-Q.



## Activity A — Inspect the composed QFT circuit

Execute the script and examine the circuit produced by `cudaq.draw`. Identify the repeating structure corresponding to each (U_k) block and verify that:

* each qubit receives exactly one Hadamard gate,
* controlled phase rotations are applied only from qubits with higher indices,

Explore how the circuit structure changes when the number of qubits increases.

---


## Activity B — Modify the input state

Change `input_state` to different computational basis states, such as:

* a single excitation (e.g., `[0, 1, 0]`)
* all ones
* alternating bits

Predict how the QFT output changes for different input basis states, and verify your predictions by inspecting the circuit and reasoning about how phases accumulate. Identify the initial basis state for which the QFT produces an identical superposition of all basis states, and explain why this occurs.



