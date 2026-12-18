"""Expose the emotion detector as the package's public function."""

from .emotion_detection import emotion_detector

__all__ = ["emotion_detector"]
