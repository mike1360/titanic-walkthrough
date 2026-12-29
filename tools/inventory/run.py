"""Refresh the ship inventory from the installed release assets."""
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
for folder in ('deck-audit','named-audit'):
    subprocess.run([sys.executable,'-B',str(here/folder/'audit.py'),str(here.parents[1])],check=True)
subprocess.run([sys.executable,'-B',str(here/'index.py')], check=True)
