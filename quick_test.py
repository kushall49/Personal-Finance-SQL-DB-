"""
Quick Test Runner - Skips server check
Run this when you know the server is already running
"""

import subprocess
import sys

print("\n" + "="*70)
print("🧪 RUNNING SMOKE TESTS")
print("="*70 + "\n")

# Run pytest directly
cmd = [
    sys.executable, "-m", "pytest",
    "-m", "smoke",
    "-v",
    "--tb=short",
    "--no-header",
    "-p", "no:warnings"
]

result = subprocess.run(cmd)
sys.exit(result.returncode)
