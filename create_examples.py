#!/usr/bin/env python3
"""
Create example images for the demo.
"""

import cv2
import numpy as np
from pathlib import Path

def create_example_images():
    """Create example before and after images."""
    examples_dir = Path("examples")
    examples_dir.mkdir(exist_ok=True)

    # Before image: simple gradient
    before = np.zeros((400, 400, 3), dtype=np.uint8)
    for i in range(400):
        color = int(255 * i / 400)
        cv2.line(before, (0, i), (400, i), (color, color, color), 1)

    cv2.putText(before, "BEFORE", (150, 200), cv2.FONT_HERSHEY_DUPLEX, 1.5, (0, 0, 255), 2)

    # After image: enhanced with effects
    after = before.copy()
    cv2.putText(after, "AFTER", (150, 200), cv2.FONT_HERSHEY_DUPLEX, 1.5, (0, 255, 0), 2)

    # Add some "enhancement" effects
    cv2.circle(after, (200, 200), 50, (0, 255, 255), 3)
    cv2.rectangle(after, (100, 100), (300, 300), (255, 0, 0), 2)

    cv2.imwrite(str(examples_dir / "before.jpg"), before)
    cv2.imwrite(str(examples_dir / "after.jpg"), after)

    print("✅ Example images created in examples/")

if __name__ == "__main__":
    create_example_images()
