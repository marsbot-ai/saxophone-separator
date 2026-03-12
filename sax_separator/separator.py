"""
Core saxophone separation functionality.
"""

import torch
import torchaudio
import numpy as np
from pathlib import Path
from typing import Union, Optional, Dict, List
import warnings
from tqdm import tqdm

try:
    from demucs.pretrained import get_model
    from demucs.apply import apply_model
    DEMUC_AVAILABLE = True
except ImportError:
    DEMUC_AVAILABLE = False
    warnings.warn("Demucs not installed. Some features may be limited.")

from .audio import load_audio, save_audio, preprocess_for_separation, postprocess_separated


class SaxophoneSeparator:
    """
    Main class for saxophone separation from mixed audio.
    
    Uses deep learning models (Demucs by default) to separate saxophone
    from background accompaniment in music recordings.
    """
    
    AVAILABLE_MODELS = {
        "htdemucs": "Demucs v4 (HT) - 4 stems (drums, bass, vocals, other)",
        "htdemucs_ft": "Demucs v4 Fine-tuned - Better quality, slower",
        "htdemucs_6s": "Demucs v4 6-stem - Includes piano and guitar separation",
        "mdx": "MDX-Net - Alternative model",
    }
    
    def __init__(
        self,
        model_name: str = "htdemucs_ft",
        device: Optional[str] = None,
        segment_length: Optional[int] = None
    ):
        """
        Initialize the saxophone separator.
        
        Args:
            model_name: Name of the separation model to use
            device: Device to run on ('cuda', 'cpu', or None for auto)
            segment_length: Segment length for processing (None for auto)
        """
        self.model_name = model_name
        self.device = self._get_device(device)
        self.segment_length = segment_length
        self.model = None
        self._load_model()
    
    def _get_device(self, device: Optional[str]) -> str:
        """Determine the device to use."""
        if device is not None:
            return device
        if torch.cuda.is_available():
            return "cuda"
        if torch.backends.mps.is_available():
            return "mps"
        return "cpu"
    
    def _load_model(self):
        """Load the separation model."""
        if not DEMUC_AVAILABLE:
            raise RuntimeError(
                "Demucs is required but not installed. "
                "Install with: pip install demucs"
            )
        
        try:
            print(f"Loading model: {self.model_name}")
            self.model = get_model(self.model_name)
            self.model.to(self.device)
            self.model.eval()
            
            # Get model info
            self.sources = self.model.sources
            self.samplerate = self.model.samplerate
            
            print(f"Model loaded. Sources: {self.sources}")
            print(f"Sample rate: {self.samplerate} Hz")
            
        except Exception as e:
            raise RuntimeError(f"Failed to load model {self.model_name}: {e}")
    
    def separate_file(
        self,
        input_path: Union[str, Path],
        output_dir: Union[str, Path],
        output_format: str = "wav",
        extract_saxophone: bool = True,
        extract_accompaniment: bool = True
    ) -> Dict[str, Path]:
        """
        Separate saxophone from an audio file.
        
        Args:
            input_path: Path to input audio file
            output_dir: Directory for output files
            output_format: Output audio format (wav, mp3, flac)
            extract_saxophone: Whether to extract saxophone (from 'other' stem)
            extract_accompaniment: Whether to extract accompaniment
        
        Returns:
            Dictionary mapping stem names to output paths
        """
        input_path = Path(input_path)
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"Processing: {input_path.name}")
        
        # Load audio
        audio, sr = load_audio(input_path, sr=self.samplerate, mono=False)
        print(f"Loaded audio: {audio.shape}, SR: {sr} Hz")
        
        # Separate
        results = self.separate(audio)
        
        # Save outputs
        outputs = {}
        base_name = input_path.stem
        
        for stem_name, stem_audio in results.items():
            output_path = output_dir / f"{base_name}_{stem_name}.{output_format}"
            save_audio(output_path, stem_audio, sr=self.samplerate)
            outputs[stem_name] = output_path
            print(f"Saved: {output_path}")
        
        # Create saxophone-specific outputs
        if extract_saxophone and "other" in results:
            sax_path = output_dir / f"{base_name}_saxophone.{output_format}"
            save_audio(sax_path, results["other"], sr=self.samplerate)
            outputs["saxophone"] = sax_path
            print(f"Saved saxophone: {sax_path}")
        
        # Create accompaniment (everything except saxophone)
        if extract_accompaniment and "other" in results:
            accompaniment_stems = [s for s in self.sources if s != "other"]
            if accompaniment_stems:
                accompaniment = np.sum([results[s] for s in accompaniment_stems], axis=0)
                accomp_path = output_dir / f"{base_name}_accompaniment.{output_format}"
                save_audio(accomp_path, accompaniment, sr=self.samplerate)
                outputs["accompaniment"] = accomp_path
                print(f"Saved accompaniment: {accomp_path}")
        
        return outputs
    
    def separate(
        self,
        audio: Union[np.ndarray, torch.Tensor],
        sr: Optional[int] = None
    ) -> Dict[str, np.ndarray]:
        """
        Separate audio into stems.
        
        Args:
            audio: Input audio (channels, samples) or (batch, channels, samples)
            sr: Sample rate of input (will resample if different from model)
        
        Returns:
            Dictionary mapping stem names to audio arrays
        """
        if self.model is None:
            raise RuntimeError("Model not loaded. Call _load_model() first.")
        
        # Convert to torch tensor
        if isinstance(audio, np.ndarray):
            audio = torch.from_numpy(audio).float()
        
        # Ensure correct shape
        if audio.ndim == 1:
            audio = audio.unsqueeze(0).repeat(2, 1)  # Mono to stereo
        if audio.ndim == 2:
            audio = audio.unsqueeze(0)  # Add batch dimension
        
        audio = audio.to(self.device)
        
        # Resample if needed
        if sr and sr != self.samplerate:
            resampler = torchaudio.transforms.Resample(sr, self.samplerate).to(self.device)
            audio = resampler(audio)
        
        # Apply separation
        with torch.no_grad():
            if self.segment_length:
                # Process in segments for memory efficiency
                results = apply_model(
                    self.model,
                    audio,
                    segment=self.segment_length,
                    device=self.device
                )
            else:
                results = apply_model(self.model, audio, device=self.device)
        
        # Convert back to numpy
        results_dict = {}
        for i, source_name in enumerate(self.sources):
            source_audio = results[0, i].cpu().numpy()
            results_dict[source_name] = source_audio
        
        return results_dict
    
    def separate_batch(
        self,
        input_files: List[Union[str, Path]],
        output_dir: Union[str, Path],
        output_format: str = "wav"
    ) -> List[Dict[str, Path]]:
        """
        Process multiple files in batch.
        
        Args:
            input_files: List of input audio files
            output_dir: Output directory
            output_format: Output format
        
        Returns:
            List of result dictionaries
        """
        results = []
        for input_file in tqdm(input_files, desc="Processing files"):
            try:
                result = self.separate_file(input_file, output_dir, output_format)
                results.append(result)
            except Exception as e:
                warnings.warn(f"Failed to process {input_file}: {e}")
                results.append({})
        
        return results
    
    def get_model_info(self) -> Dict:
        """Get information about the loaded model."""
        return {
            "model_name": self.model_name,
            "device": self.device,
            "sources": self.sources,
            "samplerate": self.samplerate,
            "segment_length": self.segment_length
        }
