"""
Goh Music Beta v0.1
Music effects library with 3 built-in effects
"""

from .processor import MusicProcessor
from .effects import AVAILABLE_EFFECTS

__version__ = "0.1.0-beta"
__all__ = ["MusicProcessor", "AVAILABLE_EFFECTS"]
