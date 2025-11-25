"""
Video Merger Module
Merge dubbed audio and captions with the original video.
"""

import subprocess
import os
from moviepy import VideoFileClip, AudioFileClip


def merge_video(
    video_path: str,
    audio_path: str,
    subtitle_path: str,
    output_path: str
) -> str:
    """
    Merge video with dubbed audio and burn-in subtitles.
    
    Args:
        video_path: Path to original video file
        audio_path: Path to dubbed audio file
        subtitle_path: Path to subtitle file (.srt)
        output_path: Path for output video file
        
    Returns:
        Path to merged video file
    """
    # Use FFmpeg for reliable video processing with subtitle burn-in
    # This approach handles audio sync and subtitle rendering properly
    
    try:
        # FFmpeg command to:
        # 1. Take video from original
        # 2. Replace audio with dubbed audio
        # 3. Burn-in subtitles
        cmd = [
            'ffmpeg',
            '-y',  # Overwrite output
            '-i', video_path,  # Input video
            '-i', audio_path,  # Input audio
            '-vf', f"subtitles='{subtitle_path}'",  # Burn-in subtitles
            '-map', '0:v',  # Use video from first input
            '-map', '1:a',  # Use audio from second input
            '-c:v', 'libx264',  # Video codec
            '-c:a', 'aac',  # Audio codec
            '-shortest',  # Match duration to shortest stream
            output_path
        ]
        
        # Run FFmpeg
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            # If subtitle burn-in fails, try without subtitles and add separately
            print("Warning: Subtitle burn-in failed, trying alternative method...")
            return merge_video_simple(video_path, audio_path, subtitle_path, output_path)
        
        return output_path
        
    except FileNotFoundError:
        # FFmpeg not found, use MoviePy fallback
        print("FFmpeg not found, using MoviePy fallback...")
        return merge_video_moviepy(video_path, audio_path, output_path)


def merge_video_simple(
    video_path: str,
    audio_path: str,
    subtitle_path: str,
    output_path: str
) -> str:
    """
    Simple merge without subtitle burn-in (subtitles as separate file).
    
    Args:
        video_path: Path to original video file
        audio_path: Path to dubbed audio file
        subtitle_path: Path to subtitle file
        output_path: Path for output video file
        
    Returns:
        Path to merged video file
    """
    cmd = [
        'ffmpeg',
        '-y',
        '-i', video_path,
        '-i', audio_path,
        '-map', '0:v',
        '-map', '1:a',
        '-c:v', 'copy',
        '-c:a', 'aac',
        '-shortest',
        output_path
    ]
    
    subprocess.run(cmd, capture_output=True, text=True, check=True)
    
    print(f"Note: Subtitles saved separately at: {subtitle_path}")
    print("      You can add them to any video player that supports SRT files.")
    
    return output_path


def merge_video_moviepy(
    video_path: str,
    audio_path: str,
    output_path: str
) -> str:
    """
    Merge video with dubbed audio using MoviePy (no subtitle burn-in).
    
    Args:
        video_path: Path to original video file
        audio_path: Path to dubbed audio file
        output_path: Path for output video file
        
    Returns:
        Path to merged video file
    """
    # Load video and audio
    video = VideoFileClip(video_path)
    audio = AudioFileClip(audio_path)
    
    # Set new audio
    final_video = video.set_audio(audio)
    
    # Ensure output duration matches
    if audio.duration < video.duration:
        final_video = final_video.subclip(0, audio.duration)
    
    # Write output
    final_video.write_videofile(
        output_path,
        codec='libx264',
        audio_codec='aac'
    )
    
    # Cleanup
    video.close()
    audio.close()
    final_video.close()
    
    return output_path


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) >= 4:
        video = sys.argv[1]
        audio = sys.argv[2]
        subtitles = sys.argv[3]
        output = sys.argv[4] if len(sys.argv) > 4 else "output_dubbed.mp4"
        
        result = merge_video(video, audio, subtitles, output)
        print(f"Merged video saved to: {result}")
    else:
        print("Usage: python video_merger.py <video> <audio> <subtitles> [output]")

