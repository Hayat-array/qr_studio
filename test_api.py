"""Compatibility entry point for QR Studio's offline Flask API tests.

Run this script or use `python -m unittest discover -s tests -v`.
No live Flask server is required.
"""
import sys
import unittest


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.discover("tests")
    outcome = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if outcome.wasSuccessful() else 1)
