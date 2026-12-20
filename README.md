# Python, Caching and Distributed Training: Design Patterns

![python](https://img.shields.io/badge/python-3.12%20%7C%203.13%20%7C%203.14-3776AB?logo=python&logoColor=white)
![pytorch](https://img.shields.io/badge/PyTorch-2.11%E2%80%932.16-EE4C2C?logo=pytorch&logoColor=white)
![django](https://img.shields.io/badge/Django-6.1.4-092E20?logo=django&logoColor=white)
![memcached](https://img.shields.io/badge/Memcached-1.6.24-4C9BE0)
![pymemcache](https://img.shields.io/badge/pymemcache-4.0.0-blue)
![lz4](https://img.shields.io/badge/lz4-4.4.5-blue)
![tests](https://img.shields.io/badge/tests-22-brightgreen)
[![license](https://img.shields.io/github/license/subunidades/python-caching-ddp-patterns)](LICENSE)
[![last commit](https://img.shields.io/github/last-commit/subunidades/python-caching-ddp-patterns)](https://github.com/subunidades/python-caching-ddp-patterns/commits)
[![issues](https://img.shields.io/github/issues/subunidades/python-caching-ddp-patterns)](https://github.com/subunidades/python-caching-ddp-patterns/issues)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)

Runnable companion code for the reference guide **Python, Caching and Distributed Training: Design Patterns**: twelve short, tested patterns for the Python object model, Memcached caching, and PyTorch training.

Every pattern follows the same shape: **Use when**, a minimal working example, then **Rules** that tell you what breaks and why. This repo lets you run every example and verify every claim yourself.

> Free and open source. This repo holds the code, tests and benchmarks for the guide, plus a one-page [rules cheat sheet](RULES.md).

## What's covered

| Part | Sections | Code |
|---|---|---|
| 1. Python object model | Stateful callables, dispatch by name, registry and singleton, descriptors, method binding, cooperative inheritance | [`patterns/object_model.py`](patterns/object_model.py) |
| 2. `__slots__` and Memcached | Slotted dataclasses, pickle vs JSON serializers, Django cache serde | [`patterns/slots_cache.py`](patterns/slots_cache.py), [`examples/django_settings.py`](examples/django_settings.py) |
| 3. Caching PyTorch tensors | Cached `Dataset` with fallback, compression trade-offs | [`patterns/tensor_cache.py`](patterns/tensor_cache.py) |
| 4. Distributed Data Parallel | Multi-process training with `torchrun` | [`scripts/train_ddp.py`](scripts/train_ddp.py) |

## Quick start

```bash
git clone https://github.com/subunidades/python-caching-ddp-patterns
cd python-caching-ddp-patterns
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
docker compose up -d        # Memcached 1.6.24, default 1 MB item limit
pytest -m "not slow"        # fast tests
pytest                      # includes the 2-process DDP run
```

Tests that need Memcached skip themselves when it isn't running, so you can start without Docker.

## See the cache work

```bash
python -m patterns.tensor_cache
```

- `CACHE HIT: second read matches the first` means the server is running and the cache works.
- `NO CACHE: second read was prepared again` means the server is down and the dataset fell back to direct loading.

The demo uses random tensors, so a match proves the second read came from the cache.

## Run the DDP example

```bash
torchrun --nproc_per_node=2 scripts/train_ddp.py
```

Uses NCCL when CUDA is available and Gloo otherwise, so it runs on a CPU-only laptop. Rank 0 prints the loss and saves `model.pt`.

## Reproduce the benchmarks

```bash
python benchmarks/slots_memory.py   # memory of 100,000 regular vs slotted instances
python benchmarks/compression.py    # zlib level 1 vs lz4 on 3x224x224 float32 tensors
```

Numbers in the guide were measured on the author's machines. Yours will differ with Python version, hardware, and data, so these scripts exist for you to check them.

## Tested with

The author ran everything in the guide in three environments, all with pymemcache 4.0.0, lz4 4.4.5, Django 6.1.4 and Memcached 1.6.24:

| Environment | Python | PyTorch | Backend |
|---|---|---|---|
| Sandbox | 3.12.3 | 2.16.0 | CPU, gloo |
| GitHub Codespaces | 3.14.2 | 2.16.0 (CPU) | CPU, gloo |
| Kaggle, 2 x Tesla T4 | 3.13.16 | 2.11.0 (CUDA 13.0) | GPU, nccl |

Details of what ran where: [VERIFICATION.md](VERIFICATION.md). Corrections to the guide: [ERRATA.md](ERRATA.md).

## Repository layout

```
patterns/        importable code for Parts 1 to 3
scripts/         train_ddp.py (launched with torchrun)
examples/        settings snippets to copy into your project
benchmarks/      scripts that reproduce the guide's tables
tests/           pytest suite, 22 tests (Memcached tests skip when no server is running)
docker-compose.yml   Memcached 1.6.24 (default item limit, -c 1024)
RULES.md         one-page summary of every rule in the guide
ERRATA.md        corrections to the guide
VERIFICATION.md  what was tested, on which versions
```

## Notes before you use this in production

- **Pickle** is only safe with a trusted cache. Prefer the JSON serde when the cache is shared or exposed.
- The cached dataset swallows `OSError` and `MemcacheError` by design, so training continues when Memcached is down. Monitor your cache separately, because a stalled server adds up to the timeout to each read and write.
- `docker-compose.yml` is for local development only. It has no authentication.

## Contributing

Found a wrong claim or a snippet that fails on your setup? Open an issue with your Python, PyTorch, and OS versions and the full traceback. See [CONTRIBUTING.md](CONTRIBUTING.md). Fixes that come out of issues are credited in [CHANGELOG.md](CHANGELOG.md).

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Mike Listrom.
