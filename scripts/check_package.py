"""Exercise the frozen Tk application on the native build runner."""
import subprocess
import sys
from pathlib import Path

subprocess.run([str(Path(sys.argv[1]).resolve()), "--smoke-test"], check=True, timeout=60)
