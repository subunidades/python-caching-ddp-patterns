"""Reproduce the section 3.1 compression table (zlib level 1 vs lz4)."""
import io
import time
import zlib

import lz4.frame
import torch


def raw_bytes(t):
    buf = io.BytesIO()
    torch.save(t, buf)
    return buf.getvalue()


def bench(name, fn, raw, reps=50):
    start = time.perf_counter()
    for _ in range(reps):
        out = fn(raw)
    ms = (time.perf_counter() - start) / reps * 1000
    print(f"  {name:8} ratio {len(out) / len(raw):.2f}   {ms:6.2f} ms/tensor")


if __name__ == "__main__":
    smooth = torch.linspace(0, 1, 3 * 224 * 224).reshape(3, 224, 224)
    for label, t in (("random", torch.randn(3, 224, 224)), ("smooth", smooth)):
        raw = raw_bytes(t)
        print(f"{label} data, {len(raw)} bytes")
        bench("zlib-1", lambda b: zlib.compress(b, 1), raw)
        bench("lz4", lz4.frame.compress, raw)
