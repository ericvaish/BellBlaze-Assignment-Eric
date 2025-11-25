"""
Speech-to-Text (Transcription) Module
Extract and transcribe speech from video with accurate timestamps using Whisper.
"""

import whisper
import json
from moviepy import VideoFileClip
import tempfile
import os


def extract_audio(video_path: str) -> str:
    """
    Extract audio from video file.
    
    Args:
        video_path: Path to video file
        
    Returns:
        Path to extracted audio file
    """
    video = VideoFileClip(video_path)
    
    # Create temp file for audio
    temp_audio = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    temp_audio.close()
    
    # Extract audio
    video.audio.write_audiofile(temp_audio.name)
    video.close()
    
    return temp_audio.name


def transcribe_audio(video_path: str, output_file: str) -> list:
    """
    Transcribe audio from video file with timestamps.
    
    Args:
        video_path: Path to input video file
        output_file: Path to save transcription JSON
        
    Returns:
        List of transcription segments with timestamps
    """
    # Extract audio from video
    audio_path = extract_audio(video_path)
    
    try:
        # Load Whisper model
        model = whisper.load_model("base")
        
        # Transcribe with word-level timestamps
        result = model.transcribe(
            audio_path,
            word_timestamps=True,
            verbose=False
        )
        
        # Extract segments with timestamps
        segments = []
        for segment in result["segments"]:
            seg_data = {
                "id": segment["id"],
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"].strip()
            }
            segments.append(seg_data)
        
        # Save transcription to file
        transcription_data = {
            "language": result["language"],
            "full_text": result["text"],
            "segments": segments
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(transcription_data, f, ensure_ascii=False, indent=2)
        
        return segments
        
    finally:
        # Cleanup temp audio file
        if os.path.exists(audio_path):
            os.remove(audio_path)


def transcription_to_srt(segments: list, output_file: str):
    """
    Convert transcription segments to SRT format.
    
    Args:
        segments: List of transcription segments
        output_file: Path to save SRT file
    """
    def format_timestamp(seconds: float) -> str:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for i, segment in enumerate(segments, 1):
            start_time = format_timestamp(segment['start'])
            end_time = format_timestamp(segment['end'])
            text = segment['text']
            
            f.write(f"{i}\n")
            f.write(f"{start_time} --> {end_time}\n")
            f.write(f"{text}\n\n")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        output = sys.argv[2] if len(sys.argv) > 2 else "transcription.json"
        segments = transcribe_audio(sys.argv[1], output)
        print(f"Transcription saved to: {output}")
        print(f"Total segments: {len(segments)}")
    else:
        print("Usage: python transcriber.py <video_path> [output_file]")

