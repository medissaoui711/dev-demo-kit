"""
Core demo generator module.
Handles frame generation, video and GIF creation.
"""

import cv2
import numpy as np
import imageio
from pathlib import Path
from typing import List, Optional, Tuple
import logging
from datetime import datetime

from .visual_effects import VisualEffects

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DemoGenerator:
    """Professional demo generator with comprehensive features."""

    def __init__(
        self,
        input_path: Path,
        annotated_path: Path,
        output_name: str,
        title: Optional[str] = None,
        side_by_side: bool = False,
        labels: bool = True,
        border: bool = False,
        transition_type: str = "fade"
    ):
        """
        Initialize demo generator.

        Args:
            input_path: Path to input (before) image
            annotated_path: Path to annotated (after) image
            output_name: Base name for output files
            title: Optional title overlay text
            side_by_side: Add side-by-side comparison at end
            labels: Add BEFORE/AFTER labels
            border: Add border around images
            transition_type: Type of transition (fade/slide)
        """
        self.input_path = Path(input_path)
        self.annotated_path = Path(annotated_path)
        self.output_name = output_name
        self.title = title
        self.side_by_side = side_by_side
        self.labels = labels
        self.border = border
        self.transition_type = transition_type

        # Create output directory with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.output_dir = Path("demo_output") / f"{output_name}_{timestamp}"
        self.output_dir.mkdir(parents=True, exist_ok=True)

        logger.info(f"Output directory: {self.output_dir}")

    def _load_and_prepare_images(self) -> Tuple[np.ndarray, np.ndarray]:
        """
        Load and prepare images for demo generation.

        Returns:
            Tuple of (before_image, after_image)
        """
        # Load images
        img_before = cv2.imread(str(self.input_path))
        img_after = cv2.imread(str(self.annotated_path))

        if img_before is None:
            raise ValueError(f"Could not load input image: {self.input_path}")

        if img_after is None:
            raise ValueError(f"Could not load annotated image: {self.annotated_path}")

        # Resize to match
        img_before, img_after = VisualEffects.resize_to_match(
            img_before,
            img_after,
            method="min"
        )

        # Add border if requested
        if self.border:
            img_before = VisualEffects.add_border(img_before)
            img_after = VisualEffects.add_border(img_after)

        # Add labels if requested
        if self.labels:
            img_before = VisualEffects.add_label(img_before, "BEFORE", "top-left")
            img_after = VisualEffects.add_label(img_after, "AFTER", "top-left")

        return img_before, img_after

    def generate_frames(
        self,
        duration: float = 2.0,
        fps: int = 24,
        hold_before: float = 1.0,
        hold_after: float = 1.0,
        comparison_duration: float = 1.5
    ) -> List[np.ndarray]:
        """
        Generate all frames for the demo.

        Args:
            duration: Transition duration in seconds
            fps: Frames per second
            hold_before: Hold before image duration in seconds
            hold_after: Hold after image duration in seconds
            comparison_duration: Duration of side-by-side comparison in seconds

        Returns:
            List of frames (BGR format)
        """
        logger.info("Generating frames...")

        # Load and prepare images
        img_before, img_after = self._load_and_prepare_images()

        frames = []

        # Add title overlay if provided
        if self.title:
            title_frame = img_before.copy()
            title_frames = VisualEffects.add_title_overlay(
                title_frame,
                self.title,
                duration=1.0,
                fps=fps
            )
            frames.extend(title_frames)

        # Hold BEFORE frame
        if hold_before > 0:
            before_frames = [img_before.copy() for _ in range(int(hold_before * fps))]
            frames.extend(before_frames)

        # Transition frames
        transition_frames = VisualEffects.create_transition(
            img_before,
            img_after,
            duration,
            fps,
            self.transition_type
        )
        frames.extend(transition_frames)

        # Hold AFTER frame
        if hold_after > 0:
            after_frames = [img_after.copy() for _ in range(int(hold_after * fps))]
            frames.extend(after_frames)

        # Add side-by-side comparison if requested
        if self.side_by_side:
            comparison = VisualEffects.create_side_by_side(img_before, img_after)

            if self.labels:
                comparison = VisualEffects.add_label(comparison, "COMPARISON", "top-center")

            comparison_frames = [
                comparison.copy()
                for _ in range(int(comparison_duration * fps))
            ]
            frames.extend(comparison_frames)

        logger.info(f"Generated {len(frames)} frames")
        return frames

    def save_video(
        self,
        frames: List[np.ndarray],
        fps: int = 24,
        codec: str = 'mp4v'
    ) -> Path:
        """
        Save frames as MP4 video.

        Args:
            frames: List of frames
            fps: Frames per second
            codec: Video codec (mp4v, avc1, etc.)

        Returns:
            Path to saved video file
        """
        if not frames:
            raise ValueError("No frames to save")

        video_path = self.output_dir / f"{self.output_name}.mp4"

        height, width = frames[0].shape[:2]
        fourcc = cv2.VideoWriter_fourcc(*codec)
        out = cv2.VideoWriter(str(video_path), fourcc, fps, (width, height))

        for frame in frames:
            out.write(frame)

        out.release()

        logger.info(f"Video saved: {video_path}")
        return video_path

    def save_gif(
        self,
        frames: List[np.ndarray],
        fps: int = 24,
        high_quality: bool = False
    ) -> Path:
        """
        Save frames as GIF.

        Args:
            frames: List of frames
            fps: Frames per second
            high_quality: Use high quality encoding

        Returns:
            Path to saved GIF file
        """
        if not frames:
            raise ValueError("No frames to save")

        gif_path = self.output_dir / f"{self.output_name}.gif"

        # Convert BGR to RGB
        rgb_frames = [cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) for frame in frames]

        # Save with options
        kwargs = {'fps': fps, 'loop': 0}

        if high_quality:
            kwargs['optimize'] = True
            kwargs['subrectangles'] = True

        imageio.mimsave(gif_path, rgb_frames, **kwargs)

        logger.info(f"GIF saved: {gif_path}")
        return gif_path

    def generate_all(
        self,
        duration: float = 2.0,
        fps: int = 24,
        hold_before: float = 1.0,
        hold_after: float = 1.0,
        gif_only: bool = False,
        high_quality: bool = False
    ) -> Tuple[Optional[Path], Path]:
        """
        Generate complete demo with all options.

        Args:
            duration: Transition duration in seconds
            fps: Frames per second
            hold_before: Hold before image duration in seconds
            hold_after: Hold after image duration in seconds
            gif_only: Generate only GIF (skip video)
            high_quality: Use high quality encoding

        Returns:
            Tuple of (video_path, gif_path)
        """
        logger.info(f"Generating demo: {self.output_name}")

        # Generate frames
        frames = self.generate_frames(
            duration=duration,
            fps=fps,
            hold_before=hold_before,
            hold_after=hold_after
        )

        # Save GIF
        gif_path = self.save_gif(frames, fps, high_quality)

        # Save video if requested
        video_path = None
        if not gif_only:
            video_path = self.save_video(frames, fps)

        logger.info(f"Demo ready! Output directory: {self.output_dir}")
        return video_path, gif_path
