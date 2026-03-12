"""
Command-line interface for Saxophone Separator.
"""

import click
from pathlib import Path
from typing import Optional
import sys

from sax_separator import SaxophoneSeparator
from sax_separator.audio import get_audio_info


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """
    Saxophone Separator - Extract saxophone from mixed audio.
    
    Uses deep learning to separate saxophone tracks from accompaniment
    in music recordings.
    """
    pass


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output-dir', '-o', default='./output', 
              help='Output directory (default: ./output)')
@click.option('--format', '-f', default='wav', 
              type=click.Choice(['wav', 'mp3', 'flac']),
              help='Output format (default: wav)')
@click.option('--model', '-m', default='htdemucs_ft',
              type=click.Choice(['htdemucs', 'htdemucs_ft', 'htdemucs_6s']),
              help='Separation model (default: htdemucs_ft)')
@click.option('--device', '-d', default=None,
              type=click.Choice(['cuda', 'cpu', 'mps']),
              help='Device for computation (default: auto)')
@click.option('--segment', '-s', default=None, type=int,
              help='Segment length in seconds (for memory efficiency)')
@click.option('--sax-only', is_flag=True,
              help='Only output saxophone track')
@click.option('--accompaniment-only', is_flag=True,
              help='Only output accompaniment track')
def separate(
    input_file: str,
    output_dir: str,
    format: str,
    model: str,
    device: Optional[str],
    segment: Optional[int],
    sax_only: bool,
    accompaniment_only: bool
):
    """
    Separate saxophone from an audio file.
    
    INPUT_FILE: Path to the input audio file
    """
    try:
        # Initialize separator
        separator = SaxophoneSeparator(
            model_name=model,
            device=device,
            segment_length=segment
        )
        
        # Show audio info
        info = get_audio_info(input_file)
        click.echo(f"Input: {input_file}")
        click.echo(f"Duration: {info['duration']:.2f}s, "
                  f"SR: {info['sample_rate']}Hz, "
                  f"Channels: {info['channels']}")
        
        # Separate
        extract_sax = not accompaniment_only
        extract_accomp = not sax_only
        
        results = separator.separate_file(
            input_file,
            output_dir,
            format,
            extract_saxophone=extract_sax,
            extract_accompaniment=extract_accomp
        )
        
        click.echo("\n✓ Separation complete!")
        click.echo("\nOutput files:")
        for name, path in results.items():
            click.echo(f"  • {name}: {path}")
        
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.argument('input_dir', type=click.Path(exists=True, file_okay=False))
@click.option('--output-dir', '-o', default='./output',
              help='Output directory (default: ./output)')
@click.option('--format', '-f', default='wav',
              type=click.Choice(['wav', 'mp3', 'flac']),
              help='Output format')
@click.option('--model', '-m', default='htdemucs_ft',
              type=click.Choice(['htdemucs', 'htdemucs_ft', 'htdemucs_6s']),
              help='Separation model')
@click.option('--device', '-d', default=None,
              type=click.Choice(['cuda', 'cpu', 'mps']),
              help='Device for computation')
@click.option('--extensions', '-e', default='mp3,wav,flac,m4a,aac',
              help='Audio file extensions to process (comma-separated)')
def batch(
    input_dir: str,
    output_dir: str,
    format: str,
    model: str,
    device: Optional[str],
    extensions: str
):
    """
    Process all audio files in a directory.
    
    INPUT_DIR: Directory containing audio files
    """
    from sax_separator.separator import SaxophoneSeparator
    
    try:
        # Initialize separator
        separator = SaxophoneSeparator(
            model_name=model,
            device=device
        )
        
        # Find audio files
        input_path = Path(input_dir)
        ext_list = [f".{e.strip().lstrip('.')}" for e in extensions.split(',')]
        
        audio_files = []
        for ext in ext_list:
            audio_files.extend(input_path.glob(f"**/*{ext}"))
        
        if not audio_files:
            click.echo(f"No audio files found in {input_dir}")
            sys.exit(1)
        
        click.echo(f"Found {len(audio_files)} audio files")
        
        # Process
        results = separator.separate_batch(audio_files, output_dir, format)
        
        click.echo(f"\n✓ Batch processing complete!")
        click.echo(f"Processed: {len([r for r in results if r])} files")
        click.echo(f"Failed: {len([r for r in results if not r])} files")
        
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@cli.command()
def models():
    """
    List available separation models.
    """
    click.echo("Available models:")
    click.echo()
    
    models_info = SaxophoneSeparator.AVAILABLE_MODELS
    for name, desc in models_info.items():
        click.echo(f"  {name}")
        click.echo(f"    {desc}")
        click.echo()
    
    click.echo("Recommendations:")
    click.echo("  • htdemucs_ft - Best quality, slower (recommended)")
    click.echo("  • htdemucs - Good quality, faster")
    click.echo("  • htdemucs_6s - If you need piano/guitar separation")


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
def info(input_file: str):
    """
    Show information about an audio file.
    
    INPUT_FILE: Path to the audio file
    """
    try:
        info_data = get_audio_info(input_file)
        
        click.echo(f"File: {input_file}")
        click.echo(f"Format: {info_data['format']}")
        click.echo(f"Subtype: {info_data['subtype']}")
        click.echo(f"Duration: {info_data['duration']:.2f} seconds")
        click.echo(f"Sample Rate: {info_data['sample_rate']} Hz")
        click.echo(f"Channels: {info_data['channels']}")
        
    except Exception as e:
        click.echo(f"Error reading file: {e}", err=True)
        sys.exit(1)


def main():
    """Entry point for the CLI."""
    cli()


if __name__ == '__main__':
    main()
