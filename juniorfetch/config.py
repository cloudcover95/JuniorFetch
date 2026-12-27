"""Bridge: canonical Settings live in repo-root config.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config import Settings, settings  # noqa: E402,F401
