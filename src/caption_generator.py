"""
Caption Generation Module
Create subtitle files (.srt) from translation output.
"""

import json


def format_timestamp(seconds: float) -> str:
    """
    Format seconds to SRT timestamp format.
    
    Args:
        seconds: Time in seconds
        
    Returns:
        Formatted timestamp string (HH:MM:SS,mmm)
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def create_subtitles(segments: list, output_file: str) -> str:
    """
    Create SRT subtitle file from translated segments.
    
    Args:
        segments: List of translated segments with timestamps
        output_file: Path to save SRT file
        
    Returns:
        Path to generated subtitle file
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        for i, segment in enumerate(segments, 1):
            start_time = format_timestamp(segment['start'])
            end_time = format_timestamp(segment['end'])
            
            # Use translated text if available, otherwise use original
            text = segment.get('translated_text', segment.get('text', ''))
            
            f.write(f"{i}\n")
            f.write(f"{start_time} --> {end_time}\n")
            f.write(f"{text}\n\n")
    
    return output_file


def create_subtitles_vtt(segments: list, output_file: str) -> str:
    """
    Create VTT subtitle file from translated segments.
    
    Args:
        segments: List of translated segments with timestamps
        output_file: Path to save VTT file
        
    Returns:
        Path to generated subtitle file
    """
    def format_vtt_timestamp(seconds: float) -> str:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("WEBVTT\n\n")
        
        for i, segment in enumerate(segments, 1):
            start_time = format_vtt_timestamp(segment['start'])
            end_time = format_vtt_timestamp(segment['end'])
            
            text = segment.get('translated_text', segment.get('text', ''))
            
            f.write(f"{i}\n")
            f.write(f"{start_time} --> {end_time}\n")
            f.write(f"{text}\n\n")
    
    return output_file


def create_subtitles_from_file(input_file: str, output_file: str, format: str = 'srt') -> str:
    """
    Create subtitle file from a translation JSON file.
    
    Args:
        input_file: Path to translation JSON file
        output_file: Path to save subtitle file
        format: Output format ('srt' or 'vtt')
        
    Returns:
        Path to generated subtitle file
    """
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    segments = data.get('segments', [])
    
    if format == 'vtt':
        return create_subtitles_vtt(segments, output_file)
    else:
        return create_subtitles(segments, output_file)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) >= 2:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else "subtitles.srt"
        fmt = sys.argv[3] if len(sys.argv) > 3 else "srt"
        
        result = create_subtitles_from_file(input_file, output_file, fmt)
        print(f"Subtitles saved to: {result}")
    else:
        print("Usage: python caption_generator.py <translation_file> [output_file] [format]")
        print("       format: 'srt' (default) or 'vtt'")

