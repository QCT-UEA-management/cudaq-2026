
# CUDA-Q-2026: Training Labs

This repository contains the hands-on labs and scripts for the **CUDA-Q Hybrid Quantum-Classical Computing** tutorial. These exercises focus on programming heterogeneous architectures using NVIDIA’s open-source platform.

## Instructions to run the labs.

scontrol show reservation


First connect to the cluster:

```bash
ssh -J user_id@cool.hpc.lrz.de user_id@login.ai.lrz.de
salloc --reservation=qct_training_prep -p lrz-dgx-a100-40x8-mig --qos=mig  --gres=gpu:1
srun --pty bash
```

Then start your container using enroot:

```bash
enroot import docker://nvcr.io/nvidia/quantum/cuda-quantum:cu12-0.13.0 # 💡 The image will be already there
enroot create nvidia+quantum+cuda-quantum+cu12-0.13.0.sqsh
enroot start --root --rw nvidia+quantum+cuda-quantum+cu12-0.13.0
python3 -m pip list
```

Install external packets inside the container:

```bash
sudo apt-get update && sudo apt-get install -y gfortran
sudo apt install python3.12-venv
python -m venv --system-site-packages my_env
source my_env/bin/activate
python3 -m pip install cudaq-solvers -q
python3 -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
#python3 -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
```

Go to the work directory

```bash
cd
cd cuda-q-2026/   # 💡 The labs will be already there
```bash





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
