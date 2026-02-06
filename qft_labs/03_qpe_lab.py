import cudaq
import numpy as np

# 1. Modular QFT (Pure kernel)
@cudaq.kernel
def qft_kernel(qubits: cudaq.qview):
    n = len(qubits)
    for k in range(n):
        h(qubits[k])
        for m in range(k + 1, n):
            angle = (2 * np.pi) / (2 ** (m - k + 1))
            cr1(angle, qubits[m], qubits[k])

# 2. The Main QPE Algorithm
@cudaq.kernel
def qpe(precision_qubits: int, target_phase: float):
    # Top register (t qubits) for precision
    counting_register = cudaq.qvector(precision_qubits)

    # Bottom register (1 qubit) to hold the eigenstate |u>
    state_register = cudaq.qvector(1)

    # -- Step 1: Prepare eigenstate |1>  --
    x(state_register[0])

    # Superposition on counting qubits
    h(counting_register)

    # -- Step 2: Apply controlled unitary operations --
    for i in range(precision_qubits):
        angle = target_phase * (2**i)
        cr1(angle, counting_register[i], state_register[0])

    # -- Step 3: Inverse QFT --
    cudaq.adjoint(qft_kernel, counting_register)

    # -- Step 4: Measure --
    mz(counting_register)

# 3. Test Application
if __name__ == "__main__":

    # Example 1. Let's try to estimate phi
    # Note that 1/3 = 0.333333333 ...
    phi = 1/3 
    test_phase = 2 * np.pi * (phi) 

    # Define number of qubits in register A. 
    # In this implementation, register B where the initial 
    # eigenfunciton is encoded has one qubit. 
    t = 8  #  bits of precision
    
    # Run the simulation
    result = cudaq.sample(qpe, t, test_phase, shots_count = 10)
    
    print("\nMeasurement Results:")
    print(result)

    # Convert most frequent bitstring to estimated phase
    most_frequent = result.most_probable()

    # Note: Depending on qubit ordering/endianness, you might need to reverse the string
    decimal_val = int(most_frequent, 2)
    estimated_phase = decimal_val / (2**t)
    
    print(f"\nMost frequent bitstring: {most_frequent}")
    print(f"Estimated phase: {estimated_phase} (Target: {phi})")