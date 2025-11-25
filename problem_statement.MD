AI Assignment: Video Dubbing & Caption Generation 
1. Problem Statement 
Design and develop an AI-based system that can: 
- Detect the spoken language from an input video, 
- Generate subtitles (captions) in the same or another language, and 
- Dub the video into a target language selected by the user. 
 
The goal is to create an end-to-end automated pipeline that takes a video as input and outputs a dubbed video with synchronized audio and captions. 

2. Objectives 
• Detect source audio language from the input video. 
• Convert audio speech to text (transcription). 
• Translate the text into the target language. 
• Generate natural-sounding dubbed speech (TTS) in the target language. 
• Sync the generated audio and captions with the original video timeline. 
• Produce a final video file with dubbed audio and burned-in subtitles. 

3. Assignment Tasks 
Task 
Description 
Expected Output 
Language Detection 
Automatically detect the spoken language of the input video using an AI model or API. 
Detected language code (e.g., 'en', 'hi', 'gu', ‘ta’) 
Speech-to-Text (Transcription) 
Extract and transcribe the original speech into text with accurate timestamps. 
.srt or .json transcription file with timestamps 
Translation 
Translate the transcribed text into a target language selected by user. 
Translated text file 
Text-to-Speech (TTS) Dubbing 
Generate target language audio using an AI TTS model with natural voice. 
.wav or .mp3 dubbed audio file 
Caption Creation 
Create subtitle files (.srt or .vtt) in the target language using translation output. 
Subtitle file 
Video Merge 
Replace or overlay original audio with the dubbed version, sync captions. 
Final .mp4 video with dubbed audio + captions 
4. Technical Expectations 
Candidates may use any technology stack or API. Preference will be given to solutions demonstrating practical AI integration. 
 
Recommended APIs/Models: 
- Speech Recognition: OpenAI Whisper, Google Speech-to-Text 
- Translation: Google Translate API, AWS Translate, HuggingFace MarianMT 
- Text-to-Speech: ElevenLabs, AWS Polly, Coqui.ai 
- Video Processing: MoviePy, FFmpeg, OpenCV 
 
Preferred Language: Python (Flask or Streamlit optional for UI demo). 

5. Expected Deliverables 
1. Architecture / Design Document. 
2. Code Implementation (Python scripts or Jupyter notebook). 
3. Sample Input Video (15–30 sec). 
4. Output Artifacts: Transcription, Translation, Dubbed Audio, Final Video. 
5. README File with setup instructions. 

7. Submission Guidelines 
• Format: Zip file or GitHub repository link. 
• Directory structure: 
  - /src → source code 
  - /data → sample input/output 
  - /docs → design notes/diagrams 
  - README.md → setup instructions 
• Duration: 5 days from assignment receipt. 
• Submission: Share GitHub or zip file via email. 

8. Bonus (Optional Enhancements) 
• Voice cloning to preserve original speaker tone. 
• Multi-speaker identification and dubbing. 
• Simple upload UI with language selection. 