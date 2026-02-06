# Lab 01 — Exploring a QFT Building Block U_k

This lab studies a single Quantum Fourier Transform block `U_k`:
- prepares a computational basis state from `input_state`
- applies `H` to qubit `k`
- applies a ladder of controlled phase rotations from qubits `m > k` onto qubit `k`

## Activity A — Visualize U_k for different k
1. Run the circuit for k = 0, 1, 2, 3.
2. For each circuit, list the gates and explain the pattern.
3. Modify the input state and observe the changes in the circuit.

## Activity B — Predict and test one amplitude
Choose one basis output bitstring and predict (qualitatively) whether it should pick up a phase and why. Confirm with the printed amplitudes.

## Activity C - Execute on CPU instead of GPU 
Select a different backend to execute the circuit by modifying the line `cudaq.set_target("nvidia")` and replacing the argument with `"qpp-cpu"`. Re-run the script using this CPU-based simulator and verify that the circuit diagram and output amplitudes remain the same.


# Useful Documentation

[1] https://nvidia.github.io/cuda-quantum/latest/api/languages/python_api.html#cudaq.State
[2] https://nvidia.github.io/cuda-quantum/latest/using/backends/simulators.html