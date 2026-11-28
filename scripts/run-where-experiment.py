"""Explicit delegation to a complete experiment workspace; never infer a parent directory."""
import argparse
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser(description='Full experiments belong to the complete project repository. This backend starts independently with START.cmd.')
parser.add_argument('cohort', choices=['formal', 'return'])
parser.add_argument('--workspace', type=Path, required=True, help='Explicit root of the complete experiment project')
args, extra = parser.parse_known_args()
entry = args.workspace.resolve() / 'RSI/rsi-data-spring-boot/scripts/run-where-experiment.py'
if not entry.is_file() or entry.resolve() == Path(__file__).resolve():
    parser.error('Select a complete experiment workspace with RSI/ and dataset/. No experiment was started.')
raise SystemExit(subprocess.call([sys.executable, '-B', str(entry), args.cohort, *extra]))
