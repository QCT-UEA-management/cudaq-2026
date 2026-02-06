

## Workflow for CUDA-Q in AI systems


Your partition will be this one: ```lrz-dgx-a100-40x8-mig```.


```bash
salloc -p lrz-dgx-1-v100x8  --gres=gpu:1 --time=01:00:00
srun --pty bash
enroot import --output cuda-quantum.sqsh docker://nvcr.io/nvidia/quantum/cuda-quantum:cu12-0.13.0
enroot create cuda-quantum.sqsh
enroot start cuda-quantum
```


## Somme issues 

Some GPUs are out of date for CUDA-Q. 

GPU Model,Architecture,Compute Capability,Supported?
Tesla K80,Kepler,3.7,❌ No
Tesla M40/M60,Maxwell,5.2,❌ No
Tesla P100,Pascal,6.0,❌ No
Tesla V100,Volta,7.0,✅ Yes (Minimum)
A100,Ampere,8.0,✅ Yes
H100,Hopper,9.0,✅ Yes

The workflow associated to partition `lrz-dgx-1-v100x8` create a runtime error:
RuntimeError: architecture mismatch


