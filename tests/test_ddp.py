import shutil
import subprocess
import sys

import pytest

pytest.importorskip("torch")


@pytest.mark.slow
def test_ddp_two_processes(tmp_path):
    torchrun = shutil.which("torchrun")
    if torchrun is None:
        pytest.skip("torchrun not found")
    result = subprocess.run(
        [torchrun, "--nproc_per_node=2", "--master_port=29517",
         str(__import__("pathlib").Path(__file__).parent.parent / "scripts" / "train_ddp.py")],
        cwd=tmp_path, capture_output=True, text=True, timeout=240,
    )
    assert result.returncode == 0, result.stderr[-2000:]
    assert "epoch 4 loss" in result.stdout
    assert (tmp_path / "model.pt").exists()
