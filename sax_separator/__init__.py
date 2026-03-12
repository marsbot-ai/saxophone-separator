"""
Saxophone Separator - A tool for separating saxophone from mixed audio.

This package provides tools to isolate saxophone tracks from music recordings
using deep learning-based source separation.
"""

__version__ = "0.1.0"
__author__ = "Mars"
__email__ = ""

from .separator import SaxophoneSeparator
from .audio import load_audio, save_audio

__all__ = ["SaxophoneSeparator", "load_audio", "save_audio"]
