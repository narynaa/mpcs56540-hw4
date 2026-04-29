import os
import pytest


@pytest.fixture(autouse=True)
def screenshots_dir():
    os.makedirs("screenshots", exist_ok=True)
