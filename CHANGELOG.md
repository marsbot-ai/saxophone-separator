# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2025-03-12

### Added
- Initial release of Saxophone Separator
- Core separation functionality using Demucs models
- Command-line interface with multiple commands:
  - `separate` - Single file processing
  - `batch` - Batch processing
  - `models` - List available models
  - `info` - Audio file information
- Python API for programmatic access
- Support for multiple output formats (WAV, MP3, FLAC)
- GPU acceleration support (CUDA, MPS)
- Memory-efficient segmented processing
- Batch processing for multiple files
- Comprehensive documentation (English and Chinese)
- Installation script for easy setup
- CI/CD workflow with GitHub Actions
- Example scripts and usage demonstrations

### Technical Details
- Built on PyTorch and Demucs
- Audio processing with librosa and soundfile
- CLI built with Click
- MIT License

[Unreleased]: https://github.com/yourusername/saxophone-separator/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/yourusername/saxophone-separator/releases/tag/v0.1.0
