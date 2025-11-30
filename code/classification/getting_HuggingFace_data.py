from datasets import load_dataset

dataset = load_dataset("tridm/UIT-VSMEC")

from huggingface_hub import snapshot_download

local_path = snapshot_download(
    repo_id="tridm/UIT-VSMEC",
    repo_type="dataset",
    local_dir="."  
)