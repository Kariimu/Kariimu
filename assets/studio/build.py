"""Redraw every page:  python assets/studio/build.py   (needs fonttools and Windows fonts)"""
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
jobs = [subprocess.Popen([sys.executable, f + '.py'], cwd=here) for f in ('cover', 'beast', 'house', 'side', 'shelf', 'end')]
sys.exit(max(j.wait() for j in jobs))
