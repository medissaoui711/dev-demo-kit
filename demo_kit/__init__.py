"""
dev-demo-kit - Professional demo generator for developers
Turn before/after images into stunning videos and GIFs with one command.
"""

__version__ = "0.2.0"
__author__ = "Your Name"
__license__ = "MIT"

from .generator import DemoGenerator
from .visual_effects import VisualEffects
from .cli import main

__all__ = ["DemoGenerator", "VisualEffects", "main"]
