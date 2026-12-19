"""Run the standalone Devel suite from the portfolio test workflow."""
import subprocess
import sys
from pathlib import Path


def test_devel_suite():
    subprocess.run(
        [sys.executable, "-m", "unittest", "-v", "test_devel"],
        cwd=Path(__file__).resolve().parents[1] / "Devel",
        check=True,
    )
