"""
Example usage of Saxophone Separator.

This script demonstrates how to use the saxophone separator
for both single file and batch processing.
"""

from pathlib import Path
from sax_separator import SaxophoneSeparator


def example_single_file():
    """
    Example: Separate a single audio file.
    """
    print("=" * 50)
    print("Example: Single File Processing")
    print("=" * 50)
    
    # Initialize the separator
    # Use 'htdemucs_ft' for best quality (slower)
    # Use 'htdemucs' for faster processing
    print("\n1. Initializing separator...")
    separator = SaxophoneSeparator(
        model_name='htdemucs_ft',
        device=None  # Auto-detect (cuda > mps > cpu)
    )
    
    # Show model info
    info = separator.get_model_info()
    print(f"   Model: {info['model_name']}")
    print(f"   Device: {info['device']}")
    print(f"   Sample Rate: {info['samplerate']} Hz")
    print(f"   Sources: {', '.join(info['sources'])}")
    
    # Process a file
    input_file = "path/to/your/saxophone_song.mp3"
    output_dir = "./output"
    
    print(f"\n2. Processing: {input_file}")
    print(f"   Output directory: {output_dir}")
    
    # Note: This will fail if the file doesn't exist
    # Replace with an actual file path to test
    try:
        results = separator.separate_file(
            input_path=input_file,
            output_dir=output_dir,
            output_format='wav',  # Options: wav, mp3, flac
            extract_saxophone=True,
            extract_accompaniment=True
        )
        
        print("\n3. Separation complete!")
        print("   Output files:")
        for name, path in results.items():
            print(f"     • {name}: {path}")
            
    except FileNotFoundError:
        print(f"\n   Note: File not found: {input_file}")
        print("   Please update the path to an existing audio file.")


def example_batch_processing():
    """
    Example: Batch process multiple files.
    """
    print("\n" + "=" * 50)
    print("Example: Batch Processing")
    print("=" * 50)
    
    print("\n1. Initializing separator...")
    separator = SaxophoneSeparator(model_name='htdemucs')
    
    # Find all audio files in a directory
    input_dir = Path("./music")
    output_dir = "./output"
    
    print(f"\n2. Scanning directory: {input_dir}")
    
    # Supported extensions
    extensions = ['.mp3', '.wav', '.flac', '.m4a']
    audio_files = []
    for ext in extensions:
        audio_files.extend(input_dir.glob(f"*{ext}"))
    
    if not audio_files:
        print(f"   No audio files found in {input_dir}")
        print("   Please create the directory and add some audio files.")
        return
    
    print(f"   Found {len(audio_files)} audio files")
    
    print(f"\n3. Processing files...")
    results = separator.separate_batch(
        input_files=audio_files,
        output_dir=output_dir,
        output_format='mp3'
    )
    
    print(f"\n4. Batch processing complete!")
    print(f"   Successfully processed: {len([r for r in results if r])} files")
    print(f"   Failed: {len([r for r in results if not r])} files")


def example_custom_processing():
    """
    Example: Custom processing with memory-efficient segmentation.
    """
    print("\n" + "=" * 50)
    print("Example: Memory-Efficient Processing")
    print("=" * 50)
    
    print("\n1. Initializing separator with segmentation...")
    # Process in 10-second segments to save memory
    separator = SaxophoneSeparator(
        model_name='htdemucs_ft',
        segment_length=10  # seconds
    )
    
    print("\n2. This mode is useful for:")
    print("   • Long audio files (> 5 minutes)")
    print("   • Limited GPU memory")
    print("   • Processing on CPU")
    
    # Processing is the same as before
    # separator.separate_file(...)


def example_python_api():
    """
    Example: Using the Python API directly with numpy arrays.
    """
    print("\n" + "=" * 50)
    print("Example: Direct Python API")
    print("=" * 50)
    
    from sax_separator.audio import load_audio, save_audio
    
    print("\n1. Loading audio file...")
    # audio, sr = load_audio("input.mp3", sr=44100)
    print("   (Commented out - requires actual file)")
    
    print("\n2. Initializing separator...")
    separator = SaxophoneSeparator()
    
    print("\n3. Separating audio...")
    # stems = separator.separate(audio, sr=sr)
    print("   (Commented out - requires actual audio)")
    
    print("\n4. Accessing individual stems:")
    print("   stems['drums']     -> Drum track")
    print("   stems['bass']      -> Bass track")
    print("   stems['vocals']    -> Vocal track")
    print("   stems['other']     -> Other instruments (includes saxophone)")
    
    print("\n5. Saving results:")
    # save_audio("saxophone.wav", stems['other'], sr=44100)
    print("   (Commented out - requires actual audio)")


def main():
    """
    Run all examples.
    """
    print("\n")
    print("╔" + "=" * 48 + "╗")
    print("║" + " " * 10 + "SAXOPHONE SEPARATOR EXAMPLES" + " " * 10 + "║")
    print("╚" + "=" * 48 + "╝")
    print("\n")
    
    try:
        example_single_file()
    except Exception as e:
        print(f"Error in single file example: {e}")
    
    try:
        example_batch_processing()
    except Exception as e:
        print(f"Error in batch example: {e}")
    
    try:
        example_custom_processing()
    except Exception as e:
        print(f"Error in custom processing example: {e}")
    
    try:
        example_python_api()
    except Exception as e:
        print(f"Error in Python API example: {e}")
    
    print("\n" + "=" * 50)
    print("Examples completed!")
    print("=" * 50)
    print("\nFor more information, see README.md")
    print("To get started:")
    print("  1. Install dependencies: pip install -r requirements.txt")
    print("  2. Run CLI: python cli.py --help")
    print("  3. Try with a real file: python cli.py separate your_file.mp3")
    print()


if __name__ == "__main__":
    main()
