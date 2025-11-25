"""
Language Detection Module
Automatically detect the spoken language from video/audio using Whisper.
"""

import whisper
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


def detect_language(video_path: str) -> str:
    """
    Detect the spoken language from a video file using Whisper.
    
    Args:
        video_path: Path to input video file
        
    Returns:
        Detected language code (e.g., 'en', 'hi', 'es')
    """
    # Extract audio from video
    audio_path = extract_audio(video_path)
    
    try:
        # Load Whisper model (using base for speed, can use larger for accuracy)
        model = whisper.load_model("base")
        
        # Load audio and detect language
        audio = whisper.load_audio(audio_path)
        audio = whisper.pad_or_trim(audio)
        
        # Make log-Mel spectrogram
        mel = whisper.log_mel_spectrogram(audio).to(model.device)
        
        # Detect language
        _, probs = model.detect_language(mel)
        detected_lang = max(probs, key=probs.get)
        
        return detected_lang
        
    finally:
        # Cleanup temp audio file
        if os.path.exists(audio_path):
            os.remove(audio_path)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        lang = detect_language(sys.argv[1])
        print(f"Detected language: {lang}")
    else:
        print("Usage: python language_detector.py <video_path>")

