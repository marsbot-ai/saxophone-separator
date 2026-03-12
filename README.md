# 🎷 Saxophone Separator

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A deep learning-based tool for separating saxophone from mixed audio recordings. Built on top of [Demucs](https://github.com/facebookresearch/demucs) and other state-of-the-art source separation models.

## ✨ Features

- 🎵 Separate saxophone from accompaniment in music recordings
- 🚀 Support for multiple separation models (Demucs v4)
- 🎯 Batch processing for multiple files
- 🎛️ Command-line interface and Python API
- 🖥️ Optional Web UI for easy interaction
- 💾 Multiple output formats (WAV, MP3, FLAC)
- ⚡ GPU acceleration support (CUDA, MPS on Apple Silicon)

## 📦 Installation

### Requirements

- Python 3.8 or higher
- PyTorch 2.0+
- CUDA (optional, for GPU acceleration)

### Install from source

```bash
# Clone the repository
git clone https://github.com/yourusername/saxophone-separator.git
cd saxophone-separator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### GPU Support

For NVIDIA GPU acceleration:
```bash
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu118
```

For Apple Silicon (M1/M2/M3):
```bash
pip install torch torchaudio
```

## 🚀 Quick Start

### Command Line Usage

```bash
# Separate a single file
python cli.py separate input.mp3 -o ./output

# Specify output format
python cli.py separate input.mp3 -o ./output -f mp3

# Use specific model
python cli.py separate input.mp3 --model htdemucs_ft

# Batch process a directory
python cli.py batch ./music_folder -o ./output -f wav

# Only extract saxophone track
python cli.py separate input.mp3 --sax-only

# Show audio file info
python cli.py info input.mp3
```

### Python API

```python
from sax_separator import SaxophoneSeparator

# Initialize separator
separator = SaxophoneSeparator(model_name='htdemucs_ft')

# Separate a file
results = separator.separate_file(
    input_path='input.mp3',
    output_dir='./output',
    output_format='wav'
)

# Output will contain:
# - drums.wav
# - bass.wav
# - vocals.wav
# - other.wav (contains saxophone)
# - saxophone.wav (extracted from other)
# - accompaniment.wav (everything except saxophone)
```

### Processing Audio Arrays

```python
import numpy as np
from sax_separator import SaxophoneSeparator
from sax_separator.audio import load_audio, save_audio

# Load audio
audio, sr = load_audio('input.mp3', sr=44100)

# Initialize and separate
separator = SaxophoneSeparator()
stems = separator.separate(audio, sr=sr)

# stems is a dict with keys: drums, bass, vocals, other
saxophone = stems['other']  # Saxophone is typically in the 'other' stem

# Save result
save_audio('saxophone.wav', saxophone, sr=44100)
```

## 🎛️ Available Models

| Model | Description | Quality | Speed |
|-------|-------------|---------|-------|
| `htdemucs` | Demucs v4 base | Good | Fast |
| `htdemucs_ft` | Demucs v4 fine-tuned | Best | Slow |
| `htdemucs_6s` | Demucs v4 6-stem | Good | Medium |

**Recommendation**: Use `htdemucs_ft` for best quality, `htdemucs` for faster processing.

## 📁 Output Structure

```
output/
├── input_drums.wav      # Drum track
├── input_bass.wav       # Bass track
├── input_vocals.wav     # Vocal track (if any)
├── input_other.wav      # Other instruments (includes saxophone)
├── input_saxophone.wav  # Extracted saxophone
└── input_accompaniment.wav  # Everything except saxophone
```

## 🔧 Advanced Usage

### Memory-Efficient Processing

For long audio files, process in segments:

```python
separator = SaxophoneSeparator(
    model_name='htdemucs_ft',
    segment_length=10  # Process 10-second segments
)
```

### Custom Device Selection

```python
# Force CPU
separator = SaxophoneSeparator(device='cpu')

# Use MPS (Apple Silicon)
separator = SaxophoneSeparator(device='mps')
```

### Batch Processing

```python
from pathlib import Path

separator = SaxophoneSeparator()
input_files = list(Path('./music').glob('*.mp3'))

results = separator.separate_batch(
    input_files,
    output_dir='./output',
    output_format='mp3'
)
```

## ⚙️ System Requirements

### Minimum
- CPU: Any modern x86_64 processor
- RAM: 8 GB
- Storage: 2 GB free space

### Recommended
- CPU: Multi-core processor
- GPU: NVIDIA GPU with 8GB+ VRAM (or Apple Silicon)
- RAM: 16 GB
- Storage: 5 GB free space

## 🐛 Troubleshooting

### Out of Memory

If you encounter OOM errors with long audio files:
```bash
python cli.py separate long_file.mp3 --segment 10
```

### Slow Processing

Use the faster model:
```bash
python cli.py separate input.mp3 --model htdemucs
```

### Audio Format Issues

Install ffmpeg for better format support:
```bash
# Ubuntu/Debian
sudo apt-get install ffmpeg

# macOS
brew install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Demucs](https://github.com/facebookresearch/demucs) by Facebook Research for the separation models
- [Librosa](https://librosa.org/) for audio processing
- [PyTorch](https://pytorch.org/) for the deep learning framework

## 📧 Contact

If you have any questions or suggestions, please open an issue on GitHub.

---

Made with ❤️ for saxophone enthusiasts 🎷
