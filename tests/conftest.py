"""
Pytest configuration and fixtures.
"""

import pytest
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))


@pytest.fixture
def sample_images():
    """Provide sample image paths for testing."""
    from pathlib import Path
    import cv2
    import numpy as np

    examples_dir = Path(__file__).parent.parent / "examples"
    examples_dir.mkdir(exist_ok=True)

    before_path = examples_dir / "before.jpg"
    after_path = examples_dir / "after.jpg"

    if not before_path.exists() or not after_path.exists():
        # Create sample images
        before_img = np.zeros((400, 400, 3), dtype=np.uint8)
        after_img = np.ones((400, 400, 3), dtype=np.uint8) * 255

        cv2.imwrite(str(before_path), before_img)
        cv2.imwrite(str(after_path), after_img)

    return before_path, after_path
