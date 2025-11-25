"""
Video Dubbing & Caption Generation Pipeline
End-to-end system for video dubbing with synchronized audio and captions.
"""

import os
import json
import argparse
from pathlib import Path

from language_detector import detect_language
from transcriber import transcribe_audio
from translator import translate_text
from tts_generator import generate_speech
from caption_generator import create_subtitles
from video_merger import merge_video


def run_pipeline(
    input_video: str,
    target_language: str,
    output_dir: str = "output"
) -> dict:
    """
    Run the complete video dubbing pipeline.
    
    Args:
        input_video: Path to input video file
        target_language: Target language code (e.g., 'es', 'hi', 'fr')
        output_dir: Directory to save output files
        
    Returns:
        Dictionary containing paths to all generated artifacts
    """
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    video_name = Path(input_video).stem
    artifacts = {}
    
    print("=" * 60)
    print("VIDEO DUBBING & CAPTION GENERATION PIPELINE")
    print("=" * 60)
    
    # Step 1: Language Detection
    print("\n[1/6] Detecting source language...")
    source_language = detect_language(input_video)
    print(f"      Detected language: {source_language}")
    artifacts['source_language'] = source_language
    
    # Step 2: Speech-to-Text (Transcription)
    print("\n[2/6] Transcribing audio...")
    transcription_file = output_path / f"{video_name}_transcription.json"
    transcription = transcribe_audio(input_video, str(transcription_file))
    print(f"      Transcription saved to: {transcription_file}")
    artifacts['transcription'] = str(transcription_file)
    
    # Step 3: Translation
    print(f"\n[3/6] Translating to {target_language}...")
    translation_file = output_path / f"{video_name}_translation_{target_language}.json"
    translation = translate_text(
        transcription, 
        source_language, 
        target_language, 
        str(translation_file)
    )
    print(f"      Translation saved to: {translation_file}")
    artifacts['translation'] = str(translation_file)
    
    # Step 4: Text-to-Speech (TTS) Dubbing
    print(f"\n[4/6] Generating dubbed audio in {target_language}...")
    dubbed_audio = output_path / f"{video_name}_dubbed_{target_language}.mp3"
    generate_speech(translation, target_language, str(dubbed_audio))
    print(f"      Dubbed audio saved to: {dubbed_audio}")
    artifacts['dubbed_audio'] = str(dubbed_audio)
    
    # Step 5: Caption Creation
    print(f"\n[5/6] Creating subtitles...")
    subtitle_file = output_path / f"{video_name}_subtitles_{target_language}.srt"
    create_subtitles(translation, str(subtitle_file))
    print(f"      Subtitles saved to: {subtitle_file}")
    artifacts['subtitles'] = str(subtitle_file)
    
    # Step 6: Video Merge
    print(f"\n[6/6] Merging video with dubbed audio and captions...")
    final_video = output_path / f"{video_name}_dubbed_{target_language}.mp4"
    merge_video(
        input_video, 
        str(dubbed_audio), 
        str(subtitle_file), 
        str(final_video)
    )
    print(f"      Final video saved to: {final_video}")
    artifacts['final_video'] = str(final_video)
    
    print("\n" + "=" * 60)
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 60)
    
    # Save artifacts summary
    summary_file = output_path / f"{video_name}_artifacts.json"
    with open(summary_file, 'w') as f:
        json.dump(artifacts, f, indent=2)
    
    return artifacts


def main():
    parser = argparse.ArgumentParser(
        description="Video Dubbing & Caption Generation Pipeline"
    )
    parser.add_argument(
        "input_video",
        help="Path to input video file"
    )
    parser.add_argument(
        "-t", "--target-language",
        required=True,
        help="Target language code (e.g., 'es' for Spanish, 'hi' for Hindi)"
    )
    parser.add_argument(
        "-o", "--output-dir",
        default="output",
        help="Output directory for generated files (default: output)"
    )
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input_video):
        print(f"Error: Input video not found: {args.input_video}")
        return 1
    
    run_pipeline(
        args.input_video,
        args.target_language,
        args.output_dir
    )
    
    return 0


if __name__ == "__main__":
    exit(main())

