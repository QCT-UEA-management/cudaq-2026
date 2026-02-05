import cudaq
import numpy as np
from typing import List
import itertools

@cudaq.kernel
def Uk_kernel(input_state: List[int], k: int):
    """
    Apply the QFT unitary block U_k (book indexing).
    """

    n = len(input_state)
    qubits = cudaq.qvector(n)

    for i in range(n):
        if input_state[i] == 1:
            x(qubits[i]) 
    
    h(qubits[k]) 

    for m in range(k + 1, n):      
        angle = (2 * np.pi) / (2 ** (m - k + 1))
        cr1(angle, [qubits[m]], qubits[k])  

cudaq.set_target("nvidia")
input_state = [1, 1, 0, 0]
k = 0  
print(cudaq.draw(Uk_kernel, input_state, k))

state = cudaq.get_state(Uk_kernel, input_state, k)
n = state.num_qubits()
for bits in itertools.product("01", repeat=n):
    b = "".join(bits)
    amp = state.amplitude(b)
    print(f"|{b}>: {amp}   (p={abs(amp)**2:.6g})")
