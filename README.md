
# CUDA-Q-2026: Training Labs

This repository contains the hands-on labs and scripts for the **CUDA-Q Hybrid Quantum-Classical Computing** tutorial. These exercises focus on programming heterogeneous architectures using NVIDIA’s open-source platform.

## Instructions to run the labs.

First connect to the cluster and get the repo with the materials:

```bash
ssh -J <username>@cool.hpc.lrz.de <username>@login.ai.lrz.de
git clone https://gitlab.com/qlab-qct/cudaq-lab.git
```

To allocate your GPU resources and start an interactive session, run the following commands in your terminal:

```bash
salloc --reservation=qct_training_prep -p lrz-dgx-a100-40x8-mig --time=02:00:00 --qos=mig  --gres=gpu:1
srun --pty bash
```

Then start your container using enroot and return to the home directory:

```bash
enroot create ~/cuda-q-training/nvidia+quantum+cuda-quantum+cu12-0.13.0.sqsh
enroot start --root --rw nvidia+quantum+cuda-quantum+cu12-0.13.0
cd 
```

Install external packets inside the container:

```bash
sudo apt-get update
sudo apt-get install -y gfortran
sudo apt install python3.12-venv
python -m venv --system-site-packages my_env
source my_env/bin/activate
python3 -m pip install cudaq-solvers -q
python3 -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
python3 -m pip install scikit-learn
```

Move to the lab directory

```bash
cd ~/cudaq-lab
```



## 🔬 Technical Focus

* **Algorithmic Implementation:** Detailed implementation and GPU-accelerated benchmarking of the **Quantum Fourier Transform (QFT)**.
* **Hybrid AI & ML:** Programming **Hybrid Neural Networks** using the "AI for Quantum" framework.
* **Advanced Simulation:** Leveraging **Tensor Networks** to scale simulations on classical supercomputing hardware.
* **Practical Applications:** Interactive examples of GPU-acceleration for near-term quantum hardware.

## 📂 Repository Contents

* **/qft_labs**: Practical tasks focused on quanum fourier transform. 
* **/cudaq**: Practical tasks based on CUDA-Q on ML and chemistry.
* **/tn_labs**: Practical tasks focused on tensor network applications.

For the materials in the folder `cudaq` you can also check this links:

https://github.com/NVIDIA/cuda-q-academic/blob/main/chemistry-simulations/adapt_vqe.ipynb
https://nvidia.github.io/cuda-quantum/latest/applications/python/hybrid_quantum_neural_networks.html

## 🎯 Key Takeaway

Participants will learn to develop, optimize, and scale hybrid applications using **CUDA-Q**, specifically tailored for execution on high-performance computing (HPC) environments like LRZ.



## Contacts

We welcome questions, feedback, and contributions. Feel free to reach out to us via email:

- 📧 Esperanza Cuenca Gomez — [ecuencagomez@nvidia.com](mailto:ecuencagomez@nvidia.com) 
- 📧 Mario Hernandez Vera — [Mario.HernandezVera@lrz.de](mailto:Mario.HernandezVera@lrz.de)  
- 📧 Tobias Bauer — [Tobias.Bauer@lrz.de](mailto:Tobias.Bauer@lrz.de)
