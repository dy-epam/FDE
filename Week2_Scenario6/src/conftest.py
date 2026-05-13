# conftest.py — pytest root configuration
# Ensures src/ is on the Python path so jasi_novelty_agent is importable
# without installing the package.
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
