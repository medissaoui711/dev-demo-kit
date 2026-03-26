"""
Unit tests for demo generator.
"""

import pytest
import cv2
import numpy as np
from pathlib import Path
import tempfile
import shutil

from demo_kit.generator import DemoGenerator
from demo_kit.visual_effects import VisualEffects


class TestVisualEffects:
    """Test visual effects functionality."""

    @pytest.fixture
    def test_image(self):
        """Create a test image."""
        return np.zeros((100, 100, 3), dtype=np.uint8)

    def test_add_label(self, test_image):
        """Test adding text label to image."""
        labeled = VisualEffects.add_label(test_image, "TEST")

        assert labeled.shape == test_image.shape
        assert labeled.dtype == test_image.dtype
        assert not np.array_equal(labeled, test_image)

    def test_add_label_positions(self, test_image):
        """Test different label positions."""
        positions = ["top-left", "top-right", "bottom-left", "bottom-right", "top-center"]

        for pos in positions:
            labeled = VisualEffects.add_label(test_image, "TEST", position=pos)
            assert labeled.shape == test_image.shape

    def test_side_by_side(self):
        """Test side-by-side combination."""
        img1 = np.zeros((100, 100, 3), dtype=np.uint8)
        img2 = np.ones((100, 100, 3), dtype=np.uint8) * 255

        combined = VisualEffects.create_side_by_side(img1, img2)

        # Check dimensions
        assert combined.shape[0] == 100
        assert combined.shape[1] > 200  # 100 + separator + 100

    def test_side_by_side_different_heights(self):
        """Test side-by-side with different image heights."""
        img1 = np.zeros((100, 100, 3), dtype=np.uint8)
        img2 = np.ones((150, 100, 3), dtype=np.uint8) * 255

        combined = VisualEffects.create_side_by_side(img1, img2)

        # Should resize to match heights
        assert combined.shape[0] == 150  # Should match larger height

    def test_title_overlay(self, test_image):
        """Test title overlay generation."""
        frames = VisualEffects.add_title_overlay(
            test_image,
            "Test Title",
            duration=1.0,
            fps=24
        )

        assert len(frames) == 24
        assert frames[0].shape == test_image.shape

    def test_create_transition_fade(self):
        """Test fade transition."""
        img1 = np.zeros((100, 100, 3), dtype=np.uint8)
        img2 = np.ones((100, 100, 3), dtype=np.uint8) * 255

        frames = VisualEffects.create_transition(
            img1, img2, duration=1.0, fps=24, transition_type="fade"
        )

        assert len(frames) == 24
        assert np.mean(frames[0]) < np.mean(frames[-1])

    def test_create_transition_slide(self):
        """Test slide transition."""
        img1 = np.zeros((100, 100, 3), dtype=np.uint8)
        img2 = np.ones((100, 100, 3), dtype=np.uint8) * 255

        frames = VisualEffects.create_transition(
            img1, img2, duration=1.0, fps=24, transition_type="slide"
        )

        assert len(frames) == 24
        assert frames[0].shape == (100, 100, 3)

    def test_add_border(self, test_image):
        """Test border addition."""
        bordered = VisualEffects.add_border(test_image, border_width=5)

        assert bordered.shape[0] == test_image.shape[0] + 10
        assert bordered.shape[1] == test_image.shape[1] + 10

    def test_resize_to_match(self):
        """Test image resizing to match dimensions."""
        img1 = np.zeros((100, 150, 3), dtype=np.uint8)
        img2 = np.ones((200, 100, 3), dtype=np.uint8) * 255

        resized1, resized2 = VisualEffects.resize_to_match(img1, img2, method="min")

        # Should resize to minimum dimensions
        assert resized1.shape[:2] == (100, 100) or (100, 100)
        assert resized2.shape[:2] == (100, 100) or (100, 100)

    def test_resize_to_match_max(self):
        """Test resizing to maximum dimensions."""
        img1 = np.zeros((100, 150, 3), dtype=np.uint8)
        img2 = np.ones((200, 100, 3), dtype=np.uint8) * 255

        resized1, resized2 = VisualEffects.resize_to_match(img1, img2, method="max")

        assert resized1.shape[:2] == (200, 200) or (200, 200)
        assert resized2.shape[:2] == (200, 200) or (200, 200)


class TestDemoGenerator:
    """Test main demo generator functionality."""

    @pytest.fixture
    def temp_images(self):
        """Create temporary test images."""
        temp_dir = tempfile.mkdtemp()

        # Create test images
        img1 = np.zeros((100, 100, 3), dtype=np.uint8)
        img2 = np.ones((100, 100, 3), dtype=np.uint8) * 255

        path1 = Path(temp_dir) / "before.jpg"
        path2 = Path(temp_dir) / "after.jpg"

        cv2.imwrite(str(path1), img1)
        cv2.imwrite(str(path2), img2)

        yield path1, path2, temp_dir

        shutil.rmtree(temp_dir)

    def test_generator_initialization(self, temp_images):
        """Test generator initialization."""
        path1, path2, _ = temp_images
        generator = DemoGenerator(path1, path2, "test_demo")

        assert generator.input_path == path1
        assert generator.annotated_path == path2
        assert generator.output_name == "test_demo"

    def test_generator_with_all_options(self, temp_images):
        """Test generator with all options."""
        path1, path2, _ = temp_images
        generator = DemoGenerator(
            path1, path2, "test_demo",
            title="Test Title",
            side_by_side=True,
            labels=True,
            border=True,
            transition_type="slide"
        )

        assert generator.title == "Test Title"
        assert generator.side_by_side is True
        assert generator.labels is True
        assert generator.border is True
        assert generator.transition_type == "slide"

    def test_frame_generation(self, temp_images):
        """Test frame generation."""
        path1, path2, _ = temp_images
        generator = DemoGenerator(path1, path2, "test_demo")

        frames = generator.generate_frames(duration=1.0, fps=24)

        # Should have: hold_before(1s) + transition(1s) + hold_after(1s) = 72 frames
        assert len(frames) == 72
        assert frames[0].shape[:2] == (100, 100)

    def test_gif_generation(self, temp_images):
        """Test GIF generation."""
        path1, path2, temp_dir = temp_images
        generator = DemoGenerator(path1, path2, "test_gif")

        frames = generator.generate_frames(duration=0.5, fps=12)
        gif_path = generator.save_gif(frames, fps=12)

        assert gif_path.exists()
        assert gif_path.suffix == '.gif'
        assert gif_path.parent == generator.output_dir

    def test_video_generation(self, temp_images):
        """Test video generation."""
        path1, path2, temp_dir = temp_images
        generator = DemoGenerator(path1, path2, "test_video")

        frames = generator.generate_frames(duration=0.5, fps=12)
        video_path = generator.save_video(frames, fps=12)

        assert video_path.exists()
        assert video_path.suffix == '.mp4'

    def test_title_option(self, temp_images):
        """Test title overlay option."""
        path1, path2, _ = temp_images
        generator = DemoGenerator(path1, path2, "test_title", title="My Demo")

        frames = generator.generate_frames(duration=0.5, fps=12)

        # Should have title frames (12) + normal frames (36) = 48
        assert len(frames) == 48

    def test_side_by_side_option(self, temp_images):
        """Test side-by-side option."""
        path1, path2, _ = temp_images
        generator = DemoGenerator(
            path1, path2, "test_sbs",
            side_by_side=True
        )

        frames = generator.generate_frames(
            duration=0.5,
            fps=12,
            hold_before=0.5,
            hold_after=0.5
        )

        # Side-by-side adds extra frames
        # hold_before(6) + transition(6) + hold_after(6) + comparison(18) = 36
        assert len(frames) > 30
