"""
Integration tests for CLI functionality.
"""

import pytest
import subprocess
import sys
from pathlib import Path
import tempfile
import cv2
import numpy as np


class TestCLI:
    """Test command-line interface."""

    @pytest.fixture
    def temp_images(self):
        """Create temporary test images."""
        import tempfile
        import shutil

        temp_dir = tempfile.mkdtemp()

        # Create test images
        img1 = np.zeros((100, 100, 3), dtype=np.uint8)
        img2 = np.ones((100, 100, 3), dtype=np.uint8) * 255

        path1 = Path(temp_dir) / "before.jpg"
        path2 = Path(temp_dir) / "after.jpg"

        cv2.imwrite(str(path1), img1)
        cv2.imwrite(str(path2), img2)

        yield path1, path2

        shutil.rmtree(temp_dir)

    def test_cli_help(self):
        """Test CLI help output."""
        result = subprocess.run(
            [sys.executable, "-m", "demo_kit.cli", "--help"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "usage:" in result.stdout
        assert "Professional Demo Generator" in result.stdout

    def test_cli_missing_arguments(self):
        """Test CLI with missing arguments."""
        result = subprocess.run(
            [sys.executable, "-m", "demo_kit.cli"],
            capture_output=True,
            text=True
        )

        assert result.returncode != 0

    def test_cli_basic_generation(self, temp_images):
        """Test basic demo generation."""
        path1, path2 = temp_images

        result = subprocess.run(
            [
                sys.executable, "-m", "demo_kit.cli",
                "-i", str(path1),
                "-a", str(path2),
                "-n", "test_basic"
            ],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "Demo generation completed" in result.stdout

    def test_cli_with_title(self, temp_images):
        """Test demo generation with title."""
        path1, path2 = temp_images

        result = subprocess.run(
            [
                sys.executable, "-m", "demo_kit.cli",
                "-i", str(path1),
                "-a", str(path2),
                "-n", "test_title",
                "--title", "Test Title"
            ],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_cli_with_side_by_side(self, temp_images):
        """Test demo generation with side-by-side."""
        path1, path2 = temp_images

        result = subprocess.run(
            [
                sys.executable, "-m", "demo_kit.cli",
                "-i", str(path1),
                "-a", str(path2),
                "-n", "test_sbs",
                "--side-by-side"
            ],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_cli_gif_only(self, temp_images):
        """Test GIF-only generation."""
        path1, path2 = temp_images

        result = subprocess.run(
            [
                sys.executable, "-m", "demo_kit.cli",
                "-i", str(path1),
                "-a", str(path2),
                "-n", "test_gif_only",
                "--gif-only"
            ],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "GIF" in result.stdout
        assert "Video" not in result.stdout

    def test_cli_invalid_input(self):
        """Test CLI with invalid input file."""
        result = subprocess.run(
            [
                sys.executable, "-m", "demo_kit.cli",
                "-i", "nonexistent.jpg",
                "-a", "nonexistent.jpg",
                "-n", "test"
            ],
            capture_output=True,
            text=True
        )

        assert result.returncode != 0

    def test_cli_custom_parameters(self, temp_images):
        """Test CLI with custom parameters."""
        path1, path2 = temp_images

        result = subprocess.run(
            [
                sys.executable, "-m", "demo_kit.cli",
                "-i", str(path1),
                "-a", str(path2),
                "-n", "test_custom",
                "--duration", "3.0",
                "--fps", "30",
                "--hold-before", "2.0",
                "--hold-after", "2.0"
            ],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
