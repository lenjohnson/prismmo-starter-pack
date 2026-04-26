"""Pytest configuration for the annotated example.

Adds the example root to sys.path so the tests in tests/test_tax.py
can import tax.py directly. Standard pattern for a small worked
example that does not warrant a packaging file.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
