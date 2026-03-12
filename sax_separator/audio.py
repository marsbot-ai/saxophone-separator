"""
Audio processing utilities for saxophone separation.
"""

import numpy as np
import librosa
import soundfile as sf
import torch
import torchaudio
from pathlib import Path
from typing import Tuple, Optional
import warnings


def load_audio(
    path: str,
    sr: Optional[int] = 44100,
    mono: bool = False,
    offset: float = 0.0,
    duration: Optional[float] = None
) -> Tuple[np.ndarray, int]:
    """
    Load audio file with specified parameters.
    
    Args:
        path: Path to audio file
        sr: Target sample rate (None for original)
        mono: Convert to mono if True
        offset: Start time in seconds
        duration: Duration to load in seconds (None for all)
    
    Returns:
        Tuple of (audio_array, sample_rate)
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Audio file not found: {path}")
    
    # Try soundfile first (faster for many formats)
    try:
        audio, orig_sr = sf.read(str(path), 
                                  start=int(offset * sr) if sr else int(offset * 44100),
                                  frames=int(duration * sr) if duration and sr else None)
        
        # Convert to float32 if needed
        if audio.dtype != np.float32:
            audio = audio.astype(np.float32)
        
        # Handle mono conversion
        if mono and audio.ndim > 1:
            audio = np.mean(audio, axis=1)
        elif not mono and audio.ndim == 1:
            audio = np.stack([audio, audio], axis=0)
        elif audio.ndim > 1:
            audio = audio.T  # Channel first format
        
        # Resample if needed
        if sr and orig_sr != sr:
            audio = librosa.resample(audio, orig_sr=orig_sr, target_sr=sr)
            orig_sr = sr
        
        return audio, orig_sr
        
    except Exception as e:
        # Fallback to librosa
        warnings.warn(f"SoundFile failed, trying librosa: {e}")
        audio, orig_sr = librosa.load(
            path, 
            sr=sr, 
            mono=mono, 
            offset=offset, 
            duration=duration
        )
        if not mono and audio.ndim == 1:
            audio = np.stack([audio, audio])
        return audio, orig_sr or sr


def save_audio(
    path: str,
    audio: np.ndarray,
    sr: int = 44100,
    format: Optional[str] = None,
    normalize: bool = True
) -> None:
    """
    Save audio to file.
    
    Args:
        path: Output path
        audio: Audio array (channels, samples) or (samples,)
        sr: Sample rate
        format: Output format (None for auto-detect from extension)
        normalize: Normalize audio to prevent clipping
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    # Ensure correct shape
    if audio.ndim == 1:
        audio = audio[np.newaxis, :]
    elif audio.shape[0] > 2 and audio.ndim == 2:
        # Probably (samples, channels) format, transpose
        audio = audio.T
    
    # Normalize if requested
    if normalize:
        max_val = np.max(np.abs(audio))
        if max_val > 0:
            audio = audio / max_val * 0.95
    
    # Convert to (samples, channels) for soundfile
    if audio.shape[0] <= 2:
        audio = audio.T
    
    sf.write(str(path), audio, sr, format=format)


def get_audio_info(path: str) -> dict:
    """
    Get audio file information.
    
    Args:
        path: Path to audio file
    
    Returns:
        Dictionary with audio info
    """
    path = Path(path)
    info = sf.info(str(path))
    
    return {
        "duration": info.duration,
        "sample_rate": info.samplerate,
        "channels": info.channels,
        "format": info.format,
        "subtype": info.subtype
    }


def preprocess_for_separation(
    audio: np.ndarray,
    target_sr: int = 44100
) -> torch.Tensor:
    """
    Preprocess audio array for separation model.
    
    Args:
        audio: Input audio array
        target_sr: Target sample rate
    
    Returns:
        Preprocessed torch tensor
    """
    # Ensure stereo
    if audio.ndim == 1:
        audio = np.stack([audio, audio])
    elif audio.shape[0] > 2:
        audio = audio.T
    
    # Convert to torch tensor
    if isinstance(audio, np.ndarray):
        audio = torch.from_numpy(audio).float()
    
    return audio


def postprocess_separated(
    audio: torch.Tensor,
    original_shape: Optional[Tuple] = None
) -> np.ndarray:
    """
    Postprocess separated audio back to numpy array.
    
    Args:
        audio: Output from separation model
        original_shape: Original audio shape for validation
    
    Returns:
        Processed numpy array
    """
    if isinstance(audio, torch.Tensor):
        audio = audio.cpu().numpy()
    
    # Ensure correct shape
    if audio.ndim == 3:
        audio = audio[0]  # Remove batch dimension
    
    return audio
