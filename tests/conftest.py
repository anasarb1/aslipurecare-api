"""
Test settings. Runs before the tests import app.py, so the app starts
with dummy credentials instead of real ones.
"""

import os

os.environ["JWT_SECRET_KEY"] = "test-only-jwt-secret-not-used-anywhere-else"
os.environ["ADMIN_USER"] = "test-admin"
os.environ["ADMIN_PASS"] = "test-only-password"
