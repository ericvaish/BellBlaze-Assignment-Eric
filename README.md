# Video Dubbing & Caption Generation System

Name : Eric Vaish  
Email : ericvaish@outlook.com

AI-based system for automatic video dubbing and caption generation.

## Demo Run Output 

```
Development_SSD_DAS/BellBlaze/src via py v3.12.8 (.venv)
x python pipeline.py ../data/input/sample.mp4 -t es -o ../data/output
============================================================
VIDEO DUBBING & CAPTION GENERATION PIPELINE
============================================================

[1/6] Detecting source language...
MoviePy - Writing audio in /var/folders/28/q7h03pkx32506hxq0l39v_d80000gn/T/tmpsp9w9p3q.wav
MoviePy - Done.                                                                                                                                                                            
100%|███████████████████████████████████████| 139M/139M [00:06<00:00, 21.9MiB/s]
      Detected language: en

[2/6] Transcribing audio...
MoviePy - Writing audio in /var/folders/28/q7h03pkx32506hxq0l39v_d80000gn/T/tmp1h6tjw08.wav
MoviePy - Done.                                                                                                                                                                            
/Volumes/DAS/Development_SSD_DAS/BellBlaze/.venv/lib/python3.12/site-packages/whisper/transcribe.py:132: UserWarning: FP16 is not supported on CPU; using FP32 instead
  warnings.warn("FP16 is not supported on CPU; using FP32 instead")
Detected language: English
100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 8937/8937 [00:05<00:00, 1691.99frames/s]
      Transcription saved to: ../data/output/sample_transcription.json

[3/6] Translating to es...
      Translation saved to: ../data/output/sample_translation_es.json

[4/6] Generating dubbed audio in es...
      Dubbed audio saved to: ../data/output/sample_dubbed_es.mp3

[5/6] Creating subtitles...
      Subtitles saved to: ../data/output/sample_subtitles_es.srt

[6/6] Merging video with dubbed audio and captions...
      Final video saved to: ../data/output/sample_dubbed_es.mp4

============================================================
PIPELINE COMPLETED SUCCESSFULLY
============================================================
```

## Features

- Automatic language detection from video
- Speech-to-text transcription with timestamps
- Translation to 30+ languages
- Natural-sounding text-to-speech dubbing
- Subtitle file generation (SRT format)
- Video merge with dubbed audio and burned-in captions

## Requirements

- Python 3.9+
- FFmpeg (system installation)

## Setup

1. Install FFmpeg:

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt update && sudo apt install ffmpeg

# Windows (using chocolatey)
choco install ffmpeg
```

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Full Pipeline

```bash
cd src
python pipeline.py <input_video> -t <target_language> [-o <output_dir>]
```

**Examples:**

```bash
# Dub video to Spanish
python pipeline.py ../data/input/sample.mp4 -t es -o ../data/output

# Dub video to Hindi
python pipeline.py ../data/input/sample.mp4 -t hi -o ../data/output

# Dub video to French
python pipeline.py ../data/input/sample.mp4 -t fr -o ../data/output
```

### Individual Modules

**Language Detection:**
```bash
python language_detector.py <video_path>
```

**Transcription:**
```bash
python transcriber.py <video_path> [output_file.json]
```

**Translation:**
```bash
python translator.py <transcription.json> <target_lang> [output_file.json]
```

**TTS Generation:**
```bash
python tts_generator.py <translation.json> [output_audio.mp3]
```

**Caption Creation:**
```bash
python caption_generator.py <translation.json> [output.srt]
```

**Video Merge:**
```bash
python video_merger.py <video> <audio> <subtitles> [output.mp4]
```

## Supported Languages

| Code | Language   | Code | Language   |
|------|------------|------|------------|
| en   | English    | hi   | Hindi      |
| es   | Spanish    | ta   | Tamil      |
| fr   | French     | te   | Telugu     |
| de   | German     | gu   | Gujarati   |
| it   | Italian    | mr   | Marathi    |
| pt   | Portuguese | bn   | Bengali    |
| ru   | Russian    | ml   | Malayalam  |
| ja   | Japanese   | kn   | Kannada    |
| ko   | Korean     | pa   | Punjabi    |
| zh   | Chinese    | ar   | Arabic     |

## Output Files

After running the pipeline, the following files are generated:

- `*_transcription.json` - Original transcription with timestamps
- `*_translation_<lang>.json` - Translated text with timestamps
- `*_dubbed_<lang>.mp3` - Dubbed audio in target language
- `*_subtitles_<lang>.srt` - Subtitle file
- `*_dubbed_<lang>.mp4` - Final video with dubbed audio and captions
- `*_artifacts.json` - Summary of all generated files

## Project Structure

```
/
├── src/
│   ├── pipeline.py           # Main pipeline orchestrator
│   ├── language_detector.py  # Language detection module
│   ├── transcriber.py        # Speech-to-text module
│   ├── translator.py         # Translation module
│   ├── tts_generator.py      # Text-to-speech module
│   ├── caption_generator.py  # Subtitle creation module
│   └── video_merger.py       # Video merging module
├── data/
│   ├── input/                # Place input videos here
│   └── output/               # Generated outputs
├── docs/
│   └── architecture.txt      # System architecture
├── requirements.txt
└── README.md
```

## Technologies Used

- **OpenAI Whisper** - Speech recognition and language detection
- **Google Translate** - Text translation (via deep-translator)
- **Edge TTS** - Neural text-to-speech synthesis
- **MoviePy** - Video/audio manipulation
- **FFmpeg** - Video processing and subtitle burn-in

