"""Install RecAct in a project environment and run the local smoke checks."""

import argparse
from pathlib import Path
import subprocess
import sys
import venv


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--venv", type=Path, default=ROOT / ".venv")
    parser.add_argument("--model", action="store_true", help="also install T5 inference dependencies")
    args = parser.parse_args()
    if sys.version_info < (3, 12):
        parser.error("RecAct requires Python 3.12 or later")
    target = args.venv.resolve()
    env_python = target / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    if not env_python.is_file():
        venv.EnvBuilder(with_pip=True).create(target)
    if not (target / "pyvenv.cfg").is_file():
        parser.error(f"Not a virtual environment: {target}")
    package = ".[t5-sid]" if args.model else "."
    for command in (
        ["-m", "pip", "install", "-e", package],
        ["-m", "unittest", "discover", "-s", "tests", "-v"],
        ["-m", "recact.cli", "evaluate"],
    ):
        subprocess.run([str(env_python), *command], cwd=ROOT, check=True)
    print(f"RecAct environment ready: {env_python}")


if __name__ == "__main__":
    main()
