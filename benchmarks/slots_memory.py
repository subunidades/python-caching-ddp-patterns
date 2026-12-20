"""Reproduce the section 2.1 memory table on your machine."""
import pickle
import sys
import tracemalloc
from dataclasses import dataclass


@dataclass
class Regular:
    a: int
    b: int
    c: int
    d: int


@dataclass(slots=True)
class Slotted:
    a: int
    b: int
    c: int
    d: int


def traced_mb(cls, n=100_000):
    tracemalloc.start()
    objs = [cls(1, 2, 3, 4) for _ in range(n)]
    current, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    del objs
    return current / 1e6


if __name__ == "__main__":
    print("Python", sys.version.split()[0])
    for cls in (Regular, Slotted):
        size = len(pickle.dumps(cls(1, 2, 3, 4), protocol=5))
        print(f"{cls.__name__:8} traced MB: {traced_mb(cls):6.1f}   pickle bytes: {size}")
