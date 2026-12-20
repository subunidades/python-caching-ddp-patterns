"""Part 3. Caching PyTorch tensors (section 3.1)."""
import io

import lz4.frame  # or zlib.compress(..., level=1) / zlib.decompress
import torch
from pymemcache.client.base import Client
from pymemcache.exceptions import MemcacheError
from torch.utils.data import Dataset


def pack(t):
    buf = io.BytesIO()
    torch.save(t.cpu(), buf)
    return lz4.frame.compress(buf.getvalue())


def unpack(data):
    raw = lz4.frame.decompress(data)
    return torch.load(io.BytesIO(raw), weights_only=True)


class CachedDataset(Dataset):
    def __init__(self, file_paths, namespace, host=("localhost", 11211)):
        self.file_paths, self.host, self.client = file_paths, host, None
        self.namespace = namespace  # unique per dataset and transform, no spaces

    def __len__(self):
        return len(self.file_paths)

    def __getitem__(self, idx):
        if self.client is None:
            self.client = Client(self.host, connect_timeout=1, timeout=1)
        key = f"{self.namespace}:{idx}"
        try:
            cached = self.client.get(key)
            if cached is not None:
                return unpack(cached)
        except (OSError, MemcacheError):
            pass  # cache unavailable: prepare the data directly
        tensor = self._load(self.file_paths[idx])
        try:
            self.client.set(key, pack(tensor), noreply=False)
        except (OSError, MemcacheError):
            pass  # too large or unavailable: skip caching
        return tensor

    def _load(self, path):
        return torch.randn(3, 224, 224)  # replace with real preprocessing


if __name__ == "__main__":
    ds = CachedDataset(list(range(4)), "demo")
    first = ds[0]
    second = ds[0]
    print("shape:", tuple(first.shape))
    if torch.equal(first, second):
        print("CACHE HIT: second read matches the first")
    else:
        print("NO CACHE: second read was prepared again")
