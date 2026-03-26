"""
Command-line interface for demo generation.
Provides argument parsing and user interaction.
"""

import argparse
import sys
from pathlib import Path
import logging

from .generator import DemoGenerator

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def validate_image_path(path: str) -> Path:
    """
    Validate image file path.

    Args:
        path: Path to image file

    Returns:
        Validated Path object

    Raises:
        argparse.ArgumentTypeError: If path is invalid
    """
    file_path = Path(path)

    if not file_path.exists():
        raise argparse.ArgumentTypeError(f"File not found: {path}")

    valid_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}

    if file_path.suffix.lower() not in valid_extensions:
        raise argparse.ArgumentTypeError(
            f"Invalid file format: {path}. Supported: {', '.join(valid_extensions)}"
        )

    return file_path


def parse_arguments() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="🎬 Professional Demo Generator - Turn before/after images into stunning videos and GIFs",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s -i before.jpg -a after.jpg -n my_demo
  %(prog)s -i input.png -a output.png --title "OCR Arabic Demo" --side-by-side
  %(prog)s -i photo.jpg -a enhanced.jpg --no-labels --high-quality --gif-only
  %(prog)s -i img1.jpg -a img2.jpg --transition slide --border --duration 3.0
        """
    )

    # Required arguments
    parser.add_argument(
        "-i", "--input",
        required=True,
        type=validate_image_path,
        help="Input (before) image path"
    )
    parser.add_argument(
        "-a", "--annotated",
        required=True,
        type=validate_image_path,
        help="Annotated (after) image path"
    )
    parser.add_argument(
        "-n", "--name",
        default="demo",
        help="Output name (default: demo)"
    )

    # Visual effects
    parser.add_argument(
        "--title",
        type=str,
        help="Add title overlay to the demo"
    )
    parser.add_argument(
        "--side-by-side",
        action="store_true",
        help="Add side-by-side comparison at the end"
    )
    parser.add_argument(
        "--no-labels",
        action="store_true",
        help="Remove BEFORE/AFTER labels"
    )
    parser.add_argument(
        "--high-quality",
        action="store_true",
        help="Generate higher quality GIF (slower, larger file)"
    )
    parser.add_argument(
        "--border",
        action="store_true",
        help="Add white border around images"
    )
    parser.add_argument(
        "--transition",
        choices=["fade", "slide"],
        default="fade",
        help="Transition type between images (default: fade)"
    )

    # Technical options
    parser.add_argument(
        "-d", "--duration",
        type=float,
        default=2.0,
        help="Transition duration in seconds (default: 2.0)"
    )
    parser.add_argument(
        "--fps",
        type=int,
        default=24,
        help="Frames per second (default: 24)"
    )
    parser.add_argument(
        "--hold-before",
        type=float,
        default=1.0,
        help="Hold before image duration in seconds (default: 1.0)"
    )
    parser.add_argument(
        "--hold-after",
        type=float,
        default=1.0,
        help="Hold after image duration in seconds (default: 1.0)"
    )

    # Output options
    parser.add_argument(
        "--gif-only",
        action="store_true",
        help="Generate only GIF (skip video)"
    )
    parser.add_argument(
        "--video-only",
        action="store_true",
        help="Generate only video (skip GIF)"
    )

    return parser.parse_args()


def main() -> int:
    """
    Main entry point for CLI.

    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        args = parse_arguments()

        # Validate mutual exclusivity
        if args.gif_only and args.video_only:
            logger.error("Cannot use both --gif-only and --video-only")
            return 1

        # Create generator
        generator = DemoGenerator(
            input_path=args.input,
            annotated_path=args.annotated,
            output_name=args.name,
            title=args.title,
            side_by_side=args.side_by_side,
            labels=not args.no_labels,
            border=args.border,
            transition_type=args.transition
        )

        # Generate demo
        video_path, gif_path = generator.generate_all(
            duration=args.duration,
            fps=args.fps,
            hold_before=args.hold_before,
            hold_after=args.hold_after,
            gif_only=args.gif_only or args.video_only,
            high_quality=args.high_quality
        )

        # Print summary
        print("\n✨ Demo generation completed successfully!")
        print(f"📁 Output directory: {generator.output_dir}")

        if not args.video_only:
            print(f"🎬 GIF: {gif_path.name}")

        if not args.gif_only:
            print(f"🎥 Video: {video_path.name}")

        return 0

    except KeyboardInterrupt:
        logger.error("Process interrupted by user")
        return 1

    except Exception as e:
        logger.error(f"Failed to generate demo: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
