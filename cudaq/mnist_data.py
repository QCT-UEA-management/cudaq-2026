import os
from torchvision import datasets

DATA_DIR = "./data"

def ensure_mnist_exists():
    """Check if MNIST exists locally. If not, try to download it."""
    
    mnist_raw_path = os.path.join(DATA_DIR, "MNIST", "raw")
    
    required_files = [
        "train-images-idx3-ubyte",
        "train-labels-idx1-ubyte",
        "t10k-images-idx3-ubyte",
        "t10k-labels-idx1-ubyte"
    ]
    
    files_exist = all(
        os.path.exists(os.path.join(mnist_raw_path, f))
        for f in required_files
    )
    
    if files_exist:
        print("MNIST dataset found locally.")
        return
    
    print("MNIST dataset not found. Attempting download...")
    
    try:
        datasets.MNIST(DATA_DIR, train=True, download=True)
        datasets.MNIST(DATA_DIR, train=False, download=True)
        print("MNIST downloaded successfully.")
    except Exception as e:
        raise RuntimeError(
            "MNIST not found and automatic download failed.\n"
            "Please download MNIST on the login node first.\n"
            f"Original error: {e}"
        )
