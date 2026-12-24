"""Compatibility import for the two crawler scripts."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.job_parquet import BronzeSink
