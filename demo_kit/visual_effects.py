"""
Visual effects module for demo generation.
Provides professional overlays, transitions, and animations.
"""

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from typing import List, Optional, Tuple
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VisualEffects:
    """Professional visual effects for demo generation."""

    @staticmethod
    def add_label(
        frame: np.ndarray,
        text: str,
        position: str = "top-left",
        font_size: int = 48,
        background_opacity: float = 0.7
    ) -> np.ndarray:
        """
        Add text label to frame with semi-transparent background.

        Args:
            frame: Input image (BGR format)
            text: Text to display
            position: One of: top-left, top-right, bottom-left, bottom-right, top-center
            font_size: Font size in pixels
            background_opacity: Opacity of background rectangle (0-1)

        Returns:
            Image with label overlay
        """
        h, w = frame.shape[:2]

        # Convert to RGB for PIL
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_img = Image.fromarray(frame_rgb)
        draw = ImageDraw.Draw(pil_img, "RGBA")

        # Try multiple font locations
        font = None
        font_paths = [
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "C:\\Windows\\Fonts\\arial.ttf"
        ]

        for font_path in font_paths:
            try:
                font = ImageFont.truetype(font_path, font_size)
                break
            except (IOError, OSError):
                continue

        if font is None:
            font = ImageFont.load_default()

        # Calculate text size
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        # Calculate position
        padding = 20
        if position == "top-left":
            x, y = padding, padding
        elif position == "top-right":
            x, y = w - text_width - padding, padding
        elif position == "bottom-left":
            x, y = padding, h - text_height - padding
        elif position == "bottom-right":
            x, y = w - text_width - padding, h - text_height - padding
        elif position == "top-center":
            x, y = (w - text_width) // 2, padding
        else:
            x, y = padding, padding

        # Draw background rectangle with opacity
        bg_color = (0, 0, 0, int(255 * background_opacity))
        draw.rectangle(
            [x - 10, y - 10, x + text_width + 10, y + text_height + 10],
            fill=bg_color
        )

        # Draw text
        draw.text((x, y), text, fill=(255, 255, 255, 255), font=font)

        # Convert back to BGR
        return cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)

    @staticmethod
    def create_side_by_side(
        img1: np.ndarray,
        img2: np.ndarray,
        separator_width: int = 10,
        separator_color: Tuple[int, int, int] = (255, 255, 255)
    ) -> np.ndarray:
        """
        Create side-by-side comparison image with separator.

        Args:
            img1: First image (BGR)
            img2: Second image (BGR)
            separator_width: Width of separator line in pixels
            separator_color: RGB color of separator

        Returns:
            Combined side-by-side image
        """
        # Ensure same height
        h1, w1 = img1.shape[:2]
        h2, w2 = img2.shape[:2]

        if h1 != h2:
            # Resize to match heights
            if h1 > h2:
                new_w2 = int(w2 * h1 / h2)
                img2 = cv2.resize(img2, (new_w2, h1))
            else:
                new_w1 = int(w1 * h2 / h1)
                img1 = cv2.resize(img1, (new_w1, h2))

        # Create separator
        separator = np.full(
            (img1.shape[0], separator_width, 3),
            separator_color,
            dtype=np.uint8
        )

        # Concatenate
        combined = np.hstack([img1, separator, img2])

        return combined

    @staticmethod
    def add_title_overlay(
        frame: np.ndarray,
        title: str,
        duration: float = 1.0,
        fps: int = 24,
        font_size: int = 60
    ) -> List[np.ndarray]:
        """
        Create title animation frames with fade-in effect.

        Args:
            frame: Base frame for title
            title: Title text
            duration: Duration of title in seconds
            fps: Frames per second
            font_size: Font size in pixels

        Returns:
            List of frames with title animation
        """
        frames = []
        total_frames = int(duration * fps)
        fade_frames = min(int(fps * 0.3), total_frames)  # 0.3 seconds fade

        # Create base frame with overlay
        base_frame = frame.copy()

        # Add semi-transparent black overlay area
        overlay_height = 120
        overlay = base_frame[:overlay_height].copy()
        overlay = cv2.addWeighted(overlay, 0.4, np.zeros_like(overlay), 0.6, 0)
        base_frame[:overlay_height] = overlay

        # Try to load font
        font = cv2.FONT_HERSHEY_DUPLEX
        font_scale = font_size / 30.0
        thickness = 2

        # Get text size
        text_size = cv2.getTextSize(title, font, font_scale, thickness)[0]
        text_x = (frame.shape[1] - text_size[0]) // 2
        text_y = 70

        # Generate frames with fade
        for i in range(total_frames):
            frame_with_title = base_frame.copy()

            # Calculate alpha for fade
            if i < fade_frames:
                alpha = i / fade_frames
            else:
                alpha = 1.0

            # Draw text with alpha
            if alpha > 0:
                text_color = (int(255 * alpha), int(255 * alpha), int(255 * alpha))
                cv2.putText(
                    frame_with_title,
                    title,
                    (text_x, text_y),
                    font,
                    font_scale,
                    text_color,
                    thickness,
                    cv2.LINE_AA
                )

            frames.append(frame_with_title)

        return frames

    @staticmethod
    def create_transition(
        img1: np.ndarray,
        img2: np.ndarray,
        duration: float,
        fps: int,
        transition_type: str = "fade"
    ) -> List[np.ndarray]:
        """
        Create transition frames between two images.

        Args:
            img1: Start image
            img2: End image
            duration: Transition duration in seconds
            fps: Frames per second
            transition_type: Type of transition ("fade" or "slide")

        Returns:
            List of transition frames
        """
        frames = []
        total_frames = int(duration * fps)

        if transition_type == "fade":
            for i in range(total_frames):
                alpha = i / total_frames
                frame = cv2.addWeighted(img1, 1 - alpha, img2, alpha, 0)
                frames.append(frame)

        elif transition_type == "slide":
            h, w = img1.shape[:2]

            for i in range(total_frames):
                progress = i / total_frames
                shift = int(w * progress)

                # Create frame with sliding effect
                frame = img1.copy()
                frame[:, :w - shift] = img2[:, shift:]

                frames.append(frame)

        else:
            # Default to fade
            for i in range(total_frames):
                alpha = i / total_frames
                frame = cv2.addWeighted(img1, 1 - alpha, img2, alpha, 0)
                frames.append(frame)

        return frames

    @staticmethod
    def add_border(
        frame: np.ndarray,
        border_width: int = 5,
        border_color: Tuple[int, int, int] = (255, 255, 255)
    ) -> np.ndarray:
        """
        Add border around image.

        Args:
            frame: Input image
            border_width: Width of border in pixels
            border_color: RGB color of border

        Returns:
            Image with border
        """
        return cv2.copyMakeBorder(
            frame,
            border_width,
            border_width,
            border_width,
            border_width,
            cv2.BORDER_CONSTANT,
            value=border_color
        )

    @staticmethod
    def resize_to_match(
        img1: np.ndarray,
        img2: np.ndarray,
        method: str = "min"
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Resize images to matching dimensions.

        Args:
            img1: First image
            img2: Second image
            method: Resize method ("min", "max", "first", "second")

        Returns:
            Tuple of resized images (img1, img2)
        """
        h1, w1 = img1.shape[:2]
        h2, w2 = img2.shape[:2]

        if method == "min":
            target_h = min(h1, h2)
            target_w = min(w1, w2)
        elif method == "max":
            target_h = max(h1, h2)
            target_w = max(w1, w2)
        elif method == "first":
            target_h, target_w = h1, w1
        else:  # second
            target_h, target_w = h2, w2

        if (h1, w1) != (target_h, target_w):
            img1 = cv2.resize(img1, (target_w, target_h))

        if (h2, w2) != (target_h, target_w):
            img2 = cv2.resize(img2, (target_w, target_h))

        return img1, img2
