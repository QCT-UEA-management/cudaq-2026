# Lab 04 — Generalized Quantum Phase Estimation with Multi-Qubit States

This lab explores a **generalized Quantum Phase Estimation (QPE)** implementation using CUDA-Q.  
Unlike basic QPE examples, this script allows:

* an arbitrary **state preparation kernel**
* an arbitrary **multi-qubit unitary**
* a configurable number of **counting qubits** and **state qubits**

You will modify small parts of the script and observe how the estimated phase changes.


## What the script is doing

* Allocates:
  * `t` **counting qubits**
  * `n` **state qubits**
* Prepares a known eigenstate using `state_prep`
* Applies repeated **controlled-unitary** operations:
  $$
  U^{2^i}
  $$
* Applies the **inverse QFT**
* Measures **only the counting register**


## Activity A — Changing the eigenstate

**Goal:** Understand how the prepared eigenstate affects the measured phase.

1. Modify the state preparation kernel so that it prepares:
   * $|10\rangle$ instead of $|11\rangle$
2. Keep the same unitary (T gate on both qubits).
3. Run QPE and compute the estimated phase.

**Guiding questions**

* How many T gates now contribute a phase?
* What phase do you *expect* before running the circuit?
* Does the measured value agree with your prediction?

*Hint:* The T gate contributes a phase of $1/8$ **only when applied to $|1\rangle$**.



## Activity B — Modifying the unitary

**Goal:** See how different unitaries change the estimated phase.

1. Replace the T gates with:
   * an S gate on each qubit **or**
   * a single T gate on only one qubit
2. Keep the original state preparation.
3. Run QPE and compute the new phase estimate.

**Discussion prompts**

* Is the total phase additive across qubits?
* Does QPE measure a *local* phase or a *global* eigenphase?
* Why must the prepared state be an eigenstate of the unitary?



## Key takeaway

Quantum Phase Estimation measures the **global eigenphase** of a unitary acting on a prepared eigenstate. When a unitary applies phase rotations across multiple qubits, those phases **add together**, and QPE extracts the total phase with a resolution limited by the number of counting qubits.

QPE highlights a central quantum tradeoff: **higher precision ⇔ more qubits and deeper circuits**
