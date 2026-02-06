# Lab 03 — Quantum Phase Estimation and Precision

This lab explores how the **number of precision (counting) qubits** affects the accuracy of **Quantum Phase Estimation (QPE)**. You will run the same QPE circuit multiple times while increasing the size of the counting register and observe how the estimated phase improves.

---

## Learning goals

* Understand how QPE encodes a phase $\phi$ into a measured bitstring.
* Observe how increasing the number of precision qubits $t$ improves the resolution of the estimate.
* Connect measurement outcomes (bitstrings) to a numerical estimate:
$$
\hat{\phi} = \frac{\text{int}(\text{bitstring})}{2^t}.
$$

---

## What the script is doing

* The **counting register** has `t` qubits and is placed into superposition.
* A controlled phase operation is applied so that the counting register accumulates phase information.
* An **inverse QFT** is applied to convert phase information into a computational basis state.
* The counting register is measured, producing a bitstring whose value corresponds to the phase estimate.

---

## Activity A — Resolution sweep (main exercise)

**Goal:** Show how increasing the number of precision qubits improves phase accuracy.

1. Fix a target phase. Use the script’s default:

   * $\phi = \frac{1}{3}$, so `test_phase = 2πφ`.
2. Run the algorithm for multiple values of precision `t`, for example:

   * `t = 2, 3, 4, 5, 6`
3. For each run:

   * record the **most frequent bitstring**

   * compute the absolute error:
     $$
     | \hat{\phi} - \phi |
     $$



**Discussion prompts**

* How does the “step size” (resolution) change as you increase `t`?
* What is the smallest possible difference between two distinct estimates when using `t` qubits?

*Hint:* With `t` precision qubits, the estimate is constrained to multiples of $1/2^t$.


---

## Activity B — Confidence vs precision (shots experiment)

**Goal:** Separate two effects: *precision* (more qubits) vs *confidence* (more samples).

1. Choose one `t` (e.g., `t = 5`).
2. Run QPE with different shot counts (if your environment allows specifying shots), or simply re-run multiple times.
3. Compare how stable the most frequent bitstring is.

**💡 NOTE**

* Increasing `t` increases resolution, but does it automatically guarantee a stable estimate?
* What role do sampling statistics play?


---

## Key takeaway

Increasing the number of counting qubits `t` increases the phase resolution because QPE outputs an estimate constrained to increments of $1/2^t$. In practice, higher precision often requires more resources (more qubits, deeper circuits), so QPE illustrates a core tradeoff: **accuracy vs cost**.
