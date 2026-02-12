
# CUDA-Q-2026: Training Labs

This repository contains the hands-on labs and scripts for the **CUDA-Q Hybrid Quantum-Classical Computing** tutorial. These exercises focus on programming heterogeneous architectures using NVIDIA’s open-source platform.

## Instructions to run the labs.

First connect to the cluster:

```bash
ssh -J user_id@cool.hpc.lrz.de user_id@login.ai.lrz.de
salloc -p lrz-dgx-a100-40x8-mig --gres=gpu:1 --pty bash
```

Then start your container using enroot:

```bash
enroot import docker://nvcr.io/nvidia/quantum/cuda-quantum:cu12-0.13.0
enroot create nvidia+quantum+cuda-quantum+cu12-0.13.0.sqsh
enroot start --root --rw nvidia+quantum+cuda-quantum+cu12-0.13.0
sudo apt-get update && sudo apt-get install -y gfortran
python3 -m pip install cudaq-solvers -q
```

If we need to install packages inside the container 

```bash
apt-get update
apt install python3.12-venv
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env
source test_venv/bin/activate
```


Get the labs one inside the congainer

```bash
git clone labs
cd labs
```



## 🔬 Technical Focus

* **Algorithmic Implementation:** Detailed implementation and GPU-accelerated benchmarking of the **Quantum Fourier Transform (QFT)**.
* **Hybrid AI & ML:** Programming **Hybrid Neural Networks** using the "AI for Quantum" framework.
* **Advanced Simulation:** Leveraging **Tensor Networks** to scale simulations on classical supercomputing hardware.
* **Practical Applications:** Interactive examples of GPU-acceleration for near-term quantum hardware.

## 📂 Repository Contents

* **/qft_labs**: Practical tasks focused on quanum fourier transform. 
* **/cudaq**: Practical tasks based on CUDA-Q official documents.
* **/tn_labs**: Practical tasks focused on tensor network applications.


## 🎯 Key Takeaway

Participants will learn to develop, optimize, and scale hybrid applications using **CUDA-Q**, specifically tailored for execution on high-performance computing (HPC) environments like LRZ.









## About This Training

This training has been prepared by **Mario Hernandez Vera** and **Tobias Bauer** from the **Quantum Computing and Technologies (QCT)** team at **Leibniz Supercomputing Centre (LRZ)**.

We welcome questions, feedback, and contributions. Feel free to reach out to us via email:

- 📧 Mario Hernandez Vera — [Mario.HernandezVera@lrz.de](mailto:Mario.HernandezVera@lrz.de)  
- 📧 Tobias Bauer — [Tobias.Bauer@lrz.de](mailto:Tobias.Bauer@lrz.de)
